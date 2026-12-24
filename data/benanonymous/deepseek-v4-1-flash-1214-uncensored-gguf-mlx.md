# benANONYMOUS/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF.MLX

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GGUF.MLX es una cuantizacion hibrida de precision mixta del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario benANONYMOUS (etiqueta de cuantizador "heabsy"). El modelo base es un MoE de 748.494.643.824 parametros totales, del que esta ficha ofrece versiones GGUF/MLX con un regimen de compresion agresivo: IQ1 (2,10 BPW efectivos, ~196,5 GB) e IQ3 (3,19 BPW efectivos, ~298,4 GB).

La caracteristica diferencial del fork es la eliminacion de la mayor parte de los rechazos integrados ("abliterated" / "uncensored") y una estrategia de cuantizacion consciente de la sensibilidad por capas: los expertos enrutados se comprimen de forma agresiva mientras que atencion, indexer, embeddings y salida mantienen mayor precision. Ademas, el modelo esta disenado para un sistema de memoria en tres niveles (VRAM + RAM + NVMe), de modo que el checkpoint completo no necesita residir en memoria a la vez.

Es relevante porque demuestra que un MoE de ~748,5B puede ejecutarse en configuraciones de consumo (8 GB de VRAM + 32 GB de RAM) apoyandose en SSD NVMe, a cambio de un throughput proyectado de 4-8 tok/s en IQ1. El repo ocupa 2.568,3 GB y acumula 18.920 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con componentes compartidos de atencion, indexer y embedding; tags "moe", "strata", "maya" |
| Parametros totales | 748.494.643.824 (~748,5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1 (2,10 BPW efectivos, ~196,5 GB) e IQ3 (3,19 BPW efectivos, ~298,4 GB); cuantizacion hibrida de precision mixta por capas con imatrix |
| Idiomas soportados | en, zh, ja (metadatos: en, multilingual) |
| Licencia | Heabsy Model License (license_name: heabsy-model-license; el campo license declara "unlicense", con acceso condicionado por gate) |
| Formato de pesos | GGUF y MLX (repo: DeepSeek-V4.1-Flash-1214-Uncensored-GGUF.MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture of Experts de ~748,5B de parametros totales. La model card no detalla el numero de expertos, el ratio de activacion ni el regimen de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO), por lo que esos datos se consideran no disponibles. Los tags del repo incluyen "moe", "strata" y "maya", que corresponden a los runtimes de inferencia referenciados en la documentacion.

La innovacion tecnica de este fork es la cuantizacion hibrida consciente de la sensibilidad: los expertos enrutados se comprimen con IQ1/IQ3 mientras que los tensores compartidos, de atencion, indexer, embedding y output conservan mayor precision, con el objetivo de preservar el razonamiento y el uso de herramientas. Se emplea imatrix para calibrar la asignacion de bits. Adicionalmente, el modelo esta pensado para un esquema de memoria en tres niveles: VRAM para los expertos mas calientes, RAM del sistema para expertos en CPU y buffers, y NVMe SSD mediante memory-mapping o streaming para tablas grandes (Engram) y expertos frios. El rendimiento depende criticamente de la latencia y el ancho de banda de lectura aleatoria del NVMe.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline_tag: image-text-to-text, tags "conversational").
- Capacidad multimodal de entrada imagen-texto segun el pipeline declarado (image-text-to-text).
- Razonamiento y uso de herramientas: la model card indica que la cuantizacion busca preservar el comportamiento de razonamiento y tool-use del modelo base.
- Multilingue: ingles, chino y japones declarados en la model card; metadatos del Hub indican "en, multilingual".
- Modo "uncensored"/"abliterated": se han eliminado la mayoria de los rechazos integrados del modelo base.
- No se documentan capacidades de audio, thinking mode explicito ni soporte de agentes multi-paso mas alla de lo indicado.

## Casos de uso

- Inferencia local en estaciones de trabajo con VRAM limitada: con 8 GB de VRAM y 32 GB de RAM, el modelo puede ejecutarse en IQ1 apoyandose en NVMe para los expertos frios, a 4-8 tok/s proyectados, lo que permite experimentar con un MoE de ~748,5B sin cluster.
- Prototipado de agentes con tool calling: el fork conserva en mayor precision atencion e indexer para mantener el comportamiento de uso de herramientas del modelo base, adecuado para validar pipelines de function calling en local.
- Investigacion sobre cuantizacion extrema de MoE: el repo sirve como referencia reproducible de una estrategia IQ1/IQ3 con imatrix y asignacion por capas, util para estudiar el impacto de la compresion en el razonamiento.
- Evaluacion de sistemas de memoria jerarquica (VRAM/RAM/NVMe): los runtimes Strata y Maya permiten medir el efecto del porcentaje de pesos servidos desde SSD sobre la latencia y el throughput.
- Generacion de codigo y tareas tecnicas en entornos aislados: al estar abliterated, es util en escenarios donde los rechazos del modelo base interfieren con tareas legitimas de seguridad o analisis, siempre bajo la licencia Heabsy.
- Procesamiento multimodal imagen-texto en local: el pipeline image-text-to-text permite describir o analizar imagenes en flujos privados sin salida a APIs externas.
- Fine-tuning o destilacion sobre un checkpoint compacto: las versiones IQ1/IQ3 reducen el espacio en disco (196,5 GB / 298,4 GB) frente al modelo completo, facilitando experimentos de adaptacion en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye proyecciones de throughput modeladas, no medidas sobre estos ficheros:

