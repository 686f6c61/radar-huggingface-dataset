# mradermacher/EXALT-Baseline-GGUF

## Resumen

EXALT-Baseline-GGUF es la version cuantizada en formato GGUF del modelo EXALT-Baseline, desarrollado por el usuario pranaydeeps y cuantizado por mradermacher. Se trata de un modelo de transformers con 278.046.726 parametros (aproximadamente 278 millones), orientado a tareas de extraccion de caracteristicas (feature-extraction) y con soporte unicamente para ingles. La licencia es MIT, lo que permite uso comercial sin restricciones significativas.

El modelo base fue publicado en diciembre de 2024 y esta version cuantizada ofrece 12 variantes de cuantizacion que van desde Q2_K (0,3 GB) hasta f16 (0,7 GB), lo que facilita su despliegue en hardware muy modesto. Con 278 millones de parametros, es un modelo de pequeno tamano pensado para tareas de representacion y extraccion de embeddings mas que para generacion de texto compleja. Su relevancia actual radica en que permite ejecutar inferencia en CPU o GPUs de gama baja con un consumo de memoria minimo.

La informacion disponible sobre el modelo base es limitada: no se detallan la arquitectura interna, los datos de entrenamiento ni los benchmarks. Esta ficha recoge toda la informacion verificable disponible y marca explicitamente como "no disponible" aquellos datos que no se han publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles especificos no disponibles) |
| Parametros totales | 278.046.726 (~278 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado); pesos originales en formato transformers/safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base pranaydeeps/EXALT-Baseline. Los metadatos del Hub indican que se trata de un modelo de tipo transformer con 278.046.726 parametros y que su pipeline declarado es feature-extraction, lo que sugiere que esta disenado para generar representaciones vectoriales (embeddings) a partir de texto en lugar de para generacion autoregresiva de texto.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. Tampoco se documentan innovaciones tecnicas especificas como atencion lineal, decodificacion especulativa o arquitecturas hibridas. La cuantizacion GGUF fue realizada por mradermacher con quantize_version 2 y output_tensor_quantised 1, y no se ofrecen cuantizaciones con imatrix (weighted/imatrix quants) en el momento de la publicacion.

## Capacidades

- Extraccion de caracteristicas y generacion de embeddings de texto en ingles.
- Procesamiento de texto en ingles como unico idioma soportado.
- Inferencia en formato GGUF compatible con llama.cpp y derivados.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking mode), vision ni audio.
- No se documenta capacidad multilingue mas alla del ingles.

## Casos de uso

- Generacion de embeddings para busqueda semantica: el modelo puede producir representaciones vectoriales de documentos y consultas en ingles para alimentar indices vectoriales en sistemas de recuperacion de informacion (RAG), aprovechando su reducido tamano para despliegue en CPU.
- Clasificacion de texto por similitud: al ser un modelo de feature-extraction, permite calcular similitud coseno entre textos para tareas de deduplicacion, clustering o moderacion de contenido en ingles.
- Sistemas de recomendacion basados en contenido: los embeddings generados pueden usarse para medir afinidad entre articulos, productos o publicaciones en ingles y construir motores de recomendacion ligeros.
- Procesamiento en el borde (edge computing): con cuantizaciones de 0,3 GB (Q4_K_S, Q4_K_M), el modelo cabe en dispositivos con poca memoria y puede ejecutarse en Raspberry Pi o portatiles sin GPU dedicada para tareas de extraccion de caracteristicas.
- Filtrado y enrutamiento de consultas: en pipelines de atencion al cliente, el modelo puede vectorizar las consultas entrantes para clasificarlas y enrutarlas al departamento o respuesta adecuada.
- Prototipado rapido de pipelines de NLP: al ser un modelo pequeno con licencia MIT y multiples cuantizaciones, es adecuado para experimentar con embeddings en entornos de desarrollo con recursos limitados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,3 GB (Q2_K, Q3_K_S, IQ4_XS) y 0,7 GB (f16), segun la cuantizacion elegida.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo cabe holgadamente en GTX 1050, RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer, e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los pesos originales en transformers pueden cargarse con la libreria transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo (278 M de parametros) se espera una latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo que permitan una comparativa rigurosa con alternativas. Como referencia estructural, se comparan caracteristicas objetivas con modelos de tamano similar orientados a embeddings:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| EXALT-Baseline-GGUF | ~278 M | no disponible | MIT | Si |
| all-MiniLM-L6-v2 | ~22 M | 256 tokens | Apache 2.0 | No oficial |
| bge-small-en-v1.5 | ~33 M | 512 tokens | MIT | No oficial |
| e5-small-v2 | ~33 M | 512 tokens | MIT | No oficial |

La comparativa de rendimiento (calidad de embeddings en MTEB u otros benchmarks) no esta disponible para EXALT-Baseline, por lo que no es posible determinar si supera o iguala a estas alternativas.

## Limitaciones y advertencias

- Solo soporta ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- No se han publicado benchmarks, por lo que la calidad de los embeddings es desconocida y debe evaluarse empiricamente antes de usarla en produccion.
- No se documenta la longitud de contexto soportada, lo que impide conocer el limite maximo de texto procesable por secuencia.
- Riesgo de alucinacion: al ser un modelo de feature-extraction, no genera texto libre, pero si se usa fuera de su proposito declarado (generacion) el riesgo de salidas incoherentes es alto.
- Sesgos conocidos: no disponibles; al no documentarse el dataset de entrenamiento, no es posible evaluar sesgos de genero, raza u otros.
- Restricciones de licencia: la licencia MIT permite uso comercial sin restricciones, pero el modelo base debe verificarse por si tuviera condiciones adicionales no reflejadas en la model card.
- El modelo tiene muy pocas descargas (74) y ningun "like", lo que indica una adopcion minima y ausencia de validacion por parte de la comunidad.
- No se ofrecen cuantizaciones con imatrix, lo que puede reducir la calidad respecto a cuantizaciones ponderadas de otros modelos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/EXALT-Baseline-GGUF
- Modelo base: https://huggingface.co/pranaydeeps/EXALT-Baseline
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#EXALT-Baseline-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
