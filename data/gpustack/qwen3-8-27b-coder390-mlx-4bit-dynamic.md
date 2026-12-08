# gpustack/Qwen3.8-27B-Coder390-MLX-4bit-dynamic

## Resumen

gpustack/Qwen3.8-27B-Coder390-MLX-4bit-dynamic es una cuantizacion dinamica de 4 bits del modelo multimodal nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2, publicada por el equipo de GPUStack. El checkpoint esta empaquetado de forma nativa para MLX, el framework de Apple para computacion en silicio de Apple, e incorpora calibracion AWQ con precision mixta por modulo y un borrador especulativo DFlash2-FP8 incluido en el repositorio.

El modelo base sigue la familia Qwen3.5/Qwen3.8 (segun los tags qwen3_5 y qwen3.8) y combina atencion clasica con capas de atencion lineal del tipo GDN, ademas de una torre de vision multimodal. Con 27.356.728.560 parametros totales y un peso de aproximadamente 17,01 GiB tras la cuantizacion, esta pensado para ejecutarse en Macs con Apple Silicon mediante el motor Genie, que carga automaticamente el drafter y enruta los kernels a Metal.

Su relevancia actual radica en que permite llevar un modelo de 27B multimodal y orientado a codigo y razonamiento a hardware de consumo de Apple, manteniendo la torre de vision en BF16 y aplicando 8, 6 y 4 bits de forma selectiva segun la sensibilidad de cada modulo. La licencia es Apache-2.0, lo que facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal GDN y torre de vision multimodal (familia Qwen3.5/Qwen3.8) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits dinamica con calibracion AWQ (group_size = 64), precision mixta 8/6/4 bits por modulo, vision tower en BF16, drafter DFlash2 en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 4 shards), libreria mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido que alterna mecanismos de atencion: los tags y la configuracion de cuantizacion mencionan capas `self_attn` (atencion clasica) y capas `linear_attn` con proyecciones `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z` y `out_proj`, compatibles con un esquema de atencion lineal tipo GDN. La red tambien incluye una torre de vision (`model.visual.*`) que se ha preservado integramente en BF16 durante la cuantizacion, lo que confirma su naturaleza multimodal image-text-to-text. El nombre del modelo base sugiere un entrenamiento por SFT seguido de RLOO (optimizacion por preferencias con estimador de gradiente REINFORCE leave-one-out) y un mecanismo MTP (multi-token prediction), aunque no se dispone de detalles sobre el volumen o la composicion del dataset.

