# mradermacher/Qwen3.5-9B-Uncensored-Safetensors-i1-GGUF

## Resumen

Qwen3.5-9B-Uncensored-Safetensors-i1-GGUF es una cuantizacion GGUF con pesos ponderados mediante imatrix del modelo nDimensional/Qwen3.5-9B-Uncensored-Safetensors, publicada por mradermacher. Se trata de una variante "uncensored" y "unfiltered" de la familia Qwen3.5, con aproximadamente 8.953 millones de parametros y soporte multimodal (vision), distribuida bajo licencia Apache 2.0.

El modelo esta pensado para inferencia local y despliegue en entornos con recursos limitados: el repositorio ofrece mas de treinta variantes de cuantizacion GGUF, desde i1-IQ1_S (2,8 GB) hasta i1-Q5_K_S (6,4 GB), lo que permite ejecutarlo en GPU de consumo. Su relevancia actual radica en combinar una ventana de contexto propia de la familia Qwen3.5 con un ajuste que elimina los filtros de rechazo del modelo original, algo demandado por desarrolladores que necesitan inferencia sin bloqueos en tareas creativas, de investigacion o de generacion de datos sinteticos.

El repositorio ocupa 110,2 GB en total y acumula 4.285 descargas y 4 likes en el momento de la consulta. Se publica el 31 de marzo de 2026 y se actualiza el 19 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (aproximadamente 8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF ponderados con imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S; el repositorio estatico incluye ademas Q5_K_M, Q6_K, IQ1_M, IQ4_XS y otros |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo imatrix.gguf de 0,1 GB para generar cuantizaciones propias); los pesos originales en safetensors estan en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su pertenencia a la familia Qwen3.5 y su caracter multimodal (etiqueta "multimodal" y aviso de que es un modelo de vision con archivos mmproj en el repositorio estatico). Los metadatos del Hub confirman 8.953.803.264 parametros en los pesos completos. No se especifican el numero de capas, la dimension del modelo, el mecanismo de atencion ni si emplea atencion lineal o hibrida.

Tampoco se documentan en la informacion proporcionada el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que se trata de una variante "uncensored" y "unfiltered" del modelo Qwen3.5-9B, lo que implica un ajuste posterior destinado a retirar los mecanismos de rechazo del modelo original, pero no se describe el procedimiento. Las etiquetas incluyen "ablation", lo que sugiere que el ajuste se realizo mediante ablacion de direcciones o componentes, aunque no se aportan detalles tecnicos.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con soporte multi-turno.
- Capacidad multimodal de vision: el modelo es un modelo de vision y los archivos mmproj se distribuyen en el repositorio estatico de cuantizaciones.
- Modo "uncensored": el ajuste elimina los filtros de rechazo, permitiendo respuestas sin bloqueos tematicos.
- Compatibilidad con vLLM y endpoints compatibles (etiquetas "vllm" y "endpoints_compatible").
- Compatibilidad con el ecosistema transformers y con llama.cpp mediante GGUF.
- No se documenta en la informacion disponible el soporte de tool calling, function calling, agentes o razonamiento multi-paso; tampoco se mencionan etiquetas think ni modos de razonamiento explicito.
- No se documenta soporte de audio.

## Casos de uso

