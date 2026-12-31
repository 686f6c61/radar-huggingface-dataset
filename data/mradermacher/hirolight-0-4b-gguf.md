# mradermacher/HiroLight-0.4B-GGUF

## Resumen

HiroLight-0.4B-GGUF es la version cuantizada en formato GGUF del modelo HiroLight-0.4B, publicado por el usuario mradermacher a partir del modelo original de Zupiter. Se trata de un modelo de aproximadamente 0,4 mil millones de parametros (400 millones), orientado a despliegue en entornos con recursos limitados mediante llama.cpp y compatible con herramientas del ecosistema GGUF como Ollama.

El repositorio agrupa un conjunto de cuantizaciones estaticas generadas con una version 2 del proceso de cuantizacion, que cubre desde precision completa en float16 (x-f16) hasta formatos agresivos de 2 y 3 bits, pasando por la familia K cuantizada (Q2_K a Q8_0) y el formato IQ4_XS. Esta variedad permite ajustar el equilibrio entre tamano en disco, consumo de VRAM y calidad de salida segun el hardware disponible.

Su relevancia practica radica en que los modelos de 0,4B son candidatos naturales para inferencia en CPU, dispositivos de borde y GPUs de consumo con poca memoria. La ficha se limita a los datos disponibles; la model card original no documenta arquitectura, datos de entrenamiento ni evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | aproximadamente 0,4B (segun el nombre del modelo) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas, quantize_version 2) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo original HiroLight-0.4B en la model card disponible. El nombre indica un tamano de 0,4 mil millones de parametros, pero se desconoce si emplea un transformer denso convencional, una variante tipo MoE, una arquitectura hibrida o un modelo de espacio de estados. Tampoco consta el vocabulario, si el tokenizador o si se aplicaron tecnicas como GQA o attention lineal.

Respecto al entrenamiento, no hay datos sobre el numero de tokens, la composicion del corpus, el uso de datos sinteticos ni la presencia de etapas de RLHF, DPO o instruct tuning. Lo unico documentado es el proceso de conversion y cuantizacion: el autor indica `convert_type: hf` (conversion desde formato Hugging Face) y `output_tensor_quantised: 1`, con una version de cuantizacion 2 y una lista de variantes estaticas que no omiten el proyector multimodal (`skip_mmproj` vacio), si bien no se confirma que el modelo base incluya vision.

## Capacidades

- Generacion de texto autoregresiva en formato GGUF, ejecutable en llama.cpp y derivados.
- No consta soporte de tool calling ni de function calling.
- No consta soporte de agentes ni de razonamiento multi-paso documentado.
- Capacidades multilingues: no disponibles (el campo de idiomas aparece sin datos).
- No se documentan capacidades especiales como modo de razonamiento, vision, audio o etiquetas think.
- No se ha publicado ninguna evaluacion de codigo, matematicas, razonamiento o tareas de comprension.

## Casos de uso

- Prototipado local en ordenadores de sobremesa sin GPU: las versiones Q4_K_M o Q5_K_M de un modelo de 0,4B ocupan pocos cientos de megabytes en disco y pueden ejecutarse en CPU con llama.cpp, lo que permite probar pipelines de generacion de texto sin infraestructura dedicada.
- Complementos de autocompletado en editores y entornos de desarrollo: por su reducido tamano, un modelo de este tipo puede cargarse junto a otras herramientas y ofrecer sugerencias de lineas o fragmentos en tiempo casi real en maquinas con memoria limitada.
- Clasificacion y enrutado de texto como tarea auxiliar: puede emplearse para etiquetar consultas o determinar la intencion en un pipeline mayor, delegando en un modelo mas grande las respuestas complejas.
- Despliegue en dispositivos de borde o embebidos: las cuantizaciones Q2_K, Q3_K_S y Q3_K_M minimizan la huella de memoria, lo que facilita ejecutar el modelo en dispositivos con unos pocos cientos de megabytes de RAM libre.
- Generacion de texto en entornos aislados sin conexion: al distribuirse como archivos GGUF autocontenidos, puede integrarse en aplicaciones de escritorio o utilidades CLI que no tengan acceso a APIs en la nube.
- Experimentacion con cuantizacion en investigacion: la disponibilidad de doce variantes (de x-f16 a Q2_K e IQ4_XS) permite medir la degradacion de calidad frente a tamano y, por tanto, estudiar el impacto de la cuantizacion en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 400 millones de parametros, las cuantizaciones de 4 bits rondarian los 250-300 MB en disco y las de 8 bits en torno a 400-450 MB; las de 2 y 3 bits, por debajo de 200 MB. Son estimaciones basadas en el tamano nominal, ya que no se publican cifras exactas por archivo.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre deberia ser suficiente para las variantes cuantizadas; no consta soporte optimizado para A100, H100 u otros aceleradores de datacenter.
- GPU de consumo: si cabe en practicamente cualquier GPU de consumo, incluidas RTX 4090, RTX 3090, RTX 3060 e incluso integradas con 1-2 GB asignables, ademas de inferencia en CPU pura.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; no consta soporte de vLLM o TGI al no existir pesos en safetensors en este repositorio.
- Latencia y throughput: no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| HiroLight-0.4B-GGUF | aprox. 0,4B | no disponible | no disponible | GGUF | 12 variantes de cuantizacion; sin benchmarks publicados |
| No disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Riesgo de alucinacion elevado esperable en un modelo de 0,4B, aunque no hay evaluaciones publicadas que lo cuantifiquen.
- Se desconocen los sesgos del modelo y la composicion de su dataset de entrenamiento.
- No hay informacion sobre idiomas soportados ni calidad en castellano.
- La licencia no esta indicada en la ficha de Hugging Face; debe consultarse el repositorio original Zupiter/HiroLight-0.4B antes de cualquier uso comercial.
- Las cuantizaciones de 2 y 3 bits (Q2_K, Q3_K_S, Q3_K_M) pueden degradar notablemente la calidad en un modelo con tan pocos parametros; se recomienda validar con tareas reales antes de produccion.
- No consta la longitud de contexto; asumir ventanas largas sin verificacion puede provocar truncamientos silenciosos.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe integrarse en flujos que las requieran sin pruebas previas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/HiroLight-0.4B-GGUF
- Modelo original: https://huggingface.co/Zupiter/HiroLight-0.4B
