# FeraVolt/Laya-Multilingual-RU-EN-Q8-ONNX

## Resumen

Laya-Multilingual-RU-EN-Q8-ONNX es una versión cuantizada a 8 bits del modelo convaiinnovations/laya-multilingual, una red de decisión ("decision model") de Convai Innovations pensada para seleccionar entre acciones o continuaciones en un flujo de agente. FeraVolt publica esta variante en formato ONNX orientada a ejecución en CPU, con apenas 0,5 GB de repositorio y pesos comprimidos a 455 MB frente a los 646 MB del original en FP16.

El modelo no es un LLM generativo generalista al uso: su función declarada es "elección local de acción" (выбор действия) en el runtime del agente Nekko, consumiendo cuatro opciones candidatas por consulta y emitiendo una decisión. Por eso el paquete incluye config.json, tokenizer.json, tokenizer_config.json y rl_agent_config.json extraídos de la release decision-models-v1 de Nekko; sin esos ficheros auxiliares las ponderaciones no son utilizables.

Su relevancia radica en la reducción de huella sin degradar la decisión empírica: según el autor, en 8 consultas de control con 4 opciones, las decisiones coincidieron con el modelo FP16 en todos los casos y ambos acertaron 6 de 8, con una desviación máxima de logit de 0,05186 y una mediana de latencia de 43,48 ms frente a 43,271 ms en 8 hilos sobre un Xeon E5-1680 v3. Origen de los pesos: versión e4e9ddf de Laya Multilingual, exportada en FP16 por Nekko.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer según el modelo base convaiinnovations/laya-multilingual; no se detalla más en la información disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Estado final en Q8 ONNX: tabla de tokens en 8 bits con escala y offset por fila ajustados por mínimos cuadrados; 604 filas cuantizadas, resto de capas en FP16; tokens frecuentes de frases sintéticas RU/EN mantenidos sin redondeo |
| Idiomas soportados | Ruso (ru) y inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model_fp16.onnx como referencia FP16; pesos principales en 8 bits) |

## Arquitectura y entrenamiento

