# croptimum/mobile-judge-lora

## Resumen

`croptimum/mobile-judge-lora` es un adaptador LoRA de rango 16 publicado por el usuario croptimum sobre el modelo base Qwen/Qwen3-0.6B. Su función es actuar como juez binario: recibe una pregunta, un conjunto de hechos y una respuesta candidata, y devuelve `PASS` o `ABSTAIN` según si la respuesta está respaldada por los hechos. El adaptador se distribuye en formato GGUF (f16) para su uso con llama.cpp, lo que lo hace apto para despliegue en dispositivos con recursos muy limitados.

El caso de uso declarado es la verificación de respuestas en una aplicación agrícola ("mobile judge"), donde un sistema generador de respuestas (denominado `synthesizer-v1` en la model card) produce contestaciones a preguntas de agricultores y este adaptador filtra las que no se sostienen sobre los hechos proporcionados. El interés radica en que demuestra que un modelo de 0,6 mil millones de parámetros con un adaptador pequeño puede realizar una tarea de verificación factual restringida, aunque con limitaciones importantes de fiabilidad.

Se trata de un prototipo de investigación con cero descargas y cero likes en el momento de la consulta, publicado el 25 de diciembre de 2026, sin benchmarks públicos ni pipeline declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre transformer Qwen3-0.6B |
| Parametros totales | No disponible (modelo base Qwen3-0.6B; el adaptador LoRA no declara recuento) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF en f16 para el adaptador; el modelo base se usa en Q4_K_M (según la model card) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA); base en GGUF Q4_K_M |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 entrenado sobre Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. La model card indica que el adaptador está pensado para funcionar exclusivamente con el archivo `Qwen_Qwen3-0.6B-Q4_K_M.gguf` de `bartowski/Qwen_Qwen3-0.6B-GGUF`, y advierte explícitamente de que no funciona con otros modelos ni con otras cuantizaciones del base.

El protocolo de inferencia es estricto: prompt Qwen3 ChatML con un bloque think vacío, decodificación greedy y una gramática restringida (`root ::= "PASS" | "ABSTAIN"`) que fuerza la salida a una de esas dos etiquetas. El mensaje de sistema debe ser exactamente el texto especificado en la model card y el mensaje de usuario es un JSON compacto con tres campos: `question`, `facts` y `answer`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La model card menciona que las respuestas incorrectas usadas en los tests fueron escritas por reglas y por Claude, y que las etiquetas del último test fueron mayoritariamente generadas por reglas, sin revisión humana. También incluye un hash de verificación (`34a6ee76035803d9c68de458a435e35d7b7139e5546451eff7a7d0efcf4992a0-256`) sin contexto adicional sobre su función.

## Capacidades

- Clasificación binaria de corrección factual: devuelve `PASS` o `ABSTAIN` ante una terna pregunta/hechos/respuesta.
- Detección de respuestas que contradicen los hechos, invierten un dato, cambian un número o un nombre, convierten una duda en certeza o responden a otra pregunta.
- Salida restringida mediante gramática, lo que garantiza que la respuesta sea siempre una de las dos etiquetas válidas.
- Diseñado para ejecutarse con llama.cpp sobre el modelo base cuantizado en Q4_K_M.
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso declarados.
- No multilingüe: solo inglés.
- No dispone de modo de pensamiento operativo; el bloque think se deja vacío a propósito.

## Casos de uso

