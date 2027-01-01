# charlesnchr/Qwen4-35B-A3B-Dimensity-9500

## Resumen
Qwen4-35B-A3B-Dimensity-9500 es una cuantización y adaptación de Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura del modelo base) preparada por el usuario charlesnchr para ejecutarse en la NPU del SoC MediaTek Dimensity 9500 (MT6993). El paquete incluye pesos cuantizados por debajo de 2,2 bits por parámetro (2,13 bits en expertos frecuentes y 1,82 bits en el resto), redes compiladas con el SDK de MediaTek y una tabla de embeddings de n-gramas, acompañado de un motor de inferencia propio (`dimensity-moe`) y una app Android (`Palmwright`).

El modelo resuelve un problema concreto: llevar un MoE de 35B a memoria de móvil (unos 20 GB en el dispositivo) manteniendo calidad cercana al original. Según el autor, con pérdida de 0,635 frente a 0,630 en 816 palabras, misma primera elección el 81 % de las veces y 38 aciertos de 47 en HumanEval. Es relevante porque demuestra inferencia on-device de un MoE grande con decodificación especulativa (borrador DFlash2) sobre NPU, aunque limitado exclusivamente a ese chip y a ese motor.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), adaptado al descodificador hardware de la NPU |
| Parametros totales | 35.000 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ~2,13 bits (48 expertos más usados por capa), 1,82 bits (256 expertos), 2 bits (embeddings n-grama), INT8 (tabla de palabras); por debajo de 2,2 bits en conjunto |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (las redes `*.net` compiladas con el compilador de MediaTek pueden quedar sujetas también a su licencia) |
| Formato de pesos | Propietario del motor: `.bits`, `.records`, `.net`, `.small`/`.wide.small`, `.words`, `.said`, `links.*` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento
Parte de un modelo MoE de la familia Qwen4 (35B totales, 3B activos) y aplica cuantización a ~2 bits en el formato de los descodificadores de la NPU del Dimensity 9500. Los archivos se dividen en `experts.bits` (los 48 expertos más usados por capa a 2,13 bits/parámetro), `small.bits` (los 256 expertos por capa a 1,82 bits), `grams.records` (tabla de embeddings de n-gramas a 2 bits), redes `*.net` compiladas con el compilador de MediaTek (incluyendo el borrador DFlash2 para decodificación especulativa), pesos densos y tabla de palabras en INT8. El ajuste del redondeo y del orden de expertos se realizó sobre textos propios del autor no incluidos en el repositorio.

La tabla de n-gramas proviene de la versión móvil de Tarkh (Qwen4-35B-A3B-Tarkh-Mobile-v2) y solo se reorganizó. Se eliminó la parte multimodal para imágenes del Qwen4 original; el modelo resultante es exclusivamente de texto. No hay información disponible sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) que no proceda de su propia model card.

## Capacidades
- Generación de texto, razonamiento y respuesta a preguntas en modo conversacional.
- Programación, con soporte de tareas de código Python (usado en la medición de throughput en tareas cortas de Python) y matemáticas/sumas.
- Decodificación especulativa mediante el borrador DFlash2 (`draft.*`), integrada en el motor.
- Ejecución en el NPU de MediaTek Dimensity 9500 con el motor `dimensity-moe`.
- Integración con el agente de código de la app Android Palmwright.
- Sin capacidades multimodales: la parte de imágenes de Qwen4 se ha omitido.
- Soporte de tool calling / function calling: no disponible (no se menciona).
- Multilingüismo: no disponible.

## Casos de uso
- Asistencia de código en un móvil sin conexión: la app Palmwright permite generar y completar tareas de Python localmente con el agente interno; el modelo es adecuado por su formato optimizado para NPU y el borrador DFlash2 que acelera la escritura.
- Resolución de problemas matemáticos sencillos en el dispositivo: el autor mide un throughput de 53 tokens/s en sumas, suficiente para asistencia interactiva en un móvil habitual.
- Preguntas abiertas y consultas generales en movilidad: 33 tokens/s en preguntas abiertas como "Why is the sky blue?", viable para chat de un solo turno o conversaciones cortas.
- Escenarios de privacidad (on-device): el modelo no requiere red ni servicios en la nube al ejecutarse en la NPU; útil en empresas que no pueden enviar datos a terceros.
- Investigación y prototipado de despliegue de MoE en NPU: los scripts (`npu/converse.py send`, `npu/converse.py ask 256 200 ...`) permiten experimentar con prompts y mediciones desde un PC con `adb`.
- Evaluación comparativa de cuantización extrema (<2,2 bits): permite reproducir comparaciones de pérdida (0,635 vs 0,630) y HumanEval (38/47) frente al modelo base.
- Agentes de código embebidos en apps Android: el borrador DFlash2 y las tablas de pares de palabras reducen el coste de decodificación, adecuado para ciclos rápidos de edición de código.

