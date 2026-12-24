# mradermacher/YUBA-XV-GGUF

## Resumen

YUBA-XV-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo CompiwerAI/Mtrini-SVL-2.1-Pro, generada por el usuario mradermacher (con el soporte de infraestructura de nethype GmbH). El modelo base es un transformer conversacional de aproximadamente 8.953 millones de parametros (unos 8,95 B) orientado a razonamiento y vision, con soporte declarado para ingles, arabe, frances y darija marroqui (codigo de idioma `ary`).

El paquete ofrece once variantes GGUF con tamanos que van desde 4,0 GB (Q2_K) hasta 18,0 GB (f16), lo que permite desplegar el modelo en GPUs de consumo con cuantizaciones Q4 o Q5 y en entornos de servidor con Q6, Q8 o f16. La licencia es Apache 2.0, lo que facilita su uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que el repositorio actua como puente entre el modelo original (publicado en transformers/safetensors) y los motores de inferencia basados en llama.cpp, Ollama o LM Studio, que consumen GGUF. La model card no aporta detalles sobre arquitectura interna, longitud de contexto, datos de entrenamiento ni benchmarks, por lo que gran parte de las especificaciones figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer conversacional (detalle interno no disponible) |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 |
| Idiomas soportados | Ingles (en), arabe (ar), frances (fr) y darija marroqui (ary) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en formato transformers) |

Tamanos de los ficheros GGUF publicados:

| Cuantizacion | Tamano (GB) | Nota de la model card |
|---|---|---|
| Q2_K | 4,0 | - |
| Q3_K_S | 4,4 | - |
| Q3_K_M | 4,8 | calidad inferior |
| Q3_K_L | 5,1 | - |
| IQ4_XS | 5,4 | - |
| Q4_K_S | 5,5 | rapido, recomendado |
| Q4_K_M | 5,8 | rapido, recomendado |
| Q5_K_S | 6,4 | - |
| Q5_K_M | 6,6 | - |
| Q6_K | 7,5 | muy buena calidad |
| Q8_0 | 9,6 | rapido, mejor calidad |
| f16 | 18,0 | 16 bpw, innecesariamente grande |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base CompiwerAI/Mtrini-SVL-2.1-Pro. Los metadatos del Hub indican que se trata de un modelo de tipo transformer, con aproximadamente 8,95 B de parametros totales y pipeline conversacional. Las etiquetas del repositorio (`reasoning`, `vision`, `darija`, `mtrini`, `compiwer-ai`) sugieren que el modelo base combina capacidades de razonamiento con vision, pero no se especifica si la vision se implementa mediante un adaptador multimodal, un proyector de imagenes o una torre de vision dedicada.

Tampoco consta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o similares. En cuanto a la cuantizacion, la model card indica que se usaron cuantizaciones estaticas (`convert_type: hf`, `quantize_version: 2`) y que no habia cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion; el autor deja abierta la posibilidad de generarlas si se solicitan en la seccion de discusion de la comunidad. No se menciona si el fichero `mmproj` (proyector multimodal) se ha omitido u omitido (`skip_mmproj` vacio en la model card).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento explicito, segun las etiquetas `reasoning` del repositorio (la model card no detalla si emplea modo de pensamiento ni etiquetas think).
- Capacidades de vision inferidas de la etiqueta `vision` y del sufijo "SVL" del modelo base; no se detalla si estan operativas en los ficheros GGUF publicados.
- Soporte multilingue: ingles, arabe, frances y darija marroqui, este ultimo un idioma dialectal arabe de especial interes para aplicaciones en el norte de Africa.
- Compatibilidad con endpoints y formatos conversacionales (etiqueta `conversational` y `endpoints_compatible`).
- No se documenta explicitamente soporte de tool calling, function calling, uso de agentes o matematica avanzada.

## Casos de uso

