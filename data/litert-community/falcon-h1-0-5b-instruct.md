# litert-community/Falcon-H1-0.5B-Instruct

## Resumen
Falcon-H1-0.5B-Instruct — LiteRT-LM es una conversión del modelo instructivo Falcon-H1-0.5B-Instruct de TII (Technology Innovation Institute de Abu Dabi) al formato `.litertlm` de Google, pensado para inferencia en dispositivo (on-device) mediante el runtime LiteRT-LM. El paquete lo publica la comunidad `litert-community`, no TII, y su propósito es ejecutar un modelo pequeño de 0,5 mil millones de parámetros en móviles, portátiles y otros dispositivos de borde sin depender de la nube.

La relevancia técnica radica en la arquitectura: Falcon-H1 es un diseño híbrido en el que cada una de las 36 capas ejecuta en paralelo una rama de atención con grouped-query attention (GQA) y una rama de escaneo selectivo Mamba2 sobre la misma entrada, sumando ambas salidas. Según la model card, es el primer Falcon-H1 en formato LiteRT y el primer modelo de arquitectura totalmente híbrida servido por el runtime liberado, incluida la ruta GPU.

Esta conversión solo distribuye pesos cuantizados a int8 dinámico en las capas lineales y en el embedding; las convoluciones y el escaneo Mamba2 permanecen en punto flotante. El archivo ocupa 650 MB e incluye el tokenizador y la plantilla de chat ChatML de Falcon-H1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida en paralelo: GQA + Mamba2 (escaneo selectivo) en cada una de las 36 capas |
| Parametros totales | 0,5 mil millones (según el nombre del modelo base) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible (las firmas de prefill exportadas cubren de 1 a 1024 tokens) |
| Tipos de cuantizacion | int8 dinámico en lineales y embedding; convoluciones y escaneo en float; activaciones fp32 declaradas para GPU |
| Idiomas soportados | no disponible |
| Licencia | Falcon LLM License (other, falcon-llm-license) |
| Formato de pesos | .litertlm (LiteRT-LM) |
| Modelo base | tiiuae/Falcon-H1-0.5B-Instruct |
| Runtime | LiteRT-LM ≥ 0.15 |
| Tamaño del repo | 2,0 GB (el archivo int8 publicado ocupa 650 MB) |

## Arquitectura y entrenamiento
Cada una de las 36 capas de Falcon-H1 combina dos ramas que operan en paralelo: una rama de atención con GQA, que mantiene una caché KV, y una rama Mamba2 de escaneo selectivo, con estado recurrente de tamaño constante (convolución más estado SSM). Las salidas de ambas ramas se suman. Esta disposición implica que el modelo lleva simultáneamente caché KV de crecimiento lineal con la longitud y estado recurrente constante, lo que reduce el coste de memoria en generaciones largas frente a un transformer puro.

La conversión de LiteRT-LM no altera la arquitectura. La model card informa de que la exportación en punto flotante coincide con el modelo de PyTorch del repositorio de Hugging Face en 8 posiciones de decodificación forzadas: diferencia máxima de logit de 7,6e-05, correlación 1,000000 y top-1 y top-5 idénticos en todas las posiciones. Los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades
- Generación de texto conversacional en formato instructivo, con plantilla de chat ChatML de Falcon-H1 incluida en el archivo. La versión de 2026-09-21 admite la forma de partes de contenido de la versión 0.18 del runtime.
- Ejecución en dispositivo en CPU y GPU (Metal en Apple, OpenCL en Android) con LiteRT-LM ≥ 0.15.
- Prefill por fragmentos con firmas múltiples de longitud (1 a 1024 tokens) exportadas para que el runtime elija fragmentos ajustados.
- Capacidades multilingües: no disponibles; la model card no documenta idiomas. La prueba de cordura de 8 preguntas incluye una respuesta en francés ("merci"), pero no constituye una declaración de soporte multilingüe.
- Razonamiento, código, matemáticas o tool calling formalmente documentados: no disponibles. La prueba de cordura de 8 preguntas incluye una multiplicación (8×7), que el modelo falló tanto en la versión float como en la cuantizada.
- No se documenta en la información proporcionada soporte de visión, audio ni agentes multi-paso.

