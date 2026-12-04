# AbstractFramework/minimax-music3-4bit

## Resumen

minimax-music3-4bit es una versión pre-cuantizada a 4 bits de MiniMaxAI/MiniMax-Music3, un modelo de generación de música a partir de texto que produce canciones con letra cantada o instrumentales de hasta 360 segundos en estéreo a 44,1 kHz. La publica el usuario AbstractFramework (colaborador @lpalbou) mediante la herramienta AbstractMusic, y está pensada exclusivamente para ejecutarse con el runtime MLX en Apple Silicon. El paquete reduce la descarga de 28,6 GB a 9,6 GB.

El modelo no es un checkpoint al uso de Diffusers o Transformers: el runtime de PyTorch no lo lee. Es un paquete completo con cuantización afín de MLX aplicada sobre los pesos publicados, sin reentrenamiento, e incluye el modelo de lenguaje (8,6 B parámetros), el transformer de flujo (2,4 B), el decodificador de profundidad, el codificador de condición, el vocoder y el tokenizador.

Su relevancia radica en que permite generar música de forma local en equipos Apple con memoria unificada moderada: 16,4 GB de pico en modo residente y 9,7 GB en modo escalonado, con una velocidad de 13,6 fotogramas por segundo (frente a 9,0 del modelo original). Es una opción práctica para prototipado musical, creación de bandas sonoras y experimentación con letras cantadas sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo compuesto: modelo de lenguaje autorregresivo + transformer de flujo (difusión) + decodificador de profundidad + vocoder; empaquetado para MLX |
| Parametros totales | 11 B aproximadamente (8,6 B del modelo de lenguaje + 2,4 B del transformer de flujo, más componentes auxiliares) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (grupo 32) en bloques del modelo de lenguaje; embedding de tokens a 8 bits (grupo 64); cabeza de salida en bfloat16 (16.385 filas); transformer de flujo con bloques a 8 bits (grupo 64); capas de entrada, salida y tiempo en bfloat16; resto de componentes sin cambios |
| Idiomas soportados | No disponible (la model card no especifica idiomas; el modelo genera letras cantadas en el idioma que se le proporcione) |
| Licencia | MiniMax-Music3 Community License (uso comercial permitido con condiciones) |
| Formato de pesos | safetensors (cuantización afín MLX) |

## Arquitectura y entrenamiento

MiniMax-Music3 combina un modelo de lenguaje autorregresivo de 8,6 B parámetros con un transformer de flujo de 2,4 B parámetros que actúa como etapa de difusión para generar el audio. A ello se suman un decodificador de profundidad, un codificador de condición, un vocoder y un tokenizador. El modelo de lenguaje genera una representación intermedia condicionada por el texto (caption estructurada y letra) y el transformer de flujo produce la forma de onda final a 44,1 kHz en estéreo. La duración máxima de generación es de 360 segundos.

Esta versión concreta no ha sido reentrenada: se aplicó cuantización afín de MLX sobre los pesos originales (revisión `1b525ccb685ae809f33027c51c351eeb5833cf72`), generada con la herramienta `mlx_package` de AbstractMusic con la receta `4bit`. El modelo de lenguaje mantiene bloques a 4 bits con grupo de 32, el embedding de tokens a 8 bits con grupo de 64 y la cabeza de salida en bfloat16 con las 16.385 filas que lee el muestreador. El transformer de flujo conserva sus bloques a 8 bits (grupo 64) y sus capas de entrada, salida y tiempo en bfloat16. El decodificador de profundidad, el codificador de condición, el vocoder y el tokenizador son copias sin modificar. No se dispone de información sobre el dataset de entrenamiento original ni sobre el proceso de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de música a partir de texto: produce canciones con letra cantada o instrumentales a partir de una caption descriptiva y, opcionalmente, un archivo de letra.
- Duración de hasta 360 segundos por petición, con longitud exacta garantizada (todas las muestras medidas respetaron la duración solicitada).
- Salida de audio estéreo a 44,1 kHz.
- Control de estilo mediante caption estructurada (género, instrumentación, tipo de voz, tempo).
- Sincronización de letra cantada: admite hojas de letra densas, dispersas, con trabalenguas y con números y nombres propios.
- Generación reproducible: acepta semilla (seed) para fijar la variación entre generaciones.
- Ejecución local en Apple Silicon mediante MLX, sin dependencia de servicios en la nube.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo generativo de audio, no un LLM conversacional.
- Sin capacidades de visión ni audio de entrada.

