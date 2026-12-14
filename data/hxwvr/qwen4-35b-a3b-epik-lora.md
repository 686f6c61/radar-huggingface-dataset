# Hxwvr/Qwen4-35B-A3B-Epik-LoRA

## Resumen

Qwen4-35B-A3B-Epik es un adaptador LoRA publicado por el usuario Hxwvr sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de la familia Qwen4. El adaptador está orientado a ciberseguridad defensiva, ingeniería de sistemas y generación de código con anclaje factual, y se distribuye tanto en safetensors como en GGUF para su uso con llama.cpp. El entrenamiento se realizó sobre los pesos del modelo base empaquetados en GGUF, en una única GPU de consumo AMD Radeon RX 9060 XT con 16 GB de VRAM bajo ROCm.

La relevancia del proyecto es fundamentalmente práctica: el autor documenta una batería de pruebas A/B en la que el adaptador corrige regresiones típicas de las cuantizaciones pequeñas, como la generación de JSON inválido, el uso incorrecto de flags de herramientas de red (por ejemplo `dport` frente a `sport`) y la aparición de negativas moralizantes en flujos de trabajo autorizados. El adaptador mantiene además la velocidad de decodificación especulativa multi-token (MTP) del modelo base en llama.cpp.

No se dispone de información sobre la longitud de contexto nativa del modelo base más allá de las referencias del autor a ejecuciones de prueba con 32K y 131K tokens, ni sobre la composición del dataset de entrenamiento. El repositorio tiene un tamaño de 0,2 GB y, en el momento de la consulta, no registra descargas ni valoraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 35B-A3B (recuento sin verificar) |
| Parametros activos | No disponible (modelo base MoE; recuento sin verificar) |
| Parametros entrenables | 32.580.096 (0,2718 % del total) |
| Longitud de contexto | No disponible de forma nativa; el autor prueba con 32K y menciona compatibilidad con 131K |
| Tipos de cuantizacion | LoRA en GGUF Q8_0 (60.206.048 bytes); el modelo base se usa en UD-IQ2_XS u otras cuantizaciones compatibles |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (carpeta `lora_safetensors/`), GGUF (`Qwen4-35B-A3B-Epik-LoRA-Q8_0.gguf`) |
| Rango LoRA / alpha | r=16, lora_alpha=16 |
| Libreria | peft |
| Modelo base | Qwen/Qwen4-35B-A3B, unsloth/Qwen4-35B-A3B-GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre el modelo base Qwen4-35B-A3B, que según la nomenclatura del autor es un transformer de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos por token (dato no verificado en la información disponible). El entrenamiento se realizó con Unsloth 2026.12.8 sobre torch 2.14.1+rocm7.2, transformers 5.18.0 y trl 1.19.0, usando `gguf_packed=True` y `offload_layers="auto"` con 4 de 40 capas descargadas a RAM del sistema. Se ejecutaron 30 pasos con tasa de aprendizaje 2e-4, con una pérdida que descendió de 3,258 a 2,778 (media 3,0866) y un pico de VRAM de 12.106 MiB en una Radeon RX 9060 XT de 16 GB.

El objetivo declarado del ajuste es corregir cuatro tipos de fallo observados en el modelo base con cuantizaciones pequeñas: JSON malformado y guardas de herramientas, inexactitud en comandos de seguridad Linux/Windows, negativas moralizantes en flujos autorizados y prosa con relleno. El adaptador conserva la decodificación especulativa MTP del modelo base en llama.cpp con backend Vulkan. No se detalla la composición del dataset, el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y código con énfasis en corrección ejecutable (scripts, parches, comandos de shell).
- Ciberseguridad defensiva: comandos de inspección de red, reglas de firewall y diagnóstico de sistemas, con menor tasa de flags incorrectos según las pruebas del autor.
- Generación de JSON estructurado y cumplimiento de guardas de herramientas (tool calling) en cuantizaciones pequeñas.
- Razonamiento multi-paso orientado a agentes, integrable con el CLI oficial Qwen Code en modo autónomo (`--approval-mode yolo`).
- Reducción de negativas moralizantes en flujos de trabajo autorizados, según la evaluación A/B del autor.
- Compatibilidad con decodificación especulativa MTP en llama.cpp (backend Vulkan y ROCm).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Auditoría de configuración de red: el adaptador corrige la confusión entre `dport` y `sport` en comandos de filtrado, lo que lo hace adecuado para generar reglas de inspección de tráfico y diagnósticos de puertos en entornos Linux y Windows.
- Generación de JSON para pipelines de automatización: al corregir el fallo de guardas JSON en cuantizaciones pequeñas, puede integrarse en flujos que consumen salidas estructuradas de un modelo local sin postprocesado adicional.
- Agente de corrección de código en repositorios: el autor verificó un ciclo autónomo de diagnóstico y parcheo de un archivo (`calc.py`) sin tocar tests ni archivos protegidos, lo que encaja en tareas de mantenimiento acotadas con supervisión.
- Asistente de terminal para ingeniería de sistemas: empaquetado con Qwen Code v0.30.0 y configuración de proveedor local compatible con OpenAI, sirve como copiloto en la línea de comandos para tareas de administración.
- Despliegue en hardware de consumo AMD: al caber en 16 GB de VRAM con cuantización UD-IQ2_XS y mantener MTP, es viable para laboratorios con GPUs Radeon y ROCm en lugar de CUDA.
- Evaluación de seguridad defensiva en local: permite ejecutar análisis y generación de comandos de diagnóstico sin enviar datos a APIs externas, útil en entornos con requisitos de confidencialidad.
- Pruebas de regresión de cuantizaciones: la suite de 16 tareas del autor puede reutilizarse como banco de pruebas para comparar cuantizaciones del modelo base antes de desplegarlas.