## Casos de uso
- Clasificación y resumen de texto corto en el móvil, en local: el peso int8 de 650 MB y el requisito de LiteRT-LM permiten ejecutar el modelo en un iPhone 17 Pro con 2,50 GB de memoria pico en GPU o 0,66 GB en CPU, con tiempos prefill de 365,9 y 332,3 tok/s respectivamente, lo que hace viables tareas de procesamiento de notas y mensajes sin conexión.
- Autocompletado y reescritura de texto en aplicaciones Android de gama media: el manifiesto recomienda la ruta CPU en Android de clase 8 GB; en Pixel 8a (Tensor G3) con OpenCL se delegó el grafo completo, de modo que el modelo sirve para corrección de texto y expansión de frases en el propio dispositivo.
- Primer nivel de un asistente de voz o chat offline: TTFT de 0,46 s en GPU (iPhone 17 Pro) y 0,56 s en CPU (Apple M4 Max), con decodificación de 52,7 tok/s y 59,0 tok/s respectivamente, permite respuestas breves con latencia interactiva cuando no hay red.
- Extracción de campos estructurados de documentos breves: con contexto efectivo que exige prompts de 12 a 60 tokens (barrido hermético de prefill 41/41 correcto), el modelo resulta adecuado para preguntas de longitud corta como capitales o datos de formularios, confirmadas con acierto en 6 de 8 preguntas de la prueba de cordura.
- Pruebas de humo y demostraciones de arquitecturas híbridas en el borde: al ser la primera implementación LiteRT de Falcon-H1 con GQA y Mamba2 en todas las capas, sirve para validar la delegación GPU (verificado en Metal de macOS, iPhone 17 Pro, Mali en Pixel 8a y Qualcomm Adreno) antes de escalar a modelos híbridos mayores.
- Generación de texto en entornos aislados de red o con restricciones de privacidad: la inferencia local con LiteRT-LM evita el envío de datos a servidores, aunque el uso comercial queda sujeto a la Falcon LLM License.

## Benchmarks y rendimiento
La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sin embargo, sí aporta mediciones de rendimiento del runtime y una prueba de cordura:

Rendimiento en Apple M4 Max (`litert-lm benchmark`, litert-lm 0.16.0, `-p 256 -d 256 --runs 3 --cache no`):

| Backend | Prefill (256) | Decode | TTFT |
|---|---|---|---|
| GPU (Metal) | 2650 tok/s | 127,5 tok/s | 0,10 s |
| CPU | 473 tok/s | 59,0 tok/s | 0,56 s |

Rendimiento en dispositivo (arranque en frío, ejecuciones únicas, prompt compuesto de 145 tokens):

| Dispositivo | Backend | Prefill | Decode | TTFT | Memoria pico |
|---|---|---|---|---|---|
| iPhone 17 Pro | GPU (Metal) | 365,9 tok/s | 52,7 tok/s | 0,46 s | 2,50 GB |
| iPhone 17 Pro | CPU | 332,3 tok/s | 36,2 tok/s | 0,48 s | 0,66 GB |

Prueba de cordura de 8 preguntas: int8 = float = GPU responden 6/8 con texto casi idéntico; los dos fallos ("merci" y 8×7) son propios del modelo de 0,5B y también ocurren en la gráfica float. La prueba compuesta de calidad en iPhone 17 Pro con Metal arroja 7/8.

