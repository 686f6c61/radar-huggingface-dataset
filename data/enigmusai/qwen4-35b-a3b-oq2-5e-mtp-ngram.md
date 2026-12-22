# EnigmusAI/Qwen4-35B-A3B-oQ2.5e-mtp-ngram

## Resumen

EnigmusAI/Qwen4-35B-A3B-oQ2.5e-mtp-ngram es un repack del checkpoint cuantizado en MLX `mlx-community/Qwen4-35B-A3B-oQ2.5e-mtp`, que a su vez deriva de Qwen/Qwen4-35B-A3B, un modelo vision-lenguaje de arquitectura MoE con 35B parámetros totales y 3B activados, acompañado de una tabla de embeddings n-gram de 20B parámetros y una cabeza de predicción multi-token (MTP). El modelo base es de Qwen y la cuantización mixta oQ (oMLX v0.8.5) y el repack son obra de la comunidad.

La aportación concreta de este repack es de almacenamiento: reorganiza las tablas n-gram en 16 tablas por cabeza (`ngram_embedding.{0…15}`) en lugar de 128 shards por tabla, de modo que MLX puede dejarlas en disco y leer filas bajo demanda. Según el autor, esto reduce el pico de memoria durante la carga de 35,3 GiB a 13,7 GiB en un M4 Max de 64 GB, manteniendo la memoria retenida tras la carga en torno a 12,8 GiB y la velocidad de decodificación en 59-63 tok/s (frente a 62-64 tok/s del original con tablas en disco).

