# desert-ant-labs/title

## Resumen

Title es un modelo de lenguaje especializado en la generación automática de títulos y descripciones breves para cualquier pasaje de texto. Lo desarrolla Desert Ant Labs y forma parte de su suite de modelos on-device para plataformas Apple (iOS, macOS, tvOS, visionOS) y Android. El modelo resuelve un problema muy concreto: producir un título factual de entre 3 y 8 palabras y una descripción de una o dos frases para un fragmento de texto, con un registro deliberadamente plano, sin emojis, hashtags ni clickbait, y con una descripción que identifique ese pasaje concreto y no su tema genérico.

Técnicamente, Title es un modelo de 352.379.904 parámetros (aproximadamente 352 millones) basado en la arquitectura GraniteMoEHybrid, según los tags del repositorio. Se distribuye en dos formatos: pesos safetensors cuantizados a 6 bits para MLX en plataformas Apple, y un bundle LiteRT-LM en int8 para Android. La longitud de contexto efectiva es de 1.280 tokens, con un límite de generación de 96 tokens por respuesta.

Su relevancia actual radica en el despliegue on-device: el modelo se ejecuta en la GPU mediante MLX en Apple y en la CPU mediante LiteRT-LM en Android, sin necesidad de conexión a un servidor. El modelo está fine-tuneado sobre clips de transcripción, aunque según la model card también funciona razonablemente bien con párrafos de noticias, descripciones de productos y correos electrónicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GraniteMoEHybrid |
| Parámetros totales | 352.379.904 |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.280 tokens |
| Tipos de cuantización | 6 bits (MLX/safetensors), int8 (LiteRT-LM) |
| Idiomas soportados | Multilingüe |
| Licencia | desert-ant-labs-source-available (other) |
| Formato de pesos | safetensors (MLX), litertlm (LiteRT-LM) |

## Arquitectura y entrenamiento

Title emplea la arquitectura GraniteMoEHybrid, una variante de mezcla de expertos híbrida. El dato de parámetros totales (352 millones) procede de los safetensors del repositorio; el número de parámetros activos por token no está disponible en la información proporcionada. El modelo se distribuye cuantizado a 6 bits en el formato MLX para Apple y en int8 dentro del bundle LiteRT-LM para Android, que incluye además el tokenizador y los metadatos de tokens de parada.

Según la model card, el modelo está fine-tuneado sobre clips de transcripción, con una plantilla de chat específica contra la que se entrenó el fine-tune. El autor advierte explícitamente que debe mantenerse la plantilla de chat tal como se distribuye, ya que una plantilla diferente cambia la tarea que realiza el modelo. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El tokenizador es BPE a nivel de byte con merges.

## Capacidades

- Generación de títulos factuales de 3 a 8 palabras, sin puntuación final.
- Generación de descripciones de una o dos frases que identifican el pasaje concreto.
- Generación de tarjetas (título y descripción) en el idioma del pasaje de entrada.
- Procesamiento de clips de transcripción, párrafos de noticias, descripciones de productos y correos electrónicos.
- Ejecución on-device: GPU vía MLX en Apple, CPU vía LiteRT-LM en Android.
- Gestión de lotes de clips mediante `cards(for:)`, que devuelve las tarjetas alineadas por índice con los clips de entrada.
- Soporte multilingüe declarado, aunque el rendimiento varía notablemente según el sistema de escritura (véanse limitaciones).
- No se menciona soporte de tool calling, function calling, agentes ni modo de razonamiento en la información disponible.

## Casos de uso

- **Titulación automática de vídeos y podcasts**: el modelo está fine-tuneado sobre clips de transcripción, por lo que puede generar un título y una descripción para cada clip de un vídeo largo. La API `cards(for:)` procesa los clips en orden y devuelve las tarjetas alineadas por índice, lo que simplifica la integración en editores de vídeo.
- **Resumen de correos electrónicos en el cliente de correo**: al ejecutarse on-device, el modelo puede generar una línea de asunto y una descripción breve de un correo sin enviar el contenido a un servidor, lo que resulta adecuado para aplicaciones con requisitos de privacidad estrictos.
- **Descripciones de producto en aplicaciones de comercio**: para párrafos descriptivos de productos, el modelo genera una descripción de una o dos frases con registro plano y sin clickbait, útil para fichas de catálogo generadas automáticamente.
- **Titulación de artículos y párrafos de noticias**: el modelo produce títulos factuales de 3 a 8 palabras para párrafos de noticias, adecuado para agregadores o lectores de RSS que necesiten encabezados consistentes.
- **Generación de tarjetas en aplicaciones de notas**: en una app de notas o de transcripción, el modelo puede generar un título y una descripción para cada nota o fragmento de transcripción, con la ventaja de que el procesamiento ocurre en el dispositivo y no requiere conectividad.
- **Procesamiento por lotes de transcripciones en Android**: con un rendimiento medido de 1,20 s por tarjeta en CPU en un Nothing Phone (3) para 220 clips de transcripción, el modelo es viable para procesar lotes de transcripciones en segundo plano en dispositivos Android de gama media-alta.
- **Titulación de contenido en apps Apple multiplataforma**: al ejecutarse sobre MLX en iOS, macOS, tvOS y visionOS, el modelo puede integrarse en aplicaciones de la misma familia para titular contenido de forma coherente en todos los dispositivos.

