# kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-imatrix-GGUF

## Resumen

Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-imatrix-GGUF es una cuantización GGUF de 4 bits del modelo Qwen3.8-Flash-Next en su variante sin censura (orcarouter/Qwen3.8-Flash-Next-Uncensored), publicada por el usuario kingjones777. El repositorio no distribuye un modelo nuevo, sino un empaquetado específico orientado al ecosistema AMD: usa el formato de tensores ROCmFP4 (4,25 bits por peso) y la arquitectura `qwen4exp` de llama.cpp, pensada para ejecutarse en GPUs integradas Strix Halo (Ryzen AI Max+ 395, gfx1151).

El problema que resuelve es ejecutar un modelo de gran tamaño en una APU con memoria unificada de hasta 128 GiB, algo inviable en FP16 o BF16. Con 94,41 GB de pesos en 4,27 bits por peso de media, cabe en la memoria unificada de una Ryzen AI Max+ 395 y ofrece una ventana de contexto configurable de hasta 131.072 tokens. La receta "FAST-imatrix" incorpora calibración imatrix para reducir la perplejidad respecto a la build FAST original, manteniendo el mismo tamaño y velocidad.

Es relevante porque demuestra que un modelo de esta escala puede correr en hardware de consumo de gama alta con AMD, con velocidades medidas de 2.171 tok/s de prompt processing y 86,5 tok/s de generación en builds optimizadas, además de soporte de visión mediante el archivo mmproj en BF16. No obstante, requiere un build específico de llama.cpp y no funciona con el árbol upstream sin parches.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (transformer con mezcla de expertos; expertos, capas recurrentes y feed-forward) |
| Parametros totales | no disponible (el recuento del repositorio no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configurable en el motor) |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits/peso) mayoritario, Q6_K para el output head, FP32 para routers y capas recurrentes; mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (3 shards, 94,41 GB; 4,27 bits/peso de media) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura `qwen4exp`, que combina capas de atención, capas recurrentes y capas feed-forward con mezcla de expertos (se aprecian routers en FP32 y expertos compartidos). El repositorio incluye además un head de multi-token prediction (MTP) que puede usarse como drafter especulativo con `--spec-type draft-mtp`, previa aplicación del parche correspondiente.

La variante sin censura proviene de orcarouter/Qwen3.8-Flash-Next-Uncensored, un modelo derivado de Qwen/Qwen3.8-Flash-Next al que se le ha eliminado el comportamiento de rechazo. Esta cuantización concreta se generó con la receta FAST-imatrix: cuantización ROCmFP4 para la mayoría de tensores, Q6_K para el output head y FP32 para routers y capas recurrentes, con calibración imatrix para mejorar la fidelidad frente a la build FAST sin imatrix. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se usaron RLHF o DPO.

## Capacidades

- Generación de texto en contexto largo, con ventana de hasta 131.072 tokens.
- Razonamiento con modo thinking opcional, activable por petición mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Tool calling y function calling; el autor reporta 7/8 llamadas correctas en modo obligatorio y automático.
- Capacidades de visión mediante el archivo complementario `mmproj-Qwen3.8-Flash-Next-Uncensored-BF16.gguf` (test de visión: pass).
- Generación de código; se midió a 33,3 tok/s de media en dos prompts de código.
- Decodificación especulativa con el head MTP incluido.
- Sin guardrails de rechazo (variante uncensored), lo que elimina negativas automáticas a peticiones sensibles.

## Casos de uso

- Inferencia local en Ryzen AI Max+ 395: es el escenario principal; el modelo cabe en la memoria unificada de la APU y ofrece velocidades de 34 tok/s en la build 0.20.2 y 86,5 tok/s en builds más recientes con Lemonade.
- Procesamiento de documentos largos: con 131.072 tokens de contexto y 1.909 tok/s de prompt processing en prompts de 14.400 a 22.200 tokens, permite resumir o analizar contratos, informes o expedientes completos en una sola pasada.
- Asistentes locales con tool calling: los 7/8 aciertos en llamadas a herramientas lo hacen viable para agentes que invocan APIs externas, gestión de archivos o consultas SQL desde una máquina local sin dependencia de la nube.
- Análisis de imagen con modelo local: el mmproj en BF16 habilita transcripción de capturas, descripción de diagramas o extracción de datos de documentos escaneados.
- Investigación sobre alineación y comportamiento de modelos: al no tener rechazo, es útil para estudiar sesgos, robustez o calidad de respuestas en dominios que otros modelos filtran.
- Generación de código asistida en estación de trabajo: 33,3 tok/s en prompts de código y soporte de chat multi-turno permiten un asistente de programación local.
- Evaluación de cuantizaciones: la receta imatrix frente a FAST sin imatrix sirve como referencia para medir el impacto de la calibración en perplejidad a 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de rendimiento del motor:

