# mradermacher/DarkLily-12B-GGUF

## Resumen

DarkLily-12B-GGUF es la distribucion en formato GGUF del modelo DarkLily-12B, un modelo de lenguaje de 12.247.782.400 parametros (~12,2 mil millones) creado por yamatazen mediante la tecnica de fusion de modelos (merge) con el algoritmo SLERP, usando la herramienta mergekit. Esta version concreta ha sido cuantizada y publicada por mradermacher bajo licencia Apache 2.0, ofreciendo 11 variantes de cuantizacion que van desde Q2_K (4,9 GB) hasta Q8_0 (13,1 GB).

El modelo esta orientado a conversacion (tag "conversational") y declara soporte para ingles y japones. Al tratarse de una fusion de modelos base, su interes principal radica en combinar capacidades de distintos modelos de ~12B en un unico checkpoint, y esta version GGUF facilita su despliegue en entornos locales con llama.cpp, Ollama o cualquier runtime compatible con GGUF, sin necesidad de GPU de gran memoria.

La relevancia actual de esta ficha es practica: permite a desarrolladores e investigadores evaluar rapidamente si DarkLily-12B encaja en sus necesidades de inferencia local, conociendo tamano, cuantizaciones disponibles, licencia permisiva (Apache 2.0) y limitaciones de documentacion del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fusion de modelos mediante mergekit, algoritmo SLERP); detalles internos no disponibles |
| Parametros totales | 12.247.782.400 (~12,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (tambien disponible version i1 con quants ponderados/imatrix) |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 84,7 GB con todas las variantes); modelo base en transformers/safetensors |
| Modelo base | yamatazen/DarkLily-12B |
| Libreria | transformers (etiquetado), GGUF para inferencia |
| Descargas | 2.702 |

## Arquitectura y entrenamiento

DarkLily-12B es un modelo resultante de una fusion (model merge) realizada con mergekit empleando el metodo SLERP (Spherical Linear Interpolation). Este metodo interpola esfericamente los pesos de dos o mas modelos base para combinar sus capacidades sin necesidad de reentrenamiento adicional. Los detalles concretos de los modelos fuente que se fusionaron, el numero de tokens de entrenamiento, la composicion del dataset y si hubo fases de RLHF o DPO no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion no reside en la arquitectura del modelo en si, sino en la distribucion: mradermacher ha generado 11 cuantizaciones GGUF estaticas de calidad y tamano variables, ademas de una coleccion separada con quants ponderados/imatrix (DarkLily-12B-i1-GGUF) que suelen ofrecer mejor calidad por bit en rangos bajos. La model card incluye referencias a graficas comparativas de perplejidad entre tipos de cuantizacion (grafica de ikawrakow) y a las notas de Artefact2 sobre eleccion de quants.

## Capacidades

- Generacion de texto conversacional en ingles y japones (segun los metadatos de idioma de la model card).
- Razonamiento y generacion de codigo: no disponible de forma explicita; al ser una fusion de modelos de ~12B es esperable un rendimiento generalista, pero no hay documentacion que lo confirme.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a ingles y japones segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Inferencia local en equipos de desarrollo: la variante Q4_K_M (7,6 GB) cabe en GPUs de consumo con 8-12 GB de VRAM y permite ejecutar un modelo de 12B en portatiles o estaciones de trabajo sin GPU dedicada de datacenter, usando llama.cpp u Ollama.
- Prototipado de chatbots conversacionales en ingles y japones: el modelo esta etiquetado como "conversational" y su licencia Apache 2.0 permite integrarlo en productos internos o comerciales sin restricciones de atribucion complejas.
- Evaluacion de tecnicas de model merging: investigadores que estudian fusiones SLERP pueden usar este checkpoint como caso de estudio y comparar su comportamiento frente a los modelos originales.
- Despliegue en entornos con memoria limitada: las variantes Q2_K (4,9 GB) y Q3_K_S (5,6 GB) permiten ejecutar el modelo en GPUs de 6-8 GB o incluso en CPU con cuantizacion agresiva, a costa de calidad.
- Servicio de generacion de texto en servidores modestos: con Q5_K_M (8,8 GB) o Q6_K (10,2 GB) se obtiene buena calidad en GPUs de 12-16 GB, adecuado para APIs internas de baja concurrencia.
- Experimentacion con modelos japoneses: para desarrolladores que necesitan un modelo bilingue en-jp de ~12B con licencia permisiva, esta distribucion GGUF simplifica las pruebas sin requerir infraestructura de transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~4,9 GB; Q3_K_S ~5,6 GB; Q3_K_M ~6,2 GB; Q3_K_L ~6,7 GB; IQ4_XS ~6,9 GB; Q4_K_S ~7,2 GB; Q4_K_M ~7,6 GB; Q5_K_S ~8,6 GB; Q5_K_M ~8,8 GB; Q6_K ~10,2 GB; Q8_0 ~13,1 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: para Q4_K_M, GPUs de 8-12 GB como RTX 3060 12GB, RTX 4070 o RTX 4080; para Q6_K y Q8_0, GPUs de 16-24 GB como RTX 4090, A5000 o A6000; en datacenter, A100/H100 solo si se necesita alta concurrencia.
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones (Q2_K a Q5_K_M) en GPUs de 8-12 GB; Q6_K y Q8_0 requieren 12-16 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; los endpoints son compatibles con la API de OpenAI segun el tag "endpoints_compatible".
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DarkLily-12B-GGUF | ~12,2B | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF en HF (11 quants) |
| Mistral-7B-Instruct (GGUF) | ~7,2B | 32K (segun version) | Benchmarks publicos conocidos | Apache 2.0 | Amplia disponibilidad GGUF |
| Qwen2.5-14B-Instruct (GGUF) | ~14,7B | 128K | Benchmarks publicos conocidos | Apache 2.0 (mayoria variantes) | Amplia disponibilidad GGUF |
| Llama-3.1-8B-Instruct (GGUF) | ~8B | 128K | Benchmarks publicos conocidos | Llama 3.1 Community | Amplia disponibilidad GGUF |

Nota: la comparativa se ofrece como referencia de categoria; no hay datos de rendimiento de DarkLily-12B que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a modelos similares; conviene evaluar el modelo en la tarea concreta antes de produccion.
- Idiomas limitados: solo ingles y japones declarados; no hay soporte documentado de castellano.
- Longitud de contexto desconocida: no se especifica la ventana de contexto, lo que dificulta planificar casos de uso con documentos largos.
- Riesgo de alucinacion: inherente a modelos de ~12B sin documentacion de alineamiento; no hay datos sobre RLHF/DPO.
- Origen por fusion: al ser un merge SLERP, el comportamiento puede ser menos predecible que un modelo entrenado de forma directa; los modelos fuente no estan documentados en la informacion disponible.
- Licencia Apache 2.0: permisiva para uso comercial, pero el modelo base y los modelos fusionados pueden tener sus propias condiciones que conviene verificar en yamatazen/DarkLily-12B.
- Cuantizaciones bajas (Q2_K, Q3_K): la propia model card advierte de "lower quality" en Q3_K_M; para produccion se recomienda Q4_K_M o superior.
- Repo de 84,7 GB: descargar el repositorio completo es costoso; conviene descargar solo el archivo GGUF de la cuantizacion deseada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/DarkLily-12B-GGUF
- Modelo base: https://huggingface.co/yamatazen/DarkLily-12B
- Quants ponderados/imatrix: https://huggingface.co/mradermacher/DarkLily-12B-i1-GGUF
- Pagina de vista general de quants: https://hf.tst.eu/model#DarkLily-12B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
