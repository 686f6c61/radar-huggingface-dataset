# experimentalmachines/SmolLM2-135M-Instruct-q8kv-ExecuTorch

## Resumen

SmolLM2-135M-Instruct-q8kv-ExecuTorch es una conversión cuantizada del modelo instructivo SmolLM2-135M de Hugging Face, empaquetada en formato ExecuTorch (`.pte`) para ejecución en CPU mediante el backend XNNPACK, orientada a dispositivos Android y despliegue on-device. La peculiaridad de esta release es que la caché KV se almacena en 8 bits en lugar de 32, lo que reduce el ancho de memoria durante la generación sin modificar los pesos de 4 bits (8da4w con GPTQ) ya presentes en la versión de caché de 32 bits del mismo autor.

El modelo base es un transformer decoder de 135 millones de parámetros con ventana de 2.048 tokens en su versión original; esta conversión ofrece cinco archivos `.pte` con ventanas fijas de 2k, 4k, 8k, 16k y 32k tokens. El interés práctico es la eficiencia en memoria y velocidad de decodificación en móviles: según el estudio del propio autor sobre otros modelos, la caché de 8 bits generó respuestas entre 1,2 y 3,4 veces más rápido que la de 32 bits con la ventana casi llena.

Se distribuye bajo licencia Apache 2.0, igual que el modelo base, y requiere ExecuTorch 1.5.1 o superior con operadores personalizados (`llama::custom_quantized_sdpa`) y kernels cuantizados. No hay datos publicados sobre descargas ni valoraciones en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (base SmolLM2-135M-Instruct) |
| Parametros totales | 135 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048, 4.096, 8.192, 16.384 y 32.768 tokens segun archivo `.pte` |
| Tipos de cuantizacion | Pesos: 4 bits (8da4w con GPTQ); cache KV: 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` (XNNPACK), 0,11-0,12 GB por archivo; repositorio de 0,6 GB |

## Arquitectura y entrenamiento

El modelo base, SmolLM2-135M-Instruct, es una variante del transformer decoder de 135 millones de parámetros publicada por Hugging Face, adaptada con ajuste instructivo (supervisión y preferencias) para conversación. Esta vacuna no modifica el entrenamiento del modelo base: aplica cuantización de pesos a 4 bits (esquema 8da4w-GPTQ) y sustituye la caché KV de 32 bits por una caché de 8 bits, con el ancho fijo dentro de cada archivo según la ventana de contexto elegida.

Los cinco archivos comparten los mismos pesos (derivados de la revisión `12fd25f77366` del modelo base) y solo difieren en la ventana de caché configurada. La conversión se generó con ExecuTorch 1.5.1, usando el backend XNNPACK para CPU, y según el autor el archivo de 2k presenta un comportamiento muy cercano al fp32 original en las métricas distribucionales medidas (detalladas abajo). No se indica el número de tokens de entrenamiento ni la composición del dataset en la información disponible.

## Capacidades

- Generación de texto en modo instructivo (diálogo de un turno y multiturno) heredada de SmolLM2-135M-Instruct.
- Ejecución totalmente local en CPU vía XNNPACK, dentro de apps Android mediante la librería ExecuTorch (la documentación menciona las apps openweights y ExecuServe).
- Caché KV de 8 bits: reduce el uso de memoria y acelera la escritura de respuestas (1,2 a 3,4 veces la velocidad de la caché de 32 bits según el estudio del autor, con ventana casi llena).
- Cinco perfiles de ventana (2k a 32k) para ajustar el consumo de memoria según el dispositivo.
- Aplicaciones de razonamiento complejo, tool calling o agentes: no documentadas en la información disponible.
- Capacidades de visión o audio: no disponibles.
- Idiomas: no disponibles en los metadatos; heredados del base, que no se detalla aquí.

## Casos de uso

- Asistentes de texto empotrados en apps Android sin conexión: el archivo de 2k (0,11 GB) cabe con holgura y permite responder en local con latencia baja; la caché de 8 bits acelera la generación cuando la ventana se llena.
- Autocompletado o corrección de frases cortas en teclados y editores móviles: la ventana de 2.048 tokens es suficiente para contexto de conversación breve y el ejecutable pesa menos que una aplicación media.
- Clasificación y respuesta a comandos en dispositivos IoT o Raspberry Pi: XNNPACK funciona sobre CPU sin GPU, y el tamaño de 0,11 GB permite almacenamiento en flash limitada.
- Chat de soporte local para documentos largos embebidos: los archivos de 16k y 32k permiten mantener en contexto manuales o transcripciones extensas sin salir del terminal.
- Prototipado y pruebas de integración de modelos con ExecuTorch en entornos CI: el formato `.pte` y el requisito de 1.5.1 o superior facilitan testear la aplicación en x86 antes de desplegar en Android.
- Base para conversión a otros formatos o investigación sobre cuantización de caché KV: el autor publica métricas de fidelidad (KL y conservación del primer token) que sirven de referencia metodológica.

## Benchmarks y rendimiento

El autor publica una comparación distribucional (no de precisión en tareas) entre la caché de 8 bits y la de 32 bits, medida en x86 con ExecuTorch 1.5.1 sobre 141 prompts retenidos (primer token) y 1.326 tokens a lo largo de las propias respuestas del modelo original (fp32).

| Metrica | Cache 8 bits | Cache 32 bits |
|---|---|---|
| Primer token del original conservado (held-out) | 85,8 % | 87,9 % |
| KL media (held-out) | 0,183 | 0,183 |
| Token del original conservado en respuestas | 81,1 % | 82,6 % |
| KL media en respuestas | 0,180 | 0,179 |

La tabla de comparación de los archivos indica que el primer token del original se conserva en los 4 casos de 4 evaluados por archivo. No hay benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el propio autor advierte que estas cifras no miden precisión en tareas. Tampoco hay mediciones de velocidad ni memoria realizadas en teléfono para estos archivos concretos.

## Requisitos de hardware

- Tamaño en disco: 0,11 GB por archivo (0,12 GB para el de 32k); repositorio completo de 0,6 GB.
- RAM durante la inferencia: no publicada; con pesos de 4 bits y caché de 8 bits, el consumo es notablemente menor que con caché de 32 bits (el autor señala "menos memoria", sin cifra exacta).
- Ejecución: CPU con backend XNNPACK; no requiere GPU. Compatible con dispositivos Android (etiqueta `android`).
- GPU recomendadas: no aplica; el paquete está pensado para CPU. No se ofrecen versiones para CUDA, ROCm ni Metal.
- Cabe en cualquier dispositivo con CPU moderna y al menos 1 GB de RAM libre; funciona en gamas bajas de móvil, Raspberry Pi o similares.
- Requisitos de software: ExecuTorch 1.5.1 o superior, con los operadores personalizados `llama::custom_quantized_sdpa` y kernels cuantizados. El autor confirma ejecución en x86 con 1.6.0 y 1.7.0 para cinco archivos de esta familia y modelo.
- Opciones de despliegue: apps openweights (openweights en GitHub) y ExecuServe para Android; en ExecuServe el nombre corto del modelo termina en `-q8kv`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos en dispositivo. Como referencia, el estudio del autor sobre otros cuatro modelos da entre 1,2 y 3,4 veces la velocidad de escritura de respuesta frente a la caché de 32 bits, con mayores ganancias en ventanas más largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Comentario |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct-q8kv-ExecuTorch | 135 M | 2k a 32k (segun archivo) | ExecuTorch `.pte` | Apache 2.0 | Objetivo: Android / CPU XNNPACK |
| SmolLM2-135M-Instruct-ExecuTorch (mismo autor, cache 32 bits) | 135 M | 2k a 32k (segun archivo) | ExecuTorch `.pte` | Apache 2.0 | Mismos pesos 4 bits; caché más pesada y lenta |
| SmolLM2-135M-Instruct (original HF) | 135 M | 2.048 | safetensors (fp32/bf16) | Apache 2.0 | Referencia de calidad; no optimizado para móvil |
| Otros LLM on-device en ExecuTorch (familia del autor) | no disponible | no disponible | ExecuTorch `.pte` | Apache 2.0 | El estudio del autor cubre cuatro modelos adicionales, no listados |

La comparativa se limita a la información pública disponible: no hay datos de rendimiento en tareas para contrastar con alternativas de 0,1-0,5 mil millones de parámetros.

## Limitaciones y advertencias

- Modelo pequeño: con 135 millones de parámetros, la calidad en razonamiento, código y matemáticas es limitada; el propio autor califica las métricas publicadas como distribucionales y no como precisión en tareas.
- Ventana fija por archivo: el ancho de la caché está embebido en cada `.pte`; no se puede cambiar en tiempo de ejecución, por lo que hay que elegir el archivo correcto antes de desplegar.
- Calidad ligeramente inferior a la versión de 32 bits: se pierde aproximadamente un 2 % de tokens del original respecto a la caché de 32 bits en los conjuntos medidos (85,8 % frente a 87,9 % en el primer token).
- Requisito de versión: ExecuTorch 1.5.1 o superior con operadores personalizados y kernels cuantizados; versiones anteriores no son compatibles.
- Idiomas: no disponibles en la ficha; no se ha verificado cobertura multilingüe más allá del inglés.
- Riesgo de alucinación: inherente a un modelo de este tamaño sin datos de evaluación publicados.
- Sesgos: no documentados por el autor; heredados del modelo base sin auditoría publicada aquí.
- Uso comercial permitido por Apache 2.0, pero conviene revisar los términos del modelo base si se redistribuye.
- No apto para cargas donde se exija precisión demostrada en tareas: el autor no publica benchmarks de tareas y no hay mediciones en teléfono.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/experimentalmachines/SmolLM2-135M-Instruct-q8kv-ExecuTorch
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Version del mismo autor con cache de 32 bits: https://huggingface.co/experimentalmachines/SmolLM2-135M-Instruct-ExecuTorch
- Estudio de caché KV del autor: https://experimentalmachines.org/experiments/kv-cache-apps/
- App Android openweights: https://github.com/alpharomercoma/openweights
