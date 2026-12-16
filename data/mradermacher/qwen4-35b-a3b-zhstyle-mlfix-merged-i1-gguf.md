# mradermacher/Qwen4-35B-A3B-ZhStyle-MLFix-Merged-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-ZhStyle-MLFix-Merged-i1-GGUF` es un repositorio de cuantizaciones GGUF (con fichero imatrix) generado por mradermacher a partir del modelo base `huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged`. Se trata, por tanto, de un derivado de un modelo Qwen4 de tipo MoE (35B de parametros totales y 3B activos segun la nomenclatura del autor) que ha sido ajustado con LoRA por huihui-ai para adoptar un estilo en chino ("ZhStyle") y fusionado posteriormente (Merged). El repositorio no contiene pesos originales, sino exclusivamente conversiones a GGUF en distintos niveles de cuantizacion.

La relevancia de este repositorio es practica: permite ejecutar un modelo de 35B parametros totales en hardware de consumo o en servidores modestos gracias a la cuantizacion GGUF con imatrix, que reduce el tamano de los pesos hasta rangos de 20-42 GB segun el nivel elegido. El repositorio incluye ademas un fichero `imatrix` (0,5 GB) para que otros usuarios puedan generar sus propias cuantizaciones, y una amplia bateria de variantes (IQ1, IQ2, IQ3, Q2 a Q5, Q4_0, Q4_1) que cubren desde escenarios extremos de memoria hasta configuraciones de calidad recomendada.

La ficha se basa unicamente en la informacion disponible en Hugging Face y en la model card del repositorio; no se han publicado especificaciones tecnicas detalladas del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere transformer MoE por la nomenclatura A3B, no confirmado en la informacion) |
| Parametros totales | 35B (segun el nombre del modelo; dato no verificado en la model card) |
| Parametros activos | 3B (segun la nomenclatura A3B; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M (lista parcial en la model card) |
| Idiomas soportados | en (segun la model card; no se detallan otros idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones generadas por mradermacher); el modelo base esta en formato transformers |
| Tamano del repositorio | 687,6 GB (incluye todas las variantes) |
| Modelo base | huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged |
| Descargas | 6150 |
| Likes | 0 |
| Biblioteca | transformers |
| Fecha de creacion | 2026-12-13 |
| Fecha de actualizacion | 2026-12-14 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de la nomenclatura del nombre (`Qwen4-35B-A3B`), que sugiere un modelo Qwen4 de tipo Mixture of Experts con 35 mil millones de parametros totales y 3 mil millones activos por token. No se especifican el numero de capas, dimensiones ocultas, numero de expertos ni la longitud de contexto. Tampoco se documentan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO.

El proceso de derivacion si esta documentado en la model card: el modelo base `huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged` fue ajustado con LoRA (etiqueta `LoRA`, `Merged`) para aplicar un estilo en chino ("ZhStyle") y corregir un fallo de multiple-choice (`MLFix`), y posteriormente fusionado. Sobre ese modelo fusionado, mradermacher ha generado cuantizaciones GGUF con `imatrix` (etiqueta `imatrix`, `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`). El repositorio incluye un fichero `imatrix` de 0,5 GB para que otros puedan reproducir las cuantizaciones, y una nota que indica que es un modelo de vision y que los ficheros `mmproj` (si existen) estarian en el repositorio estatico `mradermacher/Qwen4-35B-A3B-ZhStyle-MLFix-Merged-GGUF`.

No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el repositorio).
- Capacidades de vision: la model card indica explicitamente "This is a vision model - mmproj files (if any) will be in the static repository", por lo que el modelo base es multimodal, aunque los ficheros de proyeccion no estan en este repositorio.
- Estilo en chino ("ZhStyle") y correccion de un fallo de multiple-choice ("MLFix"), segun el nombre y las etiquetas del modelo base.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: la model card declara unicamente `en`; no se detallan otros idiomas.
- Modo de razonamiento (thinking): no disponible en la informacion.

## Casos de uso

- **Ejecucion local en GPU de consumo**: las variantes i1-Q4_K_M (36,7 GB) e i1-Q4_K_S (35,3 GB) permiten ejecutar un modelo de 35B parametros totales en GPUs con 48 GB de VRAM (A6000, L40S, RTX A6000) o en configuraciones multi-GPU de consumo; las variantes IQ3 (26-31 GB) y Q2 (25-26 GB) amplian el rango a GPUs de 24-32 GB.
- **Servidores modestos con cuantizacion agresiva**: las variantes i1-IQ2_XXS (22,2 GB) e i1-IQ2_XS (23,2 GB) caben en una RTX 4090 de 24 GB, permitiendo servir un modelo de 35B en un unico acelerador con calidad reducida.
- **Generacion de codigo y asistencia tecnica**: el modelo base es un Qwen4, familia habitualmente orientada a tareas de codigo y razonamiento; no obstante, la informacion disponible no documenta benchmarks que confirmen el rendimiento en estas tareas.
- **Procesamiento de imagenes y documentos**: dado que la model card lo identifica como modelo de vision, puede emplearse para tareas multimodales siempre que se descarguen los ficheros `mmproj` del repositorio estatico y se use un runtime compatible con vision en GGUF (por ejemplo, llama.cpp con soporte multimodal).
- **Conversacion multi-turno en aplicaciones de chat**: la etiqueta `conversational` y el ajuste "ZhStyle" lo orientan a asistentes conversacionales, especialmente en chino; la longitud de contexto no esta documentada, por lo que no se puede garantizar el soporte de contextos largos.
- **Reproduccion y generacion de cuantizaciones propias**: el fichero `imatrix` incluido (0,5 GB) permite a equipos de investigacion generar sus propias cuantizaciones GGUF con calibracion imatrix, ajustando el compromiso entre tamano y calidad.
- **Despliegue en entornos con restricciones de memoria**: las variantes IQ1_S (20,1 GB) e IQ1_M (20,9 GB) estan etiquetadas por el autor como "for the desperate" y "mostly desperate", utiles solo cuando la memoria es el factor limitante absoluto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: depende de la cuantizacion. Rangos aproximados segun el tamano de fichero publicado:
  - i1-IQ1_S / IQ1_M: ~20-21 GB de pesos.
  - i1-IQ2_XXS / IQ2_XS / IQ2_S / IQ2_M: ~22-24,5 GB.
  - i1-Q2_K_S / Q2_K: ~25-26 GB.
  - i1-IQ3_XXS / IQ3_XS / IQ3_S / IQ3_M: ~26,5-28,5 GB.
  - i1-Q3_K_S / Q3_K_M / Q3_K_L: ~28-31 GB.
  - i1-IQ4_XS / Q4_0 / Q4_K_S / Q4_1 / Q4_K_M: ~31,5-37 GB.
  - i1-Q5_K_S / Q5_K_M: ~41-42 GB.
  - A estos valores hay que anadir el overhead de contexto KV y el runtime (tipicamente 2-6 GB adicionales segun longitud de contexto y backend).
