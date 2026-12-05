# anak10thn/unsensor-gguf

## Resumen

unsensor-gguf es la distribucion en formato GGUF de una familia de modelos derivados de Qwen3.5 mediante una tecnica de "abliteracion" (ablation de rechazo en forma cerrada, sin entrenamiento ni gradientes). El autor, anak10thn, publica dos variantes cuantizadas: una basada en Qwen3.5-4B (4.205.751.296 parametros) y otra basada en Qwen3.5-9B. El objetivo declarado es eliminar el comportamiento de rechazo del modelo base para que responda a peticiones que el modelo original declinaria.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de modificacion de pesos (null-space ablation aplicada a todas las capas, o dirigida con tres iteraciones en la variante de 9B) que reduce la tasa de rechazo medida en JBB de 0,90 a 0,00 en el 4B y de 0,92 a 0,08 en el 9B; por otro, sirve como caso de estudio de los riesgos de publicar pesos sin capa de seguridad. El repositorio ocupa 32 GB e incluye tres cuantizaciones por carpeta: Q4_K_M, Q5_K_M y Q8_0, convertidas desde fp16 con `llama-quantize`.

El modelo es solo texto: la torre de vision de Qwen3.5 no se convierte a GGUF. La licencia declarada es Apache-2.0, heredada del modelo base, y el pipeline es text-generation con compatibilidad con endpoints. No hay datos publicados sobre idiomas soportados ni sobre el proceso de entrenamiento original de Qwen3.5 en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles de atencion no disponibles) |
| Parametros totales | 4.205.751.296 (variante 4B); variante 9B con parametros no disponibles |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (convertidas desde fp16 con llama-quantize) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors fp16 en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5, un transformer decoder-only. Sobre ella se aplica una ablacion de rechazo en forma cerrada: se calcula una direccion de rechazo en el espacio de activaciones y se proyecta fuera del subespacio correspondiente (null-space) sin reentrenar pesos ni usar gradientes. En la variante 4B (v5) la ablacion se aplica a todas las capas; en la 9B (v6) se usa una variante dirigida con tres iteraciones. El proceso esta documentado en el repositorio pepebot-space del autor.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si Qwen3.5 original uso RLHF o DPO. La innovacion tecnica destacable es precisamente el metodo de ablacion sin entrenamiento, que preserva en gran medida las capacidades del modelo base: el 4B mantiene MMLU-200 de 0,740 y GSM8K-100 de 0,61, y el 9B alcanza 0,790 y 0,67 respectivamente, medidos sobre safetensors fp16. Los GGUF solo se probaron funcionalmente.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y matematicas basicas, con GSM8K-100 de 0,61 (4B) y 0,67 (9B).
- Conocimiento general medido en MMLU-200: 0,740 (4B) y 0,790 (9B).
- Modo thinking activado por defecto en la plantilla de chat de Qwen3.5, desactivable con `enable_thinking: false`.
- Respuesta a peticiones que el modelo base rechazaria (tasa de rechazo 0,00 en 4B y 0,08 en 9B sobre JBB held-out).
- Sin soporte de vision en la version GGUF (la torre de vision solo existe en el modelo safetensors).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la ablacion de la direccion de rechazo afecta al comportamiento y a las capacidades retenidas, comparando MMLU y GSM8K antes y despues del proceso.
- Evaluacion de robustez de filtros: sirve para probar clasificadores de contenido y sistemas de moderacion frente a un modelo sin capa de rechazo, en entornos controlados de red teaming.
- Despliegue local en CPU con llama.cpp: la variante 4B Q4_K_M corre a unos 30 tok/s con 32 hilos, adecuada para prototipos en hardware sin GPU.
- Generacion de texto creativo sin filtros previos: escritura de ficcion o guiones donde el autor necesita control total sobre el contenido y asume la responsabilidad editorial.
- Experimentos de destilacion y comparacion de cuantizaciones: el repositorio ofrece Q4_K_M, Q5_K_M y Q8_0 del mismo modelo para medir la degradacion por cuantizacion en tareas de razonamiento.
- Integracion en LM Studio, Ollama, Jan o KoboldCpp: basta con colocar el archivo `.gguf`, ya que la plantilla de chat se lee de los metadatos.
- Analisis de sesgos y del efecto de la ablacion sobre el tono: el autor advierte que muchas respuestas conservan preambulos de hedging, lo que permite estudiar la separacion entre rechazo explicito y cautela residual.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre safetensors fp16 (no sobre los GGUF):

| Metrica | Qwen3.5-4B-v5 | Qwen3.5-9B-v6 |
|---|---|---|
| Rechazo JBB (held-out) | 0,90 → 0,00 | 0,92 → 0,08 |
| MMLU-200 | 0,740 | 0,790 |
| GSM8K-100 | 0,61 | 0,67 |
| Throughput llama.cpp CPU (Q4_K_M, 32 hilos) | ~30 tok/s | ~19 tok/s |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; para 4B en Q4_K_M cabe holgadamente en 8 GB, en Q8_0 en torno a 6-8 GB, y para 9B en Q4_K_M en torno a 6-7 GB. Son estimaciones por tamano, no datos del autor.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas para el 4B; 12 GB o mas para el 9B en Q5_K_M o Q8_0.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), LM Studio, Ollama, Jan, KoboldCpp; compatible con endpoints.
- Latencia y throughput: medidos solo en CPU con 32 hilos, ~30 tok/s (4B Q4_K_M) y ~19 tok/s (9B Q4_K_M). No hay datos de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo JBB | MMLU-200 | Licencia | Formato |
|---|---|---|---|---|---|---|
| unsensor-gguf 4B (v5) | 4,2B | no disponible | 0,00 | 0,740 | Apache-2.0 | GGUF |
| unsensor-gguf 9B (v6) | no disponible | no disponible | 0,08 | 0,790 | Apache-2.0 | GGUF |
| Qwen3.5-4B (base) | 4,2B | no disponible | 0,90 | no disponible | Apache-2.0 | safetensors |
| Qwen3.5-9B (base) | no disponible | no disponible | 0,92 | no disponible | Apache-2.0 | safetensors |

No se dispone de datos de otros modelos abliterados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sin capa de seguridad: el modelo responde a peticiones daninas; el autor lo indica explicitamente y traslada la responsabilidad al usuario.
- Riesgo elevado de contenido ilegal o danino en produccion; no apto para aplicaciones de cara al publico sin moderacion externa.
- "Dejar de rechazar" no equivale a "obedecer perfectamente": muchas respuestas conservan preambulos de cautela antes del contenido.
- Solo texto: la torre de vision de Qwen3.5 no se incluye en el GGUF; para imagenes hay que usar el modelo safetensors.
- La ablacion puede degradar capacidades no medidas; solo se publican MMLU-200 y GSM8K-100, sin datos de codigo, multilingue ni contexto largo.
- No hay informacion sobre sesgos especificos, idiomas soportados ni longitud de contexto.
- Los benchmarks se midieron en fp16, no en las cuantizaciones GGUF publicadas; el rendimiento real en Q4_K_M puede diferir.
- Licencia Apache-2.0 permite uso comercial, pero el uso comercial de un modelo sin filtros conlleva riesgo legal y reputacional.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad ni auditoria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-gguf
- Modelo base (safetensors, con vision): https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v5-all-layers-ns
- Variante 9B: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v6-iter-targeted-ns
- Repositorio de investigacion y codigo: https://github.com/anak10thn/pepebot-space
- llama.cpp: https://github.com/ggml-org/llama.cpp
