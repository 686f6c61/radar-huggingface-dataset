# experimentalmachines/Qwen2.5-1.5B-Instruct-q8kv-ExecuTorch

## Resumen

Qwen2.5-1.5B-Instruct-q8kv-ExecuTorch es una distribución lista para inferencia en dispositivo (*on-device*) del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicada por el usuario experimentalmachines. Empaqueta el modelo en formato ExecuTorch (`.pte`) para ejecución en CPU mediante XNNPACK, con pesos cuantizados a 4 bits (esquema 8da4w con GPTQ) y una caché KV almacenada en 8 bits en lugar de 32. El objetivo es reducir la huella de memoria y acelerar la generación en terminales Android sin GPU dedicada.

Los archivos cubren ventanas de contexto de 2k, 4k, 8k, 16k y 32k tokens, con tamaños entre 1,11 y 1,17 GB, lo que permite elegir el compromiso entre longitud de contexto y memoria. El autor advierte explícitamente de que la cuantización de la caché KV a 8 bits degrada la calidad por encima de su umbral interno (KL medio de 0,468 frente a 0,219 con caché de 32 bits), por lo que recomienda los archivos con caché de 32 bits para usos sensibles a la fidelidad.

La relevancia de esta ficha es práctica: muestra un caso real de cuantización agresiva de la caché KV en el ecosistema ExecuTorch, con métricas de fidelidad publicadas y una advertencia honesta sobre sus límites. Es útil para desarrolladores que evalúan si merece la pena sacrificar calidad a cambio de velocidad y memoria en despliegues móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-1.5B-Instruct); empaquetado para ExecuTorch/XNNPACK |
| Parametros totales | 1,5 mil millones (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 o 32.768 tokens según archivo `.pte` |
| Tipos de cuantizacion | Pesos a 4 bits (esquema 8da4w con GPTQ); caché KV a 8 bits; activaciones a 8 bits (según la nomenclatura 8da4w) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pte` (ExecuTorch); tamaño del repositorio 5,6 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parámetros de Alibaba, ajustado para instrucciones. Esta publicación no lo reentrena: lo convierte a ExecuTorch para ejecución en CPU con el backend XNNPACK, aplicando cuantización de pesos a 4 bits (8da4w con GPTQ) y cuantizando la caché KV a 8 bits.

La innovación técnica principal es precisamente la caché KV en 8 bits. El ancho de la caché queda fijado dentro de cada archivo `.pte`, de modo que el usuario elige la ventana deseada (de 2k a 32k tokens) sin cambiar los pesos, que son los mismos que los de la versión con caché de 32 bits. Los archivos requieren ExecuTorch 1.5.1 o superior, con los operadores personalizados de LLM (`llama::custom_quantized_sdpa`) y los kernels cuantizados; el autor indica que cinco de sus archivos de caché de 8 bits, de cinco familias de modelos, también funcionaron en 1.6.0 y 1.7.0 sobre x86. No se detallan datos de entrenamiento ni proceso de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto en modo instrucción, heredada de Qwen2.5-1.5B-Instruct.
- Ejecución completamente en dispositivo sobre CPU (XNNPACK), pensada para Android.
- Ventanas de contexto seleccionables de hasta 32.768 tokens mediante archivos específicos.
- Cuantización de pesos a 4 bits y caché KV a 8 bits para reducir memoria.
- No se documentan en la información proporcionada capacidades de tool calling, agentes, visión, audio ni multilingüismo.
- Compatible con las aplicaciones openweights y ExecuServe en Android (en ExecuServe el nombre corto del modelo termina en `-q8kv`).

## Casos de uso

- Asistentes de chat offline en Android: el modelo corre en CPU con XNNPACK y archivos de ~1,1 GB, apto para escenarios sin conexión o con privacidad estricta donde el texto no debe salir del dispositivo.
- Autocompletado y ayuda a la escritura en aplicaciones móviles: la ventana de 2k o 4k cubre conversaciones y documentos breves con baja latencia.
- Resumen de notas y documentos cortos en el propio terminal: la variante de 8k permite procesar textos de varias páginas sin servidor.
- Clasificación y extracción de información en pipelines locales: generación de etiquetas, respuestas cortas o formularios a partir de texto del usuario, con el modelo como motor de texto.
- Prototipado de aplicaciones ExecuTorch: sirve como referencia para validar el pipeline de exportación, los operadores cuantizados y las apps openweights/ExecuServe.
- Pruebas de compromiso calidad/velocidad: útil para medir el impacto real de la caché KV de 8 bits frente a 32 bits en un dispositivo concreto antes de decidir en producción.
- Educación e investigación sobre cuantización on-device: el autor publica métricas de KL y de coincidencia de tokens que permiten reproducir el análisis de degradación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad frente al modelo original en fp32, medidas en el archivo de 2k sobre x86 con ExecuTorch 1.5.1, con 141 prompts reservados y 1.506 tokens de las respuestas originales:

| Metrica | Cache 8 bits | Cache 32 bits |
|---|---|---|
| Primer token original conservado (held-out) | 70,2 % | 73,8 % |
| KL medio (held-out) | 0,468 | 0,219 |
| Token original conservado en respuestas | 86,9 % | 88,5 % |
| KL medio en respuestas | 0,106 | 0,081 |

El autor señala que el KL medio de 0,468 de la caché de 8 bits supera su límite de calidad de 0,10, mientras que la caché de 32 bits se queda en 0,219. Son métricas de primer token y de distribución, no de precisión en tareas. Respecto a velocidad, los archivos no se han cronometrado en teléfono; en el estudio del autor sobre otros cuatro modelos, la caché de 8 bits escribió respuestas entre 1,2 y 3,4 veces más rápido que la de 32 bits con la ventana casi llena, con mayores ganancias en ventanas largas, y usó menos memoria, mientras que la lectura del prompt tardó lo mismo o algo menos.

## Requisitos de hardware

- Inferencia en CPU con XNNPACK; no requiere GPU. Los archivos `.pte` ocupan entre 1,11 GB (2k y 4k) y 1,17 GB (32k).
- Recomendado para dispositivos Android con al menos ~2 GB de RAM libre, dado el peso del archivo y la caché KV; no se publican cifras exactas de memoria pico.
- Cabe en cualquier móvil o mini-PC moderno y también en portátiles sin GPU; el autor no indica GPU recomendadas porque el despliegue objetivo es CPU.
- Requiere ExecuTorch 1.5.1 o superior con los operadores personalizados de LLM y kernels cuantizados; se ha probado también en 1.6.0 y 1.7.0 sobre x86 en cinco archivos de caché de 8 bits.
- Opciones de despliegue: aplicaciones openweights y ExecuServe (Android) y ejecución mediante ExecuTorch en x86. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.pte` es específico de ExecuTorch.
- Latencia y throughput: no cronometrados en teléfono; como referencia cualitativa, la caché de 8 bits es entre 1,2 y 3,4 veces más rápida escribiendo respuestas que la de 32 bits con ventana casi llena en el estudio del autor sobre otros modelos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-q8kv-ExecuTorch (este) | 1,5 B | hasta 32.768 (por archivo) | `.pte` (ExecuTorch) | Apache 2.0 | Pesos 4 bits, caché KV 8 bits; calidad degradada frente a caché 32 bits |
| Qwen2.5-1.5B-Instruct-ExecuTorch (mismo autor) | 1,5 B | hasta 32.768 | `.pte` | Apache 2.0 | Mismos pesos 4 bits con caché KV de 32 bits; KL medio 0,219 frente a 0,468 |
| Qwen2.5-1.5B-Instruct (original) | 1,5 B | 32.768 | safetensors | Apache 2.0 | Modelo base en fp32/bf16; referencia de calidad, no optimizado para CPU móvil |
| Otros modelos CPU de ~1-2 B en ExecuTorch | no disponible | no disponible | `.pte` | variable | El autor menciona cuatro modelos adicionales en su estudio, sin detallarlos aquí |

## Limitaciones y advertencias

- La caché KV de 8 bits degrada la calidad por encima del umbral interno del autor: KL medio de 0,468 frente a 0,219 con caché de 32 bits, frente a un límite de 0,10. El propio autor recomienda los archivos de 32 bits cuando importe la fidelidad.
- Las métricas publicadas son de primer token y de distribución, no de precisión en tareas; no hay benchmarks estándar que respalden el rendimiento en producción.
- El ancho de la caché está fijado en cada archivo, por lo que cambiar de ventana implica cambiar de archivo; no hay ajuste dinámico.
- El modelo base es de 1,5 mil millones de parámetros: capacidad limitada para razonamiento complejo, matemáticas avanzadas y tareas de varios pasos.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos en la información proporcionada, pero al ser un modelo de lenguaje pequeño conviene validar sus salidas en usos críticos.
- La licencia Apache 2.0 permite uso comercial, siempre que se respeten los términos del modelo base; los archivos de licencia upstream se incluyen sin cambios.
- Requiere ExecuTorch 1.5.1 o superior y los operadores personalizados de LLM y kernels cuantizados; versiones anteriores o entornos sin esos operadores no funcionarán.
- Los archivos no se han cronometrado en teléfono, así que las cifras de velocidad son extrapolaciones del estudio del autor sobre otros cuatro modelos.

## Enlaces

- Hugging Face: https://huggingface.co/experimentalmachines/Qwen2.5-1.5B-Instruct-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Versión con caché de 32 bits: https://huggingface.co/experimentalmachines/Qwen2.5-1.5B-Instruct-ExecuTorch
- Estudio del autor sobre caché KV: https://experimentalmachines.org/experiments/kv-cache-apps/
- Aplicación openweights: https://github.com/alpharomercoma/openweights
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/blob/main/LICENSE
