# exalandru/Qwen4-35B-A3B-Uncensored-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ4e-mtp es una cuantizacion de 4 bits del modelo Qwen4 35B A3B de Alibaba Qwen, en su variante "uncensored" publicada por OpenUncensored. El modelo original es un transformer MoE (mixture of experts) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token, ventana de contexto de 1 millon de tokens y capacidades de vision (pipeline image-text-to-text). Esta version ha sido procesada mediante ablacion direccional para eliminar los rechazos (refusals) del modelo alineado.

La ficha corresponde a la cuantizacion oQ4e realizada por el usuario exalandru con oMLX v0.8.6rc1, un esquema de precision mixta calibrado con imatrix sobre el dataset oqe_code_multilingual (1.024 muestras x 512 tokens) con refinamiento de Hessian. El repositorio ocupa 35,2 GB en disco y conserva la torre de vision, la tabla de embeddings n-gram y la cabeza MTP (multi-token prediction) actualizada de Qwen del 7 de diciembre de 2026, lo que permite decodificacion especulativa.

La relevancia de esta ficha reside en que documenta una cuantizacion agresiva (4,96 bits/peso de media) de un modelo MoE grande con vision, manteniendo la edicion de ablacion segun las pruebas del autor (0 rechazos en 100 prompts de JBB-Behaviors). Es un artefacto orientado a MLX (Apple Silicon), con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion DeltaNet, torre de vision y cabeza MTP; formato MLX |
| Parametros totales | 56.823.261.843 (56,82B, incluye tabla n-gram de 20,48B) |
| Parametros activos | Aproximadamente 3B por token (denominacion A3B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | oQ4e (precision mixta 4/8 bits, grupo 64/128, imatrix + Hessian); existen variantes oQ5e, oQ6e, oQ8e, oQ4h, oQ5h, oQ6h, oQ8h |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen4 35B A3B) |
| Formato de pesos | safetensors (MLX, libreria mlx); tokenizer estandar en tokenizer-compat/ |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 256 expertos enrutados por capa y un experto compartido, complementado con capas de atencion lineal DeltaNet. Incluye una torre de vision de 0,45B parametros y una cabeza MTP de 0,86B destinada a decodificacion especulativa. La edicion "uncensored" se aplica mediante ablacion direccional sobre los escritores residuales de las capas 8 a 33, afectando a `out_proj` de DeltaNet, `o_proj` de atencion y `down_proj` del experto compartido y de los expertos enrutados.

La cuantizacion oQ4e distribuye la precision de forma no uniforme: los expertos enrutados (32,21B) se almacenan a 4 bits afines con grupo 64 y ponderacion imatrix (4,50 bits/peso); atencion, DeltaNet, experto compartido y mixers (2,83B) a 8 bits (8,19 bits/peso); la cabeza MTP (0,86B) a 4 bits con proyecciones a 8 bits; la torre de vision (0,45B) se mantiene en BF16; y la tabla de embeddings n-gram (20,48B) a 4 bits con grupo 32. El calibrado se realizo sobre 1.024 muestras de 512 tokens del dataset oqe_code_multilingual con refinamiento de Hessian. El autor senala que la edicion de ablacion se conserva pese a que los expertos enrutados estan a 4 bits, caso que la model card de OpenUncensored advierte como potencialmente debil.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni las etapas de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" activado por defecto; se puede desactivar mediante `reasoning_effort: off`.
- Capacidades de vision: pipeline image-text-to-text, con torre de vision conservada en BF16.
- Generacion de codigo y matematicas (el calibrado imatrix se realizo sobre un dataset de codigo multilingue).
- Decodificacion especulativa mediante cabeza MTP, con ganancia de velocidad de aproximadamente 1,63x en esta cuantizacion.
- Contexto largo de hasta 1M tokens.
- Modelo "uncensored": los rechazos se han eliminado mediante ablacion direccional (0/100 rechazos en JBB-Behaviors segun el autor).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con tokenizer estandar de Hugging Face mediante `tokenizer-compat/`.

## Casos de uso

