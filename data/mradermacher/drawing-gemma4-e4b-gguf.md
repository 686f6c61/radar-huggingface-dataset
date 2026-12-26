# mradermacher/drawing-gemma4-e4b-GGUF

## Resumen

`mradermacher/drawing-gemma4-e4b-GGUF` es la version cuantizada en formato GGUF del modelo `sketchingsquad/drawing-gemma4-e4b`, publicada por mradermacher el 25 de diciembre de 2026. Se trata de una conversion estatica generada con la herramienta de cuantizacion de mradermacher (conversion de tipo `hf`, `quantize_version: 2`, `output_tensor_quantised: 1`), pensada para ejecutar el modelo base mediante llama.cpp y derivados.

El modelo base pertenece a la familia Gemma 4 en su variante «e4b», con 7.518.069.290 parametros segun los metadatos del Hub y capacidad multimodal, a juzgar por la inclusion de ficheros `mmproj` (proyeccion multimodal) junto a los pesos cuantizados. El repositorio ocupa 76,7 GB y ofrece 13 ficheros GGUF con niveles de cuantizacion desde Q2_K (4,5 GB) hasta f16 (15,1 GB).

Es relevante porque permite ejecutar un modelo multimodal de ~7,5 mil millones de parametros en hardware de consumo: la cuantizacion Q4_K_M (5,4 GB) es la opcion recomendada por el autor por equilibrio entre velocidad y calidad, y las variantes `mmproj` permiten mantener las capacidades de vision. No obstante, no se dispone de informacion sobre la licencia, la arquitectura detallada, el contexto ni los resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4, variante e4b; multimodal con proyeccion `mmproj`) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card de la cuantizacion no describe la arquitectura del modelo base. Los metadatos indican que el modelo pertenece a la familia Gemma 4, con 7.518.069.290 parametros y naturaleza multimodal: el repositorio incluye dos ficheros suplementarios de proyeccion multimodal (`mmproj-Q8_0`, 0,7 GB, y `mmproj-f16`, 1,1 GB), lo que implica soporte de entrada de imagenes. No se especifica si se trata de un transformer denso, un modelo de mezcla de expertos ni si usa atencion lineal o hibrida.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas (decodificacion especulativa, modo thinking, etc.). La unica informacion del procedimiento de cuantizacion indica que las cuantizaciones son estaticas, sin versiones con imatrix ni ponderadas: el autor senala que no tenia previstas cuantizaciones weighted/imatrix y que estas pueden solicitarse mediante una discusion de la comunidad.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` y el pipeline declarado.
- Capacidad multimodal (entrada de imagen) por la presencia de ficheros `mmproj`, aunque no se detalla que tareas de vision cubre.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que permite despliegue mediante servidores compatibles con la API de Hugging Face.
- Ejecucion local en llama.cpp y sus derivados gracias al formato GGUF.
- No hay informacion sobre tool calling, function calling, soporte de agentes, razonamiento multi-paso, capacidades matematicas o de codigo especiales, ni modo thinking.

## Casos de uso

- Procesamiento local de imagenes y texto en escritorio: combinando el GGUF Q4_K_M (5,4 GB) con el fichero `mmproj-Q8_0` (0,7 GB) se puede ejecutar un modelo multimodal en una GPU de consumo de 8-12 GB, util para prototipos de descripcion de imagenes o OCR asistido.
- Prototipado rapido en portatil con llama.cpp u Ollama: los niveles Q2_K a Q4_K_S (4,5-5,3 GB) caben en GPUs de 6-8 GB o incluso en CPU con RAM suficiente, lo que permite desarrollo sin servidores dedicados.
- Evaluacion de calidad frente a cuantizacion: el repositorio ofrece una escalera completa de 12 niveles (Q2_K hasta f16), adecuada para medir la degradacion de calidad con curvas de perplejidad antes de fijar un nivel para produccion.
- Integracion en aplicaciones conversacionales en ingles: el modelo esta etiquetado como `conversational` y `endpoints_compatible`, por lo que puede servirse detras de un endpoint compatible con la API de chat de forma directa.
- Investigacion sobre cuantizacion de modelos multimodales: al disponer de `mmproj` en Q8_0 y f16 por separado, es posible estudiar el impacto de la precision de la proyeccion multimodal sin recuantizar el backbone completo.
- Despliegue de bajo coste en entornos aislados: la ausencia de dependencia de servicios en la nube y el rango de tamanos (4,5-15,1 GB) permiten instalarlo en equipos sin conexion externa, siempre que se respete la licencia del modelo base, que no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos mas overhead de contexto), segun tipo de cuantizacion: Q2_K ~4,5 GB; Q3_K_S ~4,8 GB; Q3_K_M ~5,0 GB; Q3_K_L ~5,1 GB; IQ4_XS ~5,2 GB; Q4_K_S ~5,3 GB; Q4_K_M ~5,4 GB; Q5_K_S ~5,8 GB; Q5_K_M ~5,9 GB; Q6_K ~6,3 GB; Q8_0 ~8,1 GB; f16 ~15,1 GB. Sumar 0,7 GB (`mmproj-Q8_0`) o 1,1 GB (`mmproj-f16`) si se usa la componente multimodal.
- Cabe en GPU de consumo: si, en GPUs de 8 GB (Q4_K_M con mmproj Q8_0 va justo), 12 GB (cualquier cuantizacion hasta Q6_K con margen) y 16 GB (Q8_0 completo); f16 requiere 24 GB o mas (RTX 3090/4090, A100, H100).
- GPU recomendadas: RTX 4090/3090 para Q8_0 y f16; RTX 4070/3060 12 GB para Q4_K_M-Q6_K; A100/H100 solo como opcion de mayor rendimiento o despliegue multiusuario.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; los ficheros `mmproj` son el suplemento necesario para la ruta multimodal. El repositorio esta marcado como `endpoints_compatible`.
- Latencia y throughput: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de metadatos verificados de la familia Gemma 4 en la informacion proporcionada, por lo que no es posible establecer una comparativa numerica. Como referencia estructural del mismo repositorio:

| Variante | Tipo | Tamano (GB) | Uso recomendado segun el autor |
|---|---|---|---|
| Q2_K | GGUF | 4,5 | maximo ahorro de memoria, menor calidad |
| IQ4_XS | GGUF | 5,2 | alternativa IQ de bajo tamano |
| Q4_K_S / Q4_K_M | GGUF | 5,3 / 5,4 | rapidas, recomendadas |
| Q6_K | GGUF | 6,3 | muy buena calidad |
| Q8_0 | GGUF | 8,1 | rapida, mejor calidad |
| f16 | GGUF | 15,1 | 16 bpw, sobredimensionada |
| mmproj-Q8_0 / mmproj-f16 | suplemento multimodal | 0,7 / 1,1 | ruta de vision |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Es imprescindible revisar la licencia del modelo base `sketchingsquad/drawing-gemma4-e4b` antes de cualquier despliegue en produccion.
- El modelo base es un derivado de terceros (`sketchingsquad/drawing-gemma4-e4b`) y no de un repositorio oficial de Google; no hay garantia de que su entrenamiento, datos o comportamiento esten alineados con los modelos Gemma publicados.
- Solo ingles declarado (`language: en`): no hay soporte multilingue documentado, incluido el castellano.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema minimo, sin validacion comunitaria ni informes de calidad.
- Las cuantizaciones son estaticas, sin imatrix: el propio autor advierte que las versiones ponderadas no estan disponibles y que los niveles mas bajos (Q2_K, Q3_K_M) tienen calidad reducida.
- Riesgo de alucinacion no evaluado: no hay benchmarks ni evaluaciones de seguridad publicadas.
- El tamano del repositorio (76,7 GB) obliga a descargar un unico fichero concreto, no el repo completo, en entornos con ancho de banda limitado.
- La ventana de contexto no esta documentada, lo que impide planificar flujos de contexto largo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/drawing-gemma4-e4b-GGUF
- Modelo base: https://huggingface.co/sketchingsquad/drawing-gemma4-e4b
- Lista de descargas y vista general del autor: https://hf.tst.eu/model#drawing-gemma4-e4b-GGUF
- Guia de uso de GGUF (README de TheBloke citado por el autor): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Web del patrocinador: https://www.nethype.de/
