# litert-community/Nemotron-Labs-Cascade-3-30B-A3B

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) de 30.000 millones de parametros totales desarrollado por NVIDIA Labs, del que esta ficha documenta la conversion a LiteRT-LM publicada por la comunidad litert-community. El modelo original combina capas Mamba-2 con capas de atencion en una arquitectura hibrida, lo que permite un prellenado y una decodificacion mas eficientes que un transformer denso equivalente. Esta pensado para generacion de texto y razonamiento en ingles, con modo de razonamiento configurable (etiquetas think) activado por defecto.

La version de LiteRT-LM es una cuantizacion mixta de 4 y 8 bits distribuida en formato `.litertlm`, con una ventana de contexto reducida a 4.096 tokens y un tamano de archivo de 20,1 GB en su variante GPU v2. Su relevancia actual radica en que permite ejecutar un MoE de 30B en el GPU de un Mac Apple Silicon con un único `pip install`, alcanzando 114,4 tokens/s de decodificacion en un M5 Max de 64 GB, lo que acerca el despliegue local de modelos de esta escala en equipos de sobremesa.

El repositorio tiene 983 descargas y fue creado el 21 de diciembre de 2026, con ultima actualizacion el 26 de diciembre de 2026. Los tres archivos publicados comparten el limite de 4.096 tokens de contexto, muy inferior al contexto nativo del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + atencion, con mezcla de expertos (MoE); 52 capas en el archivo convertido |
| Parametros totales | 30B (nombre del modelo: 30B-A3B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 4.096 tokens en los archivos LiteRT-LM publicados |
| Tipos de cuantizacion | Mixta int4/int8: expertos enrutados a 4 bits; en GPU file v2 tambien expertos compartidos y matrices de entrada de capas Mamba-2 a 4 bits (bloques de 32, 64 filas de cada matriz de entrada a 8 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 (Other) |
| Formato de pesos | `.litertlm` (LiteRT-LM); repositorios GGUF derivados de terceros (bartowski, mradermacher) |
| Tamano del repositorio | 61,4 GB |
| Tamano de archivo | 20,1 GB (GPU file v2) / 20,6 GB (GPU file v1 y archivo antiguo) |
| Libreria | litert-lm (0.21.0 o posterior para los archivos GPU) |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B |

## Arquitectura y entrenamiento

El modelo original es un transformer hibrido que alterna capas Mamba-2 (modelo de espacio de estados) con capas de atencion, sobre una estructura MoE con 30B de parametros totales y 3B activos por token. En el archivo LiteRT-LM se contabilizan 52 capas, de las cuales dos corresponden a capas GPU cuyo comportamiento se documenta explicitamente como problematico en LiteRT-LM 0.19.1. La mezcla de expertos se divide en expertos enrutados y expertos compartidos, ambos presentes en los pesos cuantizados.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de ajuste. Tampoco se detalla en la informacion proporcionada si el modelo emplea decodificacion especulativa u otras optimizaciones de inferencia en el runtime original. La cuantizacion de la version GPU file v2 uso matrices de importancia publicadas por bartowski y mradermacher para redondear las matrices de entrada de las capas Mamba-2 y los expertos compartidos a 4 bits.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento opcional mediante etiquetas think, activado por defecto y desactivable con `ThinkingConfig(enable_thinking=False)`.
- Razonamiento aritmetico: resuelve problemas de varios pasos; en GSM8K con el razonamiento desactivado obtiene 1.204 aciertos de 1.319 (91,3 %) en GPU file v2.
- Conversacion multiturno: mantiene el contexto en chats de tres turnos (suma, recuperacion de un nombre y doble de la suma) con resultados correctos.
- Recuperacion de informacion en contexto: localiza un numero en un texto de aproximadamente 1.500 tokens.
- Copia exacta de cadenas largas: 12 de 12 numeros de 48 digitos copiados correctamente.
- Generacion de codigo, tool calling, function calling y capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Multilingue: no; solo ingles.

## Casos de uso

- Razonamiento matematico local en equipos Apple Silicon: el modelo resuelve el 91,3 % del conjunto de test completo de GSM8K con el razonamiento desactivado y 114,4 tokens/s de decodificacion en un M5 Max, adecuado para prototipado offline de problemas aritmeticos sin conexion a servidores.
- Asistente de escritorio en macOS: con 20,1 GB de archivo y 21,4 GB de pico de memoria, cabe en un Mac de 64 GB y permite integrar un asistente conversacional en aplicaciones nativas mediante la API Python de LiteRT-LM.
- Procesamiento de documentos cortos en contexto: la ventana de 4.096 tokens admite resumenes, extraccion de datos y localizacion de cifras en textos de unas pocas paginas, como se demuestra con la busqueda de un numero en un texto de 1.500 tokens.
- Extraccion y verificacion de identificadores: la copia exacta de 12 numeros de 48 digitos lo hace apto para tareas de transcripcion controlada de IBAN, identificadores fiscales o claves, aunque siempre con validacion posterior.
- Chat multiturno con memoria de corto alcance: util para dialogos de pocos turnos donde se arrastra informacion previa, como calculos encadenados o recordar un nombre mencionado antes.
- Evaluacion comparativa de cuantizaciones: los tres archivos publicados permiten medir el impacto de bajar a 4 bits los expertos compartidos y las matrices Mamba-2 sobre latencia, memoria y precision (92,2 % frente a 91,3 % en GSM8K).
- Soporte offline en entornos sin GPU dedicada: el archivo antiguo esta pensado para CPU y para LiteRT-LM 0.19.1 o 0.20, por lo que sirve como fallback en equipos sin aceleracion Grafica compatible.

## Benchmarks y rendimiento

Precision:

| Tarea | GPU file v2 (int4) | GPU file v1 (int8 en compartidos y Mamba) |
|---|---|---|
| GSM8K, razonamiento desactivado, 1.319 preguntas | 1.204 (91,3 %) | 1.216 (92,2 %) |
| GSM8K, razonamiento activado, primeras 40 preguntas, hasta 3.000 tokens nuevos | 38/40 | 38/40 |
| 8 preguntas cortas, razonamiento activado | 8/8 | 8/8 |
| 8 preguntas cortas, razonamiento desactivado | 8/8 | 8/8 |
| Localizar un numero en texto de ~1.500 tokens | correcto | correcto |
| Chat de tres turnos | correcto | correcto |
| Copia de 12 numeros de 48 digitos | 12/12 | 12/12 |

Rendimiento en Apple M5 Max (64 GB), LiteRT-LM 0.21.0, benchmark de 1.024 tokens de entrada y 256 de salida, contexto 2.048:

| Archivo | Prefill (tokens/s) | Decode (tokens/s) | Memoria pico |
|---|---:|---:|---:|
| GPU file v2 | 1.267 | 114,4 | 21,4 GB |
| GPU file v1 | 1.266 | 108,2 | 21,8 GB |
| Archivo antiguo | 1.137 | 84,2 | 23,0 GB |

Rendimiento en Apple M4 Max (128 GB), LiteRT-LM 0.21.0:

| Archivo | Prefill (tokens/s) | Decode (tokens/s) | Memoria pico |
|---|---:|---:|---:|
| GPU file v1 | 873 | 95,4 | 22,0 GB |
| Archivo antiguo | 811 | 74,0 | 23,1 GB |

## Requisitos de hardware

- Memoria pico en GPU: 21,4 GB con GPU file v2 en M5 Max y 22,0 GB con GPU file v1 en M4 Max; el archivo antiguo alcanza 23,0-23,1 GB.
- Macs recomendados: Apple M5 Max con 64 GB y Apple M4 Max con 128 GB son los unicos equipos verificados por el autor de la conversion.
- Macs con menos de 64 GB de memoria: no comprobado y muy probablemente insuficiente, dado el pico de 21,4 GB mas el uso del sistema.
- GPUs dedicadas: no comprobado; no hay datos de NVIDIA A100, H100 ni RTX 4090 en la informacion disponible.
- CPU: el archivo antiguo funciona en CPU (velocidades no publicadas para CPU); los archivos GPU no se han probado en CPU.
- Despliegue: LiteRT-LM 0.21.0 o posterior (Python 3.11 o superior) con `backend=litert_lm.Backend.GPU()` para los archivos GPU; LiteRT-LM 0.19.1 o 0.20 con el archivo antiguo. Debe usarse `cache_dir=":nocache"` en GPU.
- Latencia y throughput: 114,4 tokens/s de decodificacion y 1.267 tokens/s de prellenado en M5 Max con GPU file v2.
- No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada; solo existen repositorios GGUF de terceros como punto de partida para otros runtimes.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (LiteRT-LM) | 30B | 3B | 4.096 | openmdw-1.1 | Hugging Face, LiteRT-LM |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | 30B | 3B | no disponible | openmdw-1.1 | Hugging Face |
| Nemotron-Labs-Cascade-3-30B-A3B-GGUF (bartowski) | 30B | 3B | no disponible | openmdw-1.1 | Hugging Face, GGUF |
| Nemotron-Labs-Cascade-3-30B-A3B-i1-GGUF (mradermacher) | 30B | 3B | no disponible | openmdw-1.1 | Hugging Face, GGUF |

No se proporcionan datos de benchmark del modelo base ni de las versiones GGUF, por lo que no es posible una comparativa de rendimiento entre formatos. No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto reducida a 4.096 tokens en todos los archivos LiteRT-LM publicados, lo que descarta tareas de contexto largo.
- Solo ingles: no hay soporte multilingue declarado.
- El archivo GPU no debe usarse con LiteRT-LM 0.19.1: dos de las 52 capas del GPU file v1, ejecutadas con GPU por software en esa version, abrieron sin error pero calcularon probabilidades de palabra incorrectas. GPU file v2 comparte el mismo grafo y no se probo alli.
- Con el razonamiento activado, el runtime vuelve a prellenar el mensaje del usuario y toda la respuesta tras cada turno (visto con el archivo antiguo), lo que incrementa el coste de cada interaccion.
- El caché de GPU debe permanecer desactivado (`cache_dir=":nocache"`): todas las velocidades y respuestas publicadas se midieron asi.
- No esta comprobado: el modelo completo en LiteRT-LM 0.20, Macs distintos del M5 Max y M4 Max, Macs con menos de 64 GB y GPUs reales en Windows y Linux.
- La cuantizacion a 4 bits de los expertos compartidos y las matrices Mamba-2 en GPU file v2 cuesta algo de precision (91,3 % frente a 92,2 % en GSM8K); otras entradas pueden diferir mas.
- Riesgo de alucinacion: no se publican evaluaciones de fidelidad ni de tasa de alucinacion; el unico control empírico es la copia exacta de cadenas y la recuperacion en contexto corto.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia openmdw-1.1: antes de usar en produccion comercial es necesario revisar los terminos enlazados en el repositorio, ya que el campo `license` figura como `other`.
- Rendimiento medido unicamente con `top_k=1` (modo codicioso) y en una configuracion de benchmark concreta; el muestreo variado puede cambiar tanto la velocidad como la calidad.

## Enlaces

- Repositorio de la conversion: https://huggingface.co/litert-community/Nemotron-Labs-Cascade-3-30B-A3B
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- GGUF de bartowski: https://huggingface.co/bartowski/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- GGUF de mradermacher: https://huggingface.co/mradermacher/Nemotron-Labs-Cascade-3-30B-A3B-i1-GGUF
