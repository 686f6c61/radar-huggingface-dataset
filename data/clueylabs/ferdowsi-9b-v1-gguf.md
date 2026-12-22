# ClueyLabs/ferdowsi-9b-v1-GGUF

## Resumen

Ferdowsi 9B v1 (GGUF) es la versión cuantizada en formato GGUF del modelo Ferdowsi 9B v1 de ClueyLabs, un modelo multimodal de 9.197 millones de parámetros (9B) construido sobre la arquitectura Qwen3.5 y especializado en persa iraní y bilingüe persa-inglés. ClueyLabs lo presenta como la primera entrega pública de su trilogía persa nativa, con pesos GGUF generados mediante `llama-quantize` para su uso en Ollama, LM Studio y llama.cpp.

El modelo aborda un problema concreto: los modelos multilingües de código abierto como Qwen3.5 son fuertes en código, razonamiento y visión, pero en persa iraní cotidiano suenan a traducción automática, fallan con modismos coloquiales (ta'arof, abreviaturas de toman/rial) y pierden el hilo en conversaciones multi-turno. Ferdowsi v1 se ajusta con 33,6 millones de tokens persas curados para corregir estos fallos sin sacrificar capacidades previas.

Su relevancia actual radica en que mantiene las capacidades del modelo base (código, visión, tool calling, modo de razonamiento) mientras mejora el rendimiento en persa: según la model card, supera al Qwen3.5-9B original en HumanEval-164 (136/164 frente a 133) y alcanza un 85,0 % en Thinking Gate 120. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5, transformer multimodal image-text-to-text) |
| Parametros totales | 9.197.093.888 (9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (9,1 GB), Q4_K_M (5,4 GB); proyector de visión mmproj en BF16 (879 MB) |
| Idiomas soportados | Persa (fa) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con Modelfile para Ollama) |

## Arquitectura y entrenamiento

Ferdowsi 9B v1 se construye sobre Qwen3.5-9B, un modelo multimodal de tipo image-text-to-text, y conserva su arquitectura completa, incluyendo el proyector de visión. El ajuste se realizó con 33,6 millones de tokens persas curados, procedentes de corpus persas abiertos y profesores locales de código abierto, sin salidas de modelos propietarios de frontera ni fuga de datos de evaluación.

El conjunto de datos se desglosa en cinco bloques: conocimiento iraní y prosa limpia (7,6 M tokens, con normalización estricta de ZWNJ), preguntas y respuestas factuales desde múltiples ángulos (9,7 M), diálogos iraníes multi-turno naturales en 8 dominios cotidianos (3,1 M), incertidumbre honesta y abstención ante premisas falsas (1,0 M) y trazas de razonamiento bilingües con etiquetas think, código Python, resolución de problemas STEM y esquemas de tool calling (12,1 M).

La model card destaca garantías de "cero olvido": el modelo mantiene el rendimiento en código (HumanEval-164: 136/164 en BF16, 137 en MLX-8bit, 135 en MLX-4bit, frente a 133 del Qwen3.5-9B original), conserva la precisión de visión (30/30 en Vision-30) y mantiene tanto el modo rápido sin etiquetas think como el modo de razonamiento opt-in. No se detallan innovaciones arquitectónicas propias más allá del ajuste fino; la model card menciona decodificación dual-mode y retención de tool calling.

## Capacidades

- Generación de texto en persa iraní e inglés, con prosa persa natural y normalización ZWNJ.
- Razonamiento en dos modos: modo rápido (sin etiquetas think) y modo de razonamiento opt-in con etiquetas think.
- Generación y resolución de código Python (HumanEval-164: 136/164 en BF16).
- Matemáticas y problemas STEM.
- Visión multimodal (image-text-to-text) con proyector mmproj en BF16.
- Tool calling y function calling estructurado (Tool30: 44/45 en modo sin think, 43/45 en modo think).
- Resistencia a inyección de prompts (Tool-Inject-60: 51/60 frente a 46/60 del modelo base, con 0 acciones fabricadas).
- Conversación multi-turno en persa con memoria entre turnos.
- Abstención ante premisas falsas y prompts ambiguos.
- Capacidades bilingües persa-inglés.

## Casos de uso

- Atención al cliente en persa: el modelo gestiona conversaciones multi-turno con modismos iraníes, ta'arof y abreviaturas de toman/rial, y su entrenamiento en abstención reduce respuestas inventadas ante consultas ambiguas.
- Generación de código en producción: soporta tool calling estructurado y puede integrarse en pipelines de CI/CD para generar o revisar código Python, manteniendo el rendimiento en HumanEval del modelo base.
- Asistentes con razonamiento controlado: el modo dual permite usar respuestas rápidas para consultas simples y activar el modo think para problemas de razonamiento o STEM, con menor tasa de bucles (9,3 %).
- Procesamiento de documentos con imágenes en persa: al conservar la capacidad de visión (30/30 en Vision-30), puede extraer y describir contenido de capturas, formularios o documentos escaneados.
- Agentes con tool calling: los esquemas estructurados y la resistencia a inyección de prompts lo hacen adecuado para agentes que invocan APIs en entornos con entradas no confiables.
- Despliegue local en escritorio: las cuantizaciones Q4_K_M (5,4 GB) y Q8_0 (9,1 GB) permiten ejecutarlo con Ollama o llama.cpp en equipos sin GPU de datacenter.
- Traducción y redacción persa-inglés: el modelo bilingüe puede asistir en redacción de correos, artículos o documentación técnica entre ambos idiomas.

