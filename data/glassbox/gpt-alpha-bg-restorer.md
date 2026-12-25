# glassbox/gpt-alpha-bg-restorer

## Resumen

gpt-alpha-bg-restorer es un modelo de lenguaje de tipo GPT entrenado desde cero por el usuario glassbox para una tarea muy concreta: convertir shlyokavitsa (texto en bulgaro escrito con un teclado latino, sin transliteracion formal) de vuelta a cirilico. El repositorio incluye dos checkpoints de distinto tamano, 3,16 M y 4,73 M de parametros, lo que lo sitúa en la categoria de modelos ultraligeros diseñados para ejecutarse en CPU, en el navegador mediante WebAssembly o en dispositivos sin GPU.

El problema que resuelve es cotidiano para usuarios búlgaros: escribir en cirilico cuando el teclado activo es latino produce cadenas como "blagodarya za pomoshtta" que un modelo grande multilingue no logra normalizar de forma fiable. Este modelo lo hace con una tasa de error de caracteres de 0,0031 en frases de 20 palabras con decodificacion restringida, frente a 0,005 de exact match que obtienen BgGPT-Gemma-2-2.6B-IT y BgGPT-Gemma-3-4B-IT con prompting de 5 ejemplos.

Es relevante ahora por dos motivos: demuestra que un modelo de menos de 5 M de parametros puede superar ampliamente a modelos de miles de millones en una tarea de dominio cerrado, y ofrece un ejemplo reproducible de entrenamiento from-scratch con evaluacion publica y herramientas de interpretabilidad (laboratorio de atencion y probabilidades por caracter, y read-out con autoencoder disperso en el checkpoint pequeno).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT, character-level, con RoPE, RMSNorm, SwiGLU y weight tying |
| Parametros totales | 4.734.208 (checkpoint grande, `restore_big.pt`); 3.16 M en el checkpoint pequeno (`restore_ckpt.pt`) |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | Bloque de 688 tokens en el modelo de 4,73 M; bloque de 348 en el de 3,16 M |
| Tipos de cuantizacion | No disponible (los artefactos distribuidos son pesos en precision de entrenamiento: PyTorch state dict, safetensors y WebAssembly con pesos embebidos) |
| Idiomas soportados | Bulgaro (`bg`), entrada en alfabeto latino y salida en cirilico |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` para el grande, subcarpeta `small/` para el pequeno), PyTorch state dict (`.pt`) y binarios WebAssembly (`.wasm`) con pesos embebidos |

Detalles adicionales del checkpoint grande: dimension del modelo 256, 6 capas, 8 cabezas de atencion. El pequeno: dimension 256, 4 capas, 8 cabezas. Vocabulario de 60 caracteres (latino de entrada, cirilico de salida, `=` y salto de linea). Cabeza de salida atada al embedding de tokens y almacenada una sola vez.

## Arquitectura y entrenamiento

Ambos checkpoints son transformers decoder-only de tipo GPT a nivel de caracter, entrenados desde cero (`from-scratch`) por el autor. Emplean codificacion posicional rotatoria (RoPE), normalizacion RMSNorm, activacion SwiGLU y atado de pesos entre la matriz de embedding y la cabeza de proyeccion final. El vocabulario es de 60 caracteres, lo que hace que la tarea se formule como traduccion caracter a caracter con contexto completo de la frase.

No se dispone de datos publicados sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni sobre el uso de tecnicas de alineacion como RLHF o DPO; la informacion disponible solo indica que el entrenamiento se hizo desde cero y que el conjunto de evaluacion (`glassbox/shlyokavitsa-pairs`) se construyo a partir de Wikipedia en bulgaro, articulos que el modelo no vio durante el entrenamiento. La inferencia recomendada utiliza decodificacion restringida (constrained decoding), que es el ajuste por defecto y mejora tanto el exact match como la tasa de error de caracteres respecto a la decodificacion voraz sin restricciones. El modelo de 4,73 M se entreno con frases de hasta unas 20 palabras (frontera de longitud de entrenamiento), mientras que el de 3,16 M se entreno aproximadamente hasta 6 palabras.

## Capacidades

- Restauracion de texto: convierte shlyokavitsa (bulgaro tecleado en latino) a cirilico correcto, por ejemplo `chetesh li knigi` a `четеш ли книги`.
- Procesamiento a nivel de caracter: opera sobre cadenas de caracteres, sin tokenizador subword, lo que elimina errores de segmentacion en entradas ruidosas.
- Decodificacion restringida configurable: permite forzar la salida al conjunto de caracteres cirilicos validos en cada paso.
- Trazabilidad: el checkpoint pequeno expone `restoreTrace(text)`, que devuelve la restauracion, los pesos de atencion y las cinco probabilidades de caracter mas altas por paso en formato JSON.
- Ejecucion local sin red: los binarios `.wasm` embeben los pesos y solo requieren `wasm_exec.js` (incluido), de modo que el texto no sale del dispositivo.
- Soporte multilingue: no disponible; el modelo esta especializado en bulgaro (`bg`) y no maneja otros idiomas.
- Tool calling / function calling: no disponible (no es una capacidad del modelo).
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Normalizacion de formularios web en búlgaro: cuando un usuario escribe en un formulario con teclado latino activo, el modelo convierte la entrada a cirilico en el cliente antes de enviarla al backend, evitando registros con texto corrupto y sin enviar datos a servidores externos.
- Clasificacion de correo y documentos: un pipeline de NLP en bulgaro que recibe texto en circulo y latino de forma mezclada puede normalizar las entradas con este modelo antes de aplicar un clasificador o un buscador, reduciendo los errores de coincidencia.
- Busqueda interna en búlgaro: aplicar la restauracion a las consultas de busqueda introducidas en transliteracion informal para aumentar el recall de un indice en cirilico, con un coste de CPU minimo y latencia de milisegundos.
- Correccion automatica en editores y chats: integracion como paso de preprocesado en un editor de texto o en un cliente de mensajeria en el navegador mediante WebAssembly, ya que el modelo cabe en memoria y no expone datos a terceros.
- Investigacion de interpretabilidad: el checkpoint de 3,16 M incluye un read-out de autoencoder disperso y un laboratorio de interpretabilidad con atencion y probabilidades por caracter, util para estudiar como un transformer pequeno aprende correspondencias ortograficas.
- Preservacion y estudio del dialecto de teclado: analisis de corpus historicos o de usuarios que escriben en shlyokavitsa, convirtiendo grandes volumenes a cirilico sin depender de servicios en la nube.
- Generacion de datos de entrenamiento: crear pares shlyokavitsa-cirilico a partir de texto búlgaro existente para alimentar otros modelos o sistemas de transliteracion mas generales.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, `verified: false`) sobre el conjunto `glassbox/shlyokavitsa-pairs` (test de 20 palabras, n = 200 por longitud, decodificacion voraz o restringida, ejecucion unica en CPU sobre pesos congelados):

| Metrica | Valor declarado |
|---|---|
| Exact match a 20 palabras (constrained) | 0,72 |
| Character error rate a 20 palabras (constrained) | 0,0031 |

Tabla ampliada por longitud de frase del modelo de 4,73 M (exact match, n = 200 por longitud, decodificacion voraz):

| Longitud (palabras) | 3 | 5 | 10 | 15 | 20 | 25 |
|---|---|---|---|---|---|---|
| Exact match, decodificacion plana | 0,955 | 0,915 | 0,810 | 0,765 | 0,670 | 0,215 |
| Exact match, constrained | 0,965 | 0,920 | 0,820 | 0,790 | 0,720 | 0,370 |
| Character error rate, plana | 0,0052 | 0,0032 | 0,0047 | 0,0034 | 0,0106 | 0,1113 |
| Character error rate, constrained | 0,0021 | 0,0026 | 0,0036 | 0,0026 | 0,0031 | 0,0131 |

Modelo de 3,16 M (decodificacion plana, mismo split):

| Longitud (palabras) | 3 | 5 | 10 | 15 | 20 | 25 |
|---|---|---|---|---|---|---|
| Exact match | 0,880 | 0,850 | 0,665 | 0,055 | 0,000 | 0,000 |
| Character error rate | 0,0085 | 0,0068 | 0,0184 | 0,2366 | 0,4493 | 0,6462 |

Comparacion con BgGPT en el mismo split de Wikipedia (exact match): segun la model card, BgGPT-Gemma-2-2.6B-IT y BgGPT-Gemma-3-4B-IT con prompting de 5 ejemplos obtienen 0,005 cada uno, frente a 0,720 del modelo de 4,73 M con constrained decoding.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; con 4,73 M de parametros en precision de entrenamiento (32 bits) el peso del modelo ocupa alrededor de 19 MB, y el repositorio completo, que incluye ambos checkpoints, binarios WebAssembly y utilidades, pesa 0,3 GB.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna de un solo hilo es suficiente; el autor menciona ejecuciones de evaluacion en CPU y en CUDA sin diferencias de precision.
- Cabe en cualquier GPU de consumo, incluida RTX 4090, y tambien en integradas sin memoria dedicada; la inferencia es viable en movil y en navegador.
- Opciones de despliegue: binarios WebAssembly con `wasm_exec.js` (incluido) para navegador o Node 18+; modulos PyTorch con los `.pt`; carga directa de safetensors con `safetensors.torch.load_file`; el script de evaluacion `restore_eval.py` del repo `bg-eval` para la comprobacion reproducida; no hay despliegue documentado con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card no publica cifras de latencia ni de tokens por segundo, solo describe ejecuciones de evaluacion en CPU con decodificacion voraz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-alpha-bg-restorer (4,73 M) | 4,73 M | Bloque de 688 tokens | Character-level GPT especifico para shlyokavitsa a búlgaro | MIT | Hugging Face y Space con WebAssembly |
| gpt-alpha-bg-restorer-multistyle | No disponible | No disponible | Variante mas reciente que soporta varias grafias (digitos por letras, `q`, `j`) y conserva numeros y palabras latinas | No disponible | Hugging Face |
| BgGPT-Gemma-2-2.6B-IT | ~2,6 B | No disponible en la informacion | Modelo generativo general para búlgaro, evaluado con prompting de 5 ejemplos | No disponible | No disponible en la informacion |
| BgGPT-Gemma-3-4B-IT | ~4 B | No disponible en la informacion | Modelo generativo general para búlgaro, evaluado con prompting de 5 ejemplos | No disponible | No disponible en la informacion |

La comparativa disponible se limita al exact match en el split de Wikipedia: 0,720 frente a 0,005 de los dos BgGPT. No hay datos comparativos sobre traduccion general, contexto ni licencia de los BgGPT en la informacion proporcionada.

## Limitaciones y advertencias

- Ambiguedad de la representacion de entrada: la letra `a` en latino puede corresponder a `а` o a `ъ` en cirilico, y el modelo debe inferirlo del contexto; no hay informacion que pueda desambiguar ese caso.
- Caida de precision fuera de la longitud de entrenamiento: con decodificacion restringida, el exact match cae de 0,720 a 20 palabras a 0,370 a 25 palabras en el modelo de 4,73 M; el modelo de 3,16 M falla practicamente por completo a partir de 15 palabras.
- Pruebas sobre transliteracion fija, texto en minusculas y sin puntuacion: el comportamiento con otras convenciones de transliteracion, mayusculas o signos de puntuacion no esta cubierto. Para esas variantes, el autor remite a la version `multistyle`.
- Nombres propios, toponimos y siglas: la model card documenta errores en Wikipedia por esta causa, por ejemplo `v sasht kato` restaurado como `в същ като` en lugar de `в сащ като` (САЩ, EE. UU.) o `vav faram hempshir` como `във фарам хемпшир` en lugar de `във фаръм хемпшир`.
- Riesgo de alucinacion: al ser un modelo de 4,73 M entrenado en tarea cerrada, el riesgo es de seleccion incorrecta de caracter, no de inventar contenido; aun asi, los errores por letra y los nombres propios pueden alterar el significado (como en el ejemplo САЩ / същ).
- Idiomas: solo búlgaro; no es un modelo multilingue y no se ha evaluado en otras lenguas.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; no se documentan restricciones adicionales. Los datos de entrenamiento provienen de Wikipedia en bulgaro y sus terminos originales podrian aplicar a la redistribucion de datos derivados, algo no detallado en la informacion disponible.
- Produccion: los resultados publicados corresponden a ejecuciones unicas (n = 200 por longitud) sobre pesos congelados y con decodificacion voraz o restringida; no hay validacion con decodificacion por muestreo, ni latencias, ni pruebas con mezclas de texto en latino y cirilico fuera de lo documentado en la version `multistyle`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/glassbox/gpt-alpha-bg-restorer
- Space de demostracion (modelo de 3,16 M, decodificacion restringida, en navegador): https://huggingface.co/spaces/glassbox/shlyokavitsa-restorer
- Variante multistyle: https://huggingface.co/glassbox/gpt-alpha-bg-restorer-multistyle
- Dataset de pares shlyokavitsa: https://huggingface.co/datasets/glassbox/shlyokavitsa-pairs
- Laboratorio de interpretabilidad: https://restorer-interp-lab.iksnerd.workers.dev
- Demo de escalado del modelo de 4,73 M: https://restorer-interp-lab.iksnerd.workers.dev/restorer-scaling
- Post-mortem de una ejecucion fallida: https://restorer-interp-lab.iksnerd.workers.dev/trace/restorer-fail
- Repositorio de evaluacion `bg-eval`: https://github.com/iksnerd/bg-eval