## Casos de uso

- Prototipado musical rápido: un compositor puede generar una maqueta de 30 a 360 segundos con la instrumentación y el estilo descritos en la caption, y usarla como referencia antes de grabar con músicos reales. El modelo cabe en un Mac con 16 GB de memoria unificada en modo residente.
- Creación de bandas sonoras para vídeo y juegos: con 360 segundos de duración máxima y salida estéreo a 44,1 kHz, se pueden generar pistas de fondo completas para tráilers, menús o niveles sin licenciar música de terceros.
- Generación de jingles y cuñas publicitarias: la caption estructurada permite fijar género, instrumentación y tipo de voz, y la letra se pasa como archivo de texto para controlar el mensaje cantado.
- Experimentación con letras cantadas: útil para validar si una letra funciona rítmicamente antes de invertir en producción; la métrica de recall de palabras reconocidas por Whisper permite evaluar la inteligibilidad de la letra generada.
- Investigación en cuantización de modelos generativos de audio: el paquete incluye métricas de fidelidad frente a los pesos publicados (7,6 % de error relativo de logits, 0,93 de solapamiento top-50, 36 dB de SNR de forma de onda) que sirven como referencia para estudiar el impacto de la cuantización a 4 bits.
- Educación y demos interactivas: al ejecutarse localmente en un portátil Apple, permite demostrar generación de música en talleres o clases sin conexión ni coste por API.
- Generación de variaciones con semilla fija: para una misma caption y letra, cambiar la semilla produce variaciones controladas, útil para explorar alternativas de arreglo.

## Benchmarks y rendimiento

Fidelidad frente a los pesos publicados (modelo de lenguaje, teacher-forced sobre 753 posiciones de tres clips de referencia):

| Pesos | Error relativo de logits | Solapamiento top-50 |
|---|---|---|
| minimax-music3-4bit | 7,6 % | 0,93 |
| minimax-music3-8bit | 1,4 % | 0,985 |
| bfloat16 frente a float32 | 0,9 % | 0,997 |

Transformer de flujo con bloques a 8 bits, misma condición y ruido: 36 dB de SNR de forma de onda frente al transformer de flujo en bfloat16 (float32 frente a bfloat16: 30 dB).

Recall de letra (clips de 30 s, caption estructurada y cuatro hojas de letra; recall = proporción de palabras reconocidas por la unión de tres pasadas de Whisper, cota inferior):

| Pesos | Clips | Recall mediano | Rango | Recall >= 0,8 | Sin canto reconocido |
|---|---|---|---|---|---|
| Pesos publicados | 12 | 0,97 | 0,82 a 1,00 | 12 de 12 | 0 de 12 |
| minimax-music3-8bit | 12 | 0,95 | 0,00 a 1,00 | 11 de 12 | 1 de 12 |
| minimax-music3-4bit | 8 | 0,84 | 0,00 a 1,00 | 5 de 8 | 1 de 8 |

Tiempo y memoria (petición de 20 s, misma caption, letra y semilla; pico de memoria según el contador de MLX; `resident` mantiene todos los componentes cargados, `staged` carga el modelo de lenguaje, lo libera y luego carga la etapa de flujo):

| Pesos | Resident: tiempo total | Resident: pico de memoria | Staged: tiempo total | Staged: pico de memoria | Fotogramas por segundo (25 = tiempo real) |
|---|---|---|---|---|---|
| MiniMaxAI/MiniMax-Music3 (publicados) | 112 s | 29,0 GB | 102 s | 17,4 GB | 9,0 |
| minimax-music3-8bit | 105 s | 19,4 GB | 98 s | 10,2 GB | 11,0 |
| minimax-music3-4bit | 92 s | 16,4 GB | 97 s | 9,7 GB | 13,6 |