- **GPU recomendadas**: para i1-Q4_K_M se recomienda una GPU de 48 GB (A6000, L40S, RTX A6000) o dos GPUs de 24 GB; para IQ3 y Q2, una RTX 4090 de 24 GB puede ser suficiente con contexto corto; para IQ1, GPUs de 24 GB con margen.
- **Cabe en consumer GPU**: si, en el rango IQ1-IQ3 en GPUs de 24 GB (RTX 3090, RTX 4090); las variantes Q4 y Q5 requieren 32-48 GB o configuraciones multi-GPU.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF; el repositorio esta etiquetado como `endpoints_compatible`. Para vision, es necesario usar el repositorio estatico con los ficheros `mmproj`.
- **Latencia y throughput estimados**: no disponible en la informacion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a aspectos estructurales verificables:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/Qwen4-35B-A3B-ZhStyle-MLFix-Merged-i1-GGUF | 35B totales / 3B activos (segun nombre) | no disponible | apache-2.0 | GGUF (cuantizado) | Cuantizaciones imatrix de un derivado LoRA fusionado de huihui-ai |
| huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged | 35B totales / 3B activos (segun nombre) | no disponible | apache-2.0 | transformers (pesos originales) | Modelo base del que derivan estas cuantizaciones |
| mradermacher/Qwen4-35B-A3B-ZhStyle-MLFix-Merged-GGUF | 35B totales / 3B activos (segun nombre) | no disponible | apache-2.0 | GGUF (cuantizaciones estaticas) | Repositorio hermano con cuantizaciones estaticas y ficheros mmproj |

No se dispone de informacion sobre modelos alternativos de la misma categoria (mismo tamano o misma tarea) para ampliar la comparativa.

## Limitaciones y advertencias

- **Sesgos conocidos**: no disponibles en la informacion proporcionada.
- **Riesgo de alucinacion**: no se documenta; al tratarse de un modelo conversacional de gran tamano, el riesgo existe pero no hay evaluaciones publicadas en la informacion disponible.
- **Limitaciones de contexto o idioma**: la model card declara unicamente `en` como idioma, aunque el nombre del modelo sugiere un ajuste para estilo en chino ("ZhStyle"). La longitud de contexto no esta documentada.
- **Restricciones de licencia**: licencia apache-2.0, que permite uso comercial con atribucion y sin restricciones copyleft significativas; no obstante, conviene verificar la licencia del modelo base original de Qwen y de los pesos de huihui-ai antes de uso comercial.
- **Caveats para produccion**:
  - Las variantes IQ1 e IQ2 estan etiquetadas por el autor como de calidad muy baja ("for the desperate", "mostly desperate", "very low quality"); no son recomendables para produccion.
  - La cuantizacion Q4_0 esta etiquetada como "fast, low quality"; Q4_K_M esta etiquetada como "fast, recommended".
  - El repositorio no incluye los ficheros `mmproj` necesarios para vision; hay que descargarlos del repositorio estatico `mradermacher/Qwen4-35B-A3B-ZhStyle-MLFix-Merged-GGUF`.
  - El modelo base es un derivado LoRA fusionado de un ajuste de huihui-ai sobre Qwen4; no se documentan evaluaciones de calidad del ajuste "ZhStyle" ni del "MLFix".
  - El recuento de parametros del repositorio no esta verificado; no se deben inferir tamanos de pesos ni requisitos de VRAM a partir de el.
  - El repositorio ocupa 687,6 GB en total; descargar todas las variantes es impractical y conviene seleccionar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-ZhStyle-MLFix-Merged-i1-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-ZhStyle-MLFix-Merged
- Repositorio hermano con cuantizaciones estaticas y ficheros mmproj: https://huggingface.co/mradermacher/Qwen4-35B-A3B-ZhStyle-MLFix-Merged-GGUF
- Pagina de resumen del modelo (enlace de la model card): https://hf.tst.eu/model#Qwen4-35B-A3B-ZhStyle-MLFix-Merged-i1-GGUF
- README de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
