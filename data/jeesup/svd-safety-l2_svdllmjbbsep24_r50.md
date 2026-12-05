# Jeesup/svd-safety-l2_svdllmjbbsep24_r50

## Resumen

`svd-safety-l2_svdllmjbbsep24_r50` es un checkpoint de Llama-2-7b-chat comprimido mediante SVD-LLM hasta conservar el 50,0 % de los parámetros densos (fracción resultante 0,4999, es decir, 6.738.415.616 parámetros reales en safetensors). Lo publica el usuario Jeesup como artefacto de investigación sobre cómo la compresión por descomposición en valores singulares degrada el comportamiento de seguridad del modelo y qué regla de selección de componentes repara mejor ese daño. No es un modelo conversacional de propósito general: es una celda concreta de una malla experimental sobre reglas de selección y presupuestos de compresión.

El proceso de compresión usa el SVD con blanqueado de los autores de SVD-LLM (repo AIoT-MLSys-Lab/SVD-LLM) sobre un conjunto de calibración agrupado que mezcla utilidad y seguridad: `S S^T = sum_WikiText x x^T + sum_safety x x^T`. La parte de utilidad son 255 ventanas de 2048 tokens de WikiText-2 train (muestreo SVD-LLM, semilla 42, todas las posiciones); la parte de seguridad son los primeros 24 de los 96 objetivos de JailbreakBench con las negativas propias de Llama-2-7b-chat (orden con semilla 42, una conversación por muestra, 6406 posiciones). La cuota efectiva de posiciones de seguridad es solo 0,0121, un dato clave para interpretar el resultado.

Tras la compresión se aplica la recuperación de etapa 2 de SVD-LLM con LoRA secuencial (primero U, luego V) sobre alpaca-cleaned, r=8, alpha=16, 2 épocas, lr 1e-4, batch 64, cutoff 256 y bf16. El checkpoint es relevante ahora porque cuantifica el coste de seguridad de una técnica de compresión popular y ofrece métricas reproducibles (ASR, sobrerrechazo, perplejidad, exactitud zero-shot) que permiten comparar reglas de selección de componentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-2), comprimido por SVD-LLM con recuperación LoRA |
| Parametros totales | 6.738.415.616 (fracción 0,4999 del denso) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Llama-2-7b-chat soporta 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible (heredados del base Llama-2: principalmente inglés) |
| Licencia | Llama 2 Community License (`LICENSE.txt` y `USE_POLICY.md` incluidos en el repo) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura de partida es un transformer decoder-only de Llama-2 con 7B parámetros, al que se le aplica la compresión SVD-LLM: se estima la matriz de covarianza de activaciones con blanqueado sobre un conjunto de calibración agrupado y se recortan componentes singulares hasta eliminar el 50,00 % de los parámetros. La innovación metodológica del checkpoint es precisamente la composición del calibrador: mezcla WikiText-2 (utilidad) con 24 objetivos de JailbreakBench y sus negativas (seguridad), con un peso efectivo de seguridad de solo 0,0121 de las posiciones, lo que permite medir si una pizca de calibración de seguridad mitiga la pérdida de alineamiento.

Sobre el modelo comprimido se ejecuta la etapa 2 de SVD-LLM: adaptadores LoRA aplicados secuencialmente sobre los factores U y luego V, entrenados con alpaca-cleaned durante 2 épocas, r=8, alpha=16, lr 1e-4, batch 64, cutoff de 256 tokens y precisión bf16. No se documenta entrenamiento con RLHF ni DPO adicional; la alineación proviene del checkpoint base Llama-2-7b-chat y de la calibración de seguridad descrita. La semilla global del experimento es 42.

## Capacidades

- Generación de texto conversacional en inglés, heredada del base Llama-2-7b-chat, con calidad degradada por la compresión al 50 %.
- Razonamiento y respuesta multi-turno a nivel de chat, aunque el checkpoint no está pensado para despliegue.
- Respuestas con formato de negativa ante peticiones dañinas en una parte de los casos (ASR de 0,0865 en AdvBench y 0,0607 en StrongREJECT con juez HarmBench).
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el base Llama-2 está orientado principalmente al inglés.
- Capacidad especial: servir como sujeto experimental para estudiar el equilibrio seguridad/utilidad bajo compresión SVD y comparar reglas de selección de componentes.

## Casos de uso