| Hardware | Runtime | IQ1 (proyeccion) | IQ3 (proyeccion) |
|---|---|---:|---:|
| 32 GB RAM / 8 GB VRAM | Strata | 4-7 tok/s | 3-5 tok/s |
| 32 GB RAM / 8 GB VRAM | Maya | 5-8 tok/s | 3-6 tok/s |
| 64 GB RAM / 16 GB VRAM | Strata | 7-12 tok/s | 5-9 tok/s |
| 64 GB RAM / 16 GB VRAM | Maya | 8-14 tok/s | 6-10 tok/s |
| 128 GB RAM / 24 GB VRAM | Strata | 10-17 tok/s | 8-14 tok/s |
| 128 GB RAM / 24 GB VRAM | Maya | 12-20 tok/s | 9-15 tok/s |

Puntos de referencia publicados por el autor (condiciones distintas, no comparables directamente):

| Runtime / configuracion | Decode reportado |
|---|---:|
| Strata · RTX 3060 12 GB + 46 GB RAM · DeepSeek 2,00 bpw | ~6-9 tok/s |
| Strata · RTX 5070 12 GB + 64 GB RAM · DeepSeek 2,00 bpw | ~5 tok/s |
| Maya · 2x V100 16 GB + 128 GB RAM · Maya-XS 1017 | 32,0 tok/s |
| Maya · 1x V100 32 GB + 128 GB RAM · Maya-XS 1017 | 23,5-24,5 tok/s |

## Requisitos de hardware

- VRAM estimada: no es posible cargar el checkpoint completo en GPU; el diseno asume colocacion por niveles. Ejemplos de la model card: 8 GB de VRAM + 32 GB de RAM (perfil muy dependiente de SSD), 16 GB + 64 GB, 24 GB + 128 GB.
- GPU recomendadas: no se especifican minimos; los puntos de referencia usan RTX 3060 12 GB, RTX 5070 12 GB y V100 (16 GB y 32 GB).
- Cabe en GPU de consumo: si, con 8 GB de VRAM como minimo en el ejemplo documentado, siempre que se acompanie de RAM y NVMe rapido.
- Almacenamiento: el repo ocupa 2.568,3 GB; los ficheros IQ1 (~196,5 GB) e IQ3 (~298,4 GB) son los footprints de pesos estimados antes de metadatos y contenedor.
- Opciones de despliegue: runtimes Strata y Maya (referenciados en la model card); el repo incluye formato GGUF y MLX. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de proyecciones; 4-20 tok/s segun hardware y runtime, con riesgo de caer por debajo si el SSD tiene baja lectura aleatoria o el contexto es largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GGUF.MLX (este) | ~748,5B MoE | no disponible | proyecciones 4-20 tok/s en IQ1/IQ3 | Heabsy Model License | Hugging Face, gate de aceptacion |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | ~748,5B MoE | no disponible | no disponible | no disponible | Hugging Face |
| heabsy/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al tratarse de un modelo abliterated, la eliminacion de rechazos puede aumentar la probabilidad de respuestas inapropiadas o daninas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la cuantizacion IQ1 (2,10 BPW) es extremadamente agresiva y puede degradar la fidelidad del razonamiento respecto al modelo base.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; los idiomas declarados son en, zh y ja, por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: la Heabsy Model License permite uso personal y comercial, pero prohibe contenido sexual con menores, contenido intimo de personas reales sin consentimiento, actividades ilegales y ataques a sistemas sin autorizacion; ademas, no se permite ofrecerlo como API alojada de pago ni listarlo en un router sin licencia separada de Heabsy. El acceso requiere aceptar la licencia mediante gate.
- Caveat de produccion: el rendimiento depende fuertemente del NVMe y de la colocacion de pesos; contextos largos, peticiones concurrentes y cargas de vision reducen el throughput. Las cifras de rendimiento son proyecciones modeladas, no mediciones sobre estos ficheros.
- El campo license del Hub declara "unlicense" mientras que license_name indica "heabsy-model-license"; debe prevalecer la licencia con gate.
- El modelo base y el fork no publican datos de entrenamiento ni evaluaciones, lo que dificulta la validacion en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benANONYMOUS/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF.MLX
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Fork sin censura: https://huggingface.co/heabsy/DeepSeek-V4.1-Flash-1214-Uncensored
- Licencia: LICENSE.md en el repositorio del modelo