## Benchmarks y rendimiento
| Metrica | Resultado | Referencia / nota |
|---|---|---|
| Perdida sobre 816 palabras | 0,635 | 0,630 del modelo original (muestra pequeña) |
| Misma primera eleccion | 81 % | Frente al modelo original |
| HumanEval | 38/47 problemas resueltos | Muestra pequeña; referencia del autor |
| Throughput Python (OPPO Find X9 Pro, 16 GB, batería) | 66 tokens/s | Mediana de tres rondas, 7-8 GB libres al inicio |
| Throughput sumas | 53 tokens/s | Mediana de tres rondas, batería |
| Throughput preguntas abiertas | 33 tokens/s | Mediana de tres rondas, batería |
| Throughput Python al 18 % de batería (carga) | 61 tokens/s | Medición en carga |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM/RAM: no es una GPU; el autor indica 20 GB de almacenamiento en el teléfono y 7-8 GB de memoria libre al inicio en un OPPO Find X9 Pro de 16 GB. El motor "toma la mayor parte de la memoria del teléfono".
- GPU recomendadas: no aplica; solo NPU del MediaTek Dimensity 9500 (MT6993). No funciona en otras GPU ni en otras NPU.
- Compatibilidad consumer: no funciona en GPU de consumo ni en otros teléfonos. En PC solo se requieren 27 GB de disco para el SDK/visión de compilación y descarga.
- Despliegue: motor propietario `dimensity-moe` (GitHub, requiere Linux x86-64, `uv`, Android NDK r30, `adb`), app Android `Palmwright` que descarga los pesos automáticamente. No compatible con transformers, llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: según las mediciones del autor en OPPO Find X9 Pro CPH2791 con Android 17: 66 tokens/s (Python), 53 (sumas), 33 (preguntas abiertas), medianas de tres rondas.
- Requisitos adicionales: `uv sync` descarga el SDK de MediaTek (licencia propia), y las redes `*.net` pueden quedar bajo esa licencia.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Dimensity-9500 (este) | 35B totales / 3B activos | No disponible | 38/47 HumanEval; perdida 0,635; 33-66 tok/s en NPU | Apache-2.0 (posible licencia MediaTek en `*.net`) | HF, solo NPU Dimensity 9500 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Referencia de calidad (perdida 0,630) | Apache-2.0 | HF, multimodal, ejecución estándar |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | No disponible | Borrador para decodificación especulativa | Apache-2.0 | HF |
| RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2 | 35B totales / 3B activos | No disponible | No disponible | Apache-2.0 | HF (fuente de la tabla de n-gramas) |

## Limitaciones y advertencias
- Solo funciona en el MediaTek Dimensity 9500 y con el motor `dimensity-moe`; no es portable a otras NPU, GPU o entornos estándar.
- Los archivos `.net` se generaron con el compilador de MediaTek, por lo que pueden estar sujetos a su licencia además de Apache-2.0.
- Se ha eliminado la parte multimodal: no admite imágenes ni audio.
- Las métricas de calidad (0,635 vs 0,630; 81 % de coincidencia; 38/47 HumanEval) corresponden a muestras pequeñas y a textos de calibración propios del autor no publicados; pueden no generalizar a otros dominios o idiomas.
- La cuantización por debajo de 2,2 bits puede degradar dominios no representados en la calibración (razonamiento complejo, código largo, idiomas distintos del inglés).
- El motor reserva la mayor parte de la memoria del teléfono; se requiere liberar 7-8 GB al inicio para las mediciones de rendimiento.
- No hay información sobre sesgos, idiomas soportados ni contexto máximo; conviene verificarlos con pruebas propias.
- Es un proyecto personal sin afiliación con MediaTek, OPPO ni Qwen; el número de descargas al publicar era 0 y solo cuenta con 1 like, por lo que la madurez de la integración es limitada.
- Riesgo de alucinación: no cuantificado en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/charlesnchr/Qwen4-35B-A3B-Dimensity-9500
- Motor `dimensity-moe`: https://github.com/charlesnchr/dimensity-moe
- App `Palmwright`: https://github.com/charlesnchr/palmwright
- Aviso previo del motor: https://github.com/charlesnchr/dimensity-moe#before-you-run-it
- Documentación de `uv`: https://docs.astral.sh/uv/
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Versión móvil de Tarkh: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-v2
