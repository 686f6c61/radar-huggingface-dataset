# experimentalmachines/LFM3-1.7B-q8kv-ExecuTorch

## Resumen

LFM3-1.7B-q8kv-ExecuTorch es una distribución cuantizada del modelo LiquidAI/LFM3-1.7B preparada por experimentalmachines para ejecutarse en dispositivo (on-device) sobre Android mediante el runtime ExecuTorch con backend XNNPACK. Reproduce la variante de pesos 4 bits (8da4w GPTQ) de la release previa con caché KV de 32 bits, pero almacena la caché KV en 8 bits en lugar de 32, lo que reduce la huella de memoria y acelera la escritura de respuestas con ventanas de contexto casi llenas.

El modelo está pensado para inferencia de texto en CPU de dispositivos móviles: cada archivo .pte fija el ancho de ventana de contexto (desde 2.048 hasta 32.768 tokens) y ronda los 1,24-1,27 GB. El repositorio ocupa 6,3 GB en total al incluir las cinco variantes de ventana.

La relevancia de esta release es práctica: permite ejecutar un modelo de 1.700 millones de parámetros en teléfonos sin GPU dedicada, con un compromiso controlado de calidad frente al modelo original y una mejora medida de 1,2x a 3,4x en velocidad de generación con caché de 8 bits frente a la de 32 bits en el estudio del autor sobre otros cuatro modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la model card de esta derivada (heredada de LiquidAI/LFM3-1.7B; no se detalla) |
| Parametros totales | 1.700 millones (según el nombre del modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 y 32.768 tokens según el archivo .pte elegido |
| Tipos de cuantizacion | Pesos 4 bits con GPTQ (esquema 8da4w); caché KV en 8 bits; kernels cuantizados XNNPACK |
| Idiomas soportados | No disponible |
| Licencia | lfm1.0 (licencia "other" en el hub, con archivo LICENSE incluido sin cambios) |
| Formato de pesos | ExecuTorch `.pte` (cinco archivos: 2k, 4k, 8k, 16k y 32k) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el proceso de entrenamiento de esta derivada; solo indica que es una cuantización de LiquidAI/LFM3-1.7B en la revisión `ac2586a34f1a`. El pipeline de conversión parte de los pesos 4 bits GPTQ (8da4w) ya empleados en la release con caché de 32 bits, y sustituye el almacenamiento de la caché KV por enteros de 8 bits con ancho fijo dentro de cada archivo `.pte`. Cada variante fija simultáneamente el tamaño de ventana de contexto.

El runtime requerido es ExecuTorch 1.5.1 con los custom ops de LLM (`llama::custom_quantized_sdpa`) y los kernels cuantizados. El autor reporta que, en un estudio con otros cuatro modelos, la caché de 8 bits escribió respuestas entre 1,2 y 3,4 veces más rápido que la de 32 bits con la ventana casi llena, con mayores ganancias a mayor longitud de ventana, además de menor uso de memoria y un tiempo de lectura del prompt similar o ligeramente inferior.

## Capacidades

- Generación de texto autoregresiva en CPU de dispositivo (backend XNNPACK), con cinco anchos de ventana seleccionables según la memoria y la longitud de contexto necesarias.
- Soporte de tool calling: la verificación de calidad del autor comparó cada archivo con el modelo original en varios prompts de tool calling, manteniendo el primer token original en 12 de 12 casos.
- Ejecución en Android mediante las aplicaciones openweights y ExecuServe, que incluyen los kernels cuantizados requeridos; en ExecuServe el nombre corto del modelo termina en `-q8kv`.
- Ahorro de memoria y mayor velocidad de decodificación gracias a la caché KV de 8 bits, especialmente con ventanas largas.
- Capacidades de razonamiento, código, matemáticas o multilingüismo: no disponibles en la información proporcionada.
- Modo de pensamiento, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes de texto integrados en aplicaciones Android: el archivo de 2k (1,24 GB) permite ejecutar generación de texto en CPU de teléfono con una ventana de 2.048 tokens, suficiente para conversaciones cortas con prompts de sistema fijos.
- Chat multi-turno con contexto medio: la variante de 8k (1,25 GB) cubre conversaciones de varias interacciones manteniendo el historial en la caché KV de 8 bits, con menor presión de memoria que la caché de 32 bits.
- Resumen y extracción de información sobre documentos largos: la variante de 16k o 32k (1,25-1,27 GB) permite introducir artículos, informes o transcripciones extensas y operar sin conexión.
- Agentes locales de tool calling: el modelo conserva el comportamiento de tool calling verificado frente al original (12 de 12 primeros tokens iguales), lo que permite construir asistentes que invocan funciones del dispositivo sin enviar datos a la nube.
- Autocompletado y reescritura de texto en editores móviles: la generación con caché de 8 bits es más rápida con la ventana casi llena, un escenario habitual en editores que mantienen contexto acumulado.
- Procesamiento de datos sensibles en local: al ejecutarse en el dispositivo, evita el envío de texto a servidores externos, útil para notas médicas, jurídicas o personales.
- Prototipado de aplicaciones on-device con ExecuTorch: sirve como referencia de integración de un modelo de 1,7B cuantizado en 4 bits con caché KV de 8 bits dentro del ecosistema ExecuTorch 1.5.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la verificación de tool calling (12 de 12 primeros tokens iguales al original en cada archivo) y las ganancias de velocidad de 1,2x a 3,4x en la escritura de respuestas con caché de 8 bits frente a 32 bits observadas en el estudio del autor sobre otros cuatro modelos; no hay mediciones de tiempo específicas para estos archivos en un teléfono.

## Requisitos de hardware

- Huella de los archivos: 1,24 GB (2k y 4k), 1,25 GB (8k y 16k) y 1,27 GB (32k); sumar la memoria de la caché KV en runtime y la del proceso.
- Ejecución en CPU de Android con XNNPACK; no se requiere GPU dedicada.
- Runtime necesario: ExecuTorch 1.5.1 con los custom ops `llama::custom_quantized_sdpa` y kernels cuantizados, disponibles en las apps openweights y ExecuServe.
- GPUs recomendadas: no aplica (objetivo CPU móvil). No se dispone de datos para A100, H100 o RTX 4090.
- Opciones de despliegue: apps Android openweights y ExecuServe; no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el formato es `.pte` específico de ExecuTorch.
- Latencia y throughput: no medidos en teléfono por el autor para estos archivos; solo las ganancias relativas de 1,2x a 3,4x frente a la caché de 32 bits en el estudio con otros modelos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-q8kv-ExecuTorch | 1,7B (4 bits, GPTQ 8da4w) | 2k-32k según archivo | `.pte` / ExecuTorch + XNNPACK | lfm1.0 | Caché KV de 8 bits; 12/12 en tool calling frente al original |
| experimentalmachines/LFM3-1.7B-ExecuTorch | 1,7B (mismos pesos 4 bits) | Mismo set de ventanas | `.pte` / ExecuTorch + XNNPACK | lfm1.0 | Caché KV de 32 bits; 1,2x-3,4x más lento al escribir con ventana casi llena según el autor |
| LiquidAI/LFM3-1.7B | 1,7B | No disponible | Pesos originales | lfm1.0 | Modelo base; la derivada cuantizada mantiene su licencia |

No se han encontrado en la información proporcionada otros modelos comparables de terceros.

## Limitaciones y advertencias

- La caché KV de 8 bits introduce una pérdida de precisión frente a la de 32 bits; solo se ha comprobado en unos pocos prompts de tool calling y no se ha ejecutado una comparación amplia con la versión de 32 bits.
- La ventana de contexto está fijada en cada archivo `.pte`: para cambiar la longitud máxima hay que distribuir el archivo correspondiente, sin posibilidad de ajuste dinámico.
- Dependencia estricta de ExecuTorch 1.5.1 con custom ops específicos (`llama::custom_quantized_sdpa`) y kernels cuantizados; versiones distintas del runtime pueden no cargar los archivos.
- No hay tiempos medidos en teléfono para estos archivos concretos; las cifras de velocidad son extrapoladas de un estudio con otros cuatro modelos.
- Idiomas soportados no documentados en la model card.
- Sesgos y riesgo de alucinación no documentados en la información disponible; al ser un modelo de 1,7B en 4 bits, cabe esperar la calidad limitada propia de ese tamaño.
- Licencia lfm1.0 (categoría "other" en el hub): las condiciones de uso comercial deben consultarse en el archivo LICENSE incluido, que se distribuye sin cambios respecto al modelo base.
- Repositorio recién creado (28 de diciembre de 2026) con 0 descargas y 0 likes: no hay validación de la comunidad ni garantías de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/experimentalmachines/LFM3-1.7B-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Release previa con caché de 32 bits: https://huggingface.co/experimentalmachines/LFM3-1.7B-ExecuTorch
- Estudio del autor sobre caché KV de 8 bits: https://experimentalmachines.org/experiments/kv-cache-apps/
- App openweights: https://github.com/alpharomercoma/openweights
- Archivo de licencia en el repositorio: LICENSE (incluido en el propio repo de Hugging Face)
