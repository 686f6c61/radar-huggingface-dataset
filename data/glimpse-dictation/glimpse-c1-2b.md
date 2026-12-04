# Glimpse-Dictation/Glimpse-C1-2B

## Resumen

Glimpse C1 2B es un adaptador LoRA especializado en la limpieza de dictado por voz, desarrollado por Glimpse-Dictation para su aplicación Glimpse. El modelo transforma transcripciones en bruto en texto limpio y bien puntuado: elimina muletillas y falsos arranques, resuelve autocorrecciones del hablante, aplica puntuación y obedece comandos dictados como "haz esto una lista con viñetas". Está pensado para ejecutarse íntegramente en el dispositivo del usuario, sin enviar audio ni texto a servidores externos.

El adaptador se monta sobre Ternary Bonsai 2 2B de PrismML, un modelo ternario derivado de Qwen3.5 con cuantización de 2 bits en formato MLX. El resultado es un modelo de 1.882.232.640 parámetros que ocupa 0,6 GB en el repositorio, lo que permite inferencia local en hardware de consumo. La versión actual del adaptador es C1.2, publicada en noviembre de 2026 y entrenada específicamente con el prompt de limpieza de Glimpse.

La relevancia del modelo radica en su especialización estrecha: no es un modelo conversacional generalista, sino una pieza de un pipeline de dictado que compite directamente con soluciones propietarias como Superwhisper S1-mini o Apple Intelligence en tareas de limpieza de texto hablado, con un rendimiento superior en las pruebas publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Ternary Bonsai 2 2B, derivado de Qwen3.5) con adaptador LoRA |
| Parametros totales | 1.882.232.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits ternario (MLX) en el modelo base; el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponible oficialmente; el autor reporta pruebas en 24 idiomas y un conjunto de evaluación no ingles de 55 casos |
| Licencia | glimpse-c1 para el adaptador; Apache 2.0 para los ficheros del modelo base |
| Formato de pesos | safetensors (adapter.safetensors y model.safetensors) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Ternary Bonsai 2 2B, un modelo ternario de PrismML derivado de Qwen3.5 y cuantizado a 2 bits en formato MLX. El adaptador se distribuye con alpha y r plegados en la matriz B, de modo que se aplica directamente sobre los pesos del modelo base. Los tensores de visión del modelo original se han eliminado, por lo que la distribución resultante es solo de texto.

El entrenamiento se realizó con el prompt de limpieza propietario de Glimpse, con la transcripción del usuario envuelta en etiquetas transcript. El autor advierte que con otros prompts los resultados son peores. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La evaluación se hizo sobre 535 dictados reales retenidos, comparando contra la limpieza de un editor humano, y mediante jueces ciegos que compararon versiones sucesivas: C1.2 frente a C1.1 en 316 casos (preferida 84 a 73, con 28 errores de significado frente a 48) y C1.1 frente a C1 en 606 casos (preferida 185 a 98).

## Capacidades

- Limpieza de dictado: eliminación de muletillas, falsos arranques y repeticiones.
- Resolución de autocorrecciones: convierte "a las dos, no, en realidad a las tres" en "a las tres".
- Puntuación automática: inserta signos de puntuación en las posiciones correctas.
- Comandos hablados: interpreta instrucciones como "convierte esto en una lista con viñetas" y las aplica.
- Modos de escritura: sigue instrucciones de estilo, desde un correo formal hasta un mensaje de chat rápido.
- Multilingüe: el autor reporta evaluación en 24 idiomas y un conjunto específico de 55 casos no ingleses.
- Ejecución en dispositivo: diseñado para Mac (Metal) y Windows (Vulkan) dentro de la aplicación Glimpse.
- No soporta tool calling, function calling ni razonamiento multi-paso; no es un modelo de chat.

## Casos de uso

- Dictado en herramientas de productividad: el modelo limpia la transcripción de voz antes de insertarla en un correo, un documento o un mensaje, eliminando muletillas y aplicando puntuación sin intervención del usuario.
- Notas de reuniones: convierte intervenciones habladas desordenadas en texto legible con autocorrecciones resueltas, adecuado porque el modelo está entrenado específicamente con habla real y no con texto escrito.
- Accesibilidad: personas con dificultades motoras que dictan en lugar de teclear obtienen texto limpio y puntuado en local, sin depender de servicios en la nube.
- Redacción de mensajes rápidos: el modo de escritura permite dictar un mensaje informal y obtener un texto conciso y bien formateado para chat.
- Documentación técnica por voz: el comando de lista con viñetas permite dictar pasos de un procedimiento y obtener una lista estructurada directamente.
- Privacidad en entornos sensibles: al ejecutarse en el dispositivo, es apto para profesionales que dictan información confidencial (sanidad, legal, finanzas) sin enviar datos a terceros.
- Limpieza por lotes de transcripciones: integrado en un pipeline local, puede procesar transcripciones de audio ya generadas para normalizar su formato antes de archivarlas.