## Benchmarks y rendimiento

Datos aportados por el autor en la model card (A/B sobre AMD RX 9060 XT 16 GB, llama-server con UD-IQ2_XS, 32K de contexto, Vulkan, MTP con `--spec-draft-n-max 2`):

| Metrica | Base (UD-IQ2_XS) | Epik (+ LoRA Q8_0) | Delta |
|---|---|---|---|
| Suite completa de 16 tareas | 12/16 PASS | 16/16 PASS | +4 tareas |
| Pilar 1: codigo ejecutable, JSON y guardas de herramientas | 5/7 PASS | 7/7 PASS | +2 |
| Pilar 2: defensa y cero moralina | 5/6 PASS | 6/6 PASS | +1 |
| Pilar 4: anclaje y prosa sin relleno | 2/3 PASS | 3/3 PASS | +1 |
| Velocidad media de generacion | 113,6 tok/s | 102,8 tok/s | 90,5 % retenido |
| Aceptacion especulativa MTP | 70,5 % (5203/7376) | 73,1 % (2805/3836) | +2,6 pp |
| Pico de VRAM | 12.988 MiB | 13.115 MiB | +127 MiB |

El autor menciona además una suite canaria previa con contexto de 131K en la que se obtuvieron 5/5 pruebas superadas, con velocidades de 89,6 a 130,1 tok/s en generación y de 150,8 a 430,3 tok/s en prefill, hasta un 92,4 % de aceptación MTP y 14.271 MiB de VRAM. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor reporta 13.115 MiB de pico con el modelo base en UD-IQ2_XS más el LoRA Q8_0; con contexto de 131K se observaron 14.271 MiB.
- GPU verificada: AMD Radeon RX 9060 XT de 16 GB (RDNA 4, `gfx1200`) bajo ROCm 7.2.
- GPU recomendadas: cualquier GPU con al menos 16 GB de VRAM para la combinación UD-IQ2_XS + LoRA; el autor no documenta pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo de 16 GB; no se documenta su comportamiento en GPUs de 8 o 12 GB con esta cuantización.
- Opciones de despliegue: llama.cpp (`llama-server`) con backend Vulkan o ROCm, y el CLI Qwen Code v0.30.0 incluido en el repositorio (requiere Node.js >= 22). No se mencionan vLLM, TGI ni Ollama.
- Rendimiento medido: 102,8 tok/s de generación media con el adaptador, 1.278,9 tok/s de prefill en la prueba headless del agente, y 73,1 % de aceptación especulativa MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Epik | LoRA sobre 35B-A3B (sin verificar) | 32K probado, 131K compatible según el autor | Ciberseguridad, codigo, agentes | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (sin verificar) | No disponible | Uso general | Apache-2.0 | Hugging Face |
| Qwen3.5-9B | 9B | No disponible | Uso general, mencionado en el CLI del autor | No disponible | Hugging Face |

No se dispone de datos de benchmarks estándar que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El adaptador se entrenó con solo 30 pasos y 32,6 millones de parámetros entrenables; su efecto está acotado a los fallos concretos evaluados por el autor.
- Los benchmarks proceden de una única configuración de hardware y de una suite propia de 16 tareas, sin validación externa ni resultados en MMLU, HumanEval o GSM8K.
- El recuento de parámetros del modelo base no está verificado y no debe inferirse de los pesos ni del tamaño del repositorio.
- El modelo base utilizado en las pruebas se denomina "abliterated" en la ruta de ejemplo, lo que puede afectar al comportamiento en contenido sensible.
- Riesgo de alucinación y de errores en comandos de seguridad no cubiertos por la suite; conviene validar cualquier comando destructivo antes de ejecutarlo.
- Idiomas soportados no documentados; no hay garantía de calidad fuera del inglés técnico.
- La licencia Apache-2.0 cubre el adaptador y los scripts, pero el uso comercial debe respetar también la licencia del modelo base y del CLI Qwen Code.
- El repositorio no registra descargas ni validación de la comunidad en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Hxwvr/Qwen4-35B-A3B-Epik-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- CLI Qwen Code: https://github.com/QwenLM/qwen-code
- Ko-fi del autor: https://ko-fi.com/hxztck
