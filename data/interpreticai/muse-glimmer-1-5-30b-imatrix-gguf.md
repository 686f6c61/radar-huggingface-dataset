# InterpreticAI/Muse-Glimmer-1.5-30B-imatrix-GGUF

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje causal denso de aproximadamente 29,6 mil millones de parametros desarrollado por Meta Superintelligence Labs, publicado en diciembre de 2026 bajo licencia Apache 2.0. Incorpora un encoder de percepcion dedicado (ViT-G/14 de unos 1,8B de parametros) que le permite aceptar entradas de texto, imagen y video, con salida exclusivamente de texto. Su diseno prioriza flujos de trabajo agenticos y generacion de codigo, con una ventana de contexto superior a 1 millon de tokens y un esquema de atencion hibrido que alterna capas locales con ventana deslizante de 2048 tokens y capas globales.

La relevancia de esta ficha concreta radica en que se trata de una cuantizacion comunitaria (no oficial de Meta) en formato GGUF con calibracion imatrix, orientada a ejecutar el modelo en GPUs de consumo de 12 GB y 16 GB de VRAM. El repositorio incluye el proyector de vision oficial en INT4 y un drafter DFlash-2 de aproximadamente 2,8B de parametros para decodificacion especulativa, lo que permite acelerar la inferencia local sin modificar los pesos del modelo base.

