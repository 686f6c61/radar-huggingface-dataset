# hif1000/Qwen3.6-35B-A3B-SQ4-GGUF

## Resumen

Qwen3.6-35B-A3B-SQ4-GGUF es una cuantizacion en formato GGUF del modelo Qwen3.6-35B-A3B, publicada por el usuario hif1000 mediante el esquema de cuantizacion Shifter (SQ4), descrito en el paper arXiv:2611.33080. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer causal con codificador de vision, arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, entrenado en pre-entrenamiento y post-entrenamiento. Esta variante cuantizada empaqueta los pesos en un unico fichero GGUF de aproximadamente 44,7 GB y esta pensada para ejecutarse con el runtime Shifter sobre Linux con CUDA, no con llama.cpp estandar.

La relevancia de esta publicacion es doble. Por un lado, Qwen3.6-35B-A3B representa la primera variante de pesos abiertos de la familia Qwen3.6, con mejoras centradas en codificacion agentica, razonamiento a nivel de repositorio y preservacion del contexto de razonamiento entre mensajes. Por otro, la cuantizacion SQ4 de Shifter propone una representacion compacta orientada a computo nativo en enteros, lo que permite reducir el peso del checkpoint manteniendo el acceso a una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000 tokens.

El modelo esta liberado bajo licencia Apache 2.0, tanto el checkpoint original como la cuantizacion, lo que facilita su uso comercial. La ficha se centra en la variante cuantizada publicada por hif1000, pero incorpora los datos tecnicos y de evaluacion del modelo base Qwen3.6-35B-A3B reproducidos en su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de vision; capas hibridas Gated DeltaNet (atencion lineal) y Gated Attention, con MoE en cada capa |
| Parametros totales | 35B |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | SQ4 (Shifter Quantization, 4 bits) en formato GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `Qwen3.6-35B-A3B-SQ4.gguf`, repo de 44,7 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida de 40 capas con un patron repetido de 10 bloques, cada uno compuesto por tres subcapas de Gated DeltaNet seguidas de una subcapa de Gated Attention, todas ellas acompanadas de una capa MoE. La Gated DeltaNet utiliza 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128; la Gated Attention usa 16 cabezas para Q y 2 para KV, con dimension de cabeza 256 y dimension de RoPE de 64. La capa MoE cuenta con 256 expertos, de los que se activan 8 enrutados mas 1 compartido, con dimension intermedia de experto de 512. La dimension oculta es 2048 y el vocabulario (padded) es de 248.320 tokens. El modelo incorpora Multi-Token Prediction (MTP) entrenado con multiples pasos y un codificador de vision, lo que lo convierte en un modelo multimodal de entrada de imagen.

El entrenamiento combina fases de pre-entrenamiento y post-entrenamiento. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO. La innovacion destacada por el autor es la preservacion del razonamiento (thinking preservation), que permite retener el contexto de razonamiento de mensajes historicos para reducir la sobrecarga en desarrollos iterativos. La cuantizacion SQ4 de Shifter, por su parte, aplica una representacion compacta orientada a computo nativo en enteros, descrita en el paper arXiv:2611.33080; el autor advierte que llama.cpp estandar no puede cargar estos ficheros y que es necesario el runtime Shifter.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de contexto muy larga (262.144 tokens nativos, hasta 1.010.000 extendidos).
- Codificacion agentica: manejo de flujos de frontend y razonamiento a nivel de repositorio, segun los destacados del modelo base.
- Capacidades de vision gracias al codificador de vision integrado en el modelo base.
- Preservacion del contexto de razonamiento entre mensajes historicos (thinking preservation), orientada a desarrollo iterativo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo base esta orientado a codificacion agentica, aunque la model card no detalla protocolos concretos.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Multi-Token Prediction (MTP) entrenado con multiples pasos, que puede aprovecharse para decodificacion especulativa.

## Casos de uso

- Codificacion agentica en repositorios: el modelo base esta optimizado para razonamiento a nivel de repositorio y flujos de frontend, por lo que puede integrarse en asistentes que navegan y modifican codigo en proyectos grandes, aprovechando la ventana de 262.144 tokens para incluir varios ficheros en contexto.
- Revision de codigo en pipelines de CI/CD: con contexto largo y capacidad de razonamiento multi-paso, puede analizar diffs extensos y multiples ficheros relacionados en una sola pasada.
- Desarrollo iterativo con preservacion de razonamiento: la opcion de retener el contexto de razonamiento de mensajes previos reduce la sobrecarga en sesiones largas de depuracion o refactorizacion.
- Analisis de documentos extensos: la ventana nativa de 262.144 tokens permite procesar informes, contratos o bases de codigo completas sin trocear, y la extension hasta 1.010.000 tokens cubre casos de corpus muy grandes.
- Asistentes multimodales: el codificador de vision del modelo base permite tareas que combinan imagen y texto, como interpretacion de capturas de interfaz o diagramas tecnicos.
- Despliegue en entornos con GPU NVIDIA y Linux: la cuantizacion SQ4 reduce el peso del checkpoint a unos 44,7 GB, lo que facilita servir el modelo con el runtime Shifter en estaciones de trabajo con CUDA, manteniendo acceso a las capacidades del modelo completo.
- Prototipado de agentes con tool calling: aunque la model card no detalla el soporte, el modelo base esta orientado a agentes; conviene validar el comportamiento de function calling antes de usarlo en produccion.