| Metrica | Valor | Contexto |
|---|---|---|
| Prompt processing (p8k) | 2.171 tok/s | Ryzen AI Max+ 395, release 0.22.8 |
| Prompt processing (p1k) | 2.063 tok/s | Ryzen AI Max+ 395, release 0.22.8 |
| Generación | 86,5 tok/s | Lemonade Super Roc 0.26.6, mediana de 3 peticiones frías |
| Prompt processing (prompts largos) | 1.909 tok/s | Lemonade, prompts de 14.400 a 22.200 tokens |
| Prompt processing (p1k) | 1.449,9 tok/s | Super Roc 0.20.2, build anterior |
| Prompt processing (p8k) | 1.558,4 tok/s | Super Roc 0.20.2 |
| Generación (p1k / p8k) | 34,03 / 33,15 tok/s | Super Roc 0.20.2 |
| Tiempo de carga | 13 s | Super Roc 0.20.2 |

## Requisitos de hardware

- VRAM/memoria: 94,41 GB de pesos en 4,27 bits/peso, más 0,91 GB del mmproj en BF16. En Strix Halo se usa memoria unificada; se mide con 128 GB.
- GPU recomendada: Ryzen AI Max+ 395 (gfx1151, Strix Halo), plataforma objetivo con la que están hechas todas las mediciones.
- Otras GPU AMD en preview: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201) mediante el build AMD Preview 1. Sin velocidades publicadas.
- GPU con menos memoria que el modelo: puede mantener capas en memoria del sistema a costa de menor velocidad.
- No compatible con GPU NVIDIA ni con llama.cpp upstream sin parches; requiere el fork kingjones30/ROCmFPX con los tipos ROCmFP4 y la arquitectura `qwen4exp`.
- Opciones de despliegue: Super Roc (motor local para Strix Halo), Lemonade y llama-server del fork ROCmFPX. No hay soporte de vLLM, TGI ni Ollama documentado.
- Versión de ROCm: se recomienda ROCm 7.13; con ROCm 10.2 el prompt processing baja alrededor de un 8 %.
- Latencia y throughput: los datos de la tabla de benchmarks; en la build 0.20.2 la carga tarda 13 s y el caché de prompt recuperó 6.961 de 6.986 tokens en el segundo turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Este repositorio (ROCmFP4 FAST imatrix) | no disponible | 131.072 | ROCmFP4 4,25 bits/peso, GGUF | qwen-community-1.0 | AMD Strix Halo (gfx1151) |
| kingjones777/...-ROCmFP4-FAST-GGUF | no disponible | 131.072 | ROCmFP4 4 bits, GGUF | qwen-community-1.0 | AMD Strix Halo (gfx1151) |
| Qwen/Qwen3.8-Flash-Next (base) | no disponible | no disponible | safetensors (original) | qwen-community-1.0 | no disponible |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | no disponible | no disponible | safetensors (original) | no disponible | no disponible |

## Limitaciones y advertencias

- Es un artefacto de investigación con el rechazo eliminado: no añade capacidades, solo retira barreras de seguridad. El autor recomienda usarlo de forma deliberada y asumir la responsabilidad de la salida.
- Riesgo de alucinación no cuantificado; no hay benchmarks de calidad publicados para esta cuantización.
- La licencia qwen-community-1.0 impone condiciones que conviene revisar antes de uso comercial; no es una licencia permisiva estándar.
- No funciona con llama.cpp upstream: hay que compilar el fork kingjones30/ROCmFPX y aplicar los parches `qwen4exp-qsa-checkpoint-fix.patch` (obligatorio) y `qwen4exp-mtp-graph-fork.patch` (para usar el drafter MTP).
- Los tipos de tensor ROCmFP4 no son reconocidos por Hugging Face; el tamaño mostrado en la plataforma puede no coincidir con el real.
- Los datos de rendimiento son de un único modelo de chip (Ryzen AI Max+ 395); el soporte en otras GPU AMD es preview y sin mediciones.
- Dependencia de la versión de ROCm: con ROCm 10.2 el rendimiento de prompt processing cae cerca de un 8 %.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-imatrix-GGUF
- Build FAST sin imatrix: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-GGUF
- Fork de llama.cpp con ROCmFP4 y qwen4exp: https://github.com/kingjones30/ROCmFPX
- ROCmFPX upstream: https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reporte de compatibilidad en otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
- Vídeo de velocidad: https://huggingface.co/kingjones777/Qwen3.8-Flash-Next-Uncensored-ROCmFP4-FAST-imatrix-GGUF/resolve/main/media/qwen3.8-flash-next.mp4
- Modelo base sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
