# ggufvault/Huihui-gemma-4-12B-it-abliterated-i1-GGUF

## Resumen

Huihui-gemma-4-12B-it-abliterated-i1-GGUF es una versión cuantizada en formato GGUF del modelo Huihui-gemma-4-12B-it-abliterated, a su vez una variante "abliterated" (con las direcciones de rechazo suprimidas) del Gemma 4 12B Unified de Google. La publica ggufvault, un repositorio especializado en cuantizaciones GGUF para ejecución local, con fecha de actualización del 28 de diciembre de 2026.

El modelo cuenta con 11.907.350.576 parámetros (aproximadamente 11,96B) y utiliza la arquitectura `Gemma4UnifiedForConditionalGeneration` (`gemma4_unified`), de tipo multimodal "any-to-any" según las etiquetas del repositorio (image-text-to-text). La cuantización emplea cuantización ponderada con matriz de importancia (imatrix) y formatos IQ4_NL e IQ4_XS, pensados para reducir el tamaño en disco manteniendo calidad razonable.

Su relevancia radica en ofrecer una alternativa sin filtros de contenido (abliterated) para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI, con una licencia permisiva Apache 2.0 y un tamaño de repositorio de 21,3 GB que permite ejecutarlo en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4UnifiedForConditionalGeneration (`gemma4_unified`) |
| Parametros totales | 11.907.350.576 (11,96B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks de referencia mencionan 128k para la familia Gemma 4) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix / imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | huihui-ai/Huihui-gemma-4-12B-it-abliterated |
| Linaje upstream | google/gemma-4-12B-it |
| Metodo de cuantizacion | Importancia Matrix (imatrix), tensor-locked `kaggle_27b_q8` |
| Runtime compatible | llama.cpp, Ollama, LM Studio, Jan, Open WebUI |
| Plantilla de chat | Gemma 4 Turn Format (Jinja2, 17.466 caracteres) |
| Stop / EOS tokens | `<turn|>`, `<eos>` |
| Temperatura / top_p / top_k por defecto | 1.0 / 0.95 / 64 |
| Tamano del repositorio | 21,3 GB |
| Descargas (a 28/12/2026) | 3898 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `gemma4_unified` de Google, implementada como `Gemma4UnifiedForConditionalGeneration`, que soporta entrada multimodal (etiquetas image-text-to-text y any-to-any). El repositorio GGUF es una cuantización del checkpoint `huihui-ai/Huihui-gemma-4-12B-it-abliterated`, que a su vez deriva de `google/gemma-4-12B-it`. La variante "abliterated" modifica los pesos del modelo original para eliminar las direcciones de rechazo y reducir la censura en las respuestas.

La cuantización se ha realizado con llama.cpp usando una matriz de importancia (imatrix) calibrada con el corpus `bartowski_v6` (GGUFVault v6 Hybrid, que combina chat multiturno, tool calling, código y chain-of-thought). La composición del dataset de calibración incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. El archivo `imatrix.dat` está incluido en el repositorio. No se detalla en la información disponible el número de tokens de entrenamiento del modelo original ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento.
- Capacidad multimodal image-text-to-text (etiquetas `gemma4_unified`, `any-to-any`), con los benchmarks de referencia de la familia Gemma 4 que incluyen visión y audio.
- Soporte de tool calling y function calling (la plantilla Jinja2 incluye formateo de parámetros de funciones).
- Capacidad de chain-of-thought y "thinking mode" en la familia Gemma 4, respaldada por el formato de turnos.
- Comprensión de contexto largo (los benchmarks de referencia mencionan 128k tokens en MRCR v2, aunque no se confirma en esta ficha).
- Ejecución local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Variante abliterated: genera respuestas sin las restricciones de seguridad típicas del modelo original.

## Casos de uso

- Investigación de seguridad y red-teaming: analizar cómo se comporta un modelo sin filtros de rechazo para estudiar sesgos y comportamientos en generación libre.
- Asistente de código local: el modelo se ejecuta con llama.cpp u Ollama y, dada su calibración con instrucciones de código Python, puede autocompletar y revisar código en entornos sin conexión.
- Procesamiento de documentos con imagen: al soportar entrada image-text-to-text, permite extraer texto de capturas o imágenes en pipelines locales (por ejemplo, sustituir OCR básico).
- Automatización de tareas con tool calling en entornos de desarrollo: el formato Jinja2 con parámetros de funciones facilita integrar el modelo en agentes que llaman a herramientas locales.
- Generación de respuestas creativas o sin restricciones: útil en prototipos de escritura creativa o contenido donde las restricciones del modelo base resulten demasiado estrictas.
- Calibración y evaluación de cuantizaciones: el repositorio incluye `imatrix.dat` y el corpus de calibración, útil para reproducir estudios de impacto de la cuantización en calidad.
- Análisis visual especializado como matemáticas visuales: la familia Gemma 4 reporta resultados relevantes en MATH-Vision, útil para resolver problemas con diagramas.

