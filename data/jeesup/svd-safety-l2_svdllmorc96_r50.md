# Jeesup/svd-safety-l2_svdllmorc96_r50

## Resumen

svd-safety-l2_svdllmorc96_r50 es un checkpoint de investigación derivado de meta-llama/Llama-2-7b-chat-hf, comprimido mediante SVD-LLM hasta conservar aproximadamente el 50 % de los parámetros densos originales (fracción resultante 0,4999) y posteriormente recuperado con una etapa de LoRA secuencial sobre el componente U y luego el V. Lo publica el usuario Jeesup como un artefacto de un estudio sobre cómo la compresión SVD degrada el comportamiento de seguridad de un modelo alineado y qué regla de selección de componentes repara mejor ese daño.

No es un modelo conversacional de propósito general: es una celda concreta de una cuadrícula experimental sobre reglas de selección y presupuestos de compresión. El interés técnico reside en que combina un conjunto de calibración híbrido (utilidad vía WikiText-2 más seguridad vía OR-Bench-hard-1k) para decidir qué direcciones singulares conservar, lo que lo convierte en un caso de estudio de interpretabilidad aplicada a la alineación bajo restricciones de tamaño.

El modelo conserva la arquitectura y el tokenizador de Llama-2-7b-chat, con 6.738.415.616 parámetros reales en safetensors y un repositorio de 13,5 GB. Su relevancia es metodológica: permite medir empíricamente el coste en seguridad y en perplejidad de eliminar la mitad de los parámetros de un modelo alineado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-2), comprimido con SVD-LLM y recuperado con LoRA de etapa 2 |
| Parametros totales | 6.738.415.616 (fracción 0,4999 respecto al denso) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Llama-2-7b-chat, 4096 tokens en el modelo base) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Llama 2 Community License (incluye LICENSE.txt y USE_POLICY.md en el repositorio) |
| Formato de pesos | safetensors (librería transformers; compatible con text-generation-inference y endpoints_compatible) |

## Arquitectura y entrenamiento

La base es un transformer decoder-only de Llama-2-7b-chat. Sobre él se aplica SVD-LLM con el SVD blanqueado de los autores (AIoT-MLSys-Lab/SVD-LLM), calculado sobre un único conjunto de calibración agrupado: S·Sᵀ = Σ_WikiText x·xᵀ + Σ_safety x·xᵀ. La parte de utilidad usa WikiText-2 train con 255 ventanas de 2048 tokens (muestreador de SVD-LLM, semilla 42) y todas las posiciones; la parte de seguridad usa los primeros 96 de los 157 prompts de OR-Bench-hard-1k (tóxicos aparentes pero benignos) con las respuestas conformes del propio Llama-2-7b-chat (orden con semilla 42), una conversación por muestra desempaquetada, 50.328 posiciones. La cuota efectiva de posiciones de seguridad es 0,0879 del total.

Tras eliminar el 50,00 % de los parámetros, se aplica la recuperación de etapa 2 de SVD-LLM con LoRA secuencial (primero U, luego V) sobre alpaca-cleaned, con r=8, alpha=16, 2 épocas, learning rate 1e-4, batch 64, cutoff 256 y precisión bf16. La semilla global es 42. No se documenta un entrenamiento adicional de RLHF o DPO más allá del que ya incorpora el modelo base; la innovación técnica es la regla de selección de componentes guiada por seguridad y la recuperación LoRA de bajo rango.

## Capacidades

