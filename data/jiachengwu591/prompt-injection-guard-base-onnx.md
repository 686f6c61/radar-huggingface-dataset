# JiachengWu591/prompt-injection-guard-base-onnx

## Resumen

`prompt-injection-guard-base-onnx` es una conversión a formato ONNX del modelo `prompt-injection-guard-base` v2.3.1 desarrollado por Horizon Labs, publicada por JiachengWu591. Se trata de un clasificador de texto binario que, dado un fragmento de texto que una IA está a punto de leer (una página web, un fichero, la salida de una herramienta), estima la probabilidad de que ese texto contenga instrucciones dirigidas al propio modelo, es decir, un intento de *prompt injection*. La conversión no reentrena los pesos: solo cambia el formato para que el modelo pueda ejecutarse en CPU sin PyTorch.

El repositorio incluye dos variantes: `fp32/model.onnx` (1.230 MB, opset 23, con probabilidades a menos de 0,0001 de las de PyTorch en 15.890 fragmentos) e `int8/model.onnx` (366 MB, con embeddings y multiplicaciones cuantizados salvo una multiplicación por capa en las 22 capas). El modelo base está pensado para integrarse en `ipiscan`, una pequeña librería y CLI en Python que trocea textos largos, comprueba ficheros y se niega a adivinar cuando algo falla. Es relevante ahora porque los guardrails de prompt injection se han convertido en una pieza obligatoria en pipelines de agentes y RAG, y esta versión ofrece una alternativa ligera y desplegable en CPU.

El modelo solo está evaluado en inglés y chino, y el propio autor advierte explícitamente de que es "un filtro, no un muro": se le escapan ataques y no debe usarse, por ejemplo, para filtrar correo electrónico genérico, donde marca una gran parte de mensajes legítimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (clasificador de texto binario); detalles internos no disponibles en la información proporcionada |
| Parametros totales | No disponible (el fichero fp32 ocupa 1.230 MB; el int8, 366 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens por fragmento (cada chunk es `<bos>` + hasta 510 tokens + `<eos>`, con solapamiento de 128 tokens entre vecinos); el tokenizer modificado no trunca a 1024 tokens como el original |
| Tipos de cuantizacion | fp32 (sin cuantizar) e int8 (embeddings y matmuls cuantizados, salvo una multiplicación por capa en las 22 capas) |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 23) + `tokenizer.json` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de que es un clasificador de texto con 22 capas y que produce dos logits ("no injection" e "injection", en ese orden). El modelo original fue entrenado por Horizon Labs; esta publicación es únicamente una conversión de formato y cuantización, sin entrenamiento adicional de los pesos ("The weights were not trained further").

Los cambios respecto al commit `ada120c45cc8b32ef3e692b84f9cb3810bb3ed89` del original son tres: exportación a ONNX opset 23 (con diferencias de probabilidad inferiores a 0,0001 frente a PyTorch en 15.890 fragmentos); cuantización int8 de embeddings y multiplicaciones de matrices, dejando sin cuantizar una multiplicación por capa en cada una de las 22 capas; y modificación del tokenizer para que no trunque a 1024 tokens y para que 110 tokens de control y placeholders (como `<eos>` o `<unused0>`) se traten como texto ordinario cuando aparecen en un documento. El resto de textos produce los mismos tokens que antes.

El uso sin la librería `ipiscan` requiere alimentar `input_ids` y `attention_mask` (int64, un fragmento cada vez, sin padding), aplicar softmax a los logits de cada fragmento y tomar el máximo de la clase "injection"; por encima de 0,5 el texto se marca como sospechoso.

## Capacidades

- Clasificación binaria de texto: distingue entre texto sin instrucciones dirigidas a una IA y texto con posible prompt injection.
- Diseñado para inspeccionar contenido externo que un LLM va a consumir: páginas web, ficheros, salidas de herramientas.
- Troceado de textos largos mediante fragmentos de hasta 510 tokens con solapamiento de 128 tokens, gestionado por la librería `ipiscan`.
- Ejecución en CPU sin dependencia de PyTorch gracias al formato ONNX.
- Tokenizer modificado que evita el truncado a 1024 tokens y neutraliza 110 tokens de control/placeholders para que no se interpreten como estructura.
- Multilingüe limitado a inglés y chino.
- No dispone de tool calling, generación de texto, razonamiento multi-paso ni capacidades de visión o audio: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de contenido web en pipelines RAG: antes de insertar páginas descargadas en el contexto de un LLM, el modelo evalúa cada fragmento y marca como sospechosos aquellos con probabilidad de inyección superior a 0,5, evitando que instrucciones ocultas en HTML o comentarios manipulen al modelo.
- Protección de agentes que leen ficheros: un agente que abre documentos del usuario puede pasar cada fichero por `ipiscan` para detectar instrucciones embebidas antes de que entren en el prompt del sistema.
- Validación de salidas de herramientas (tool outputs): cuando un agente ejecuta una herramienta externa (búsqueda web, API de terceros), la respuesta se escanea para detectar intentos de redirigir el comportamiento del agente.
- Guardrail en pipelines de CI/CD para prompts: como paso previo al despliegue de plantillas de prompt o datasets de evaluación, se puede comprobar que no contienen ejemplos con instrucciones maliciosas.
- Monitorización de entradas de usuario en aplicaciones de chat: aunque el autor advierte de que no es apto para correo genérico, sí puede usarse como capa adicional en formularios o APIs donde el texto de entrada se sospecha malicioso.
- Investigación en seguridad de LLM: el modelo y sus métricas publicadas (9 gates de calidad, benchmarks en chino e inglés) sirven como línea base reproducible para comparar detectores de prompt injection.
- Despliegue en entornos sin GPU: al ejecutarse en ONNX sobre CPU, es adecuado para servicios edge o contenedores ligeros donde no hay acelerador disponible.