## Benchmarks y rendimiento

La información proporcionada incluye un dato de rendimiento medido, pero no benchmarks estándar de calidad (MMLU, HumanEval, GSM8K, etc.).

| Métrica | Valor | Condiciones |
|---|---|---|
| Latencia por tarjeta (Android, CPU) | 1,20 s de mediana | Nothing Phone (3), 220 clips de transcripción, excluyendo carga del modelo |
| Tasa de éxito en clips con escritura latina | 99,4% | 180 clips, ambos campos generados |
| Tasa de éxito en clips con escritura no latina | 17,5% | 40 clips, ambos campos generados |
| Uso de memoria en Android (ARM64) | ~720 MB | Bundle LiteRT-LM (364 MB) más caché de pesos en CPU |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el modelo tiene 352 millones de parámetros. A 6 bits, los pesos ocupan aproximadamente 264 MB; a int8, unos 352 MB. El bundle LiteRT-LM completo es de 364 MB y, junto con la caché de pesos en CPU, ocupó unos 720 MB en ARM64.
- **GPU recomendadas**: en Apple, el modelo se ejecuta en la GPU mediante MLX en cualquier dispositivo compatible con Metal (iPhone, iPad, Mac, Apple TV, Vision Pro). En Android, la ejecución es en CPU mediante LiteRT-LM, por lo que no requiere GPU dedicada.
- **Cabe en GPU de consumo**: sí, con amplio margen. Los pesos a 6 bits caben en cualquier GPU de consumo con más de 1 GB de VRAM, aunque el despliegue previsto es on-device, no en servidores.
- **Opciones de despliegue**: MLX (Apple), LiteRT-LM (Android), a través de los SDK Swift y Kotlin de Desert Ant Labs (`ai.desertant:title` en Kotlin, producto `Title` en Swift). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: 1,20 s de mediana por tarjeta en CPU Android (Nothing Phone (3)). Las generaciones en paralelo no son más rápidas, ya que una sola generación ya satura la GPU; además, en un teléfono añaden calor y provocan throttling durante vídeos largos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (titulación y descripción on-device) en la documentación proporcionada. Los modelos de propósito general de tamaño similar (por ejemplo, en el rango de 300 a 500 millones de parámetros) no están documentados en esta información, por lo que la comparativa no está disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Title | 352 M | 1.280 tokens | source-available | Hugging Face, SDK Swift/Kotlin |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo a veces abre una descripción con una frase de relleno que su propia instrucción prohíbe; el autor recomienda revisar cada tarjeta antes de mostrarla a un usuario.
- Puede equivocarse en detalles con prosa general; es más preciso con clips de transcripción, párrafos de noticias, descripciones de productos y correos electrónicos.
- Con entradas inusuales, puede seguir generando hasta alcanzar el límite de tokens de respuesta (96 por defecto); en Swift se puede ajustar con `maxTokens`.
- El rendimiento multilingüe es muy desigual: en el benchmark de Android, el 99,4% de los clips con escritura latina produjeron ambos campos, frente al 17,5% de los clips con escritura no latina.
- La licencia es `desert-ant-labs-source-available`, una licencia de tipo "other" con enlace a https://license.desertant.com/; no es una licencia de código abierto estándar, por lo que deben revisarse las condiciones antes de un uso comercial.
- Debe mantenerse la plantilla de chat tal como se distribuye; una plantilla diferente cambia la tarea que realiza el modelo.
- En iOS, es necesario llamar a `suspend()` antes de que la app pase a segundo plano y a `resume()` al volver, ya que iOS revoca el acceso a la GPU en segundo plano.
- El parser de la respuesta debe ser tolerante: el modelo a veces se desvía del formato de dos líneas etiquetadas (`TITLE:` y `DESC:`).
- No se dispone de información sobre sesgos conocidos del modelo en la documentación proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/title
- Pesos v0.2.0: https://huggingface.co/desert-ant-labs/title/tree/v0.2.0
- Licencia: https://license.desertant.com/
- Repositorio del SDK (desert-ant-core): https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación del modelo en el repositorio: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/title.md
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
