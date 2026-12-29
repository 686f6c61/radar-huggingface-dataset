# mradermacher/Sundance-26B-A4B-it-qat-DPO-i1-GGUF

## Resumen

Sundance-26B-A4B-it-qat-DPO-i1-GGUF es una coleccion de cuantizaciones GGUF (generadas con imatrix y el metodo i1) del modelo base alphawolfdev/Sundance-26B-A4B-it-qat-DPO, publicada por mradermacher. El modelo original tiene 25.233.142.046 parametros (aproximadamente 25,23 mil millones) y esta orientado a escritura creativa, roleplay y narrativa ambientada en la frontera estadounidense del siglo XIX. El sufijo A4B sugiere una arquitectura Mixture of Experts con aproximadamente 4 mil millones de parametros activos, aunque la model card no detalla la arquitectura.

El repositorio ofrece un rango amplio de cuantizaciones, desde IQ1_S (8,4 GB) hasta Q4_K_M (16,9 GB), lo que permite ejecutar el modelo en GPUs de consumo con 12-24 GB de VRAM. El modelo es bilingue ingles-espanol segun los metadatos y fue entrenado con datasets propios del autor (The-Irish-Penny-Journal, Sundance-26B-DPO-SFW y Timberline-Bilingual-Western-Frontier-Narrative-Dataset), incluyendo una fase de DPO y cuantizacion consciente de cuantizacion (QAT). Es relevante para desarrolladores que necesitan un modelo narrativo especializado y desplegable en local con llama.cpp u Ollama.

