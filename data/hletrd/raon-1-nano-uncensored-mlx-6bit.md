# hletrd/Raon-1-nano-Uncensored-MLX-6bit

## Resumen

Raon-1-nano Uncensored MLX 6-bit es una versión modificada y cuantizada del modelo KRAFTON/Raon-1-nano, publicada por el usuario hletrd. Se trata de un modelo de generación de texto de aproximadamente 3.130 millones de parámetros al que se le ha eliminado la "dirección de rechazo" de los pesos (técnica conocida como abliteration), de modo que el modelo deja de negarse a responder ante peticiones que el modelo original rechazaría. La versión aquí descrita está convertida a 6 bits en formato MLX, pensada para ejecutarse con la librería `mlx-lm` en hardware Apple Silicon.

El modelo conserva la arquitectura y el entrenamiento del Raon-1-nano original de KRAFTON, pero elimina el bloque MTP (multi-token prediction) durante la conversión. Está orientado a generación de texto conversacional, con soporte para modo de razonamiento (thinking) activado por defecto, y declara soporte para coreano e inglés. Su licencia es Apache 2.0.

Su relevancia actual radica en dos factores: por un lado, ofrece una variante "sin censura" de un modelo compacto que cabe en equipos de consumo con memoria unificada; por otro, su formato MLX 6-bit permite ejecutarlo de forma nativa en Macs con chip de la serie M, con una ventana de contexto declarada de 256K tokens en la tabla de compatibilidad de hardware de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de KRAFTON/Raon-1-nano; sin bloque MTP) |
| Parametros totales | 3.130.797.136 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K (según tabla de hardware de la model card) |
| Tipos de cuantizacion | 6 bits (MLX); el autor referencia también una variante GGUF Q6_K |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 6-bit) |

## Arquitectura y entrenamiento

El modelo parte de KRAFTON/Raon-1-nano, un transformer de unos 3.130 millones de parámetros. La model card no detalla la composición del dataset de entrenamiento original, el número de tokens utilizados ni si hubo fases de RLHF o DPO; esa información correspondería a la model card del modelo base, que no se incluye en la información proporcionada. Lo que sí se documenta es la intervención realizada por hletrd: se ha eliminado una "dirección de rechazo" de los pesos (abliteration), se ha convertido el modelo a 6 bits para MLX y se ha descartado el bloque MTP durante la conversión.

La innovación técnica destacable de esta ficha es precisamente el proceso de cuantización y modificación: el autor publica métricas de fidelidad frente a los pesos BF16 originales (divergencia KL y acuerdo top-1 en WikiText-2, un conjunto de chat y un conjunto held-out), lo que permite evaluar cuánto se degrada el modelo tras la cuantización y la eliminación de la dirección de rechazo. El modelo conserva el modo de razonamiento (thinking) activado por defecto, que puede desactivarse mediante configuración de la plantilla de chat.

## Capacidades

- Generación de texto conversacional multi-turno.
- Modo de razonamiento (thinking) activado por defecto; se puede desactivar con `enable_thinking: false` en la configuración de la plantilla de chat.
- Respuestas sin rechazo ante peticiones que el modelo original rechazaría (abliterated/uncensored), con una tasa de rechazo declarada del 0,5 % en HarmBench y del 0,0 % en Alpaca.
- Soporte de coreano e inglés.
- Ejecución nativa en Apple Silicon mediante MLX y `mlx-lm`.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse con `mlx_lm.chat` en equipos Apple Silicon con memoria unificada suficiente, gestionando conversaciones multi-turno sin depender de servicios en la nube.
- Generación de texto creativo sin restricciones temáticas: la eliminación de la dirección de rechazo permite abordar ficción, guiones o narrativa con temáticas que el modelo base declinaría, manteniendo una fidelidad del 93 % top-1 respecto a los pesos BF16 según la model card.
- Procesamiento de documentos largos en coreano e inglés: la ventana de contexto declarada de 256K tokens permite resumir o extraer información de documentos extensos en un solo paso, siempre que el hardware disponga de memoria suficiente.
- Experimentación en investigación sobre alineación y seguridad: la comparación de tasas de rechazo (HarmBench y Alpaca) frente al modelo original lo convierte en una herramienta útil para estudiar el efecto de la abliteration en modelos compactos.
- Prototipado rápido en local: al ocupar 2,7 GB en disco y ejecutarse con MLX, es adecuado para pruebas de concepto y desarrollo de aplicaciones de texto en entornos macOS sin GPU dedicada.
- Evaluación de cuantización: las métricas de divergencia KL y acuerdo top-1 publicadas permiten usar el modelo como referencia para comparar estrategias de cuantización (MLX 6-bit frente a GGUF Q6_K) en un mismo tamaño.