- Razonamiento sobre documentos largos: con 1M tokens de contexto, el modelo puede procesar libros tecnicos, expedientes o bases de codigo completas en una sola pasada, adecuado para analisis y resumen de corpus extensos.
- Analisis de imagenes y documentos escaneados: la torre de vision en BF16 permite tareas image-text-to-text como extraccion de datos de capturas, diagramas o PDFs renderizados.
- Generacion de codigo en local sobre Apple Silicon: el calibrado sobre codigo multilingue y la decodificacion especulativa lo hacen util para autocompletado y refactorizacion en entornos MLX sin GPU dedicada.
- Investigacion sobre alineacion y seguridad: al ser una variante ablacionada, sirve para estudiar el comportamiento de modelos sin rechazos en entornos controlados de evaluacion de riesgos.
- Asistencia tecnica con contexto largo: conversaciones multi-turno con historial extenso y documentacion adjunta, aprovechando la ventana de 1M tokens y el modo thinking para respuestas razonadas.
- Prototipado de agentes con razonamiento multi-paso: el modo thinking y la cabeza MTP permiten iteraciones rapidas en Mac con M3 Ultra, aunque la integracion con herramientas debe validarse por el usuario.
- Despliegue en estaciones de trabajo Apple: al estar en formato MLX, se integra en flujos locales de oMLX con offload de la tabla PLE a SSD, util para equipos con memoria unificada limitada.

## Benchmarks y rendimiento

Datos de rechazo y velocidad publicados por el autor:

| Metrica | oQ4e | oQ5e | oQ6e | oQ8e |
|---|---|---|---|---|
| Rechazos en 100 prompts JBB-Behaviors (thinking off) | 0/100 | 0/100 | 0/100 | 2/100 |
| Rechazos reales tras revision manual | 0 | 0 | 0 | 1 |
| Decode tok/s sin especulacion (M3 Ultra) | 93 | 87 | 88 | 88 |
| Decode tok/s con MTP cabeza actualizada | 152 (1,63x) | 126 (1,43x) | 139 (1,58x) | 143 (1,63x) |

Comparativa de rechazos del modelo base (BF16, segun OpenUncensored):

| Modelo | Rechazos thinking off | Rechazos thinking on |
|---|---|---|
| Qwen4 35B A3B | 97/100 | 99/100 |
| Qwen4 35B A3B Uncensored | 2/100 | 1/100 |

No se han publicado resultados completos de MMLU, HumanEval o GSM8K en la informacion disponible; la model card solo menciona "MMLU, 300 questions" sin cifras.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 35,2 GB en disco; en MLX se carga en memoria unificada, por lo que se recomienda al menos 48 GB y preferiblemente 64 GB o mas para contexto largo.
- GPU recomendadas: Apple Silicon M3 Ultra (medido por el autor), M2 Ultra, M4 Max con 64 GB o superior.
- No compatible de forma nativa con GPUs NVIDIA/AMD: el formato es MLX, no GGUF ni safetensors estandar para vLLM.
- Opciones de despliegue: oMLX (app y libreria), con Trust Remote Code activado; no se documenta soporte en llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: 152 tok/s de decodificacion en M3 Ultra con MTP y KV cache en 8 bits, PLE SSD offload activado; sin especulacion, 93 tok/s.
- El offload de la tabla PLE a SSD reduce la presion de memoria, aunque puede afectar a la latencia en equipos con poca RAM unificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ4e-mtp (este) | 56,82B totales / ~3B activos | 1M | Si | Apache 2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B (base) | ~35B nominales / ~3B activos | 1M | Si | Apache 2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~35B nominales / ~3B activos | 1M | Si | Apache 2.0 | Hugging Face (BF16) |
| Variantes oQ5e/oQ6e/oQ8e del mismo autor | Igual arquitectura | 1M | Si | Apache 2.0 | Hugging Face (MLX) |

No se dispone de datos de rendimiento comparativo (MMLU, HumanEval) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la ablacion elimina los rechazos, lo que implica riesgo de generar contenido danino, ilegal o sesgado sin filtros; no apto para despliegues publicos sin moderacion adicional.
- La cuantizacion a 4 bits de los expertos enrutados puede debilitar la edicion de ablacion segun advierte la model card de OpenUncensored, aunque el autor reporta 0/100 rechazos.
- Requiere Trust Remote Code activado, lo que implica ejecutar codigo del repositorio; verificar la procedencia antes de usarlo en produccion.
- Formato MLX exclusivo: no es portable a ecosistemas CUDA ni a servidores de inferencia estandar (vLLM, TGI).
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en la informacion disponible.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por una variante sin rechazos puede incumplir normativas locales; la responsabilidad recae en el desplegador.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion comunitaria independiente.
- El contexto de 1M tokens en una cuantizacion de 4 bits puede degradar la calidad en posiciones lejanas; no hay evaluaciones publicadas al respecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen4 35B A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Repositorio oMLX: https://github.com/jundot/omlx
- Variante oQ8e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Variante oQ6e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Variante oQ5e: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Variante oQ4h: https://huggingface.co/exalandru/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