Mediciones realizadas en un Apple M5 Max con 128 GB, mlx 0.31.2 y AbstractMusic 0.2.0. Son medidas de una sola máquina, no garantías.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,4 GB de pico en modo residente y 9,7 GB en modo escalonado para una petición de 20 s. El paquete pesa 9,6 GB en disco.
- Hardware soportado: exclusivamente Apple Silicon con runtime MLX. No funciona con CUDA, MPS de PyTorch ni CPU a través de PyTorch; el runtime de PyTorch rechaza este paquete.
- ¿Cabe en hardware de consumo? Sí, en equipos Apple Silicon con memoria unificada suficiente (el modo escalonado reduce el pico a menos de 10 GB, por lo que equipos de 16 GB son viables en la práctica).
- Opciones de despliegue: CLI de AbstractMusic (`abstractmusic t2m`) o API de Python mediante `MiniMaxMusic3BackendConfig`. Requiere `pip install "abstractmusic[minimax-music3-mlx]>=0.2.0"`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 92 s para generar 20 s de audio en modo residente (13,6 fotogramas por segundo, donde 25 equivale a tiempo real) en un M5 Max; 97 s en modo escalonado. El modo residente es más rápido pero consume más memoria.
- El paquete fija el runtime, los anchos de bits y el dtype: las opciones `--runtime torch`, `--lm-bits` y `--dtype float32` se rechazan.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Duración de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minimax-music3-4bit | ~11 B (8,6 B LM + 2,4 B flujo) | No disponible | Hasta 360 s, 44,1 kHz estéreo | MiniMax-Music3 Community License | Hugging Face, solo MLX/Apple Silicon |
| MiniMaxAI/MiniMax-Music3 (pesos publicados) | ~11 B | No disponible | Hasta 360 s, 44,1 kHz estéreo | MiniMax-Music3 Community License | Hugging Face, PyTorch (CUDA, MPS, CPU) |
| AbstractFramework/minimax-music3-8bit | ~11 B | No disponible | Hasta 360 s, 44,1 kHz estéreo | MiniMax-Music3 Community License | Hugging Face, solo MLX/Apple Silicon |

No se dispone de datos de benchmarks comparativos con otros modelos de generación de música a texto en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX: no es utilizable en GPUs NVIDIA, AMD ni en CPU mediante PyTorch. El runtime de PyTorch no lee este paquete.
- Pérdida de fidelidad por cuantización: 7,6 % de error relativo de logits y 0,93 de solapamiento top-50 frente a los pesos en bfloat16, frente al 1,4 % y 0,985 de la versión de 8 bits.
- Degradación del recall de letra: recall mediano de 0,84 frente a 0,97 de los pesos publicados; solo 5 de 8 clips alcanzaron recall >= 0,8, y 1 de 8 no produjo canto reconocido. La muestra es pequeña (cuatro casos de letra con dos semillas cada uno), por lo que no permite concluir si la cuantización altera la frecuencia de clips sin voz. Se recomienda generar varias semillas cuando la letra sea importante.
- Riesgo de clips sin canto: aunque se solicite letra, el modelo puede producir una pieza instrumental válida en la tonalidad pedida pero sin voz. Ocurre también con los pesos publicados.
- Licencia con condiciones para uso comercial: un producto o servicio comercial debe mostrar de forma destacada "MiniMax-Music3" en su interfaz de usuario; por encima de 20 millones de USD de ingresos anuales se requiere autorización escrita de MiniMax; un producto o servicio alojado que permita a terceros generar debe mantener salvaguardas contra usos que violen la licencia; se aplica la Política de Uso Aceptable. El texto de la licencia es la autoridad.
- Idiomas soportados no documentados: la model card no especifica qué idiomas maneja la letra cantada.
- Sin datos sobre sesgos del modelo base ni sobre el dataset de entrenamiento original.
- Mediciones de rendimiento realizadas en una única máquina (M5 Max, 128 GB): no deben tomarse como garantía para otros equipos.
- Longitud de contexto del modelo de lenguaje no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractFramework/minimax-music3-4bit
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-Music3
- Versión de 8 bits: https://huggingface.co/AbstractFramework/minimax-music3-8bit
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-Music3/blob/main/LICENSE
- Repositorio AbstractMusic: https://github.com/lpalbou/AbstractMusic
- Documentación de MiniMax-Music3 en AbstractMusic: https://github.com/lpalbou/AbstractMusic/blob/main/docs/minimax-music3.md
- Perfil del autor de la cuantización: https://huggingface.co/lpalbou
