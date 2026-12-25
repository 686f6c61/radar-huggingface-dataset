# MaliosDark/sablina-3M

## Resumen

Sablina 3M es un modelo de lenguaje minúsculo de aproximadamente 3 millones de parámetros desarrollado por MaliosDark. No es un modelo de propósito general ni una adaptación de otro modelo: está entrenado desde cero y pensado como el "cerebro" de Sablina, una mascota virtual tipo tamagotchi implementada sobre una placa ESP32-S3 con capacidad de auditoría Wi-Fi.

El modelo emplea una arquitectura transformer pequeña (dimensión 256, capa oculta 768, 3 capas, 8 cabezas de atención, vocabulario de 2048 tokens y ventana de contexto de 256 tokens) y se distribuye cuantizado en Q8, ocupando unos 3,1 MB en flash. Su interés reside en que demuestra la viabilidad de ejecutar inferencia de lenguaje completamente offline en microcontroladores con 8 MB de PSRAM, un nicho muy alejado de los LLM convencionales pero relevante para proyectos de electrónica embebida y agentes locales de bajo consumo.

El modelo está publicado bajo licencia GPL-2.0, con 0 descargas y 0 likes en el momento de la consulta, y el repositorio ocupa 0,0 GB según los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (3 capas, dim 256, hidden 768, 8 cabezas) |
| Parámetros totales | 3.081.984 (~3M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | Q8 (aproximadamente 3,1 MB en flash) |
| Idiomas soportados | No disponible |
| Licencia | GPL-2.0 |
| Formato de pesos | Binario propietario (`sablina3M.bin`), tokenizer en `tok512.bin` |
| Vocabulario | 2048 tokens (BPE, SentencePiece) |
| Plataforma objetivo | ESP32-S3 (8 MB PSRAM) y PC |

## Arquitectura y entrenamiento

Sablina 3M es un transformer estándar de tamaño muy reducido: 3 capas, dimensión de modelo de 256, dimensión oculta de 768 y 8 cabezas de atención. El vocabulario es de 2048 tokens y se construyó con un tokenizador BPE propio basado en SentencePiece, entrenado sobre el mismo corpus que el modelo. La ventana de contexto es de 256 tokens, coherente con las restricciones de memoria de un ESP32-S3.

El entrenamiento se realizó desde cero en una RTX 3090 Ti sobre un corpus propio de aproximadamente 2,8 MB y 55.863 líneas. El corpus combina textos de estados de ánimo, frases y saludos propios del personaje tamagotchi, preguntas y respuestas de terminal/CLI, texto de herramientas de auditoría Wi-Fi y muestras de syslog. No se documenta en la model card el uso de RLHF, DPO ni otras técnicas de alineación, ni se especifica el número total de tokens de entrenamiento. Tampoco se describe ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto muy acotada al dominio del personaje y a la temática de terminal y auditoría Wi-Fi.
- Conversación y respuestas a preguntas de tipo CLI/terminal incluidas en el corpus de entrenamiento.
- Generación de frases, saludos y expresiones de estado de ánimo para la mascota digital.
- Procesamiento de texto de diagnóstico (muestras de syslog y salida de herramientas de auditoría Wi-Fi).
- Inferencia completamente offline en ESP32-S3 con 8 MB de PSRAM, y también ejecutable en PC.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- No se documenta capacidad multilingüe; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Mascota virtual conversacional en ESP32-S3: el modelo gestiona las interacciones de ánimo, saludos y frases de Sablina completamente offline, aprovechando que el modelo cabe en ~3,1 MB de flash y 256 tokens de contexto son suficientes para turnos cortos.
- Registro y respuesta automática a eventos de auditoría Wi-Fi en el dispositivo: dado que el corpus incluye texto de herramientas de auditoría y muestras de syslog, el modelo puede generar resúmenes cortos de eventos capturados localmente.
- Asistente de comandos de terminal embebido: el corpus incluye Q&A de CLI, por lo que el modelo puede ofrecer respuestas breves de ayuda de línea de comandos en dispositivos sin conectividad.
- Demostración educativa de inferencia en microcontroladores: sirve como ejemplo de referencia para enseñar el pipeline completo (tokenizador BPE pequeño, entrenamiento desde cero, cuantización Q8 y despliegue en ESP32).
- Prototipado de agentes locales con presupuesto de memoria mínimo: útil para desarrolladores que necesitan validar comportamiento de un LM en hardware de bajo consumo antes de escalar a modelos mayores.
- Pruebas de concepto de personajes con "voz propia": el autor entrenó el modelo para capturar el estilo de su mascota, lo que lo hace adecuado para proyectos artísticos o de identidad de personaje en hardware embebido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en CPU/GPU estándar; en ESP32-S3 ocupa ~3,1 MB en flash y se ejecuta en PSRAM (8 MB recomendados).
- GPU recomendadas: no aplica para inferencia; el entrenamiento se realizó en una RTX 3090 Ti (según el autor).
- Cabe en consumidor: sí, es un modelo diseñado específicamente para ejecutarse en un microcontrolador ESP32-S3 y también en cualquier PC.
- Opciones de despliegue: firmware propietario en ESP32-S3, ejecución en PC con los archivos `sablina3M.bin` y `tok512.bin`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No hay información sobre modelos comparables de 3 millones de parámetros entrenados para ESP32 en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado desde cero con un corpus de ~2,8 MB, por lo que su conocimiento del lenguaje es extremadamente limitado y probablemente muy frágil fuera del dominio del personaje y del CLI/syslog.
- Sesgos conocidos: no documentados, aunque el corpus tan reducido puede reflejar las preferencias del autor.
- Riesgo de alucinación: alto fuera del dominio de entrenamiento; incluso dentro puede producir salidas incoherentes por el tamaño y la limitación de contexto (256 tokens).
- Limitaciones de contexto: ventana de 256 tokens muy pequeña, insuficiente para conversaciones multi-turno prolongadas o documentos largos.
- Idiomas soportados: no disponibles; no hay evidencia de cobertura multilingüe.
- Restricciones de licencia: GPL-2.0, lo que implica obligaciones de compartir código fuente derivado en proyectos que lo integren; conviene revisar la compatibilidad con uso comercial.
- El formato de pesos es binario propietario y el repositorio no incluye documentación de formato de checkpoint.
- Número de descargas 0 y likes 0 en el momento de la consulta; no hay evidencia de uso mayoritario ni de mantención continuada.
- El pipeline de Hugging Face no está definido, por lo que no se garantiza integración con librerías estándar como transformers.

## Enlaces

- Hugging Face: https://huggingface.co/MaliosDark/sablina-3M
- Firmware ESP32: https://github.com/MaliosDark/Sablina-Tamagotchi-ESP32
- Repositorio y enlaces adicionales: no disponibles en la información proporcionada
