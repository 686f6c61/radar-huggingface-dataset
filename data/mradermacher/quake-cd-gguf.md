# mradermacher/QUAKE-CD-GGUF

## Resumen

QUAKE-CD es un modelo de vision-lenguaje especializado en deteccion de cambios (change detection) sobre imagenes de teledeteccion (remote sensing). El modelo original fue desarrollado por An-Xiao y esta construido sobre la arquitectura Qwen3-VL, con aproximadamente 8.190 millones de parametros. La version aqui descrita es una cuantizacion GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware mas modesto mediante llama.cpp y herramientas compatibles.

El modelo aborda un problema concreto: comparar pares de imagenes satelitales o aereas de la misma zona tomadas en momentos distintos y describir o localizar los cambios producidos (edificaciones nuevas, deforestacion, inundaciones, etc.). La innovacion principal es el uso de una representacion en quadtree para procesar imagenes de alta resolucion de forma eficiente, combinada con las capacidades de razonamiento visual de Qwen3-VL.

Esta ficha se centra en la version GGUF, que ofrece 13 variantes de cuantizacion desde Q2_K (3,4 GB) hasta f16 (16,5 GB), mas dos ficheros mmproj (Q8_0 y f16) para el codificador multimodal. La licencia Apache 2.0 facilita su uso comercial, y el modelo esta etiquetado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en Qwen3-VL con representacion quadtree para imagenes de alta resolucion |
| Parametros totales | 8.190.735.360 (8,19 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Datos adicionales de la cuantizacion:

| Fichero | Tipo | Tamano (GB) | Notas |
|---|---|---|---|
| QUAKE-CD.mmproj-Q8_0.gguf | mmproj Q8_0 | 0,9 | suplemento multimodal |
| QUAKE-CD.mmproj-f16.gguf | mmproj f16 | 1,3 | suplemento multimodal |
| QUAKE-CD.Q2_K.gguf | Q2_K | 3,4 | calidad baja |
| QUAKE-CD.Q3_K_S.gguf | Q3_K_S | 3,9 | |
| QUAKE-CD.Q3_K_M.gguf | Q3_K_M | 4,2 | calidad inferior |
| QUAKE-CD.Q3_K_L.gguf | Q3_K_L | 4,5 | |
| QUAKE-CD.IQ4_XS.gguf | IQ4_XS | 4,7 | |
| QUAKE-CD.Q4_K_S.gguf | Q4_K_S | 4,9 | rapido, recomendado |
| QUAKE-CD.Q4_K_M.gguf | Q4_K_M | 5,1 | rapido, recomendado |
| QUAKE-CD.Q5_K_S.gguf | Q5_K_S | 5,8 | |
| QUAKE-CD.Q5_K_M.gguf | Q5_K_M | 6,0 | |
| QUAKE-CD.Q6_K.gguf | Q6_K | 6,8 | muy buena calidad |
| QUAKE-CD.Q8_0.gguf | Q8_0 | 8,8 | rapido, mejor calidad |
| QUAKE-CD.f16.gguf | f16 | 16,5 | 16 bpw, excesivo |

## Arquitectura y entrenamiento

QUAKE-CD parte de Qwen3-VL, un transformer multimodal que combina un codificador visual con un modelo de lenguaje. Sobre esa base, el modelo incorpora una representacion en quadtree para gestionar pares de imagenes de teledeteccion de alta resolucion: la imagen se descompone recursivamente en cuadrantes, lo que permite centrar el computo en las regiones con cambios potenciales en lugar de procesar todos los pixeles por igual. Esta estrategia reduce el coste computacional asociado a imagenes de gran tamano, habituales en escenas satelitales.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica la estrategia exacta de fusion de las dos imagenes (pre y post) ni el mecanismo de atencion empleado para el quadtree. Toda esa informacion figura como no disponible en la documentacion accesible. La cuantizacion de mradermacher se ha realizado en formato GGUF estatico (quantize_version 2, output_tensor_quantised 1, convert_type hf), sin cuantizaciones ponderadas o imatrix en el momento de la publicacion.

## Capacidades

- Deteccion de cambios en pares de imagenes de teledeteccion: identifica y describe diferencias entre una imagen de referencia y una imagen posterior de la misma zona.
- Razonamiento visual sobre imagenes de alta resolucion gracias a la representacion en quadtree.
- Generacion de descripciones en lenguaje natural de los cambios detectados (formato conversacional).
- Procesamiento multimodal imagen-texto heredado de Qwen3-VL.
- Soporte de conversacion multi-turno (etiqueta conversational en Hugging Face).
- Capacidades de tool calling y function calling: no confirmadas en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: la model card solo declara ingles.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Monitorizacion de deforestacion: el modelo puede comparar imagenes satelitales de una misma region tomadas con meses de diferencia y describir que areas han perdido cobertura vegetal, aprovechando el procesamiento quadtree para escenas de alta resolucion.
- Deteccion de nuevas construcciones: util para ayuntamientos y organismos de planificacion urbana que necesitan identificar edificaciones no declaradas comparando ortofotos de distintas fechas.
- Evaluacion de danos por catastrofes: tras una inundacion o un incendio, el modelo compara imagenes pre y post evento y genera un informe textual de las zonas afectadas, agilizando la respuesta de emergencias.
- Seguimiento de cambios en infraestructura agricola: permite detectar nuevos invernaderos, balsas de riego o cambios de cultivo en explotaciones extensas a partir de imagenes aereas periodicas.
- Analisis de expansion urbana: comparar pares de imagenes de una ciudad en distintos anos para describir el crecimiento de la mancha urbana y las zonas de nuevo desarrollo.
- Verificacion de cumplimiento ambiental: organismos reguladores pueden usar el modelo para comprobar si una explotacion minera o industrial ha modificado su huella respecto a la imagen de referencia autorizada.
- Investigacion en teledeteccion: el formato GGUF permite desplegar el modelo en entornos con GPU de consumo para experimentacion academica, sin necesidad de infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de la cuantizacion no incluye metricas de evaluacion, y no se dispone de datos del modelo base en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): desde 3,4 GB con Q2_K hasta 16,5 GB con f16. A esa cifra hay que sumar el fichero mmproj (0,9 GB en Q8_0 o 1,3 GB en f16) y el espacio para el contexto KV cache.
- Configuracion recomendada en consumer: Q4_K_M (5,1 GB) mas mmproj Q8_0 (0,9 GB) permite ejecutar el modelo en GPUs de 8 GB o mas, como RTX 3060 Ti, RTX 4060 Ti o RTX 3070.
- Configuracion de alta calidad: Q8_0 (8,8 GB) mas mmproj f16 (1,3 GB) requiere alrededor de 10-12 GB de VRAM, adecuado para RTX 4070 Ti, RTX 4080 o RTX 4090.
- f16 (16,5 GB) mas mmproj f16 requiere mas de 18 GB, por lo que necesita RTX 4090 (24 GB), A100 o H100, o bien ejecucion parcial en CPU.
- Despliegue: llama.cpp y cualquier frontend compatible con GGUF (Ollama, LM Studio, koboldcpp). El pipeline declarado es transformers, por lo que tambien puede usarse el modelo base en safetensors con vLLM o TGI, aunque esta version concreta esta pensada para llama.cpp.
- Latencia y throughput: no disponibles. El procesamiento de imagenes de alta resolucion con quadtree puede incrementar el tiempo de prefill respecto a modelos visuales convencionales.