## Benchmarks y rendimiento

Los datos de benchmarks reproducidos en la model card corresponden al modelo base Qwen3.6-35B-A3B y a modelos comparables. La tabla publicada incluye la categoria "Coding Agent" con la metrica SWE-bench Verified; los valores disponibles en la informacion proporcionada son:

| Modelo | SWE-bench Verified |
|---|---|
| Qwen3.5-27B | 75,0 |
| Gemma4-31B | 52,0 |
| Qwen3.5-35BA3B | 70,0 |
| Gemma4-26BA4B | no disponible (truncado en la informacion) |
| Qwen3.6-35BA3B | no disponible (truncado en la informacion) |

La model card referencia una imagen con el conjunto completo de resultados (`qwen3.6_35b_a3b_score.png`) y un blog post, pero los valores restantes no estan incluidos en la informacion proporcionada. No se han publicado resultados de benchmarks especificos de la cuantizacion SQ4 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 44,7 GB; se necesita al menos esa cantidad de memoria de GPU para cargar los pesos en VRAM, mas overhead de contexto y runtime. Con contexto largo, los requisitos crecen de forma significativa.
- GPU recomendadas: no disponible en la informacion proporcionada; el runtime Shifter requiere Linux x86-64, glibc 2.35 o superior y un driver NVIDIA compatible con CUDA.
- Cabe en GPU de consumo: no disponible; con 44,7 GB de pesos, no cabe en GPUs de consumo de 24 GB o menos sin tecnicas adicionales no documentadas.
- Opciones de despliegue: exclusivamente el runtime Shifter (`pip install shifter-launcher`, `shifter serve hif1000/Qwen3.6-35B-A3B-SQ4-GGUF`). llama.cpp estandar no puede cargar estos ficheros. No se mencionan vLLM, TGI, Ollama ni SGLang para esta variante cuantizada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | 262.144 nativos, hasta 1.010.000 | no disponible (truncado) | Apache 2.0 | Hugging Face, Transformers, vLLM, SGLang, KTransformers |
| Qwen3.5-35BA3B | 35B totales / 3B activos | no disponible | 70,0 | no disponible | Hugging Face |
| Qwen3.5-27B | 27B | no disponible | 75,0 | no disponible | Hugging Face |
| Gemma4-31B | 31B | no disponible | 52,0 | no disponible | Hugging Face |
| Gemma4-26BA4B | 26B totales / 4B activos | no disponible | no disponible (truncado) | no disponible | Hugging Face |

La comparativa se limita a los datos presentes en la model card; no se dispone de informacion sobre contexto, licencia ni disponibilidad de los modelos alternativos mas alla de lo indicado.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros SQ4 solo se cargan con el runtime Shifter; llama.cpp estandar no los soporta, lo que limita la portabilidad frente a cuantizaciones GGUF convencionales.
- Requisitos de plataforma: el runtime Shifter exige Linux x86-64, glibc 2.35 o superior y driver NVIDIA compatible; no se documenta soporte para macOS, Windows nativo ni aceleradores no NVIDIA.
- Riesgo de alucinacion: no se documenta en la informacion proporcionada; como todo modelo generativo, es un riesgo inherente que debe mitigarse en produccion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; la model card no detalla la cobertura linguistica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del checkpoint base y del runtime Shifter por separado.
- Impacto de la cuantizacion: no se han publicado evaluaciones del rendimiento de la variante SQ4 frente al modelo base en la informacion disponible; la degradacion por cuantizacion a 4 bits no esta cuantificada.
- Contexto extendido: la extension hasta 1.010.000 tokens requiere tecnicas adicionales no detalladas y puede elevar mucho el consumo de memoria.
- Soporte de tool calling y agentes: no confirmado explicitamente para esta variante en la informacion proporcionada; validar antes de usar en produccion.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/hif1000/Qwen3.6-35B-A3B-SQ4-GGUF
- Modelo base Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Paper de Shifter Quantization: https://arxiv.org/abs/2611.33080
- Guia de instalacion de Shifter: https://github.com/yufenghuang/shifter/blob/main/docs/install.md
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