La model card advierte de contenido no apto para todas las audiencias (NSFW) y senala que el modelo es de vision, con archivos mmproj disponibles en el repositorio estatico. El repositorio suma 10.203 descargas y 3 likes desde su creacion el 19 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (el sufijo A4B sugiere Mixture of Experts con ~4B activos; etiqueta gemma4 en los tags) |
| Parametros totales | 25.233.142.046 (~25,23 B) |
| Parametros activos | No disponible (aproximadamente 4 B segun el sufijo A4B, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M (mas archivo imatrix) |
| Idiomas soportados | Ingles y espanol (segun metadatos de la model card) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna. Los metadatos indican 25.233.142.046 parametros totales y la nomenclatura A4B, coherente con un diseno Mixture of Experts de aproximadamente 4 mil millones de parametros activos. La etiqueta gemma4 sugiere que el modelo base deriva de la familia Gemma 4, aunque no se confirma explicitamente. El modelo original es un modelo de vision segun la propia model card de mradermacher, que remite al repositorio estatico para los archivos mmproj.

El entrenamiento del modelo base incluye una fase de DPO (Direct Preference Optimization), segun el sufijo DPO y el dataset Sundance-26B-DPO-SFW. Los datasets empleados son The-Irish-Penny-Journal, Sundance-26B-DPO-SFW y Timberline-Bilingual-Western-Frontier-Narrative-Dataset, todos ellos orientados a narrativa y escritura creativa. El sufijo qat indica cuantizacion consciente de cuantizacion durante el entrenamiento. No se dispone de datos sobre numero de tokens de entrenamiento, composicion exacta del dataset ni uso de RLHF.

## Capacidades

- Generacion de texto narrativo y escritura creativa con ambientacion de frontera del siglo XIX.
- Roleplay conversacional multi-turno, con etiqueta conversational en los metadatos.
- Capacidad multilingue limitada a ingles y espanol.
- Capacidad de vision (el modelo base es un modelo de vision, con archivos mmproj en el repositorio estatico).
- Contenido NSFW (etiqueta nsfw y not-for-all-audiences).
- Compatible con endpoints (tag endpoints_compatible).
- Conversacion generalista segun los tags, aunque el enfasis principal es narrativo.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Escritura creativa asistida: generacion de relatos y novelas ambientadas en el oeste estadounidense del siglo XIX, aprovechando el entrenamiento especifico en narrativa fronteriza de los datasets Timberline y The-Irish-Penny-Journal.
- Roleplay interactivo en local: despliegue en consumidor con cuantizaciones Q4_K_M (16,9 GB) para sesiones de roleplay con personajes historicos, dado el enfoque del modelo y la ventana de contexto conversacional.
- Generacion narrativa bilingue ingles-espanol: produccion de dialogos y descripciones en ambos idiomas, util para localizacion de contenido narrativo.
- Prototipado de agentes narrativos en investigacion: evaluacion de modelos cuantizados con QAT y DPO en tareas de generacion de ficcion y coherencia de personaje, al ser un punto de comparacion accesible en GGUF.
- Generacion de guiones y material para juegos de rol de mesa: creacion de trasfondos, dialogos y descripciones de escenarios con estetica western.
- Fine-tuning posterior sobre datos propios: uso de las cuantizaciones como referencia o del modelo base en transformers como punto de partida para ajuste con datasets narrativos especializados.
- Despliegue offline en estaciones de trabajo sin GPU de datacenter: las cuantizaciones IQ3/IQ4 permiten ejecucion en GPUs de consumo con 12-24 GB de VRAM mediante llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: IQ1_S ~8,4 GB; IQ2_M ~10,5 GB; IQ3_S ~12,3 GB; IQ4_XS ~14,0 GB; Q4_K_S ~15,6 GB; Q4_K_M ~16,9 GB (mas overhead de contexto KV cache).
- GPU recomendadas: para cuantizaciones Q4_K_M, GPU con 24 GB de VRAM (RTX 3090, RTX 4090, A5000) o superiores. Para cuantizaciones IQ2/IQ3, GPU de 12-16 GB (RTX 4070 Ti, RTX 4080).
- Cabe en GPU de consumo: si, en RTX 3090/4090 con Q4_K_M, y en GPUs de 12 GB con cuantizaciones IQ2/IQ3, con posible descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; para el modelo base en transformers, vLLM o TGI (sujeto a soporte de la arquitectura Gemma 4).
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~4B activos, se espera throughput superior al de un modelo denso de 25B, pero no hay cifras publicadas.
- Tamano total del repositorio: 241,2 GB (todas las cuantizaciones).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (narrativa western bilingue en GGUF).

## Limitaciones y advertencias

- Contenido NSFW: el modelo esta etiquetado como nsfw y not-for-all-audiences; no es adecuado para entornos infantiles o sin moderacion.
- Licencia no disponible: no se especifica la licencia del modelo base ni de las cuantizaciones, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible verificar la licencia del modelo original antes de produccion.
- Riesgo de alucinacion: al ser un modelo orientado a ficcion y roleplay, no debe usarse como fuente factual sin verificacion.
- Contexto e idiomas: la longitud de contexto no esta documentada y el soporte multilingue se limita a ingles y espanol.
- Cuantizaciones de muy baja precision (IQ1, IQ2) pueden degradar significativamente la calidad narrativa y la coherencia; se recomienda IQ3_S o superior para uso serio.
- Arquitectura no documentada en detalle: la model card no detalla atencion, capas, dimensiones ni parametros activos exactos, lo que dificulta predecir rendimiento.
- Vision: requiere archivos mmproj del repositorio estatico para usar la capacidad multimodal; no estan en este repositorio.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/mradermacher/Sundance-26B-A4B-it-qat-DPO-i1-GGUF
- Modelo base: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/Sundance-26B-A4B-it-qat-DPO-GGUF
- Pagina de descarga rapida de mradermacher: https://hf.tst.eu/model#Sundance-26B-A4B-it-qat-DPO-i1-GGUF
- FAQ de solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Datasets: https://huggingface.co/datasets/alphawolfdev/The-Irish-Penny-Journal, https://huggingface.co/datasets/alphawolfdev/Sundance-26B-DPO-SFW, https://huggingface.co/datasets/alphawolfdev/Timberline-Bilingual-Western-Frontier-Narrative-Dataset