## Benchmarks y rendimiento

Datos de la model card (comparativa con el modelo base y otras variantes de la familia):

| Modelo | Params | MasalBench (1.700) | PQuAD-test (F1/EM) | WMT24++ (chrF++) | Global-MMLU-fa | Conv persa (5-dim) | Truncs @640 | Loops | Thinking (120) | HumanEval (164) |
|---|---|---|---|---|---|---|---|---|---|---|
| Ferdowsi 9B v1 | 9B | 82,1 % (ctx 95,7 %) | 85,5 % / 61,8 % | 48,2 (0,0 bleed) | 60,2 % | 43,6 % (8/8 dom) | 1,2 % | 9,3 % | 85,0 % | 136 (+3) |
| Ferdowsi 4B v1 | 4B | 76,8 % (ctx 90,3 %) | 85,2 % / 63,0 % | 46,9 (0,0 bleed) | 53,9 % | 33,0 % (2,0x) | 1,0 % | 14,7 % | 79,2 % | 128 |
| Ferdowsi 2B v1 | 2B | No disponible (tabla truncada en la información) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Otros resultados citados en la model card para Ferdowsi 9B v1: puntuación conversacional persa 2,15 veces la del 9B original, Thinking Gate 120 con +14,2 pp y +40 pp en conversaciones persas de 9-16 turnos, Tool30 con 44/45 (sin think) y 43/45 (con think), Tool-Inject-60 con 51/60 frente a 46/60 del original, y Vision-30 con 30/30. No se han publicado resultados completos del modelo base Qwen3.5-9B en la información disponible más allá de los puntos de comparación mencionados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,4 GB para Q4_K_M y 9,1 GB para Q8_0, más el proyector de visión mmproj BF16 (879 MB) si se usa multimodalidad.
- GPU recomendadas: no disponibles en la información; por tamaño, cabría en GPUs de consumo con 8-12 GB de VRAM para Q4_K_M y en GPUs de 12-16 GB para Q8_0.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4080 o RTX 4090 con Q4_K_M y Q8_0; no se confirma en la información.
- Opciones de despliegue: Ollama (incluye Modelfile), LM Studio, llama.cpp, y la variante BF16 canónica para vLLM y SGLang.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Rendimiento persa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ferdowsi 9B v1 (GGUF) | 9B | No disponible | MasalBench 82,1 %, PQuAD 85,5 % F1, HumanEval 136/164 | Apache 2.0 | GGUF, BF16, MLX 8-bit/4-bit |
| Qwen3.5-9B (base) | 9B | No disponible | HumanEval 133/164; puntuación conversacional persa 2,15x inferior; Thinking Gate 120 con -14,2 pp | No disponible en la información | BF16 y cuantizaciones estándar |
| Ferdowsi 4B v1 | 4B | No disponible | MasalBench 76,8 %, PQuAD 85,2 % F1, HumanEval 128/164 | Apache 2.0 | BF16, GGUF, MLX 8-bit |
| Ferdowsi 2B v1 | 2B | No disponible | No disponible | Apache 2.0 | BF16, GGUF, MLX 8-bit |

La comparativa con otros modelos persas de terceros no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una "research preview": la model card la etiqueta como primera entrega pública, sin garantías de estabilidad para producción.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: el entrenamiento incluye 1,0 M de tokens de abstención y la model card reporta 0 acciones fabricadas en Tool-Inject-60, pero no se cuantifica la tasa de alucinación general.
- Limitaciones de idioma: solo persa e inglés; no hay datos de rendimiento en otros idiomas.
- Longitud de contexto: no disponible; la model card menciona truncamientos al 1,2 % en evaluaciones a 640 tokens, pero no especifica la ventana máxima.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5.
- Caveat para producción: las cuantizaciones GGUF pueden degradar ligeramente el rendimiento (HumanEval: 137 en Q8, 135 en Q4 frente a 136 en BF16); para máxima fidelidad se recomienda la variante BF16 canónica.
- El proyector de visión (mmproj) es un archivo separado que debe cargarse junto al modelo para usar multimodalidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-GGUF
- Modelo base BF16: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1
- Variante MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-MLX-4bit
- Ferdowsi 4B v1 BF16: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1
- Ferdowsi 4B v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-GGUF
- Ferdowsi 4B v1 MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-MLX-8bit
- Ferdowsi 2B v1 BF16: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1
- Ferdowsi 2B v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1-GGUF
- Ferdowsi 2B v1 MLX 8-bit: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1-MLX-8bit
- Página de la organización: https://huggingface.co/ClueyLabs
- Sitio web de Cluey Labs: https://clueylabs.com/