La cuantizacion aplicada por GPUStack es el elemento diferencial: se realiza calibracion AWQ offline sobre 256 muestras de `bartowski-v3` con `seq_len = 1024`, calibrando 128 de 128 grupos RMSNorm sin anadir operaciones en tiempo de ejecucion. El empaquetado usa el modo affine estandar de MLX con `group_size = 64` y sobrescrituras de precision por modulo: 98 modulos en 8 bits (embeddings, lm_head y proyecciones de atencion lineal), 118 en 6 bits (proyecciones q/k/v/o de atencion, out_proj de atencion lineal y primer/ultimo bloque MLP), 282 en 4 bits (MLP interiores y proyecciones in_proj_qkv/z) y 686 tensores conservados en BF16 (vision, RMSNorm, A_log, dt_bias, conv1d). Ademas se incluye un drafter especulativo DFlash2-FP8 en el subdirectorio `speculator/`, lo que habilita decodificacion especulativa para reducir latencia.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con enfasis en tareas de codigo segun los tags `coding` y `reasoning`.
- Capacidades multimodales de imagen a texto: la torre de vision se mantiene en BF16, por lo que el modelo acepta entradas de imagen junto a texto.
- Modo de razonamiento eficiente (el nombre del modelo base incluye "EfficientThink"), orientado a reducir el coste de cadenas de pensamiento largas.
- Prediccion multi-token (MTP) en el modelo base y decodificacion especulativa mediante el drafter DFlash2 incluido.
- Soporte de conversaciones multi-turno (tag `conversational`).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte explicito de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia a la programacion en local sobre Mac: el modelo puede generar y explicar codigo en un portatil o Mac Studio con Apple Silicon gracias a sus ~17 GiB de pesos cuantizados, sin necesidad de GPU dedicada.
- Revision de codigo con capturas de pantalla: al conservar la torre de vision en BF16, permite adjuntar imagenes (diagramas, errores en pantalla, fragmentos de IDE) y pedir analisis o correcciones.
- Prototipado de agentes de razonamiento: el modo EfficientThink y la decodificacion especulativa con el drafter DFlash2 permiten cadenas de razonamiento mas largas con menor latencia percibida.
- Desarrollo offline en entornos sin conectividad: al ejecutarse con Genie de forma local, es apto para equipos con requisitos de privacidad o sin acceso a APIs en la nube.
- Generacion de documentacion tecnica a partir de diagramas o capturas: combinando entrada de imagen y texto para producir explicaciones o resumenes.
- Evaluacion e investigacion de tecnicas de cuantizacion: el checkpoint sirve como referencia practica de cuantizacion dinamica AWQ con precision mixta por modulo en MLX, util para comparar calidad frente al modelo base en BF16.
- Integracion en pipelines de CI/CD para tareas de analisis estatico asistido: mediante el servidor `genie serve`, que expone un endpoint al que se pueden enviar peticiones desde scripts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio unificado estimado: aproximadamente 17,01 GiB de pesos en 4 bits dinamicos, mas overhead de contexto y del drafter DFlash2-FP8.
- Hardware objetivo: Macs con Apple Silicon (macOS 14.0 o superior; se recomienda macOS 26.0 o superior). No esta pensado para GPUs NVIDIA ni CUDA.
- Memoria recomendada: se requiere un Mac con memoria unificada suficiente para alojar los ~17 GiB de pesos mas el contexto; no se especifica el minimo exacto en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (por ejemplo, configuraciones de 32 GB o superiores); no aplica a GPUs dedicadas tipo RTX 4090.
- Despliegue recomendado: Genie (motor de inferencia de GPUStack para Apple Silicon), instalable via npm (`@gpustack/genie`), con comandos `genie serve`, `genie start`, `genie generate`.
- Otros runners: al ser un checkpoint MLX, es compatible con el ecosistema MLX y mlx-vlm; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion especulativa con el drafter DFlash2 esta orientada a reducirlos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| gpustack/Qwen3.8-27B-Coder390-MLX-4bit-dynamic | 27,36B | no disponible | 4 bits dinamica AWQ (mixta 8/6/4) | Apache-2.0 | Apple Silicon (MLX) |
| Modelo base nerkyor/Qwen3.8-27B-Coder390-...-DFlash2 | 27,36B (estimado) | no disponible | BF16 (original) | Apache-2.0 | Multiples |
| Alternativas comparables de 27B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits con precision mixta puede degradar la calidad respecto al modelo base en BF16, especialmente en tareas de razonamiento complejo o generacion de codigo de alta precision; no se aportan metricas de degradacion.
- El modelo base presenta un nombre compuesto que sugiere multiples etapas de ajuste (SFT, RLOO, MTP) sobre el que no se documentan detalles de datos ni de sesgos.
- Riesgo de alucinacion inherente a los modelos generativos, sin evaluaciones publicadas que lo cuantifiquen.
- Idiomas soportados no documentados; no se garantiza un rendimiento uniforme fuera del ingles o el chino.
- Longitud de contexto no especificada, lo que dificulta planificar despliegues con ventanas largas.
- Dependencia de hardware Apple Silicon y del motor Genie: no es portable a CUDA sin reconversion.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base original antes de un uso comercial a gran escala.
- El repositorio tiene un numero muy bajo de descargas (168) y cero likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Qwen3.8-27B-Coder390-MLX-4bit-dynamic
- Modelo base: https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
- Repositorio de Genie: https://github.com/gpustack/genie
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