Es relevante para desarrolladores que despliegan el modelo en Apple Silicon con memoria unificada limitada: permite cargar un checkpoint de 27,8 GB de repositorio sin duplicar en RAM la tabla n-gram de 11,9 GiB. La contrapartida es que solo funciona con cargadores que entiendan el nuevo layout, como mlx-swift-lm.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE vision-lenguaje (qwen4_moe) con cabeza MTP y embedding n-gram; cuantización mixta MLX (oQ) |
| Parámetros totales | 56,823B lógicos en el checkpoint (35,038B LM + 20,480B n-gram + 0,447B visión + resto MTP/normas); el modelo base Qwen4-35B-A3B declara 35B + 20B n-gram |
| Parámetros activos | 3B (según el modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Afín 2-bit grupo 64 (49,1% de pesos), 3-bit grupo 64, 4-bit grupo 64, 8-bit grupo 128 y 64, BF16; n-gram afín 4-bit grupo 32; media efectiva 3,308 bits/peso sin n-gram y 3,918 bits/peso total |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con `model-ngram.safetensors` para las tablas n-gram; tokenizer.json + plantilla Jinja |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts multimodal de Qwen con 35B parámetros totales y 3B activos por token, más un encoder de visión de 0,447B parámetros y una cabeza de predicción multi-token (MTP) que puede usarse para decodificación especulativa en oMLX. Adicionalmente incorpora un embedding n-gram de 20,480B parámetros que el autor describe como almacenado a 4 bits afín con grupo 32 (5,00 bits/peso efectivos, 11,921 GiB).

La cuantización es mixta y asimétrica: la mayor parte de los pesos del LM (27,917B, 49,13%) se guarda a 2 bits afín con grupo 64, mientras que capas sensibles se conservan a 3, 4 y 8 bits, y 0,470B parámetros permanecen en BF16. El repack no altera valores de pesos: solo cambia el layout de almacenamiento de las tablas n-gram (de 128 shards por tabla a 16 tablas por cabeza), elimina `ngram_embedding.weight_scale` (que valía 1,0) y actualiza `config.json` e índice para que cada tabla por cabeza declare su propia cuantización (afín 4-bit, grupo 32). No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Comprensión de imágenes y texto combinados mediante el encoder de visión incluido en el checkpoint.
- Razonamiento con modo "thinking" (la model card menciona conversaciones con thinking activado y desactivado, y razonamiento pasado en el historial).
- Soporte de tool calling / function calling a través de la plantilla de chat Jinja, con la restricción de que `arguments` debe pasarse como objeto JSON ya parseado.
- Decodificación especulativa mediante la cabeza MTP cuando el runtime la habilita (oMLX); la salida greedy es idéntica con MTP activado o desactivado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ejecución en Apple Silicon vía MLX, con opción de mantener las tablas n-gram en disco y leerlas bajo demanda.

## Casos de uso

- Asistente multimodal local en Mac: el modelo procesa imágenes y texto en un equipo Apple Silicon de 64 GB de memoria unificada; el repack permite cargarlo con un pico de 13,7 GiB en lugar de 35,3 GiB, dejando margen para el resto del sistema.
- Chat conversacional con herramientas: la plantilla Jinja soporta tool calling, por lo que puede integrarse en asistentes que invocan APIs; conviene pasar los argumentos como objeto parseado y filtrar texto no confiable para evitar inyección de tokens especiales.
- Razonamiento multi-paso con modo thinking: útil en tareas de análisis donde se requiere una cadena de razonamiento explícita antes de la respuesta final, con la posibilidad de conservar razonamiento previo en el historial.
- Decodificación especulativa en producción local: activando la cabeza MTP en oMLX se acelera la generación manteniendo salida greedy idéntica, adecuado para servidores de inferencia en Mac Studio.
- Análisis de documentos con imágenes: extracción y resumen de información de capturas, diagramas o páginas escaneadas combinadas con instrucciones textuales.
- Evaluación comparativa de cuantizaciones: como build de 2,5 bits, sirve para medir la pérdida de fidelidad frente a oQ3e-mtp (83,7% vs 87,5% de coincidencia con la referencia oQ8h según el autor) en máquinas donde el build de 30,9 GB no cabe.
- Prototipado de agentes con memoria de contexto largo: el modelo incluye n-gram embedding de 20B parámetros, aunque la longitud de contexto no está documentada en la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas de fidelidad y rendimiento de carga/decodificación:

| Métrica | Original, tablas en disco | Este repack, tablas en disco | Tablas en memoria |
|---|---|---|---|
| Pico de memoria durante carga | 35,3 GiB | 13,7 GiB | 26,2 GiB |
| Memoria retenida tras carga | 12,7 GiB | 12,8 GiB | 26,0 GiB |
| Decodificación, 256 tokens | 62-64 tok/s | 59-63 tok/s | 70-71 tok/s |

Medido en M4 Max, 64 GB, con mlx-swift-lm. Fidelidad frente a la referencia oQ8h: 83,7% para este build (oQ2.5e-mtp) frente a 87,5% de oQ3e-mtp y 62,4% del build 3bit (25,2 GB), con p < 0,001 en pruebas pareadas.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 25,915 GiB en almacenamiento (27,8 GB de repositorio); con tablas n-gram en disco, la memoria retenida tras la carga es de 12,8 GiB y el pico de carga de 13,7 GiB en mlx-swift-lm sobre M4 Max de 64 GB.
- GPU recomendadas: Apple Silicon con memoria unificada (medido en M4 Max, 64 GB). No hay datos para GPU NVIDIA u otras.
- Cabe en GPU de consumo: sí, en Apple Silicon de 64 GB o superior según las mediciones; no hay datos para GPUs de consumo NVIDIA.
- Opciones de despliegue: mlx-swift-lm (soporta el layout de este repack); mlx-vlm y oMLX pueden no cargarlo porque esperan el layout `shards.{i}` del original. Para esos runtimes debe usarse el checkpoint original `mlx-community/Qwen4-35B-A3B-oQ2.5e-mtp`.
- Latencia y throughput: 59-63 tok/s en decodificación de 256 tokens con tablas en disco y 70-71 tok/s con tablas en memoria (M4 Max, 64 GB, mlx-swift-lm).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EnigmusAI/Qwen4-35B-A3B-oQ2.5e-mtp-ngram | 35B LM + 20B n-gram, 3B activos | no disponible | 83,7% fidelidad vs oQ8h; 59-63 tok/s (M4 Max) | apache-2.0 | HF, MLX, solo mlx-swift-lm |
| mlx-community/Qwen4-35B-A3B-oQ2.5e-mtp | 35B LM + 20B n-gram, 3B activos | no disponible | 62-64 tok/s con tablas en disco; pico de carga 35,3 GiB | apache-2.0 | HF, MLX, compatible con mlx-vlm y oMLX |
| mlx-community/Qwen4-35B-A3B-oQ3e-mtp | 35B LM + 20B n-gram, 3B activos | no disponible | 87,5% fidelidad vs oQ8h; decodifica más rápido con MTP off | apache-2.0 | HF, MLX, 30,9 GB |
| mlx-community/Qwen4-35B-A3B-3bit | 35B LM + 20B n-gram, 3B activos | no disponible | 62,4% fidelidad vs oQ8h | apache-2.0 | HF, MLX, 25,2 GB |

## Limitaciones y advertencias

- Compatibilidad restringida: los cargadores que esperan el layout `shards.{i}` (mlx-vlm, posiblemente oMLX) no cargan este repack; hay que usar el original en esos runtimes.
- Seguridad del tokenizer: la plantilla Jinja incluida convierte texto con tokens especiales dentro de un mensaje (por ejemplo `<|im_start|>system`) en tokens de control reales, lo que permite falsificar turnos de sistema o asistente si el prompt contiene texto no confiable. Qwen's Python tokenizer no lo hace. Mitigación: usar oQ3e-mtp (que incluye el tokenizer de Qwen y requiere Trust Remote Code) o eliminar texto con tokens especiales antes de construir el prompt.
- Tool calling: la plantilla falla si `arguments` de una llamada del asistente es una cadena JSON (formato OpenAI); debe pasarse como objeto parseado.
- Tokenización de bordes: mensajes que empiezan o terminan con espacios pueden dividirse en tokens de forma ligeramente distinta.
- Fidelidad reducida por cuantización: 83,7% de coincidencia con la referencia oQ8h, inferior al 87,5% de oQ3e-mtp; para aplicaciones sensibles a precisión conviene el build de 3 bits si cabe en memoria.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; es un riesgo general de los LLM y de las cuantizaciones agresivas a 2 bits en casi la mitad de los pesos.
- Idiomas y contexto: no documentados.
- Licencia apache-2.0: permite uso comercial, pero el modelo base y la cuantización provienen de Qwen y mlx-community; conviene revisar las condiciones del modelo base.
- La cabeza MTP solo aporta aceleración si el runtime la activa (oMLX); en otros runtimes no se usa.

## Enlaces

- Repack en Hugging Face: https://huggingface.co/EnigmusAI/Qwen4-35B-A3B-oQ2.5e-mtp-ngram
- Modelo base cuantizado: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ2.5e-mtp
- Alternativa de mayor precisión (oQ3e-mtp): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ3e-mtp
- Alternativa 3bit: https://huggingface.co/mlx-community/Qwen4-35B-A3B-3bit
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantización oQ/oMLX: https://github.com/jundot/omlx
