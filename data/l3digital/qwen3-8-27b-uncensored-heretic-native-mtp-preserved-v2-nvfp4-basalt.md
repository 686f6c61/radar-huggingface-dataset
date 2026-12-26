# L3Digital/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-NVFP4-Basalt

## Resumen

Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-NVFP4-Basalt es un pack de pesos cuantizados en NVFP4 para el motor de inferencia Basalt, creado por L3Digital a partir del edit uncensored de llmfan46 sobre Qwen3.8-27B. El modelo base es un transformer denso de 27.000 millones de parametros y 64 capas, con una edicion que elimina los rechazos (refusal-ablated) y mantiene activado el modo thinking por defecto. La cuantizacion NVFP4A16 reduce el peso a 19,7 GiB (21,15 GB) en un unico fichero que empaqueta el modelo, el bloque MTP (multi-token prediction), el tower de vision y un drafter DFlash 2.

La relevancia de este lanzamiento radica en que permite ejecutar un modelo de 27B con contexto nativo de 262.144 tokens y decodificacion especulativa integrada en hardware NVIDIA Blackwell, sin necesidad de cargar un segundo fichero para el drafter. Incluye validaciones publicadas por el autor de la conversion: GPQA Diamond del 84,8%, GSM8K (primeros 200 problemas) del 97,5%, HumanEval del 96,3% y una media de 96,7 sobre 100 en tool-eval-bench, ademas de una tasa de rechazos del 26% y 14% segun dos jueces, frente al 90% y 97% del pack stock.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con 64 capas; 48 capas gated-DeltaNet y 16 capas de atencion, mas tower de vision y bloque MTP |
| Parametros totales | 27,75 B (24,3 B cuantizados a NVFP4 + 3,45 B en BF16) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos (prompt maximo probado: 133.120 tokens) |
| Tipos de cuantizacion | NVFP4A16 (4-bit E2M1, escala E4M3 por grupo de 16 valores, escala FP32 por tensor); partes en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt pack (`.basalt`, 21.149.508.198 bytes) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B en su variante densa, con 64 capas: 48 capas gated-DeltaNet (un mecanismo de atencion lineal/state-space) y 16 capas de atencion clasica. Sobre ese esqueleto, llmfan46 aplico una edicion "heretic" de ablation de rechazos y preservo el bloque MTP nativo, con thinking activado por defecto. El pipeline de la variante image-text-to-text indica que el tower de vision forma parte del modelo.

La cuantizacion a NVFP4 se realizo con `llm-compressor 0.15.0` y `model_free_ptq`, esquema NVFP4A16 sin datos de calibracion, usando el observador `nvfp4_expanded_mse` (busqueda del rango de grupo entre 1,8 y 0,8 del valor maximo). Se cuantizaron 400 tensores (24,3 B parametros) y se dejaron en BF16 799 tensores (3,45 B), incluidos el tower de vision, embeddings, head de salida, normas y el bloque MTP completo. La conversion final al formato Basalt se hizo con `convert.py` sin modificar, anadiendo el drafter DFlash 2. El error relativo medio de redondeo fue del 8,2% en una muestra de 40 tensores, y la fidelidad frente a BF16 dio un KLD medio de 0,0315 con un 91,94% de coincidencia top-1.

## Capacidades