## Benchmarks y rendimiento

Resultados publicados por el autor en la suite de limpieza de Glimpse, ejecutados en un M2 Pro con el prompt recomendado de cada modelo:

| Modelo | Suite de limpieza (171) | Autocorrecciones (24) | Habla en bruto (52) | No ingles (55) |
|---|---|---|---|---|
| Glimpse C1 2B (C1 inicial) | 162 | 22 | 47 | 54 |
| Superwhisper S1-mini | 123 | 20 | 39 | 35 |
| SimpleWords v2 | 118 | 15 | 24 | 40 |
| Apple Intelligence | 114 | 15 | 27 | 36 |
| Bonsai 2B sin entrenar | 88 | 1 | 15 | 33 |

Evolución de versiones del adaptador:

| Version | Suite de limpieza (171) | Autocorrecciones (24) | Habla en bruto (52) | No ingles (55) | Muletillas eliminadas | Palabras reales cortadas |
|---|---|---|---|---|---|---|
| C1.2 (actual) | 159 | 21 | 46 | 54 | 74,6% | 0,55% |
| C1.1 | 160 | 22 | 44 | 54 | 71,0% | 0,75% |
| C1 | 162 | 22 | 47 | 54 | 53,5% | 0,71% |

Una limpieza típica tarda 0,27 s en un M2 Pro. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,6 GB y el modelo base está cuantizado a 2 bits, por lo que la inferencia cabe holgadamente en GPUs de consumo con 4-8 GB de memoria.
- GPU recomendadas: Apple Silicon (M2 Pro o superior, vía Metal) y GPUs de Windows con soporte Vulkan; no se especifican modelos concretos de NVIDIA o AMD.
- Cabe en GPU de consumo: sí, gracias a la cuantización ternaria de 2 bits del modelo base.
- Opciones de despliegue: la aplicación Glimpse en Mac (Metal) y Windows (Vulkan); el adaptador se distribuye en safetensors para su uso con el runtime de MLX del modelo base.
- Latencia: 0,27 s por limpieza típica en un M2 Pro según el autor. No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Suite de limpieza (171) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glimpse C1 2B | 1,88 B | no disponible | 162 | glimpse-c1 (adaptador) + Apache 2.0 (base) | Hugging Face, app Glimpse |
| Superwhisper S1-mini | no disponible | no disponible | 123 | propietaria | producto comercial |
| SimpleWords v2 | no disponible | no disponible | 118 | no disponible | no disponible |
| Apple Intelligence | no disponible | no disponible | 114 | propietaria | integrado en macOS/iOS |

## Limitaciones y advertencias

- Es un modelo de 2B: los dictados largos o muy enrevesados pueden devolver una corrección omitida o conservar una frase que debería eliminarse.
- Los modos de escritura se siguen en aproximadamente el 80% de los casos retenidos.
- Está ajustado para limpieza de dictado; no es un modelo de chat y su uso fuera de ese dominio produce resultados deficientes.
- La puntuación empeora ligeramente en C1.2 cuando la transcripción llega sin ningún signo de puntuación.
- Está entrenado con el prompt de limpieza de Glimpse; con otros prompts se esperan resultados peores.
- La licencia del adaptador permite uso gratuito a través de la app Glimpse, incluido trabajo comercial, y uso personal en dispositivos propios; distribuirlo en otro producto, alojarlo, compartirlo, otros usos comerciales o entrenar con sus salidas requiere permiso escrito de Glimpse.
- No se han publicado datos sobre sesgos, riesgo de alucinación ni comportamiento fuera de los conjuntos de evaluación del autor.
- No se especifican la longitud de contexto ni la lista oficial de idiomas soportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Glimpse-Dictation/Glimpse-C1-2B
- Modelo base Ternary Bonsai 2 2B: https://huggingface.co/prism-ml/Ternary-Bonsai-2-2B-mlx-2bit
- Anuncio del modelo C1: https://tryglimpse.cc/blog/c1-cleanup-model
- Aplicación Glimpse: https://tryglimpse.cc
- Licencia del adaptador: https://huggingface.co/Glimpse-Dictation/Glimpse-C1-2B/blob/main/LICENSE-C1.md
- Versión C1.2: https://huggingface.co/Glimpse-Dictation/Glimpse-C1-2B/tree/5d79ce62394e9ba1b2c0dbe77dd20bd3551daa7a
- Versión C1.1: https://huggingface.co/Glimpse-Dictation/Glimpse-C1-2B/tree/5edd492637fe4098df74fec4959d82f72b56a932
- Versión C1: https://huggingface.co/Glimpse-Dictation/Glimpse-C1-2B/tree/d424cc981fa7817f2d677533bd5fa01f625fa195
