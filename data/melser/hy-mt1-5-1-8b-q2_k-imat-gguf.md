# melser/HY-MT1.5-1.8B-Q2_K-imat-GGUF

## Resumen

HY-MT1.5-1.8B-Q2_K-imat-GGUF es una cuantizacion de terceros del modelo de traduccion tencent/HY-MT1.5-1.8B, publicada por el usuario melser. El modelo base es un transformer de 1.791.080.448 parametros (aproximadamente 1,8 mil millones) orientado especificamente a traduccion automatica multilingue, con soporte declarado para 33 idiomas.

El aporte de esta variante no es el modelo en si, sino el proceso de cuantizacion: en lugar de aplicar un Q2_K estandar, que degrada gravemente la calidad en idiomas de bajos recursos (el autor documenta alucinaciones en aleman y ruso), se recalibro la cuantizacion con una importance matrix (imatrix) calculada sobre 11.027 lineas de texto real de traduccion multilingue (wmt24pp). El resultado es un archivo GGUF de unos 777 MB que, segun las mediciones del autor, conserva la calidad del modelo original a un tamano apto para hardware de gama baja.

Es relevante porque demuestra que una cuantizacion agresiva a 2 bits puede ser viable para tareas de traduccion si se calibra correctamente, habilitando despliegue local en equipos sin GPU dedicada o con GPU de entrada, con compatibilidad universal via Vulkan y una API compatible con OpenAI a traves de llama-server.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante concreta en la informacion disponible) |
| Parametros totales | 1.791.080.448 (aproximadamente 1,8 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 256`) |
| Tipos de cuantizacion | Q2_K con importance matrix (imatrix); el modelo base dispone de Q8_0 oficial y Q3_K_S como referencia |
| Idiomas soportados | 33: chino, ingles, frances, portugues, espanol, japones, turco, ruso, arabe, coreano, tailandes, italiano, aleman, vietnamita, malayo, indonesio, filipino, hindi, chino tradicional, polaco, checo, neerlandes, jemer, birmano, persa, gujarati, urdu, telugu, marathi, hebreo, bengali, tamil y ucraniano |
| Licencia | tencent-hy-community-license (Tencent HY Community License Agreement) |
| Formato de pesos | GGUF (plantilla de chat embebida) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base tencent/HY-MT1.5-1.8B mas alla de que se trata de un modelo de traduccion de aproximadamente 1,8 mil millones de parametros. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Lo que si esta documentado es el proceso de cuantizacion de esta variante: se parte del GGUF oficial Q8_0 del modelo base, se calcula una importance matrix con `llama-imatrix` sobre un corpus de calibracion de 11.027 lineas de texto multilingue real (wmt24pp) y se recuantiza a Q2_K con `llama-quantize --allow-requantize --imatrix`. El corpus de calibracion y la matriz resultante se incluyen en el repositorio para permitir la reproduccion exacta. La innovacion tecnica destacable es precisamente esta: la imatrix corrige el colapso de calidad tipico de las cuantizaciones a 2 bits, recuperando el rendimiento en idiomas de bajos recursos a igual tamano y velocidad.

## Capacidades

- Traduccion automatica multilingue entre 33 idiomas, con formato de prompt `Translate to <idioma>: <texto>`.
- Generacion de texto conversacional (el repo esta marcado como `conversational` y la plantilla de chat va embebida en el GGUF).
- API compatible con OpenAI mediante `llama-server` (`/v1/chat/completions`).
- Ejecucion en CPU, CUDA y Vulkan con llama.cpp.
- Decodificacion determinista recomendada con `temperature 0` para traduccion.
- No se documentan capacidades de razonamiento multi-paso, tool calling, vision, audio ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Traduccion local en equipos de gama baja: con 778 MiB de memoria residente total (737 MiB de pesos), el modelo cabe en portatiles sin GPU dedicada y funciona via Vulkan en cualquier GPU compatible, lo que permite traduccion offline sin depender de servicios en la nube.
- Traduccion de documentos y correos en tiempo real: una frase tipica se traduce de extremo a extremo en unos 200 ms en una Tesla T4, adecuado para interfaces de traduccion interactiva o extensiones de navegador.
- Servicio de traduccion autoalojado con API OpenAI-compatible: `llama-server` expone `/v1/chat/completions`, de modo que se puede sustituir una llamada a la API de un proveedor externo por un endpoint local sin reescribir el codigo cliente.
- Traduccion multilingue en entornos con requisitos de privacidad: al ejecutarse integramente en local, los textos sensibles (contratos, documentacion interna, comunicaciones de clientes) no salen de la infraestructura propia.
- Procesamiento por lotes de contenido multilingue: con un throughput de 145 t/s en CUDA y 3.535 t/s de procesamiento de prompt en T4, es viable traducir volumenes moderados de texto en pipelines batch.
- Traduccion en dispositivos embebidos o edge: el archivo de 777 MB y el soporte de Vulkan lo hacen desplegable en mini-PC, Raspberry Pi con GPU compatible o equipos industriales con 8 nucleos de CPU (aproximadamente 25,8 t/s en un Xeon 8259CL de 8 nucleos).
- Prototipado e investigacion en traduccion automatica: al incluirse el corpus de calibracion y la imatrix, sirve como caso reproducible para estudiar el efecto de la calibracion en cuantizaciones de baja precision.

## Benchmarks y rendimiento

Calidad: chrF++ sobre 100 pares de frases de FLORES200 devtest (espanol a ingles), mismo hardware, decodificacion greedy:

| Modelo | chrF++ |
|---|---:|
| HY-MT Q2_K imatrix (este archivo) | 54,36 |
| Marian small int8 estilo opus-mt (79,5 MB, referencia) | 47,64 |

Comprobacion cualitativa en 6 idiomas (es/fr/de/zh/ja/ru):

| Variante | Aprobadas |
|---|---|
| Q2_K sin imatrix | 4/6 (alucinaciones en de y ru) |
| Q2_K con imatrix (este archivo) | 6/6 |
| Q3_K_S de referencia | 5/6 + 1 parcial |

Velocidad en Tesla T4 con llama.cpp y flash attention (media de 3 repeticiones, tokens/s):

| Backend | Q2_K imatrix (este archivo) | Q3_K_S |
|---|---:|---:|
| Vulkan | 126,8 t/s | 100,9 t/s |
| CUDA | 145,0 t/s | 125,4 t/s |
| CPU 8 nucleos Xeon 8259CL | ~25,8 t/s | ~19,9 t/s |

Procesamiento de prompt: 2.262 t/s (Vulkan) y 3.535 t/s (CUDA). Memoria: 778 MiB residentes totales (737 MiB de pesos mas contexto de 256 y buffers de computo) con `-c 256 --batch-size 64`.

## Requisitos de hardware

- VRAM/RAM estimada: 778 MiB residentes totales (737 MiB de pesos) con contexto de 256 tokens y batch de 64.
- GPU recomendadas: Tesla T4 es la GPU de referencia medida; cualquier GPU con soporte Vulkan es compatible por diseno.
- Cabe en GPU de consumo: si, al ocupar menos de 1 GB, cabe en practicamente cualquier GPU de consumo, incluidas integradas con Vulkan.
- Opciones de despliegue: llama.cpp (`llama-server` con API OpenAI-compatible), con backend CUDA o Vulkan; CPU pura como alternativa.
- Latencia y throughput: aproximadamente 200 ms por frase en T4; 126,8 t/s en Vulkan, 145,0 t/s en CUDA y ~25,8 t/s en CPU de 8 nucleos Xeon 8259CL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (chrF++ es→en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HY-MT1.5-1.8B Q2_K imatrix (este) | 1,8 B | no disponible | 54,36 | tencent-hy-community-license | GGUF en HF |
| HY-MT1.5-1.8B Q3_K_S (referencia) | 1,8 B | no disponible | no disponible (5/6 + 1 parcial en spot-check) | tencent-hy-community-license | GGUF en HF |
| Marian small int8 estilo opus-mt | no disponible | no disponible | 47,64 | no disponible | referencia de 79,5 MB |

## Limitaciones y advertencias

- La verificacion de calidad se hizo con frases de dificultad simple a media en 6 de los 33 idiomas y chrF++ solo en espanol a ingles; el autor recomienda validar los pares de idiomas concretos antes de usar en produccion.
- La cuantizacion Q2_K sin imatrix produce alucinaciones en aleman y ruso; este archivo corrige ese problema en las pruebas realizadas, pero la cuantizacion a 2 bits sigue siendo agresiva y puede degradar en dominios o pares no verificados.
- Es una version modificada de terceros: la cuantizacion y calibracion no las realizo Tencent, y el archivo no es oficial.
- Licencia Tencent HY Community License con condiciones de redistribucion: restricciones territoriales (no aplicable en la UE, Reino Unido y Corea del Sur), obligacion de acompanar el archivo Notice en distribuciones y prohibicion de usar salidas o pesos para mejorar otros modelos de IA. Uso comercial permitido por debajo de 100 millones de usuarios activos mensuales.
- No hay informacion sobre sesgos del modelo base ni sobre el riesgo de alucinacion general fuera de las pruebas documentadas.
- La longitud de contexto del modelo base no esta documentada; el ejemplo de despliegue usa solo 256 tokens de contexto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/melser/HY-MT1.5-1.8B-Q2_K-imat-GGUF
- Modelo base: https://huggingface.co/tencent/HY-MT1.5-1.8B
- GGUF oficial del modelo base: https://huggingface.co/tencent/HY-MT1.5-1.8B-GGUF
- Licencia: https://huggingface.co/tencent/HY-MT1.5-1.8B-GGUF/blob/main/License.txt