- Atencion al cliente en darija y arabe: el modelo esta entrenado o ajustado para darija marroqui, lo que permite desplegar asistentes conversacionales para usuarios de Marruecos o comunidades arabeparlantes que no dominan el arabe estandar ni el frances.
- Asistencia bilingue frances-arabe en contextos administrativos: util para clasificar consultas, resumir documentos o generar respuestas en cualquiera de los dos idiomas segun el interlocutor.
- Procesamiento documental con vision (si el proyector multimodal se distribuye junto con los pesos GGUF): extraccion de datos de facturas o formularios en arabe o frances, con verificacion posterior por un agente.
- Integracion en pipelines de generacion de codigo o chat sobre documentacion: con 8,95 B de parametros, el modelo puede ejecutarse localmente en una estacion de trabajo con GPU de 12-16 GB usando Q4_K_M (5,8 GB) para tareas de chat y generacion conversacional.
- Despliegue en edge o portatil con Q2_K (4,0 GB): escenarios de baja latencia y sin conexion para demos de razonamiento y conversacion en ingles o arabe, aceptando la perdida de calidad asociada a la cuantizacion Q2.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye once variantes, lo que permite medir el impacto de la cuantizacion sobre perplejidad y calidad en tareas de razonamiento, usando Q8_0 o f16 como referencia y comparando con Q4_K_M o IQ4_XS.
- Aplicaciones de investigacion en dialectologia arabe: el soporte de darija lo hace util como modelo de referencia para estudios comparativos entre MSA, darija y frances.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, considerando pesos + overhead de contexto):
  - Q2_K (4,0 GB): ~4,5-5,5 GB de VRAM con contexto corto.
  - Q3_K_M (4,8 GB): ~5,5-6,5 GB.
  - IQ4_XS (5,4 GB) / Q4_K_S (5,5 GB) / Q4_K_M (5,8 GB): ~6-8 GB de VRAM.
  - Q5_K_M (6,6 GB): ~7,5-9 GB.
  - Q6_K (7,5 GB): ~8,5-10 GB.
  - Q8_0 (9,6 GB): ~10-12 GB.
  - f16 (18,0 GB): ~18-20 GB.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4070/4080/4090 funcionan sin problemas con Q4 y Q5; A10G/L4 (24 GB) para produccion; A100 80 GB o H100 para f16 y contexto largo.
- Cabe en GPU de consumo: si, en cuantizaciones Q4 y Q5 en tarjetas de 8-16 GB; Q2/Q3 caben en tarjetas de 6-8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, Jan; para el modelo base en transformers, vLLM o TGI si el autor publica los pesos safetensors correspondientes.
- Latencia y throughput: no disponibles; dependen de la GPU, la cuantizacion y la longitud de contexto. La model card marca Q4_K_S y Q4_K_M como "rapidos, recomendados".

## Comparativa con modelos similares

No se han proporcionado datos comparativos especificos (benchmarks, contexto, licencia de alternativas) en la informacion disponible. Como referencia general, el modelo compite en la categoria de transformers conversacionales de aproximadamente 8-9 B de parametros con soporte multilingue y de razonamiento, pero no se dispone de cifras verificables para tabular una comparativa concreta.

| Modelo | Parametros | Contexto | Licencia | Datos en la fuente |
|---|---|---|---|---|
| YUBA-XV-GGUF (Mtrini-SVL-2.1-Pro cuantizado) | ~8,95 B | No disponible | Apache 2.0 | Si (esta ficha) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo ajustado para darija y con soporte multilingue arabe, es probable que presente sesgos de dominio no evaluados.
- Riesgo de alucinacion: como cualquier transformer conversacional de 9 B sin informacion de alineacion, no se puede descartar la generacion de contenido erroneo, especialmente en tareas de razonamiento de varios pasos.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar aplicaciones con contexto largo sin medirla empíricamente.
- Vision: aunque el repositorio etiqueta el modelo como `vision`, no consta que los ficheros GGUF incluyan el proyector multimodal (`skip_mmproj` vacio en la model card); verificar antes de asumir capacidades de imagen.
- Idiomas: el soporte de darija puede ser limitado frente al arabe estandar, y no hay evaluacion cuantitativa de calidad por idioma.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base CompiwerAI/Mtrini-SVL-2.1-Pro por si el autor original impone condiciones adicionales en su model card no recogidas aqui.
- Produccion: los cuants estaticos pueden comportarse peor en tareas de razonamiento que los cuants imatrix; la model card indica que no habia versiones ponderadas/imatrix disponibles, por lo que conviene evaluar Q4_K_M frente a IQ4_XS antes de elegir.
- Creado y actualizado en noviembre-diciembre de 2026; el repositorio puede actualizarse con nuevos cuants (por ejemplo, imatrix) que conviene revisar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/YUBA-XV-GGUF
- Modelo base (CompiwerAI/Mtrini-SVL-2.1-Pro): https://huggingface.co/CompiwerAI/Mtrini-SVL-2.1-Pro
- Indice de descargas: https://hf.tst.eu/model#YUBA-XV-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Pagina de solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de perplejidad vs cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH (patrocinador del autor): https://www.nethype.de/
