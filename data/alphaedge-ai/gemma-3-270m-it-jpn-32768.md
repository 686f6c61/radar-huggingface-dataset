# alphaedge-ai/gemma-3-270m-it-jpn-32768

## Resumen

`alphaedge-ai/gemma-3-270m-it-jpn-32768` es una version podada (trimmed) del modelo `google/gemma-3-270m-it` de Google, optimizada para japones mediante la reduccion del vocabulario del tokenizador. El autor, alphaedge-ai, aplica la tecnica de trimming descrita por Loick Bourdois en el blog de Hugging Face, que consiste en conservar unicamente los tokens mas frecuentes del idioma objetivo y eliminar el resto del vocabulario original de 262.144 tokens, dejandolo en 32.768.

El resultado es un modelo un 54,76% mas pequeno en numero de parametros (121.297.536 frente a 268.098.176) y con un huella de memoria mucho menor, manteniendo la arquitectura y el comportamiento conversacional del modelo base. Es relevante para despliegues en entornos con recursos muy limitados donde solo se necesita generacion de texto en japones, ya que reduce el tamano del repositorio a unos 0,2 GB en safetensors.

Al tratarse de una poda de vocabulario, el modelo conserva la arquitectura transformer de Gemma 3 pero pierde cobertura de otros idiomas, por lo que su uso queda restringido practicamente al japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text) |
| Parametros totales | 121.297.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base soporta cuantizacion estandar de transformers) |
| Idiomas soportados | japones (ja) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` del modelo base `google/gemma-3-270m-it`, un transformer decoder-only de 270 millones de parametros. La modificacion aplicada es exclusivamente de vocabulario: se reduce el tokenizador de 262.144 a 32.768 tokens (una reduccion del 87,50%) y se recortan las filas correspondientes de la matriz de embeddings y de la capa de salida, lo que explica la reduccion del 54,76% en parametros totales.

El proceso de seleccion de tokens se realizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se indica que se haya realizado un reentrenamiento posterior ni ajuste fino adicional tras la poda; el modelo se presenta como una version trimmed del modelo instruct original. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO en esta variante.

## Capacidades

- Generacion de texto en japones con formato conversacional (chat template).
- Razonamiento y respuesta a instrucciones heredadas del modelo `-it` de Gemma 3.
- Generacion de codigo y matematicas basicas (capacidad heredada del modelo base, aunque degradada por la poda de vocabulario).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al japones; el autor advierte explicitamente de que puede no funcionar bien en otros idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Generacion de texto en japones en dispositivos con poca memoria: el modelo ocupa unos 0,2 GB en safetensors y 121 millones de parametros, lo que permite ejecutarlo en CPU o en GPUs de gama baja para tareas de generacion de texto y chat.
- Chatbots conversacionales en japones para entornos embebidos: el formato conversacional con chat template permite integrarlo en asistentes de atencion al cliente en japones donde el presupuesto de memoria es critico.
- Prototipado rapido de aplicaciones NLP en japones: al ser un modelo pequeno con API de transformers, sirve para validar pipelines de generacion antes de escalar a modelos mayores.
- Clasificacion y etiquetado de texto en japones mediante prompts: el modelo puede usarse para tareas de prompt-based classification en japones con latencia baja.
- Generacion de respuestas en entornos offline o edge: su reducido tamano facilita despliegues en dispositivos sin conexion que requieran generacion de texto en japones.
- Fine-tuning ligero sobre dominios especificos en japones: al tener solo 121 millones de parametros, es viable ajustarlo con LoRA en una unica GPU consumer para tareas verticales.
- Evaluacion comparativa de tecnicas de trimming: sirve como caso de estudio para medir el impacto de la reduccion de vocabulario en el rendimiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica que el modelo "deberia comportarse de forma similar al original" con 32.768 tokens, sin aportar metricas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp16 (121 millones de parametros x 2 bytes) mas el overhead de activaciones y KV cache; en cuantizacion de 8 bits o 4 bits puede bajar de 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en Raspberry Pi y dispositivos similares.
- Opciones de despliegue: transformers (libreria indicada en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; no se menciona soporte explicito de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-270m-it-jpn-32768 | 121.297.536 | no disponible | japones | gemma | Version trimmed del base, vocabulario de 32.768 tokens |
| google/gemma-3-270m-it | 268.098.176 | no disponible | multilingue | gemma | Modelo base original, vocabulario de 262.144 tokens |
| Otros modelos trimmed de la familia | no disponible | no disponible | segun idioma | gemma | No se dispone de datos de comparativas en la informacion proporcionada |

## Limitaciones y advertencias

- La poda de vocabulario elimina tokens no frecuentes en japones, por lo que el rendimiento en otros idiomas puede degradarse severamente, tal como advierte el autor.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas para esta variante; al ser un modelo de 121 millones de parametros, la tendencia a alucinar puede ser alta en tareas complejas.
- Limitaciones de contexto: no se especifica la longitud de contexto soportada en la informacion disponible.
- Restricciones de licencia: el uso esta gobernado por los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial. El modelo no esta afiliado ni respaldado por Google.
- El modelo se distribuye como derivado cuantizado/podado del base; no se garantiza paridad de comportamiento con el original.
- No se dispone de informacion sobre sesgos conocidos ni sobre evaluaciones de seguridad.
- El numero de descargas (48) y likes (0) sugiere un modelo poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-270m-it-jpn-32768
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Blog de introduccion a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper Gemma 3 Technical Report: https://arxiv.org/abs/2503.19786
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