## Comparativa con modelos similares

La informacion disponible no permite una comparativa cuantitativa fiable. Se ofrece una comparacion estructural con alternativas plausibles de la misma categoria (vision-lenguaje para teledeteccion o modelos base subyacentes):

| Modelo | Parametros | Enfoque | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| QUAKE-CD (esta ficha) | 8,19 mil millones | VLM + quadtree para change detection | no disponible | Apache 2.0 | Si |
| Qwen3-VL (base) | segun variante | VLM generalista | no disponible | no disponible | no disponible |
| Modelos de change detection clasicos (p. ej. basados en CNN o Siamese) | habitualmente < 1 mil millones | Segmentacion binaria de cambios | no aplica | variable | no |

No se dispone de datos de rendimiento comparado con estos u otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card solo declara soporte de ingles; el rendimiento en castellano no esta verificado.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre datos de teledeteccion podria presentar sesgos geograficos (mejor cobertura de ciertas regiones) o temporales.
- Riesgo de alucinacion: como todo VLM, puede describir cambios inexistentes o pasar por alto cambios sutiles, especialmente en cuantizaciones bajas (Q2_K, Q3_K_S).
- La cuantizacion Q2_K y Q3_K_M estan marcadas por el propio autor como de calidad baja o inferior.
- No se especifica la longitud de contexto ni el tamano maximo de imagen soportado; conviene validar ambos antes de usarlo en produccion.
- No hay cuantizaciones imatrix o ponderadas disponibles, lo que puede penalizar la calidad frente a otros modelos con ese tipo de cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base An-Xiao/QUAKE-CD por si impone condiciones adicionales.
- El modelo esta especializado en change detection; su uso como VLM generalista puede dar resultados inferiores a modelos de proposito general.
- El repo ocupa 75,3 GB en total, por lo que la descarga completa no es practica; conviene descargar solo el quant y el mmproj necesarios.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/QUAKE-CD-GGUF
- Modelo base: https://huggingface.co/An-Xiao/QUAKE-CD
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#QUAKE-CD-GGUF
- FAQ y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
