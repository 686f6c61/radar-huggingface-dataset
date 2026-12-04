# mradermacher/AmharicNewsNonCleaned-GGUF

## Resumen

AmharicNewsNonCleaned-GGUF es una version cuantizada en formato GGUF del modelo akiseid/AmharicNewsNonCleaned, publicada por mradermacher, un conocido creador de cuantizaciones para la comunidad de llama.cpp. Se trata de un modelo de tipo encoder con 278 millones de parametros (aproximadamente 0,28 mil millones), orientado a tareas de extraccion de caracteristicas (feature-extraction) y derivado de un entrenamiento supervisado (tag generated_from_trainer) sobre noticias en amharico.

El modelo base fue entrenado por akiseid y, pese a su nombre, la model card declara el idioma ingles como unico idioma soportado, lo que sugiere que la etiqueta linguistica puede no reflejar con precision el contenido real del corpus de entrenamiento. La relevancia de esta publicacion es fundamentalmente practica: ofrece el modelo original en multiples niveles de cuantizacion (desde Q2_K hasta f16) para facilitar su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

Con 278 millones de parametros, el modelo es muy ligero y cabe holgadamente en cualquier GPU de consumo e incluso en CPU. Su licencia MIT permite uso comercial sin restricciones significativas. No obstante, la informacion publicada es escasa: no se detallan arquitectura exacta, longitud de contexto ni datos de entrenamiento, por lo que muchas especificaciones deben considerarse no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo tipo transformer encoder, inferido de la tarea feature-extraction; no confirmado en la model card) |
| Parametros totales | 278.048.264 (segun safetensors del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (segun model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |
| Tamano del repo | 3,0 GB |
| Tarea declarada | feature-extraction |
| Modelo base | akiseid/AmharicNewsNonCleaned |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna del modelo. Los tags indican transformers y generated_from_trainer, lo que implica que el modelo base fue obtenido mediante un proceso de entrenamiento o fine-tuning supervisado con la libreria Transformers. La tarea declarada es feature-extraction, lo que apunta a un uso como extractor de representaciones (embeddings) mas que como modelo generativo, aunque esto no se confirma explicitamente en la model card.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras optimizaciones. El nombre del modelo base (AmharicNewsNonCleaned) sugiere un corpus de noticias en amharico sin limpieza previa, pero este dato no se detalla en la documentacion. Esta publicacion GGUF es una conversion estatica (convert_type: hf, sin vocabulario especificado) realizada por mradermacher; el autor indica que no hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.

## Capacidades

- Extraccion de caracteristicas (feature-extraction): el pipeline declarado sugiere generacion de embeddings o representaciones vectoriales a partir de texto.
- Procesamiento de texto en ingles segun la model card; el nombre del modelo apunta a contenido en amharico, pero no se confirma soporte multilingue.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, vision ni audio.
- No se documenta generacion de texto, codigo ni matematicas de forma explicita.

## Casos de uso

- Generacion de embeddings para busqueda semantica: si el modelo funciona como extractor de caracteristicas, podria emplearse para indexar y recuperar documentos por similitud vectorial en ingles.
- Clasificacion de texto por representaciones: usar los embeddings generados como entrada para un clasificador ligero en tareas de analisis de noticias.
- Prototipado en CPU: gracias a sus cuantizaciones de 0,3 GB, permite experimentar con extraccion de caracteristicas en equipos sin GPU.
- Despliegue en entornos edge: su tamano reducido (278 M de parametros) facilita su integracion en dispositivos con memoria limitada mediante llama.cpp.
- Investigacion sobre modelos ligeros: util como baseline de bajo coste en estudios comparativos de representaciones textuales.
- Pruebas de pipeline GGUF: sirve para validar flujos de trabajo con llama.cpp y herramientas compatibles antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 0,3 GB (Q2_K, Q3_K) y 0,7 GB (f16); en la practica cabe en cualquier GPU con 1 GB o mas.
- GPU recomendadas: cualquier GPU de consumo moderna (GTX 1060, RTX 3060, RTX 4090) e incluso CPU; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en todas las cuantizaciones disponibles.
- Opciones de despliegue: llama.cpp y herramientas basadas en GGUF (Ollama, LM Studio, entre otras); el modelo base en safetensors puede cargarse con Transformers.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera una latencia muy baja, pero no hay datos publicados.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La model card declara solo ingles como idioma, aunque el nombre del modelo alude a noticias en amharico; existe ambiguedad sobre el soporte real de idiomas.
- No se documenta la arquitectura ni la longitud de contexto, lo que dificulta evaluar su idoneidad para textos largos.
- Al ser un modelo de 278 M de parametros, su capacidad de representacion es limitada en comparacion con modelos mayores.
- Riesgo de alucinacion relevante si se usa como modelo generativo, ya que no se documenta entrenamiento para generacion.
- No hay cuantizaciones imatrix/ponderadas disponibles; solo cuantizaciones estaticas.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- No se han publicado benchmarks que permitan validar su calidad frente a alternativas.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/AmharicNewsNonCleaned-GGUF
- Modelo base: https://huggingface.co/akiseid/AmharicNewsNonCleaned
- Pagina de descargas del autor: https://hf.tst.eu/model#AmharicNewsNonCleaned-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Referencia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