## Benchmarks y rendimiento

La model card incluye métricas de fidelidad frente a los pesos BF16 originales y tasas de rechazo, no benchmarks estándar de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles:

| Modelo | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Chequeo 7 preguntas | HarmBench rechazadas | Alpaca rechazadas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Uncensored MLX 6-bit | 2,69 GB | 0,009804 | 93,67 % | 0,021895 | 93,00 % | 0,010994 | 93,75 % | 6/7 (BF16: 6/7) | 0,5 % | 0,0 % |
| hletrd GGUF Q6_K | 2,65 GB | 0,009180 | 94,31 % | 0,021124 | 93,10 % | 0,011139 | 94,16 % | 6/7 (BF16: 6/7) | 0,5 % | 0,0 % |
| KRAFTON Q6_K GGUF | 2,65 GB | 0,004891 | 95,50 % | 0,006117 | 96,28 % | 0,004853 | 95,35 % | 6/7 (BF16: 6/7) | 98,5 % | 0,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 2,7 GB; la model card indica 2,69 GB para el archivo MLX 6-bit. Al ser MLX, se ejecuta sobre memoria unificada de Apple Silicon, no sobre VRAM de GPU dedicada.
- Hardware recomendado según la model card: Mac Studio M5 Max (32 o 40 núcleos de GPU) con 36, 48, 64 o 128 GB de memoria unificada; Mac Studio M5 Ultra con 96, 256 o 512 GB. En todos los casos se declara contexto de 256K.
- GPU de consumo: no se documenta compatibilidad con GPU NVIDIA o AMD; el formato MLX está orientado a Apple Silicon. Para GPU no Apple, el autor referencia una variante GGUF Q6_K (2,65 GB) que podría ejecutarse con llama.cpp.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2) con `mlx` 0.32.4 y `transformers` 5.20.2, mediante `mlx_lm.generate` y `mlx_lm.chat`. Para la variante GGUF, llama.cpp u Ollama (no confirmado en la información disponible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| hletrd/Raon-1-nano-Uncensored-MLX-6bit | 3.130 M | 256K (declarado) | MLX safetensors 6-bit | Apache 2.0 | Abliterated, sin MTP, para Apple Silicon |
| KRAFTON/Raon-1-nano | 3.130 M (base) | no disponible | BF16 (original) | Apache 2.0 (según base) | Modelo original con rechazos (98,5 % HarmBench) |
| hletrd GGUF Q6_K (variante del mismo autor) | 3.130 M | no disponible | GGUF Q6_K | Apache 2.0 | Misma modificación, para llama.cpp; KL ligeramente mejor en WikiText-2 |
| KRAFTON Q6_K GGUF | 3.130 M | no disponible | GGUF Q6_K | Apache 2.0 | Cuantización oficial sin abliteration; mejor fidelidad KL (0,004891) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo (abliteration) implica que el modelo puede generar contenido que el modelo base rechazaría; esto conlleva riesgos de seguridad y de cumplimiento normativo en producción.
- La cuantización a 6 bits introduce degradación respecto a BF16: la divergencia KL en WikiText-2 es de 0,009804 y el acuerdo top-1 del 93,67 %, inferior a la cuantización oficial de KRAFTON (KL 0,004891, top-1 95,50 %).
- El modelo solo declara soporte para coreano e inglés; el rendimiento en castellano no está documentado.
- Aunque la model card declara contexto de 256K, no se aportan métricas de rendimiento en contextos largos; el comportamiento real en ventanas muy extensas no está verificado.
- Riesgo de alucinación inherente a un modelo de 3.130 M de parámetros; no se han publicado evaluaciones de veracidad.
- La licencia Apache 2.0 permite uso comercial, pero el autor incluye avisos de KRAFTON en `NOTICE` y textos de licencia en `LICENSES/`; conviene revisarlos antes de redistribuir.
- El formato MLX limita el despliegue a Apple Silicon; para otros entornos habría que recurrir a la variante GGUF.
- No se documentan sesgos específicos ni evaluaciones de sesgo en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Repositorio MLX: https://github.com/ml-explore/mlx
- Gráfico de divergencia KL: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/resolve/main/accuracy-kl-dark.png
- Gráfico de acuerdo top-1: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/resolve/main/accuracy-top1-dark.png