La arquitectura procede del modelo base convaiinnovations/laya-multilingual (versión e4e9ddf), exportado en FP16 desde la release [Nekko decision-models-v1](https://github.com/nekko-labs/nekko-agent/releases/tag/decision-models-v1). No se publica información en la model card sobre número de capas, dimensión de ocultas, datos de entrenamiento, número de tokens ni si hubo RLHF/DPO; únicamente se indica que el modelo actúa como selector de acción dentro del runtime del agente, con una plantilla de cuatro opciones por decisión.

La modificación de FeraVolt se limita a la tabla de tokens: para cada fila se calculan códigos de 8 bits, escala y offset por mínimos cuadrados, conservando sin redondeo los tokens más frecuentes en frases sintéticas en ruso e inglés. Las capas no seleccionadas permanecen en FP16, de modo que la salida es una mezcla de pesos cuantizados y FP16 embebida en un ONNX. El procedimiento de calibración se publica en [calibrate-helpers.py](https://github.com/feravolt/nekko-agent/blob/main/scripts/calibrate-helpers.py) y, según el autor, no emplea historial de conversaciones.

## Capacidades

- Selección de acción local: dado un estado y un conjunto de cuatro opciones, emite una decisión, con validación declarada de 6 aciertos sobre 8 consultas de control.
- Compatibilidad binaria con el flujo Nekko Agent: el nombre del fichero ONNX se conserva para el cargador del agente.
- Operación en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Bilingüe ruso-inglés en la superficie de tokenización y decisión.
- No consta capacidad de generación de texto libre, código, matemáticas, visión, audio, tool calling, multi-step reasoning ni modo de razonamiento extendido; el runtime de agente es externo al modelo.

## Casos de uso

- Ruteo de agentes en local: desplegar el modelo junto a Nekko Agent para decidir entre cuatro herramientas candidatas por turno de conversación, con el runtime encargándose del estado y este ONNX del paso de selección.
- Asistencia de voz o chat en ruso sobre hardware sin GPU: los 455 MB de pesos y ~43 ms de mediana en 8 hilos permiten responder al instante en una CPU Xeon o equivalentes domésticos.
- Cumplimiento y privacidad de datos: al ejecutarse en CPU y no usar historial de chat durante la calibración, encaja en casos donde las conversaciones no pueden salir del entorno local.
- Servicios de atención en ruso con presupuesto de infraestructura reducido: el coste marginal de una instancia CPU es sustancialmente menor que el de una GPU capaz de servir el modelo FP16 completo.
- Prototipado offline de agentes: la licencia Apache 2.0 permite integrarlo en pipelines internos, en contenedores sin drivers CUDA y en entornos IA-32 de pruebas.
- Despliegue en el borde (edge) dentro de dispositivos con memoria limitada: los 0,5 GB de repositorio caben en un contenedor ligero o en un mini-PC con 2 GB de RAM libres.
- Comparación de impacto de cuantización en tus propias tareas: usar la variante Q8 ONNX frente al FP16 para medir la degradación en tu distribución de entradas, evitando las 8 consultas del autor como única referencia.

## Benchmarks y rendimiento

| Prueba | FP16 | Q8 ONNX | Fuente |
|---|---|---|---|
| Aciertos en 8 consultas de control (4 opciones) | 6/8 | 6/8 | Model card |
| Mediana de latencia, 8 hilos, Xeon E5-1680 v3, ONNX Runtime CPU, tras calentar, 3 repeticiones | 43,271 ms | 43,48 ms | Model card |
| Desviación máxima de logit | — | 0,05186 | Model card |
| Tamaño de pesos | 646 MB | 455 MB | Model card |
| Filas de tokenización cuantizadas | 0 | 604 | Model card |

No se han publicado resultados de benchmark estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El propio autor advierte en la model card que la muestra de 8 consultas es pequeña y no demuestra precisión general ni aceleración en otras tareas.

## Requisitos de hardware

- VRAM: no requiere GPU; con 455 MB de pesos, puede ejecutarse con menos de 1 GB de RAM libre en CPU.
- GPU recomendadas: ninguna en particular; el formato ONNX es ejecutable en CPU y opcionalmente con aceleradores ONNX Runtime (CUDA, DirectML, OpenVINO) si se dispone de ellos.
- Compatibilidad con GPU consumer: sí, siempre que haya una versión de ONNX Runtime con backend habilitado, aunque el gráfico publicado es solo de CPU.
- Opciones de despliegue: ONNX Runtime (CPU), integración con Nekko Agent; vLLM, llama.cpp, Ollama y TGI no son compatibles con este paquete porque el modelo no es un LLM generativo estándar.
- Latencia y throughput: mediana de 43,48 ms en 8 hilos sobre Xeon E5-1680 v3 tras calentamiento; el throughput real depende del bucle del agente y no se reporta.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| Laya-Multilingual-RU-EN-Q8-ONNX (este) | No disponible | No disponible | Apache 2.0 | ONNX Q8 + FP16 | 6/8 aciertos; 43,48 ms mediana en CPU |
| convaiinnovations/laya-multilingual (base) | No disponible | No disponible | No disponible | No disponible | 6/8 aciertos; 43,271 ms medianos en CPU FP16 (cifra del autor) |
| Nekko decision-models-v1 (release) | No disponible | No disponible | No disponible | FP16 | No disponible |

No se han identificado alternativas comparables en la información proporcionada, más allá del modelo base y del paquete de la release de Nekko; se recomienda consultar el repositorio del agente para ver si coexisten otras variantes de decisión.

## Limitaciones y advertencias

- No es un modelo generativo: la model card habla de "elección local de acción" y exige un fichero rl_agent_config.json y un tokenizer concreto para funcionar; usarlo fuera del flujo de Nekko probablemente produzca salidas no interpretables.
- La validación es extremadamente limitada: 8 consultas de control con 4 opciones y 3 repeticiones; no hay datos de robustez, dominio de entrenamiento, sesgos ni tasas de alucinación de logit frente a datos reales.
- Idiomas restringidos a ruso e inglés; no se ofrece soporte para español u otros idiomas.
- Contexto y número de parámetros no publicados: no es posible dimensionar el modelo fuera del runtime Nekko sin inspeccionar config.json.
- Licencia Apache 2.0: permite uso comercial sin restricciones más allá de las condiciones de la licencia, incluida la atribución; no se han identificado limitaciones adicionales por la parte del cuantizador.
- La cuantización es selectiva (604 filas de tokenización Q8 y resto FP16), por lo que el tamaño final depende del modelo base; si este se actualiza o cambia, la variante Q8 debe regenerarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y el modelo base no cuenta con documentación de arquitectura detallada en la extracción disponible; conviene revisar el papel antes de uso productivo.
- La latencia CPU reportada (43 ms) corresponde a 8 hilos; con menos hilos, en virtualización o con agresividad de DVFS, puede degradarse sin cotas publicadas.

## Enlaces

- [Hugging Face: FeraVolt/Laya-Multilingual-RU-EN-Q8-ONNX](https://huggingface.co/FeraVolt/Laya-Multilingual-RU-EN-Q8-ONNX)
- [Repositorio del cuantizador (feravolt/nekko-agent)](https://github.com/feravolt/nekko-agent)
- [Script de calibración](https://github.com/feravolt/nekko-agent/blob/main/scripts/calibrate-helpers.py)
- [Release Nekko decision-models-v1](https://github.com/nekko-labs/nekko-agent/releases/tag/decision-models-v1)
- [Modelo base: convaiinnovations/laya-multilingual](https://huggingface.co/convaiinnovations/laya-multilingual) (referencia por base_model, no incluida en la extracción)
- SHA-256 de model_fp16.onnx: `cfcf968a2b1b03a407a1f7f9093d0a011fb8dcbe19fbc362ae2c991c3b691b3d`