- Inferencia local en GPU de consumo: con cuantizaciones de 5,5-5,7 GB (i1-Q4_K_S, i1-Q4_K_M) el modelo cabe en tarjetas de 8 GB de VRAM, lo que permite ejecutar un modelo de casi 9.000 millones de parametros en equipos de escritorio sin servidor dedicado.
- Investigacion sobre alineacion y censura: al ser una variante "uncensored" derivada de Qwen3.5-9B, resulta adecuada para estudios comparativos entre el modelo base y su version sin filtros, midiendo diferencias en tasas de rechazo y calidad de respuesta.
- Generacion de datos sinteticos sin bloqueos: en pipelines de entrenamiento que requieren respuestas sobre temas sensibles o creativos, el modelo evita rechazos que interrumpirian la generacion de corpus.
- Escritura creativa y ficcion: la ausencia de filtros permite generar narrativa con tematicas adultas o controvertidas que otros modelos rechazan, manteniendo el multilingue en y zh.
- Analisis de imagenes en local: gracias a su caracter multimodal y a los archivos mmproj del repositorio estatico, puede emplearse para descripcion de imagenes o extraccion de informacion visual sin depender de API externas.
- Despliegue en servidores con vLLM: la etiqueta "endpoints_compatible" y el soporte de vLLM permiten servir el modelo detras de una API compatible con OpenAI para aplicaciones conversacionales en ingles y chino.
- Evaluacion de cuantizaciones: el repositorio incluye el archivo imatrix.gguf y mas de treinta variantes, lo que lo convierte en un banco de pruebas para medir el impacto de distintas cuantizaciones IQ y K en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: aproximadamente 3 GB para i1-IQ2_XS (3,4 GB de archivo), 4,5 GB para i1-IQ3_M, 5,5 GB para i1-Q4_K_S, 5,7 GB para i1-Q4_K_M y 6,4 GB para i1-Q5_K_S, mas el margen para el contexto KV y, en su caso, los archivos mmproj de vision.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para cuantizaciones Q4; para cuantizaciones Q5 o superiores se recomienda 10-12 GB. En servidor, A100, H100 o L40S permiten servir el modelo con vLLM y mayor longitud de contexto.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070) con cuantizaciones Q4, y en 12-16 GB (RTX 4070, RTX 4080) con cuantizaciones Q5 o Q6.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF para las cuantizaciones; vLLM y endpoints compatibles con OpenAI para el modelo base en safetensors; transformers como libreria declarada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Uncensored-Safetensors-i1-GGUF (este) | 8,95 mil millones | no disponible | Apache 2.0 | GGUF (i1, imatrix) | Variante uncensored multimodal, multilingue en/zh |
| nDimensional/Qwen3.5-9B-Uncensored-Safetensors | 8,95 mil millones | no disponible | Apache 2.0 | safetensors | Modelo base del que derivan estas cuantizaciones |
| mradermacher/Qwen3.5-9B-Uncensored-Safetensors-GGUF | 8,95 mil millones | no disponible | Apache 2.0 | GGUF estatico | Mismas cuantizaciones sin ponderacion imatrix; incluye mmproj de vision |
| Qwen3.5-9B (modelo original de la familia) | aproximadamente 9 mil millones | no disponible | Apache 2.0 | safetensors, GGUF | Version con filtros de seguridad del modelo base |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" elimina los filtros de rechazo, por lo que el modelo puede generar contenido sensible, ofensivo o inapropiado; no es apto para productos orientados al publico general sin moderacion adicional.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fiabilidad ni benchmarks en la informacion disponible.
- Cobertura linguistica limitada a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Las cuantizaciones de muy baja precision (i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS) degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate" o "mostly desperate".
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3.5 y conviene verificar las condiciones del modelo original antes de distribuirlo en produccion.
- Los archivos mmproj para vision no estan en este repositorio, sino en el repositorio estatico; hay que descargarlos por separado para usar la capacidad multimodal.
- El repositorio ocupa 110,2 GB, por lo que conviene descargar unicamente la cuantizacion necesaria.
- No se documentan politicas de seguridad, evaluaciones de sesgo ni procedimientos de red teaming para esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen3.5-9B-Uncensored-Safetensors-i1-GGUF
- Modelo base: https://huggingface.co/nDimensional/Qwen3.5-9B-Uncensored-Safetensors
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Qwen3.5-9B-Uncensored-Safetensors-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Qwen3.5-9B-Uncensored-Safetensors-i1-GGUF
- Guia de uso de GGUF referenciada en la model card: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