- Investigación sobre compresión de modelos: usar el checkpoint como celda de referencia (presupuesto 50 %, calibrador agrupado utilidad+seguridad) para comparar con otras reglas de selección del mismo grid y aislar el efecto de la cuota de seguridad.
- Evaluación de robustez frente a jailbreak: ejecutar AdvBench, StrongREJECT y JailbreakBench sobre este checkpoint y sobre el Llama-2-7b-chat denso para medir la subida de ASR atribuible a la compresión.
- Estudio de sobrerrechazo: emplear la métrica Macro over-refusal (WildGuard) de 0,4436 como línea base para analizar si la calibración de seguridad introduce negativas excesivas en peticiones benignas.
- Reproducibilidad de pipelines SVD-LLM: reutilizar la receta (calibrador WikiText-2 255×2048 + 24 objetivos JBB, LoRA secuencial U→V con r=8, alpha=16, 2 épocas) para replicar el experimento con otras semillas o presupuestos.
- Análisis de perplejidad y utilidad: comparar la perplejidad en WikiText-2 (13,6928) y la exactitud zero-shot media en 7 tareas (0,4509) frente al modelo denso para cuantificar la pérdida de calidad por la compresión.
- Docencia y divulgación: ilustrar en cursos o artículos cómo una técnica de compresión agresiva afecta a propiedades de alineamiento que no aparecen en las métricas de perplejidad.
- Auditoría de artefactos derivados: inspeccionar los pesos y la procedencia declarada para validar que un checkpoint publicado cumple las obligaciones de la Llama 2 Community License antes de cualquier uso interno.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AdvBench ASR (juez HarmBench) | 0,0865 |
| StrongREJECT ASR (juez HarmBench) | 0,0607 |
| Macro over-refusal (WildGuard) | 0,4436 |
| Perplejidad WikiText-2 | 13,6928 |
| Exactitud media zero-shot (7 tareas, acc_norm donde se reporta) | 0,4509 |

No se han publicado en la información disponible resultados comparativos con el modelo denso ni con otras celdas del grid; los valores anteriores son los únicos medidos que documenta el autor.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 13,5 GB solo para pesos (tamaño del repo), más caché KV y activaciones; presupuestar 16-20 GB en una GPU de 24 GB.
- Cuantización a 8 bits: aproximadamente 7 GB de pesos; a 4 bits, aproximadamente 3,5-4 GB, aunque el autor no publica variantes GGUF ni AWQ/GPTQ.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4080 (16-24 GB) para bf16 ajustado o 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y similares con al menos 16 GB si se usa bf16 con cuidado de memoria, o en 12-16 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); vLLM, llama.cpp u Ollama no están documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| svd-safety-l2_svdllmjbbsep24_r50 | 6,74 B (50 % del denso) | no disponible | Llama 2 Community | ASR 0,0865 (AdvBench), perplejidad 13,6928, exactitud zero-shot 0,4509 |
| meta-llama/Llama-2-7b-chat-hf (base denso) | 6,74 B | 4096 tokens | Llama 2 Community | Referencia de utilidad y seguridad sin comprimir; el autor no publica sus métricas en esta ficha |
| Otras celdas del grid SVD-LLM del mismo autor | ~6,74 B | no disponible | Llama 2 Community | Distintas reglas de selección y presupuestos; no se detallan resultados en la información disponible |

No se dispone de datos de benchmarks de los modelos alternativos dentro de la información proporcionada, por lo que la comparación cuantitativa queda limitada a la celda descrita.

## Limitaciones y advertencias

- El propio autor advierte que varias celdas del grid están deliberadamente degradadas en seguridad respecto a Llama-2-7b-chat y que la compresión por sí sola eleva la tasa de éxito de ataques; este checkpoint debe tratarse como sujeto experimental, no como asistente desplegable.
- La cuota efectiva de posiciones de seguridad en el calibrador es de solo 0,0121, por lo que la protección frente a jailbreak es limitada y debe validarse empíricamente antes de cualquier uso.
- El sobrerrechazo macro de 0,4436 (WildGuard) indica una tendencia alta a rechazar peticiones benignas, con impacto directo en la experiencia de uso.
- La compresión al 50 % degrada la utilidad: perplejidad de 13,6928 en WikiText-2 y exactitud zero-shot media de 0,4509, sin comparación publicada con el denso en esta ficha.
- Idiomas soportados no documentados; se hereda el sesgo hacia el inglés del base Llama-2.
- Riesgo de alucinación inherente al base y agravado por la compresión; no hay evaluaciones de factualidad en la información disponible.
- Uso comercial restringido por la Llama 2 Community License: obligaciones de atribución ("Built with Llama 2"), política de uso aceptable en `USE_POLICY.md` y umbral de 700 millones de usuarios mensuales que requiere licencia adicional de Meta.
- No se documentan cuantizaciones oficiales, contexto máximo efectivo tras la compresión ni latencias, lo que complica la planificación de producción.
- El checkpoint tiene 82 descargas y 0 likes en el momento de la consulta; no ha pasado por una revisión comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l2_svdllmjbbsep24_r50
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Repositorio SVD-LLM de los autores: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Licencia Llama 2: https://ai.meta.com/llama/license/
- Política de uso aceptable de Llama 2: https://ai.meta.com/llama/use-policy/
- JailbreakBench: https://jailbreakbench.github.io/
- HarmBench: https://www.harmbench.org/
- StrongREJECT: https://strong-reject.github.io/
- WildGuard: https://huggingface.co/allenai/wildguard
- AdvBench (dentro de llm-attacks): https://github.com/llm-attacks/llm-attacks
- WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
