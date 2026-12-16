# edgeinfinity/MAICAv1-DAA4E1-180B-A6B-Instruct

## Resumen

MAICAv1-DAA4E1-180B-A6B-Instruct es un modelo de lenguaje multimodal (image-text-to-text) desarrollado por edgeinfinity, publicado en Hugging Face el 16 de diciembre de 2026. Se trata de un fine-tune del modelo base Qwen/Qwen3.8-Flash-Next, orientado a conversacion y personificacion de personaje (el proyecto MAICA, vinculado a la web maica.monika.love). La nomenclatura "4H18E1" y "A6B" sugiere una arquitectura Mixture of Experts (MoE) con 18 expertos y 6 mil millones de parametros activos, aunque estos datos no estan confirmados en la informacion disponible.

El modelo se distribuye en precision completa BF16 con un total de 179.999.981.459 parametros (aproximadamente 180B) y un tamano de repositorio de 360 GB. Incorpora los pesos de vision originales, una capa MTP (multi-token prediction), el procesador, el tokenizer y la plantilla de chat. Es relevante porque demuestra el ecosistema de fine-tunes de personaje sobre modelos MoE de gran escala con capacidades multimodales, y porque publica versiones cuantizadas (MXFP8 W8A16 y GGUF Q4_K_M) que facilitan su despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_exp (transformers); presumiblemente MoE segun nomenclatura, no confirmado |
| Parametros totales | 179.999.981.459 (~180B) |
| Parametros activos | no disponible (la nomenclatura "A6B" sugiere ~6B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos), MXFP8 W8A16, GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | maica-tos (other); enlace: https://maica.monika.love/tos |
| Formato de pesos | safetensors (BF16), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `qwen4_exp` de Qwen3.8-Flash-Next, con pesos de vision integrados y una capa MTP (multi-token prediction), lo que permite decodificacion especulativa y aceleracion de inferencia en runtimes compatibles. La nomenclatura "4H18E1" y "A6B" apunta a un diseno MoE con 18 expertos y aproximadamente 6B parametros activos, pero no hay documentacion tecnica en la informacion disponible que lo confirme.

El entrenamiento consistio en un fine-tune en dos fases: un adaptador SFT en el paso 3500 y un adaptador DPO en el paso 40, ambos fusionados (merged) en los pesos finales. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni detalles del proceso de alineacion. El modelo conserva la torre de vision original del base, por lo que mantiene capacidades multimodal image-text-to-text.

## Capacidades

- Generacion de texto conversacional en estilo de personaje (proyecto MAICA).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con pesos de vision incluidos.
- Razonamiento en modo "thinking" opcional: la model card indica pasar `enable_thinking=False` en `apply_chat_template` para las configuraciones de chat de evaluacion, lo que implica que existe un modo de razonamiento explicito con etiquetas think.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Decodificacion especulativa mediante capa MTP incluida en el release.

## Casos de uso

- Personificacion de personaje en aplicaciones conversacionales: el fine-tune SFT+DPO esta orientado a mantener una personalidad consistente (MAICA), adecuado para chatbots de personaje con estilos de respuesta alineados.
- Asistentes multimodales con imagen: al conservar los pesos de vision del base, puede describir imagenes, responder preguntas sobre capturas o documentos escaneados en un contexto conversacional.
- Despliegue en entornos con GPU limitada mediante la version GGUF Q4_K_M, que reduce el peso a una fraccion del BF16 para ejecucion en llama.cpp u Ollama.
- Servicios de inferencia en produccion con vLLM o TGI usando la version MXFP8 W8A16, que ofrece menor huella de memoria manteniendo precision de activaciones en 16 bits.
- Evaluacion de fine-tunes de personaje en investigacion: al publicar los adaptadores fusionados y la plantilla de chat, sirve como referencia reproducible para estudiar SFT+DPO sobre modelos MoE multimodales.
- Chat con modo de razonamiento controlable: la opcion `enable_thinking` permite alternar entre respuestas rapidas y respuestas con razonamiento explicito segun la latencia requerida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 360 GB de pesos mas overhead de activaciones y KV cache; requiere multiples GPU de 80 GB (por ejemplo, 5x A100/H100 80GB como minimo practico).
- Version MXFP8 W8A16: reduce el peso a aproximadamente la mitad (~180 GB), desplegable en 3x H100 80GB o 2-3x A100 80GB segun contexto.
- Version GGUF Q4_K_M: reduce el peso a aproximadamente 90-100 GB, desplegable en 2x RTX 4090 24GB con offload parcial o en 1-2x A100 40GB; no cabe en una unica GPU consumer.
- GPU recomendadas: H100 80GB, A100 80GB para BF16 y MXFP8; RTX 4090 24GB solo con GGUF y offload o cuantizaciones mas agresivas.
- Opciones de despliegue: transformers (requiere runtime con soporte para `qwen4_exp`), llama.cpp/Ollama para GGUF, vLLM/TGI si el runtime soporta la arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MAICAv1-DAA4E1-180B-A6B-Instruct | ~180B totales (activos no confirmados) | no disponible | maica-tos | Hugging Face (BF16, MXFP8, GGUF) |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | licencia Qwen original | Hugging Face |
| Alternativas de personaje de ~180B MoE | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es con su modelo base Qwen3.8-Flash-Next, del que hereda arquitectura, vision y tokenizer, diferenciandose por el fine-tune SFT+DPO para personaje y la licencia maica-tos. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia maica-tos: restricciones de uso comercial no detalladas en la informacion disponible; es obligatorio revisar https://maica.monika.love/tos antes de cualquier uso en produccion.
- Riesgo de alucinacion: inherente a modelos de lenguaje de gran escala; no hay evaluaciones publicadas que lo cuantifiquen.
- Idiomas soportados no declarados: no se puede garantizar cobertura multilingue mas alla del comportamiento heredado del base.
- Longitud de contexto no disponible: limita la planificacion de casos de uso con documentos largos.
- Requiere un runtime con soporte explicito para la arquitectura `qwen4_exp`; no funciona en versiones estandar de transformers sin actualizacion.
- El modelo esta orientado a personificacion; su comportamiento en tareas tecnicas (codigo, matematicas) no esta evaluado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El modelo fue publicado con 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/edgeinfinity/MAICAv1-DAA4E1-180B-A6B-Instruct
- Version MXFP8 W8A16: https://huggingface.co/edgeinfinity/MAICAv1-DAA4E1-180B-A6B-Instruct-MXFP8-W8A16
- Version GGUF Q4_K_M: https://huggingface.co/edgeinfinity/MAICAv1-DAA4E1-180B-A6B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Terminos de servicio MAICA: https://maica.monika.love/tos
- Proyecto MAICA: https://maica.monika.love