- Verificación de respuestas en asistentes agrícolas: el adaptador se sitúa entre un generador de respuestas y el usuario final para descartar contestaciones que no estén respaldadas por los datos de entrada (previsión meteorológica, datos de campo, etc.).
- Filtro de salida en pipelines RAG: dado un contexto recuperado y una respuesta generada, el juez emite `ABSTAIN` cuando la respuesta introduce información ausente del contexto, como en el ejemplo de la model card sobre previsión de lluvia.
- Control de calidad previo a la publicación de contenido generado: se puede usar para marcar borradores que alteran cifras, nombres o cantidades respecto a una fuente estructurada.
- Evaluación automática de sistemas generadores: permite medir de forma rápida qué proporción de respuestas de un modelo se ajustan a los hechos proporcionados, con un coste de inferencia mínimo.
- Despliegue en dispositivos móviles o edge: al ser un adaptador LoRA sobre un modelo de 0,6B en Q4_K_M, el conjunto puede ejecutarse en hardware modesto con llama.cpp.
- Experimentación académica sobre verificación factual de bajo coste: sirve como línea base reproducible para comparar adaptadores de jueces binarios sobre modelos pequeños.
- Integración en aplicaciones de campo con conectividad intermitente: el bajo requisito de cómputo permite ejecutar la verificación localmente sin depender de un servicio en la nube.

## Benchmarks y rendimiento

La model card publica resultados de desarrollo sobre el base en 4 bits (Q4_K_M):

| Test | Sin entrenar | Entrenado |
|---|---|---|
| Hechos reales de la app: respuestas incorrectas detenidas | 1 de 89 | 85 de 89 |
| Hechos reales de la app: respuestas correctas aprobadas | 71 de 72 | 66 de 72 |
| Tipos de error nunca entrenados: detenidos | 2 de 100 | 83 de 100 |
| Errores que `synthesizer-v1` realmente comete: detenidos | no medido | 7 de 70 |

Advertencia de la propia model card: los errores de las tres primeras filas fueron escritos por reglas y por Claude, y la última fila usó las respuestas reales del Synthesizer, etiquetadas mayoritariamente por reglas y sin revisión humana. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada; el base Qwen3-0.6B en Q4_K_M ocupa del orden de unos pocos cientos de MB, pero no se ha medido ni publicado.
- GPU recomendadas: no disponibles. El formato GGUF y el tamaño del base permiten inferencia en CPU y en GPUs consumer.
- Compatibilidad con GPU consumer: no declarada explícitamente; por el tamaño del modelo base, es previsible que quepa en GPUs consumer modestas, pero no hay mediciones publicadas.
- Opciones de despliegue: llama.cpp (formato GGUF y gramática GBNF para forzar `PASS`/`ABSTAIN`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| croptimum/mobile-judge-lora | LoRA r16 sobre Qwen3-0.6B | No disponible | Juez binario PASS/ABSTAIN | Apache 2.0 | Hugging Face |
| Qwen3-0.6B base | 0,6B | No disponible | Generación general | Apache 2.0 | Hugging Face |
| Otros jueces LLM (p. ej. Prometheus, Llama Guard) | No disponible en esta ficha | No disponible | Evaluación / moderación | Distintas | Hugging Face |

No se dispone de datos de comparación con modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No debe usarse como mecanismo de seguridad: la model card advierte de que deja pasar la mayoría de los errores propios del Synthesizer (solo detiene 7 de 70).
- No detecta inversiones de causa y efecto: 0 de 10 en las pruebas realizadas.
- Solo inglés; no funciona en otros idiomas.
- Las etiquetas de entrenamiento y evaluación no han sido revisadas por una persona.
- Requiere el modelo base y la cuantización exactos (`Qwen_Qwen3-0.6B-Q4_K_M.gguf` de bartowski); no funciona con otros modelos ni con otras cuantizaciones.
- Requiere un prompt de sistema literal y un formato JSON de usuario estrictos; desviaciones pueden producir salidas incorrectas.
- Es un prototipo de investigación, no un sistema de asesoramiento agrícola.
- Licencia Apache 2.0 permite uso comercial, pero el estado de prototipo y las limitaciones anteriores desaconsejan su uso en producción sin evaluación adicional.
- No hay número de descargas ni de likes en el momento de la consulta, lo que refleja que es un artefacto recién publicado y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/croptimum/mobile-judge-lora
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Cuantización base usada: https://huggingface.co/bartowski/Qwen_Qwen3-0.6B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
