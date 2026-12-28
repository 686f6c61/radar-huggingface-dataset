# MaliosDark/sablina-3M

## Resumen

Sablina 3M es un modelo de lenguaje de 3.081.984 parámetros (aproximadamente 3M) desarrollado por MaliosDark como parte del proyecto Sablina, un tamagotchi basado en ESP32-S3 con funciones de auditoría Wi-Fi. El modelo forma parte de una familia de tres variantes (0,8M, 3M y 5,6M) entrenadas específicamente para generar líneas de personaje y respuestas de terminal/CLI en un dispositivo con recursos muy limitados. La variante 3M es una versión anterior, conservada por el autor como referencia, ya que el firmware actual emplea la versión de 0,8M por dar mejores resultados en pantalla.

Técnicamente es un transformer pequeño con dimensión 256, capa oculta 768, 3 capas, 8 cabezas de atención, vocabulario de 2048 tokens y longitud de contexto de 256 tokens. Se distribuye cuantizado en Q8 en formato llama2.c (versión 2, con cabecera de 256 bytes y escalas por grupo de 64 valores), ocupando aproximadamente 3,1 MB en flash. Su relevancia radica en ser un ejemplo extremo de inferencia totalmente offline en microcontroladores ESP32-S3, con un tokenizador BPE propio entrenado sobre un corpus muy específico (estados de ánimo, saludos y conocimiento de herramientas de auditoría Wi-Fi).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (llama2.c, export version 2, magic `ak42`) |
| Parametros totales | 3.081.984 (~3M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | Q8 (int8 con float scale por grupo de 64 valores; 3,1 MB en flash) |
| Idiomas soportados | No disponibles (corpus propio en inglés, según los ejemplos del README) |
| Licencia | GPL-2.0 |
| Formato de pesos | llama2.c checkpoint binario (`sablina3M.bin`), tokenizer `tok2048.bin` |

Configuración interna: `dim=256`, `hidden_dim=768`, `n_layers=3`, `n_heads=8`, `vocab_size=2048`, `max_seq_len=256`, embeddings de entrada/salida compartidos.

## Arquitectura y entrenamiento

Transformer estándar tipo llama2 con embeddings compartidos entre entrada y salida, normalización RMSNorm y atención multi-cabeza estándar (8 cabezas). No se indica el uso de atención lineal, decodificación especulativa ni técnicas modernas de atención eficiente; la eficiencia proviene del tamaño reducido y de la cuantización int8 con escalas por grupo.

El entrenamiento se realizó sobre un corpus propio del autor compuesto por: estados de ánimo, frases y saludos del personaje tamagotchi; pares de pregunta-respuesta de terminal/CLI; y conocimiento sobre herramientas de auditoría Wi-Fi (tanto ofensivas como defensivas). El tokenizador es un BPE de SentencePiece de 2048 tokens entrenado sobre el mismo corpus; la variante 3M tiene su propio tokenizador, distinto del compartido por las variantes 0,8M y 5,6M. No se menciona el número de tokens de entrenamiento, la composición exacta del dataset, ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto corto en personaje (líneas de mood, saludos y frases de tamagotchi).
- Respuestas de tipo pregunta-respuesta para terminal/CLI.
- Conocimiento factual limitado sobre auditoría Wi-Fi (ofensiva y defensiva).
- Generación de hasta 32 tokens por "pensamiento", con temperatura 1.0 y top-p 0.9 según la configuración del firmware.
- Ejecución totalmente offline en ESP32-S3 mediante un port en C de llama2.c (vía `DaveBben/esp32-llm`).
- Ejecutable también en PC con `runq.c` de llama2.c.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento explícito.
- Capacidades multilingües no disponibles; el corpus está orientado a inglés.

## Casos de uso

- Personaje embebido en un tamagotchi ESP32-S3: el modelo genera frases cortas de ánimo y saludos que se muestran en pantalla, mientras las decisiones de comportamiento las toma un selector determinista del firmware, no el modelo.
- Asistente de terminal en microcontrolador: puede responder preguntas cortas de CLI y comandos básicos en un dispositivo sin conexión ni GPU.
- Experimento educativo de inferencia LLM en MCU: sirve como referencia para medir cuántos parámetros y cuánta flash se necesitan para generar texto coherente en un ESP32-S3.
- Pruebas de cuantización Q8 con llama2.c: permite validar el pipeline de exportación versión 2 y comparar entre las tres variantes (0,8M, 3M, 5,6M) en condiciones idénticas.
- Generación de líneas de diálogo temático sobre auditoría Wi-Fi en contextos de demostración o formación en seguridad de redes, siempre como texto informativo y no como sustituto de herramientas reales.
- Prototipado rápido en PC con `runq.c`: permite iterar sobre el corpus y el tokenizador antes de flashear el firmware en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato numérico de calidad reportado corresponde a la variante 5,6M (validation loss 3.260 sobre su propio corpus no repetido); para la variante 3M el autor no proporciona métricas.

## Requisitos de hardware

- VRAM/recurso en dispositivo: 3,1 MB de flash aproximados para los pesos Q8; el modelo no requiere VRAM en GPU para el caso de uso principal.
- GPU recomendadas: no aplica; el modelo está pensado para ESP32-S3. En PC se ejecuta en CPU con llama2.c (`runq.c`).
- Cabe en cualquier GPU consumer y en cualquier CPU moderno por su tamaño (unos 3 MB de pesos).
- Opciones de despliegue: port en C de llama2.c para ESP32-S3 (vía `DaveBben/esp32-llm`) y `runq.c` de llama2.c en PC. No hay soporte documentado para vLLM, Ollama, TGI ni llama.cpp.
- Latencia y throughput: no disponibles. El firmware limita cada "pensamiento" a 32 tokens con temperatura 1.0 y top-p 0.9.
- Nota del autor: las variantes 3M y 5,6M se probaron primero en el dispositivo y fueron descartadas porque el tamaño y las respuestas desbordaban la pantalla; el firmware actual usa la 0,8M.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Despliegue | Rendimiento reportado |
|---|---|---|---|---|---|
| Sablina 3M | 3.081.984 | 256 | GPL-2.0 | llama2.c / ESP32-S3 | No disponible |
| Sablina 0,8M | 787.072 | 256 | GPL-2.0 | llama2.c / ESP32-S3 (versión en uso) | No disponible |
| Sablina 5,6M | 5.639.424 | 256 | GPL-2.0 | llama2.c | Validation loss 3.260 |

No se dispone de comparación con modelos externos de la misma categoría (modelos sub-10M para microcontroladores) en la información proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy limitada (256 tokens) y vocabulario reducido (2048 tokens): no apto para tareas generales de NLP.
- Generación restringida a 32 tokens por turno en el firmware; las respuestas son líneas cortas en personaje, no texto estructurado.
- Riesgo alto de alucinación en cualquier consulta fuera del corpus de entrenamiento (moods, CLI y auditoría Wi-Fi).
- Sesgos conocidos: no disponibles; dependen del corpus propio del autor, que no es público ni está auditado.
- Idiomas: no disponibles en la ficha; el corpus parece orientado a inglés, por lo que el rendimiento en castellano es presumiblemente muy pobre.
- Licencia GPL-2.0: implica obligaciones de copyleft al distribuir el modelo o derivados; revisar compatibilidad antes de integrarlo en productos propietarios.
- No hay model card detallada para la variante 3M; el autor recomienda usar la 0,8M en el dispositivo.
- No hay benchmarks ni evaluación independiente; cualquier uso en producción fuera del proyecto Sablina requeriría evaluación propia.
- El modelo no toma decisiones de firmware: el comportamiento depende del selector determinista del código del dispositivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MaliosDark/sablina-3M
- Firmware del proyecto: https://github.com/MaliosDark/Sablina-Tamagotchi-ESP32
- Runtime llama2.c para ESP32: https://github.com/DaveBben/esp32-llm (referenciado en la model card)
- Paper/repositorio de llama2.c: no disponible en la información proporcionada.
