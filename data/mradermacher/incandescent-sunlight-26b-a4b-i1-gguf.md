# mradermacher/Incandescent-Sunlight-26B-A4B-i1-GGUF

## Resumen

Incandescent-Sunlight-26B-A4B-i1-GGUF es la version cuantizada en formato GGUF del modelo Incandescent-Sunlight-26B-A4B, publicada por el usuario mradermacher. El modelo original es un merge de tipo MoE (Mezcla de Expertos) con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones de parametros activos, segun se deduce de la nomenclatura "26B-A4B". El autor original del modelo base es Sorihon.

Se trata de una cuantizacion con imatrix (importance matrix) que genera archivos GGUF en una amplia variedad de niveles de compresion, desde IQ1_S (8,6 GB) hasta Q6_K (23,3 GB), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta servidores. La model card indica que el modelo base es un modelo de vision, por lo que los archivos mmproj necesarios para el procesamiento multimodal se encuentran en el repositorio de cuantizaciones estaticas del mismo autor.

La relevancia de esta ficha radica en que permite evaluar rapidamente un modelo MoE de ~26B con solo ~4B de parametros activos, lo que ofrece un equilibrio interesante entre calidad y eficiencia computacional para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos), segun nomenclatura 26B-A4B; detalles especificos no disponibles |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (deducido de la nomenclatura A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | Ingles (segun la model card: "en") |
| Licencia | no disponible |
| Formato de pesos | GGUF (imatrix cuantizado) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. La nomenclatura "26B-A4B" indica un modelo de tipo Mezcla de Expertos (MoE) con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones de parametros activos por token, lo que reduce el coste computacional durante la inferencia. El modelo base fue creado mediante mergekit, una herramienta de fusion de modelos, y el resultado es un modelo de tipo conversacional orientado a vision (la model card indica explicitamente "This is a vision model").

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion utiliza una importance matrix (imatrix) generada especificamente para este modelo, lo que mejora la calidad de las cuantizaciones de baja precision respecto a las cuantizaciones estaticas. El autor proporciona ademas cuantizaciones estaticas en un repositorio separado.

## Capacidades

- Generacion de texto conversacional (el tag "conversational" esta presente en los metadatos).
- Procesamiento de vision: la model card indica que es un modelo de vision; los archivos mmproj necesarios estan en el repositorio de cuantizaciones estaticas.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: no disponible.

## Casos de uso

- **Asistente conversacional local en ingles**: el modelo puede gestionar conversaciones multi-turno en ingles gracias a su naturaleza conversacional y su arquitectura MoE, que reduce el coste computacional al activar solo ~4B de parametros por token, permitiendo su ejecucion en GPUs de consumo con cuantizaciones Q4_K_M (17,3 GB).
- **Procesamiento de imagenes con descripcion textual**: al ser un modelo de vision, puede utilizarse para tareas de image captioning o analisis visual combinado con texto, siempre que se descarguen los archivos mmproj del repositorio de cuantizaciones estaticas.
- **Prototipado rapido de aplicaciones de IA generativa**: la disponibilidad de cuantizaciones desde IQ1_S (8,6 GB) hasta Q6_K (23,3 GB) permite adaptar el modelo a distintos presupuestos de memoria y calidad, facilitando experimentacion en entornos de desarrollo con recursos limitados.
- **Despliegue en entornos con GPU de gama media**: la cuantizacion Q4_K_S (16,0 GB) o Q4_K_M (17,3 GB) cabe en GPUs con 24 GB de VRAM (como la RTX 4090) y ofrece un equilibrio razonable entre calidad y velocidad, adecuado para aplicaciones de inferencia local.
- **Evaluacion de modelos MoE fusionados**: investigadores interesados en estudiar el comportamiento de modelos creados mediante mergekit pueden utilizar estas cuantizaciones para comparar el rendimiento del modelo fusionado frente a sus componentes originales.
- **Integracion en pipelines con llama.cpp u Ollama**: el formato GGUF es compatible con las principales herramientas de inferencia local, lo que permite integrar el modelo en aplicaciones existentes que ya utilizan estos runtimes sin necesidad de infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: depende de la cuantizacion. La cuantizacion Q4_K_M (17,3 GB) requiere aproximadamente 18-20 GB de VRAM incluyendo overhead; la Q6_K (23,3 GB) requiere aproximadamente 24-26 GB; las cuantizaciones IQ2 (9,6-10,8 GB) pueden ejecutarse en GPUs de 12 GB.
- **GPU recomendadas**: para cuantizaciones Q4_K_M o superiores, se recomienda una RTX 4090 (24 GB) o superior; para cuantizaciones de baja precision (IQ2-IQ3), una RTX 3060 (12 GB) o RTX 4070 (12 GB) puede ser suficiente. En entornos de servidor, A100 (40/80 GB) o H100 permiten ejecutar las cuantizaciones de mayor calidad con margen.
- **Cabe en GPU de consumo**: si, en cuantizaciones Q4_K_M o inferiores en GPUs de 24 GB (RTX 4090, RTX 3090). Las cuantizaciones IQ2/IQ3 caben en GPUs de 12 GB.
- **Opciones de despliegue**: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El repositorio incluye el archivo imatrix para generar cuantizaciones personalizadas.
- **Latencia y throughput estimados**: no disponible.

## Comparativa con modelos similares

No se dispone de informacion suficiente sobre el modelo base ni sobre alternativas comparables para establecer una comparativa rigurosa. La informacion disponible no incluye datos de rendimiento, contexto ni licencia que permitan una comparacion significativa con otros modelos MoE de tamano similar.

## Limitaciones y advertencias

- **Licencia no disponible**: la licencia del modelo no esta especificada en la informacion proporcionada, lo que impide confirmar si se permite uso comercial. Es imprescindible consultar la licencia del modelo base (Sorihon/Incandescent-Sunlight-26B-A4B) antes de cualquier uso en produccion.
- **Idioma**: el modelo esta etiquetado unicamente para ingles ("en"), por lo que su rendimiento en castellano u otros idiomas no esta garantizado.
- **Modelo de vision**: los archivos mmproj necesarios para el procesamiento multimodal no estan en este repositorio, sino en el repositorio de cuantizaciones estaticas; sin ellos, el modelo no puede procesar imagenes.
- **Riesgo de alucinacion**: no se dispone de datos especificos sobre el comportamiento del modelo en tareas de generacion, pero al ser un modelo fusionado mediante mergekit, existe riesgo de alucinacion y de comportamientos inconsistentes.
- **Cuantizaciones de baja precision**: las cuantizaciones IQ1 e IQ2 tienen calidad reducida (la model card las etiqueta como "for the desperate" y "mostly desperate"), por lo que no son recomendables para uso en produccion.
- **Contexto**: se desconoce la longitud de contexto soportada, lo que limita la planificacion de aplicaciones que requieran ventanas largas.
- **Fecha de creacion**: el modelo fue creado en diciembre de 2026 segun los metadatos, lo que puede indicar que se trata de un modelo reciente con poca validacion comunitaria (0 likes).

## Enlaces

- Repositorio Hugging Face (cuantizaciones imatrix): https://huggingface.co/mradermacher/Incandescent-Sunlight-26B-A4B-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Incandescent-Sunlight-26B-A4B-GGUF
- Modelo base: https://huggingface.co/Sorihon/Incandescent-Sunlight-26B-A4B
- Pagina de resumen del modelo: https://hf.tst.eu/model#Incandescent-Sunlight-26B-A4B-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