El modelo esta pensado para despliegues locales con llama.cpp, con cuantizaciones que van desde IQ2_M (9,16 GiB) hasta Q3_K_M (12,73 GiB), manteniendo perplejidades en el rango de 3,99 a 4,23 segun la cuantizacion empleada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluyendo encoder de vision); metadatos del Hub: 2.772.159.744 (corresponden al drafter DFlash-2, no al modelo completo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | GGUF imatrix: IQ2_M, IQ3_XXS, IQ3_M, Q3_K_M; referencia oficial Q4_K; esquemas nativos NVFP4 e INT4 (INT4w/INT8a) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj INT4 y drafter DFlash-2 INT4-Q4_K |

Detalles adicionales de arquitectura del modelo base:

| Parametro | Valor |
|---|---|
| Dimension oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido |
| Ventana deslizante | 2048 tokens |
| Atencion con compuerta (gated) | Si |
| Cabezas Q / KV | 32 / 2 (GQA 16:1) |
| Dimension de cabeza | 128 |
| Tipo de FFN | SwiGLU, dimension intermedia 19.968 |
| Codificacion posicional | RoPE (theta = 500.000), solo en capas locales |
| Vocabulario | 202.048 (200.000 tokens BPE + 2.048 especiales) |
| Tokens visuales maximos por imagen | 4.096 |
| Modalidades | Entrada: texto, imagen, video; salida: texto |
| Fecha de corte de conocimiento | 2026-02-28 |

## Arquitectura y entrenamiento

Muse Glimmer 1.5 emplea un transformer causal denso de 52 capas con un patron de atencion hibrido que combina tres capas locales de ventana deslizante (2048 tokens) por cada capa global. La atencion usa GQA con relacion 16:1 (32 cabezas de consulta y 2 de clave/valor) y dimension de cabeza de 128, con atencion con compuerta. La codificacion posicional RoPE con theta de 500.000 se aplica solo en las capas locales. El encoder de percepcion es un ViT-G/14 de 50 capas, anchura 1536 y patch de 14, con unos 1,8B de parametros, que admite hasta 4.096 tokens visuales por imagen.

El modelo se distribuye con dos esquemas cuantizados entrenados mediante destilacion consciente de cuantizacion (QAD) a partir de los pesos BF16: NVFP4, para GPUs NVIDIA Blackwell con Tensor Cores nativos, e INT4 (pesos INT4, activaciones INT8) para hardware con operaciones INT8 nativas (aceleradores neuronales de Apple M5+, NVIDIA pre-Blackwell, GPUs AMD/Intel y CPUs). Cada esquema se acompana de drafters DFlash-2 (~2,8B, 5 capas, QAT W4A16) y encoders de percepcion PTQ de precision mixta. La cache KV es hibrida: 13 capas globales y 39 locales SWA-2048, con cuantizacion especifica por ambito (NVFP4 o INT4 en global, BF16/FP16 en local).

Los datos de entrenamiento son contenido multimodal procedente de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curado y enriquecido por redes de proveedores externos y personal de Meta. No se especifica el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en tareas complejas, con trazas de razonamiento mas concisas que en la version 1.0.
- Generacion y finalizacion de codigo, con enfasis en tareas de programacion multi-paso.
- Flujos agenticos: ejecucion de tareas complejas con secuencias de llamadas a herramientas mas breves.
- Soporte de tool calling y function calling integrado en el entrenamiento agentico.
- Razonamiento multi-paso con menor sobrecarga computacional gracias a trazas reducidas.
- Capacidades multimodales de entrada: imagenes y video, con hasta 4.096 tokens visuales por imagen.
- Manejo de contexto largo: ventana de 1M+ tokens reforzada con entrenamiento en contexto extendido.
- Decodificacion especulativa mediante el drafter DFlash-2 incluido, con tipo de especulacion draft-dflash.
- Capacidades multilingues: no disponible (no se detallan idiomas en la informacion proporcionada).

## Casos de uso

- Asistente de programacion en local: el modelo puede generar, revisar y refactorizar codigo en un entorno de desarrollo sin conexion a la nube, aprovechando su ventana de 1M+ tokens para cargar repositorios completos y su soporte de tool calling para integrarse con herramientas de edicion y ejecucion.
- Agentes autonomos de multiples pasos: con trazas de razonamiento y secuencias de llamadas a herramientas mas concisas, es adecuado para pipelines agenticos que encadenan busquedas, ejecucion de comandos y verificacion de resultados con menor coste computacional.
- Analisis de documentacion tecnica extensa: la ventana de 1M+ tokens permite procesar manuales, especificaciones y bases de codigo de gran tamano en una sola pasada, util para auditorias y preguntas sobre documentos largos.
- Procesamiento de imagenes y video en flujos de trabajo: al aceptar entradas visuales con hasta 4.096 tokens por imagen, sirve para describir capturas de pantalla, extraer informacion de diagramas o analizar fotogramas de video en tareas de documentacion y soporte.
- Asistente de atencion al cliente con contexto largo: puede mantener conversaciones multi-turno con historial extenso y consultar bases de conocimiento largas, con la ventaja de ejecutarse en GPUs de 12-16 GB.
- Generacion de codigo en pipelines de CI/CD: mediante tool calling y despliegue con llama-server, puede integrarse como servicio de revision de codigo o generacion de pruebas dentro de flujos automatizados.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ3_XXS e IQ2_M (10,36 y 9,16 GiB) permiten inferencia local en GPUs de 12 GB, con decodificacion especulativa para reducir latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento proporcionados son de perplejidad (PPL) medida con `llama-perplexity` de llama.cpp sobre un conjunto de texto reservado, con contexto de 512 tokens y la misma configuracion para todos los ficheros:

| Fichero | Cuantizacion | Tamano | PPL | GPU sugerida |
|---|---|---:|---:|---|
| Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf (referencia oficial) | Q4_K | 14,60 GiB | 4,18 ± 0,13 | 16 GB+ |
| Muse-Glimmer-1.5-30B-imatrix-IQ3_M.gguf | IQ3_M | 11,93 GiB | 3,99 ± 0,12 | 16 GB |
| Muse-Glimmer-1.5-30B-imatrix-Q3_K_M.gguf | Q3_K_M | 12,73 GiB | 4,21 ± 0,13 | 16 GB |
| Muse-Glimmer-1.5-30B-imatrix-IQ3_XXS.gguf | IQ3_XXS | 10,36 GiB | 4,11 ± 0,13 | 12 GB |
| Muse-Glimmer-1.5-30B-imatrix-IQ2_M.gguf | IQ2_M | 9,16 GiB | 4,23 ± 0,13 | 12 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 9,16 GiB (IQ2_M) y 12,73 GiB (Q3_K_M) solo para los pesos del modelo. Hay que sumar el proyector de vision (mmproj INT4), el drafter DFlash-2 (~2,8B parametros, INT4-Q4_K) si se usa decodificacion especulativa, y la cache KV.
- Cache KV: el modelo base soporta cache KV hibrida de 4 bits (`-ctk q4_1 -ctv q4_1 --cache-type-k-swa f16 --cache-type-v-swa f16`), que requiere una compilacion de llama.cpp con el PR #35154. La cache KV nativa del modelo base se reparte en 13 capas globales y 39 locales SWA-2048.
- GPUs recomendadas: el repositorio apunta explicitamente a GPUs de 12 GB y 16 GB. Para las cuantizaciones IQ3_XXS e IQ2_M se sugiere GPU de 12 GB; para IQ3_M y Q3_K_M, GPU de 16 GB. La referencia oficial Q4_K requiere 16 GB+.
- Caben en GPU de consumo: si, en tarjetas de 12 GB y 16 GB (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti 16 GB, RTX 4080 16 GB, RTX 4090 24 GB con margen amplio). El soporte de INT8 nativo en Apple M5+ permite despliegue en hardware Apple.
- Opciones de despliegue: llama.cpp (formato GGUF), con `llama-server` como servidor compatible con endpoints. El modelo base tambien ofrece esquemas NVFP4 (Blackwell) e INT4 (INT4w/INT8a) para otros runtimes.
- Latencia y throughput: no disponible. El repositorio menciona aceleracion mediante decodificacion especulativa DFlash-2 (`--spec-type draft-dflash --spec-draft-n-max 15`) y cuantizacion consciente de cuantizacion, pero no publica cifras de latencia ni tokens por segundo.

Ejemplo de lanzamiento con llama-server:

```bash
llama-server \
  -m Muse-Glimmer-1.5-30B-imatrix-IQ3_M.gguf \
  --mmproj mmproj-Muse-Glimmer-1.5-30B-INT4.gguf --image-max-tokens 4096 \
  --model-draft dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf \
  --spec-type draft-dflash --spec-draft-n-max 15 -ngld 999 \
  -ngl 999 -fa on
```

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparativa cuantitativa con modelos de la misma categoria. La unica referencia interna es la cuantizacion oficial Q4_K de Meta (14,60 GiB, PPL 4,18) frente a las variantes imatrix de este repositorio (9,16-12,73 GiB, PPL 3,99-4,23), que ofrecen tamanos menores con perplejidad equivalente o ligeramente inferior en el caso de IQ3_M.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse Glimmer 1.5 30B (imatrix GGUF, este repo) | ~29,6B | 1M+ | Apache 2.0 | GGUF en Hugging Face |
| Muse Glimmer 1.5 30B (oficial INT4 Q4_K) | ~29,6B | 1M+ | Apache 2.0 | GGUF oficial de Meta |
| Muse Glimmer 1.0 | No disponible | No disponible | Apache 2.0 | Modelo base de la arquitectura |

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos especificos en la informacion disponible. Los datos de entrenamiento incluyen contenido de productos y servicios de Meta, lo que puede introducir sesgos no documentados.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se publican evaluaciones de tasa de alucinacion. Las cuantizaciones agresivas (IQ2_M, IQ3_XXS) pueden degradar la fidelidad de las respuestas frente a los pesos BF16.
- Limitaciones de contexto o idioma: la ventana de 1M+ tokens es nominal; el rendimiento efectivo en contextos muy largos no esta cuantificado en la informacion disponible. Los idiomas soportados no se especifican.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion. Esta ficha corresponde a una cuantizacion comunitaria no oficial de Meta; el autor del repositorio lo indica explicitamente.
- Caveats para produccion: la cuantizacion imatrix es una conversion de terceros sin validacion oficial de Meta. La cache KV hibrida de 4 bits requiere una compilacion de llama.cpp con el PR #35154. El uso de decodificacion especulativa con DFlash-2 anade ~2,8B de parametros adicionales en VRAM. La perplejidad se midio con contexto de 512 tokens, por lo que no refleja el comportamiento en contextos de 1M tokens. Los metadatos del Hub indican 2.772.159.744 parametros de pesos, cifra que corresponde al drafter DFlash-2 y no al modelo completo de ~29,6B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/InterpreticAI/Muse-Glimmer-1.5-30B-imatrix-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper del encoder de percepcion: https://arxiv.org/abs/2504.13181
- Paper de cuantizacion de cache KV: https://arxiv.org/abs/2609.19969
- PR de llama.cpp para cache KV hibrida: https://github.com/ggml-org/llama.cpp/pull/35154
- Blog de DFlash-2: https://inco.ai/blog/dflash2/
- Documentacion de QAD (NVIDIA): https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