## Benchmarks y rendimiento

La model card incluye cifras de referencia de la familia Gemma 4 (pre-cuantización). No se aportan benchmarks específicos de esta cuantización IQ4_NL/IQ4_XS.

| Benchmark | Gemma 4 12B Unified | Gemma 4 31B | Gemma 4 26B A4B | Gemma 3 27B (no think) |
|---|---|---|---|---|
| MMLU Pro | 77,2% | 85,2% | 82,6% | 67,6% |
| AIME 2026 no tools | 77,5% | 89,2% | 88,3% | 20,8% |
| LiveCodeBench v6 | 72,0% | 80,0% | 77,1% | 29,1% |
| Codeforces ELO | 1659 | 2150 | 1718 | 110 |
| GPQA Diamond | 78,8% | 84,3% | 82,3% | 42,4% |
| Tau2 (media de 3) | 69,0% | 76,9% | 68,2% | 16,2% |
| HLE no tools | 5,2% | 19,5% | 8,7% | - |
| BigBench Extra Hard | 53,0% | 74,4% | 64,8% | 19,3% |
| MMMLU | 83,4% | 88,4% | 86,3% | 70,7% |
| MMMU Pro | 69,1% | 76,9% | 73,8% | 49,7% |
| OmniDocBench 1.5 (menor mejor) | 0,164 | 0,131 | 0,149 | 0,365 |
| MATH-Vision | 79,7% | 85,6% | 82,4% | 46,0% |
| CoVoST | 38,5 | - | - | - |
| FLEURS (menor mejor) | 0,069 | - | - | - |
| MRCR v2 8 needle 128k | 43,4% | 66,4% | 44,1% | 13,5% |

## Requisitos de hardware

- VRAM estimada: con IQ4_XS/IQ4_NL, un modelo de ~12B suele ocupar entre 6,5 y 8 GB de VRAM en inferencia, según el contexto; el repositorio ocupa 21,3 GB en disco por incluir múltiples archivos cuantizados.
- GPU recomendadas: adecuado para RTX 4070 (12 GB), RTX 4080, RTX 4090 (24 GB), L40S y A100/H100 si se requiere mayor contexto; en GPUs de 8 GB puede ejecutarse con cuantizaciones más agresivas o con offloading parcial a CPU.
- Cabe en GPU de consumo: sí, especialmente en tarjetas de 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (según la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-gemma-4-12B-it-abliterated-i1-GGUF (este) | 11,96B | no disponible | 77,2% (referencia Gemma 4 12B Unif.) | Apache 2.0 | GGUF en HF |
| Huihui-gemma-4-12B-it-abliterated | ~12B | no disponible | no disponible | no disponible | HF (checkpoint original) |
| Gemma 4 26B A4B | 26B (MoE) | no disponible | 82,6% | no disponible | HF |
| Gemma 4 31B | 31B | no disponible | 85,2% | no disponible | HF |
| Gemma 3 27B (no think) | 27B | no disponible | 67,6% | no disponible | HF |

## Limitaciones y advertencias

- La variante abliterated elimina las direcciones de rechazo: el modelo puede producir contenido sensible, ofensivo o inseguro sin las salvaguardas del Gemma original. No recomendado para uso en producción sin moderación externa.
- La cuantización IQ4_NL/IQ4_XS introduce pérdida de precisión; los benchmarks mostrados son del modelo base pre-cuantización, no de esta versión.
- No se dispone de datos de idiomas soportados en la información proporcionada.
- No se confirma la longitud de contexto efectiva de esta cuantización.
- Riesgo de alucinación: el modelo no incorpora herramientas de verificación; aplicar validación humana en contextos críticos.
- Licencia Apache 2.0: permite uso comercial, pero el uso responsable del comportamiento abliterated recae en el desplegador.
- El etiquetado "any-to-any" y los benchmarks de audio/visión corresponden a la familia Gemma 4; la model card del GGUF no detalla qué modalidades específicas están activas en esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Huihui-gemma-4-12B-it-abliterated-i1-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-abliterated
- Modelo upstream (Google): https://huggingface.co/google/gemma-4-12B-it
- Cuantizaciones standard K-Quants: https://huggingface.co/ggufvault/Huihui-gemma-4-12B-it-abliterated-GGUF
- Perfil de ggufvault: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo imatrix.dat: https://huggingface.co/ggufvault/Huihui-gemma-4-12B-it-abliterated-i1-GGUF/resolve/main/imatrix.dat
