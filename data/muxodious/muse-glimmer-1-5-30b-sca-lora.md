# MuXodious/Muse-Glimmer-1.5-30B-SCA-LoRA

## Resumen

Muse-Glimmer-1.5-30B-SCA-LoRA es un adaptador LoRA de tipo SCA (Sparse Column Abliteration) publicado por el usuario MuXodious sobre el modelo multimodal meta-models/Muse-Glimmer-1.5-30B, desarrollado por Meta Superintelligence Labs y liberado en diciembre de 2026 bajo licencia Apache 2.0. El adaptador elimina la capa de rechazo (refusals) del modelo base mediante ablación selectiva de columnas, generando una variante "decensored" orientada a casos de uso sin restricciones de contenido.

El modelo base es un transformer causal denso de aproximadamente 29,6B parámetros (incluyendo un codificador de percepción ViT-G/14 de ~1,8B) con una ventana de contexto de 1M+ tokens, soporte multimodal de entrada (texto, imagen y vídeo) y salida únicamente textual. Está optimizado para despliegue local en hardware de consumo mediante destilación con conciencia de cuantización (QAD), decodificación especulativa con drafters DFlash-2 y esquemas de cuantización NVFP4 e INT4.

La relevancia de esta ficha radica en que documenta tanto las capacidades del modelo base (agentes, código, contexto largo, multimodalidad) como las implicaciones técnicas y éticas de aplicar una ablación SCA que reduce los rechazos de 101/101 a 2/101, con una divergencia KL de 0,0486 respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluyendo el codificador de vision de ~1,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | NVFP4, INT4 (INT4w/INT8a), BF16 (pesos originales); adaptador LoRA en safetensors y GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA), GGUF (LoRA cuantizado) |

Especificaciones adicionales del modelo base:

| Parametro | Valor |
|---|---|
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido |
| Tamano de ventana deslizante | 2048 |
| Atencion con compuerta | Si |
| Cabezas de atencion (Q/KV) | 32 / 2 (GQA 16:1) |
| Dimension de cabeza | 128 |
| Tipo de FFN | SwiGLU |
| Dimension intermedia FFN | 19.968 |
| Codificacion posicional | RoPE (theta = 500.000), solo en capas locales |
| Vocabulario | 202.048 (200.000 BPE + 2.048 especiales) |
| Tokens visuales maximos por imagen | 4.096 |
| Modalidades soportadas | Entrada: texto + imagen + video; Salida: texto |
| Fecha de corte de conocimiento | 2026-02-28 |

Parametros del adaptador SCA:

| Parametro | Valor |
|---|---|
| Policy | benign-aware |
| window_lo | 0,42 |
| window_hi | 0,85 |
| fraction | 0,0081 |
| alpha | 10,74 |
| window_start | 21 |
| window_end | 45 |
| column_budget | 10.180 |
| columns_selected | 10.180 |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura de transformer causal denso con un patron de atencion hibrido que alterna tres capas locales con ventana deslizante de 2048 tokens y una capa global, repetido a lo largo de 52 capas. Emplea GQA con ratio 16:1 (32 cabezas de query y 2 de key/value), atencion con compuerta y FFN SwiGLU de dimension intermedia 19.968. La codificacion posicional RoPE con theta 500.000 se aplica solo en las capas locales. El codificador de percepcion es un ViT-G/14 de ~1,8B parametros, 50 capas, anchura 1536 y patch size 14, con un maximo de 4.096 tokens visuales por imagen.

Los datos de entrenamiento provienen de contenido multimodal de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. El modelo se publica con dos esquemas cuantizados obtenidos mediante destilacion con conciencia de cuantizacion (QAD) desde los pesos BF16: NVFP4 (para tensor cores nativos de NVIDIA Blackwell) e INT4 asimetrico con grupo 256 (para hardware con operaciones INT8 nativas). Cada esquema se acompana de drafters DFlash-2 de ~2,8B y 5 capas para decodificacion especulativa, lo que acelera la inferencia local.

El adaptador LoRA aqui documentado aplica Sparse Column Abliteration (SCA) mediante la herramienta Heretic v2.2.0.dev0, seleccionando 10.180 columnas en las capas 21 a 45 con una politica "benign-aware" y un alpha de 10,74. El resultado reduce los rechazos de 101/101 en el modelo original a 2/101, con una divergencia KL de 0,0486.

## Capacidades

