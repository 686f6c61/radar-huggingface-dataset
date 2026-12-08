# DLT123X/Bonsai-2.5-27B-Heretic-BF16

## Resumen

Bonsai-2.5-27B-Heretic-BF16 es un modelo de lenguaje de aproximadamente 26.900 millones de parametros publicado en Hugging Face por el usuario DLT123X. El identificador de arquitectura que declara el repositorio es `qwen3_5_text`, lo que sugiere que se trata de una adaptacion o derivado de la familia Qwen 3.5 en su variante de texto, aunque no hay documentacion oficial que lo confirme. El nombre "Heretic" y la model card, escrita mayoritariamente en vietnamita, apuntan a un fine-tuning o modificacion no oficial del modelo base.

La model card describe un proceso de "parcheo" a partir de un fichero GGUF: se aplicaron transformaciones sobre los tensores de las capas `linear_attn` (rotacion Hadamard H1024 con signo D, ajuste de RMSNorm a -1.0, redefinicion de `A_log` como log(-x) y una permutacion de las cabezas V mediante `gather`). El autor reporta una perdida de verosimilitud negativa de aproximadamente 1,53 nats/token sobre un texto de muestra usando el codigo original de Hugging Face.

El modelo es relevante principalmente como objeto de estudio tecnico: ilustra los problemas de conversion entre formatos (GGUF a safetensors) en arquitecturas hibridas con atencion lineal, y advierte de que la permutacion aplicada no es idempotente, por lo que no debe reaplicarse. No hay informacion sobre licencia, idiomas, pipeline ni datos de entrenamiento, y el repositorio no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer hibrido con capas linear_attn, segun tags del repo) |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 como version principal; el autor menciona que deriva de un GGUF, pero no detalla cuantizaciones disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16) |
| Tamano del repositorio | 168,6 GB |
| Fecha de creacion | 2026-12-08 |
| Ultima actualizacion | 2026-12-08 |

## Arquitectura y entrenamiento

El tag `qwen3_5_text` y la presencia de capas `linear_attn` con tensores `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `A_log`, `dt_bias` y `conv1d` indican una arquitectura hibrida que combina atencion clasica con mecanismos de atencion lineal de tipo state-space o lineal por convolucion, similar a los disenos de Qwen 3.5. El modelo cuenta con 48 cabezas V organizadas en 3 grupos de 16 (`arange(48).reshape(3,16).T`), dato que se deduce del proceso de permutacion descrito.

El "entrenamiento" documentado no es tal: la model card describe exclusivamente un proceso de conversion y parcheo de pesos desde un GGUF. Las modificaciones incluyen una rotacion Hadamard de dimension 1024 con signo D, el ajuste del parametro RMSNorm a -1.0, la redefinicion de `A_log` como logaritmo de valores negativos y la permutacion de las cabezas V en siete tensores por capa `linear_attn`. No se especifican tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO o cualquier etapa de alineacion. El autor valida el resultado midiendo la NLL (~1,53 nats/token) con el codigo de referencia de Hugging Face.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen 3.5 en su variante de texto.
- Razonamiento y codigo: presumibles por la familia de origen, aunque no verificados en este repositorio.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles; la model card esta en vietnamita pero no se declaran idiomas soportados.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- El modelo esta pensado como artefacto de pesos parcheados; su comportamiento funcional depende enteramente del modelo base del que derive.

## Casos de uso

- Investigacion de conversion GGUF a safetensors: el modelo sirve como caso de referencia para estudiar como se transforman tensores de atencion lineal (Hadamard, RMSNorm, `A_log`, permutacion de cabezas V) al pasar de un formato a otro.
- Auditoria de integridad de pesos: la advertencia de que el `gather` no es idempotente lo convierte en un ejemplo practico para disenar validaciones que detecten dobles parcheos.
- Reproduccion de la NLL reportada: util para verificar pipelines de inferencia con el codigo original de Hugging Face sobre arquitecturas hibridas.
- Estudio de arquitecturas hibridas con atencion lineal: permite inspeccionar el diseno de capas `linear_attn` con 48 cabezas V agrupadas en 3x16.
- Base para experimentos de fine-tuning controlado: al ser un checkpoint BF16 de ~27B, puede servir como punto de partida en laboratorios con GPU de alta gama, siempre que se resuelvan las incognitas de licencia.
- Docencia sobre riesgos de modelos no oficiales: ilustra por que conviene desconfiar de repositorios sin model card completa, licencia ni benchmarks antes de integrarlos en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la perdida de verosimilitud negativa reportada por el autor: aproximadamente 1,53 nats/token sobre un texto de muestra, medida con el codigo de referencia de Hugging Face.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 54 GB solo para pesos (26,9B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda un minimo de 64-80 GB.
- El repositorio ocupa 168,6 GB, lo que sugiere que incluye pesos en BF16 junto con otros artefactos o versiones; conviene revisar el arbol de ficheros antes de descargar.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (2x A6000 48 GB, 2x RTX 4090 24 GB con tensor parallelism).
- GPU de consumo: no cabe en una sola RTX 4090 (24 GB) en BF16; requeriria cuantizacion a 8 o 4 bits, no publicada en este repo.
- Opciones de despliegue: vLLM o TGI para BF16 en servidor; llama.cpp u Ollama solo si se generan cuantizaciones GGUF propias, con el riesgo de repetir el proceso de parcheo no idempotente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Bonsai-2.5-27B-Heretic-BF16 | ~26,9B | no disponible | no disponible | Hugging Face, 0 descargas | Derivado parcheado, sin benchmarks |
| Qwen 3.5 (variante texto, base supuesta) | segun version | no disponible | segun Qwen | Hugging Face oficial | Modelo de referencia del que probablemente deriva |
| Modelos densos ~27B de la familia Llama o Mistral | ~27B | 32k-128k tipico | licencias comunitarias | Hugging Face | Alternativas con documentacion y benchmarks publicos |

La comparativa es orientativa: no hay datos verificables de contexto, licencia ni rendimiento para Bonsai-2.5, por lo que la eleccion frente a un modelo oficial de tamano similar deberia basarse en la disponibilidad de soporte y garantias legales, no en metricas.

## Limitaciones y advertencias

- Licencia no declarada: no puede asumirse uso comercial sin autorizacion explicita del autor y, en su caso, del modelo base.
- Idiomas no declarados: se desconoce la cobertura multilingue real.
- Sin benchmarks ni evaluaciones publicas: el unico dato de calidad es una NLL de ~1,53 nats/token sobre un texto de muestra no especificado.
- Proceso de parcheo no idempotente: reaplicar el `gather` de permutacion de cabezas V corrompe los pesos; cualquier pipeline de conversion debe ejecutarse una sola vez.
- Origen no oficial: el autor no es el desarrollador del modelo base; no hay garantia de que las transformaciones preserven el comportamiento original.
- Riesgo de alucinacion y sesgos: no evaluados en este repositorio; se heredan los del modelo base, que tampoco se documenta.
- Repositorio sin descargas ni likes: no hay evidencia de uso en comunidad ni de validacion independiente.
- Model card mayoritariamente en vietnamita y centrada en detalles de conversion, no en capacidades: dificulta la evaluacion por parte de equipos que no sigan ese idioma.
- Fecha de creacion futura (2026-12-08) en los metadatos: conviene verificar la coherencia del repositorio antes de confiar en el.

## Enlaces

- Hugging Face: https://huggingface.co/DLT123X/Bonsai-2.5-27B-Heretic-BF16
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