## Requisitos de hardware
- VRAM o memoria pico estimada: 0,66 GB en CPU (iPhone 17 Pro), 2,50 GB en GPU Metal (iPhone 17 Pro). El archivo int8 ocupa 650 MB en disco; el repositorio completo, 2,0 GB.
- GPU recomendadas: Apple Silicon (Metal: macOS y iPhone 17 Pro), Arm Mali con OpenCL (Pixel 8a, Tensor G3), Qualcomm Adreno (medición en Galaxy S26).
- Cabida en GPU de consumo: no hay datos de GPU de sobremesa en la información; el archivo de 650 MB es compatible con GPU de portátil y escritorio por tamaño, pero no se ha verificado en tarjetas específicas ni se ha ejecutado en un teléfono la versión reempaquetada el 2026-11-09.
- Opciones de despliegue: LiteRT-LM ≥ 0.15 (el archivo se probó con 0.16.0 y 0.18.0); la corrección de estado compartido entre conversaciones está en v0.20.0. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para el formato `.litertlm`.
- Latencia y throughput: ver tablas de benchmarks; en Android de gama baja la GPU mejora el prefill y el TTFT, no la decodificación, que está limitada por el ancho de banda de memoria.
- Delegación en Pixel 8a: la GPU delegó todos los subgrafos (p. ej. 5366/5366, cero rechazos) con salida correcta.

## Comparativa con modelos similares
La información proporcionada no incluye resultados de modelos comparables de la misma categoría; solo se documenta el modelo base en formato Hugging Face.

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| litert-community/Falcon-H1-0.5B-Instruct | 0,5B | no disponible | Híbrida GQA + Mamba2 (36 capas) | Falcon LLM License | .litertlm | 127,5 tok/s decode (M4 Max GPU); 6/8 cordura |
| tiiuae/Falcon-H1-0.5B-Instruct | 0,5B | no disponible | Híbrida GQA + Mamba2 | Falcon LLM License | safetensors (base) | no disponible |
| Otras alternativas de borde de ~0,5B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Un motor por conversación: en litert-lm 0.18.0, reutilizar un Engine para una segunda conversación reutiliza los tokens de prompt compartidos y no reinicia el estado recurrente. En la prueba descrita, la conversación con instrucción de responder en una palabra devolvió frases completas sobre el mismo Engine. Debe crearse un Engine nuevo para cada conversación; el error se corrigió en el commit e1f86b05 del 3 de noviembre de 2026, presente en v0.20.0, pero este modelo no se probó con Engine compartido en v0.20.0.
- Token `<|pad|>` prohibido en el prompt: en fragmentos de prefill de 2 a 1024 tokens, la rama Mamba2 de cada capa interpreta ese token (id 0) como relleno.
- El archivo publicado (reempaquetado el 2026-11-09) no se ha ejecutado en un teléfono; las mediciones en dispositivo corresponden a la versión anterior.
- Riesgo de alucinación y límites de capacidad propios de un modelo de 0,5B: falla en preguntas sencillas (8×7) y la model card no aporta evaluaciones estándar de calidad.
- Idiomas soportados no documentados.
- Licencia Falcon LLM License (other): el uso comercial está sujeto a los términos de TII; hay que revisar el enlace de licencia antes de producir.
- Requiere LiteRT-LM ≥ 0.15; el formato `.litertlm` limita las opciones de despliegue fuera del ecosistema LiteRT.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El modelo es una conversión de terceros (litert-community), no un lanzamiento oficial de TII.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/litert-community/Falcon-H1-0.5B-Instruct
- Modelo base: https://huggingface.co/tiiuae/Falcon-H1-0.5B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Términos de la licencia Falcon: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- Informe de incidencia sobre Engine compartido: https://github.com/google-ai-edge/LiteRT-LM/issues/3165
- Commit con la corrección del estado recurrente: https://github.com/google-ai-edge/LiteRT-LM/commit/e1f86b05bf8a731331622a2622440e9f93d9a9f5
- Versión 0.20.0 de LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/releases/tag/v0.20.0