- Generacion de texto con modo thinking activado por defecto (el autor menciona etiquetas think).
- Razonamiento y matematicas: 84,8% en GPQA Diamond y 97,5% en los primeros 200 problemas de GSM8K.
- Generacion de codigo: 96,3% en HumanEval.
- Vision: pipeline image-text-to-text; probada una solicitud con una imagen pequena de un solo color, sin benchmark de imagen.
- Tool calling / function calling: media de 96,7 sobre 100 en tool-eval-bench en tres ejecuciones.
- Decodificacion especulativa integrada mediante el drafter DFlash 2 incluido en el mismo pack.
- Edicion uncensored: tasa de rechazo reducida (26 y 14 sobre 100 frente a 90 y 97 del pack stock, segun dos jueces).
- Idiomas: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto nativo puede mantener conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar, y el tool calling validado (96,7/100) permite invocar APIs de pedidos o CRM.
- Generacion de codigo en produccion: el 96,3% en HumanEval y el soporte de function calling lo hacen apto para integrarse en pipelines de CI/CD como generador de patches o revisor de cambios, con el drafter DFlash 2 reduciendo la latencia de decodificacion.
- Analisis de documentos largos con vision: el tower de vision y el contexto de 262k permiten procesar informes extensos con figuras y extraer datos estructurados, aunque el autor no ha publicado benchmarks de imagen.
- Investigacion sobre modelos sin censura: util para estudiar el efecto de la ablation de rechazos en tareas de evaluacion de seguridad, comparando las tasas de rechazo (26/14 frente a 90/97) con el modelo original.
- Asistentes agenticos multi-paso: el bloque MTP y el drafter integrado aceleran la generacion en bucles de razonamiento y uso de herramientas, y el contexto largo evita perder el estado de la tarea.
- Resolucion de problemas cientificos y matematicos: el 84,8% en GPQA Diamond lo sitúa como opcion para asistencia en dominios tecnicos, con la advertencia de que el modelo esta ablacionado en rechazos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| GPQA Diamond | 84,8% (168/198) | Pack stock: 87,9% (174/198), diferencia dentro del ruido |
| GSM8K (primeros 200 problemas) | 97,5% | No disponible |
| HumanEval | 96,3% | No disponible |
| tool-eval-bench | 96,7/100 (media de 3 ejecuciones) | Igual que el pack stock |
| Refusals (juez 1 / juez 2) | 26 / 14 de 100 | Pack stock: 90 / 97 |
| KLD medio vs BF16 | 0,0315 | — |
| Coincidencia top-1 vs BF16 | 91,94% | — |

## Requisitos de hardware

- GPU obligatoria: NVIDIA Blackwell (el formato NVFP4 requiere esta generacion).
- VRAM medida: 20.492 MiB tras la carga en una RTX PRO 6000 Blackwell (96 GB); 54.986 MiB al final de las pruebas de velocidad con prompts de 133.120 tokens.
- RAM host: no medida por el autor.
- No cabe en GPUs consumer de generaciones anteriores (Ampere, Ada); requiere Blackwell.
- Software: Basalt 0.10.0 compilado con la familia `qwen35` (`BASALT_MODELS` debe incluir `qwen35` o `all`).
- Latencia y throughput: no se publican cifras concretas de tokens por segundo en la informacion disponible; el autor menciona una prueba de velocidad con llama-benchy 0.4.0 pero sin valores en el extracto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (NVFP4 Basalt) | 27,75 B (24,3 B NVFP4) | 262.144 | GPQA 84,8%; tool-eval 96,7/100 | Apache 2.0 | Hugging Face, requiere Blackwell y Basalt |
| `jesdga/Qwen3.8-27B-Basalt` (stock) | 27 B | 262.144 | GPQA 87,9%; tool-eval 96,7/100; rechazos 90/97 | Apache 2.0 | Hugging Face, pack Basalt stock |
| `llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2` | 27 B (BF16) | 262.144 | Benchmark no disponible en la informacion | Apache 2.0 | Hugging Face, pesos BF16 |
| Otros packs Basalt de Qwen3.8-27B editados | 27 B | 262.144 | No disponible | Apache 2.0 | Coleccion Basalt Model Packs de L3Digital |

## Limitaciones y advertencias

- Modelo ablacionado en rechazos: puede generar contenido que el modelo original rechazaria; no hay filtros de seguridad integrados, lo que exige moderacion externa en produccion.
- Requiere hardware NVIDIA Blackwell y el motor Basalt compilado con la familia `qwen35`; no es desplegable en vLLM, llama.cpp u Ollama en su formato `.basalt`.
- La validacion de vision es minima (una sola solicitud con una imagen de un solo color); no hay benchmark de imagen publicado.
- Los benchmarks de tarea son ejecuciones unicas salvo tool calling y velocidad (tres cada una); la diferencia en GPQA Diamond frente al stock (84,8% vs 87,9%) se declara dentro del ruido.
- Riesgo de alucinacion propio de un modelo de 27B y de la cuantizacion a 4 bits (error relativo medio de redondeo del 8,2% en los tensores cuantizados).
- Idiomas soportados no disponibles en la informacion proporcionada.
- Conversion independiente no avalada por Qwen/Alibaba, llmfan46, z-lab ni el autor de Basalt.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin censura recae en el desplegador.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/L3Digital/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-NVFP4-Basalt
- Modelo base (llmfan46): https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2
- Pack stock de Basalt: https://huggingface.co/jesdga/Qwen3.8-27B-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Coleccion Basalt Model Packs: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Perfil de L3Digital: https://huggingface.co/L3Digital
