# mradermacher/Wicked-Starwisp-26B-A4B-GGUF

## Resumen

Wicked-Starwisp-26B-A4B es un modelo de lenguaje de tipo merge (combinación de checkpoints) construido por armstrong64 y etiquetado con la arquitectura gemma4 bajo el nombre de fichero "26B-A4B". mradermacher publica una colección de cuantizaciones GGUF estáticas derivadas de ese modelo base, pensadas para su uso en local con llama.cpp, Ollama u otras herramientas compatibles con GGUF.

El modelo declara 25.971.339.550 parámetros en los metadatos del Hub y está orientado a escritura creativa y conversación (etiquetas "creative-writing", "conversational"). El sufijo "A4B" sugiere una arquitectura de mezcla de expertos con aproximadamente 4.000 millones de parámetros activos, aunque la model card no lo detalla de forma explícita y el dato debe tratarse como inferido del nombre.

Es relevante ahora por su reciente publicación (diciembre de 2026) y porque mradermacher ofrece variantes desde Q2_K hasta Q8_0 y IQ4_XS, lo que permite ejecutar el modelo en equipos con capacidades muy distintas. La licencia no está especificada ni en los metadatos ni en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como "gemma4" en los tags; probablemente transformer con mezcla de expertos) |
| Parametros totales | 25.971.339.550 (según metadatos del Hub) |
| Parametros activos | no disponible de forma explicita (el nombre "A4B" sugiere ~4.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS (variante F16 generada en el proceso) |
| Idiomas soportados | ingles ("en") |
| Licencia | no disponible |
| Formato de pesos | GGUF (modelo base en formato transformers/HF safetensors) |

## Arquitectura y entrenamiento

El modelo base es un merge elaborado con mergekit (los tags incluyen "mergekit" y "merge"), por lo que previsiblemente combina los pesos de varios modelos afinados con diferentes estilos de escritura creativa. El tag "untied-head" indica que la capa de salida (lm_head) no está compartida con los embeddings de entrada.

La model card no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni técnicas de post-ajuste como RLHF o DPO. Tampoco se documenta ni la longitud de contexto ni si el merge conserva el preentrenamiento completo de Gemma 4. Toda la información disponible sobre el proceso de cuantización proviene de la model card de mradermacher, que indica que se trata de "static quants" (cuantizaciones estáticas) y que no ha elaborado cuantizaciones con imatrix.

## Capacidades

- Generación de texto y conversación de uso general.
- Escritura creativa: el modelo está etiquetado específicamente con "creative-writing".
- Conversación multi-turno (etiqueta "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible") para despliegue mediante API.
- Contexto multilingüe: limitado al inglés según los metadatos.
- No hay evidencia de capacidades de visión, audio, tool calling ni agentes en la información disponible.
- No se documentan modos de razonamiento avanzado ni etiquetas think.

## Casos de uso

- Generación de ficción: el modelo se puede emplear en pipelines de escritura asistida para redactar capítulos, diálogos o descripciones; su etiqueta "creative-writing" sugiere que el merge está optimizado para mantener coherencia estilística en narrativa.
- Escritura con personaje y voz de autor: gracias a su naturaleza merge, permite adoptar registros diversos según el prompt, útil para talleres literarios o generación de guiones.
- Chat de uso personal en local: las cuantizaciones Q4_K_S (16 GB) o Q3_K_M (13,7 GB) permiten ejecutar el modelo en GPUs de consumo o en CPU con memoria suficiente, sirviendo como asistente personal.
- Prototipado de aplicaciones conversacionales: el tag "endpoints_compatible" facilita su exposición como servicio HTTP detrás de vLLM, llama.cpp server o TGI para pruebas internas.
- Experimentación con merges: investigadores que estudian el efecto de fusionar checkpoints pueden usar este modelo como referencia reproductible, comparando sus cuantizaciones con el modelo base en formato HF.
- Benchmarking de cuantizaciones: el repositorio ofrece 11 niveles de cuantización, lo que lo convierte en un buen banco de pruebas para medir degradación de perplejidad y calidad narrativa según el tamaño.
- Generación de texto offline en entornos sin conexión: el formato GGUF combinado con llama.cpp permite desplegar el modelo en dispositivos con GPUs modestas, manteniendo privacidad total de los datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: Q2_K requiere alrededor de 8-9 GB para el modelo, Q4_K_S unos 12-14 GB, Q5_K_M en torno a 16-18 GB y Q8_0 cerca de 22-24 GB (considerando margen para el contexto KV cache).
- GPUs recomendadas: RTX 3080/3090 (24 GB VRAM) pueden alojar Q4_K_M, Q5_K_S y Q5_K_M; RTX 4090 (24 GB) puede usar cuantizaciones altas con contextos moderados; A100/H100 permiten Q8_0 con contextos amplios.
- Equipos con 8 GB de VRAM: encajarían las variantes Q2_K y Q3_K_S, sacrificando calidad de generación.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles GGUF; vLLM y TGI requieren versiones del modelo en formato safetensors (no disponibles en este repo).
- Latencia y throughput: no disponibles.
- Por el tamaño del repo (103,7 GB), se descargara la cuantizacion elegida y no el repo completo.

## Comparativa con modelos similares

No disponible: no se han proporcionado modelos de referencia comparables en la información recibida.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al derivar de Gemma 4 y de un merge de modelos afinados en inglés, los sesgos del modelo original y de los modelos fusionados se heredan previsiblemente.
- Riesgo de alucinación: como cualquier merge de modelos de lenguaje, no se han publicado evaluaciones ni salvaguardas que lo mitiguen.
- Limitación lingüística: solo se declara soporte para inglés; no hay datos sobre rendimiento en castellano u otros idiomas.
- Longitud de contexto: no especificada; puede ser distinta a la del modelo Gemma 4 original según el merge.
- Licencia: no disponible. Antes de cualquier uso comercial debe verificarse la licencia del modelo base (armstrong64/Wicked-Starwisp-26B-A4B) y la de los modelos fusionados, algo crítico si se quiere desplegar en producción.
- La cuantización Q3_K_M aparece marcada como "lower quality" por el autor, y Q4_K_S es la marcada como "fast, recommended".
- No existe información sobre el tamaño real de la ventana de contexto soportada por las cuantizaciones; conviene verificar antes de usarlo en tareas con prompts largos.
- Repositorio recién creado (0 descargas, 0 likes), sin validación comunitaria todavía.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Wicked-Starwisp-26B-A4B-GGUF
- Modelo base: https://huggingface.co/armstrong64/Wicked-Starwisp-26B-A4B
- Página de resumen y descargas de cuantizaciones: https://hf.tst.eu/model#Wicked-Starwisp-26B-A4B-GGUF
- Referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes sobre peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Información sobre el entorno de cuantización: https://www.nethype.de/