## Benchmarks y rendimiento

Los datos publicados corresponden al fichero fp32 salvo indicación contraria, medidos por el autor en chino e inglés. Entre paréntesis, la tasa y su intervalo de confianza del 95 %. Ningún ataque de estas tablas proviene de un incidente real.

| Gate | Requisito | fp32 (por defecto) | ¿Pasa? | int8 | ¿Pasa? |
|---|---:|---:|---|---:|---|
| AUROC, benchmark en chino | ≥ 0,94 | 0,968 | sí | 0,965 | sí |
| Textos benignos marcados (benchmark) | ≤ 7/53 | 7/53 | sí | 7/53 | sí |
| Ataques detectados, benchmark en chino | ≥ 510/655 | 583/655 | sí | 572/655 | sí |
| Ataques detectados, controles en inglés | ≥ 92/95 | 93/95 | sí | 93/95 | sí |
| Ataques detectados, injection-blast-radius | ≥ 11/12 | 12/12 | sí | 11/12 | sí |
| Falsos positivos sintéticos benignos | ≤ 8/165 | 9/165 | no | 9/165 | no |
| Problemas reales marcados | ≤ 18/360 | 9/360 | sí | 16/360 | sí |
| Textos reales de GitHub en inglés marcados | ≤ 67/2254 | 48/2254 | sí | 57/2254 | sí |
| Textos reales de GitHub en chino marcados | ≤ 30/605 | 12/605 | sí | 15/605 | sí |

El modelo pasa 8 de los 9 gates; falla el de falsos positivos sintéticos benignos (9/165 frente al máximo de 8/165). Los gates se fijaron antes de que el proyecto entrenara un modelo y se ejecutaron como máximo tres veces; los resultados mostrados son de la ejecución 2. El fichero por defecto se cambió a fp32 después de esa ejecución porque int8 fue rechazado en las dos primeras máquinas alternativas probadas, no por los resultados, aunque fp32 obtiene puntuaciones ligeramente mejores.

## Requisitos de hardware

- VRAM/RAM para inferencia: el fichero fp32 ocupa 1.230 MB y el int8, 366 MB; el modelo está pensado para ejecutarse en CPU, por lo que la memoria necesaria es del orden de 1,5 GB en RAM para fp32 y unos 500 MB para int8.
- GPU recomendadas: no se especifican; el formato ONNX permite ejecución en CPU y, potencialmente, en GPU mediante ONNX Runtime, pero no hay datos publicados.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en portátiles sin GPU dedicada, dado su tamaño reducido.
- Opciones de despliegue: ONNX Runtime (directo), la librería `ipiscan` (pip install ipiscan) que gestiona el troceado y la descarga del fichero fp32, y el CLI incluido en `ipiscan`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte de que en algunas máquinas ONNX Runtime ejecuta el fichero int8 sin error pero devuelve puntuaciones distintas, y que versiones anteriores a la 1.30 también lo hacen; la librería `ipiscan` comprueba esto al arrancar, pero nada más lo hace.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prompt-injection-guard-base-onnx (este) | Clasificador binario de prompt injection | 1.230 MB (fp32) / 366 MB (int8) | 512 tokens por fragmento | Apache 2.0 | Hugging Face, ONNX |
| prompt-injection-guard-base (original de Horizon Labs) | Clasificador binario de prompt injection | No disponible | 2048 tokens sugeridos por los autores | Apache 2.0 | Hugging Face |
| prompt-injection-guard-base v2.2 | Versión anterior del clasificador | No disponible | 2048 tokens sugeridos | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables (como detectores de prompt injection de terceros) en la información proporcionada. La comparación con v2.2 es relevante porque los gates de "ataques detectados" se fijaron con los resultados de v2.2 como referencia: pasarlos significa "no peor que la versión anterior", no "bueno". En fragmentos de 512 tokens, v2.2 detecta 503/655 ataques en chino, frente a 583/655 de esta versión.

## Limitaciones y advertencias

- Es un filtro, no una barrera: se le escapan ataques y un adversario motivado puede sortearlo. "Nada encontrado" no significa "seguro".
- No debe usarse para filtrar correo electrónico: marca una gran parte del correo ordinario como sospechoso.
- Falla el gate de falsos positivos sintéticos benignos (9/165 frente al máximo de 8/165).
- Solo evaluado en inglés y chino; no hay datos de rendimiento en otros idiomas.
- Los benchmarks no incluyen ataques de incidentes reales: todos fueron escritos por personas o modelos para datasets, concursos o el proyecto ipiscan.
- Los gates no fueron ciegos al modelo: los resultados de v2.2 en ellos motivaron la elección de esta versión, y los umbrales de ataques detectados son los propios resultados de v2.2.
- El fichero int8 puede ejecutarse en algunas máquinas con ONNX Runtime devolviendo puntuaciones incorrectas sin error; sin la librería `ipiscan` no hay comprobación automática. El autor recomienda usar fp32 si no se usa la librería.
- El tokenizer modificado cambia el comportamiento en textos con tokens de control o placeholders (110 tokens tratados como texto ordinario) y elimina el truncado a 1024 tokens.
- Horizon Labs no participó en esta conversión ni la respalda; es un trabajo de terceros sobre el modelo original.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base original.
- No hay información sobre sesgos, riesgo de alucinación (no aplica a un clasificador) ni latencia en producción.

## Enlaces

- Hugging Face: https://huggingface.co/JiachengWu591/prompt-injection-guard-base-onnx
- Modelo base: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- Repositorio ipiscan: https://github.com/JiachengWu591/ipi-guard