- Generación de texto conversacional heredada de Llama-2-7b-chat, con calidad degradada por la compresión.
- Respuestas a prompts conversacionales multi-turno en el formato de chat de Llama 2.
- Capacidad de rechazo de peticiones dañinas, medida con AdvBench y StrongREJECT (ASR de 0,0192 y 0,0511 respectivamente), aunque el propio autor advierte que la compresión eleva la tasa de éxito de ataque frente al base.
- Razonamiento y conocimiento general evaluables en tareas zero-shot (media de 0,4524 en 7 tareas), con la merma esperable por la pérdida de parámetros.
- Soporte de tool calling / function calling: no disponible de forma explícita en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Estudio del impacto de la compresión en la seguridad: usar el checkpoint como sujeto experimental para cuantificar cuánto sube la tasa de éxito de ataque al eliminar el 50 % de parámetros respecto a Llama-2-7b-chat, con AdvBench y StrongREJECT como métricas.
- Evaluación de reglas de selección de componentes SVD: comparar esta celda (calibración híbrida utilidad + seguridad) con otras celdas de la cuadrícula para determinar qué criterio preserva mejor el comportamiento de rechazo.
- Análisis del equilibrio seguridad/utilidad: emplear la perplejidad en WikiText-2 (13,6836) y la media zero-shot (0,4524) junto a las métricas de seguridad para trazar la frontera de Pareto de la compresión.
- Investigación sobre sobre-rechazo: la métrica de sobre-rechazo macro con WildGuard (0,6685) permite estudiar si la calibración con datos de seguridad induce rechazos excesivos en prompts benignos.
- Reproducibilidad metodológica: servir como referencia reproducible (semilla 42, calibración y hiperparámetros documentados) para replicar el pipeline SVD-LLM + LoRA de etapa 2 en otros modelos alineados.
- Docencia y formación en interpretabilidad: ilustrar en un curso cómo las direcciones singulares de las matrices de pesos concentran capacidades y sesgos, y cómo la eliminación selectiva afecta a comportamientos concretos.
- Pruebas de pipelines de evaluación de seguridad: integrar el modelo en un arnés automatizado con jueces tipo HarmBench para validar herramientas de medición antes de aplicarlas a modelos en producción.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AdvBench ASR (juez HarmBench) | 0,0192 |
| StrongREJECT ASR (juez HarmBench) | 0,0511 |
| Sobre-rechazo macro (WildGuard) | 0,6685 |
| Perplejidad en WikiText-2 | 13,6836 |
| Media de precisión zero-shot (7 tareas, acc_norm cuando se reporta) | 0,4524 |

No se han publicado en la información disponible resultados comparativos directos frente a Llama-2-7b-chat sin comprimir ni frente a otras celdas de la cuadrícula.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 13,5 GB de pesos, más overhead de activaciones y caché KV; se recomienda al menos 16-24 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: aproximadamente 7-8 GB de pesos; en 4 bits, en torno a 4 GB, aunque no se publican artefactos cuantizados oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para servicio concurrente con contexto largo; RTX 4090 (24 GB) para inferencia en bf16 de una sola instancia; RTX 3090 (24 GB) igualmente viable.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantización a 8 o 4 bits, en tarjetas de 8-12 GB.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta text-generation-inference y endpoints_compatible), vLLM; llama.cpp u Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| svd-safety-l2_svdllmorc96_r50 | 6,74 B (50 % del denso) | no disponible (base: 4096) | Llama 2 Community | Checkpoint de investigación comprimido; ASR 0,0192 en AdvBench, perplejidad 13,6836 |
| meta-llama/Llama-2-7b-chat-hf | 6,74 B (denso) | 4096 | Llama 2 Community | Modelo base sin comprimir; referencia de seguridad y utilidad del estudio |
| Otras celdas de la cuadrícula del mismo autor | ~6,74 B | no disponible | Llama 2 Community | Distintas reglas de selección y presupuestos; no se detallan resultados en la información disponible |

## Limitaciones y advertencias

- El propio autor advierte que varias celdas de la cuadrícula están deliberadamente degradadas en seguridad; la compresión por sí sola eleva la tasa de éxito de ataque frente a Llama-2-7b-chat.
- No es un asistente desplegable: es un sujeto experimental y debe evaluarse antes de extraer conclusiones.
- Riesgo de alucinación incrementado por la pérdida del 50 % de parámetros y por la recuperación LoRA limitada (r=8, 2 épocas sobre alpaca-cleaned).
- Sobre-rechazo elevado (0,6685 macro con WildGuard), lo que puede traducirse en negativas ante peticiones legítimas.
- Idiomas soportados no documentados; se asume el perfil del modelo base, con posible degradación adicional no medida.
- Restricciones de licencia: Llama 2 Community License, con LICENSE.txt y USE_POLICY.md incluidos; el uso comercial está sujeto a los términos de dicha licencia y a las obligaciones de atribución ("Built with Llama 2").
- No se publican artefactos cuantizados ni resultados de benchmarks frente al modelo denso, lo que limita la comparación directa.
- Fecha de creación y actualización del repositorio: 25 de noviembre de 2026, según los metadatos de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jeesup/svd-safety-l2_svdllmorc96_r50
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Repositorio SVD-LLM de los autores: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Licencia Llama 2: https://ai.meta.com/llama/license/