- Generacion de texto y razonamiento multi-paso con trazas de razonamiento mas concisas que la version 1.0.
- Generacion y edicion de codigo, con enfasis en tareas agenticas complejas.
- Comprension multimodal de entrada: imagenes y video, con hasta 4.096 tokens visuales por imagen.
- Soporte de tool calling / function calling con secuencias de llamadas mas concisas.
- Razonamiento agentico multi-paso para flujos de trabajo largos.
- Manejo de contexto largo de 1M+ tokens, reforzado con entrenamiento en contexto extendido.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Modo de razonamiento eficiente con trazas reducidas.
- Decodificacion especulativa integrada mediante drafters DFlash-2 en las variantes cuantizadas.
- Variante decensored (este adaptador) con rechazos reducidos a 2/101.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de 1M+ tokens, manteniendo el historial completo de interacciones sin truncamiento y respondiendo con tool calling para consultar sistemas internos.
- Generacion de codigo en produccion: soporta tool calling y razonamiento agentico, por lo que puede integrarse en pipelines de CI/CD para revisar pull requests, generar tests y corregir errores con trazas de razonamiento concisas que reducen el coste computacional.
- Agentes autonomos de larga duracion: la ventana de 1M+ tokens y el entrenamiento en contexto extendido permiten mantener estado a lo largo de tareas de varias horas, como refactorizaciones de repositorios completos o investigacion iterativa.
- Analisis de documentos con imagenes y video: el codificador ViT-G/14 permite procesar capturas de pantalla, diagramas, documentos escaneados y fotogramas de video para extraer informacion estructurada o responder preguntas sobre ellos.
- Despliegue local en hardware de consumo: las variantes NVFP4 e INT4 con QAD y decodificacion especulativa DFlash-2 estan disenadas para ejecutarse en GPUs Blackwell, Apple M5+ y GPUs AMD/Intel, facilitando inferencia privada sin conexion.
- Asistencia de programacion en IDE: el modelo puede actuar como copiloto con contexto largo del repositorio, llamando a herramientas de busqueda y ejecucion, y con latencia reducida gracias a los drafters especulativos.
- Moderacion y generacion de contenido sin restricciones (uso del adaptador SCA): en escenarios de investigacion sobre seguridad de modelos o generacion creativa sin filtros, la variante decensored reduce los rechazos manteniendo una divergencia KL baja (0,0486) respecto al original.

## Benchmarks y rendimiento

| Metrica | Este modelo (SCA) | Modelo original |
|---|---|---|
| Rechazos (refusals) | 2/101 | 101/101 |
| Divergencia KL | 0,0486 | 0 (por definicion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene ~29,6B parametros, por lo que en BF16 requeriria del orden de 60 GB, en INT4/NVFP4 aproximadamente 15-20 GB (estimacion orientativa, no confirmada en la documentacion).
- GPU recomendadas: NVIDIA Blackwell (tensor cores NVFP4 nativos) para el esquema NVFP4; hardware con operaciones INT8 nativas (Apple M5+ Neural Accelerators, NVIDIA pre-Blackwell, AMD/Intel GPUs y CPUs) para el esquema INT4.
- Cabe en GPU de consumo: si, segun el autor, gracias a QAD y decodificacion especulativa; no se especifican modelos concretos de GPU de consumo.
- Opciones de despliegue: transformers (libreria declarada); el adaptador GGUF se aplica con `--lora LoRA.gguf` en CLI o `lora = LoRA.gguf` en el preset del modelo. No se confirman vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; se menciona aceleracion mediante decodificacion especulativa con DFlash-2 y QAD, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-SCA-LoRA (este) | ~29,6B + LoRA | 1M+ | Texto + imagen + video (entrada) | Apache 2.0 | Variante decensored, rechazos 2/101 |
| Muse-Glimmer-1.5-30B (base) | ~29,6B | 1M+ | Texto + imagen + video (entrada) | Apache 2.0 | Rechazos 101/101, KL 0 |
| Muse-Glimmer-1.0 | No disponible | No disponible | No disponible | Apache 2.0 (segun coleccion) | Arquitectura predecesora citada por el autor |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador SCA elimina la mayoria de los rechazos (2/101 frente a 101/101), lo que implica que el modelo puede generar contenido que el modelo base rechazaria; debe evaluarse el riesgo antes de usarlo en produccion.
- La divergencia KL de 0,0486 indica una desviacion no nula respecto al modelo original; pueden aparecer cambios de comportamiento mas alla de los rechazos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplica el riesgo habitual de los modelos de lenguaje de 30B.
- Idiomas soportados: no disponibles; no se confirma cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador es una modificacion de terceros (MuXodious) no oficial de Meta; conviene revisar las condiciones del modelo base y del adaptador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que sugiere que los pesos pueden no estar completamente subidos o verificados.
- El recuento de parametros no esta verificado; no deben inferirse tamano de pesos ni VRAM a partir de el.
- La guia de inicio del modelo base indica que el soporte nativo en motores upstream aun no esta disponible; se requiere una guia temporal de configuracion.
- El adaptador GGUF debe aplicarse sobre el modelo base censurado correspondiente; no es un modelo autonomo.
- Fecha de corte de conocimiento: 2026-02-28; informacion posterior puede no estar reflejada.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/MuXodious/Muse-Glimmer-1.5-30B-SCA-LoRA
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Heretic: https://heretic-project.org
- Paper del codificador de percepcion: https://arxiv.org/abs/2504.13181
- Paper sobre KV cache NVFP4: https://arxiv.org/abs/2609.19969
- DFlash-2: https://inco.ai/blog/dflash2/
- QAD (NVIDIA): https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
