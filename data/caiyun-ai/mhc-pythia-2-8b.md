# Caiyun-AI/mHC-Pythia-2.8B

## Resumen

mHC-Pythia-2.8B es un modelo de lenguaje base preentrenado de 2,78 mil millones de parámetros desarrollado por Caiyun-AI. Se trata de un modelo de comparación publicado junto a LoomPythia-2.8B, creado para evaluar el impacto de la arquitectura mHC (multi-stream, con cuatro flujos) frente a la arquitectura estándar de Pythia de EleutherAI, manteniendo un presupuesto de parámetros equivalente y el mismo tokenizador. Emplea ramas seriales de atención y MLP con normalización QK y una ventana de contexto de 2048 tokens.

El modelo se entrenó sobre aproximadamente 300.000 millones de tokens del dataset Pile, replicando el régimen de entrenamiento de la familia Pythia. Su relevancia es fundamentalmente académica: sirve como referencia controlada en el artículo "Rewirable Circuits in Transformers with Loom Attention" (arXiv:2611.30634) para medir cómo las modificaciones arquitectónicas afectan al rendimiento en tareas de comprensión y modelado del lenguaje. No es un modelo instruido ni un asistente conversacional.

Al estar publicado como modelo base de comparación, su interés práctico para producción es limitado; su valor reside en la reproducibilidad de experimentos de arquitectura y en la posibilidad de estudiar variantes estructurales de transformers causales con el mismo presupuesto de cómputo que Pythia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con 4 flujos mHC, ramas seriales de atención/MLP y normalización QK |
| Parametros totales | 2.775.263.813 (2,78B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; se puede cuantizar con herramientas estándar, pero no se documentan variantes oficiales) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 5,6 GB) |

## Arquitectura y entrenamiento

mHC-Pythia-2.8B es un transformer causal con una variante arquitectónica denominada mHC de cuatro flujos, que organiza el cómputo en ramas seriales de atención y MLP en lugar del bloque residual convencional. Incorpora normalización QK en la atención y mantiene el tokenizador original de Pythia. El modelo se entrenó sobre aproximadamente 300.000 millones de tokens del dataset Pile, con el mismo presupuesto de parámetros que Pythia-2.8B, lo que permite una comparación controlada entre ambas arquitecturas. No se documenta en la información disponible si hubo fases de RLHF, DPO o ajuste fino supervisado; se trata de un modelo base preentrenado.

El repositorio incluye código opcional de prefill optimizado para PyTorch/Triton en los ficheros `fast_inference.py` y `mhc_kernels.py`, aunque la carga estándar con Hugging Face utiliza la implementación de referencia. La innovación principal es la propia estructura mHC y su evaluación frente a LoomPythia, que emplea atención Loom con circuitos reconfigurables.

## Capacidades

- Generación de texto autoregresiva en inglés como modelo base causal.
- Modelado del lenguaje y cálculo de perplejidad sobre corpus en inglés.
- Razonamiento de sentido común y comprensión lectora a nivel de modelo base (evaluado en PIQA, WinoGrande, ARC, SciQ, BoolQ, HellaSwag y RACE).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso estructurado.
- Capacidades multilingües limitadas al inglés según la model card.
- No incluye modo thinking, visión ni audio.
- No es un modelo instruido: no sigue instrucciones de forma fiable sin ajuste adicional.

## Casos de uso

- Investigación en arquitecturas de transformers: sirve como referencia controlada para comparar variantes estructurales (mHC frente a Pythia estándar) con idéntico presupuesto de parámetros y datos de entrenamiento.
- Evaluación de perplejidad y benchmarks de modelado del lenguaje: permite medir el efecto de cambios arquitectónicos sobre Pile y FLAN sin confundir variables de tamaño o tokenizador.
- Reproducibilidad de experimentos académicos: al compartir tokenizador y datos con Pythia, facilita la replicación de resultados del artículo LoomFormer.
- Base para ajuste fino supervisado: al ser un modelo base, puede servir de punto de partida para tareas downstream en inglés mediante fine-tuning específico.
- Estudio de eficiencia de kernels: el código Triton incluido permite analizar el rendimiento del prefill en la variante mHC frente a implementaciones de referencia.
- Generación de texto exploratoria en inglés: útil para pruebas de completado y análisis cualitativo de la salida del modelo base en entornos de investigación.

## Benchmarks y rendimiento

Resultados reportados en la model card (columnas de tarea en accuracy 0-shot, %; perplejidad menor es mejor):

| Modelo | Parametros | Pile ppl | FLAN ppl | LAMBADA | PIQA | WinoGrande | ARC-E | ARC-C | SciQ | BoolQ | HellaSwag | RACE-M | RACE-H | Media 0-shot / 5-shot |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Pythia-2.8B | 2,78B | 6,63 | 8,16 | 64,7 | 73,9 | 59,4 | 64,4 | 29,5 | 88,2 | 64,5 | 45,4 | 38,1 | 34,9 | 56,3 / 57,3 |
| Pythia-6.9B | 6,86B | 6,29 | 7,85 | 67,3 | 75,2 | 60,9 | 67,3 | 31,3 | 89,7 | 63,7 | 48,0 | 40,6 | 37,0 | 58,1 / 59,3 |
| mHC-Pythia-2.8B | 2,78B | 6,24 | 7,35 | 68,5 | 74,4 | 62,8 | 67,1 | 30,7 | 90,5 | 66,9 | 47,5 | 42,3 | 37,0 | 58,8 / 59,9 |
| Pythia-12B | 11,85B | 6,01 | 7,26 | 70,5 | 76,0 | 63,9 | 70,2 | 31,8 | 90,2 | 67,4 | 50,3 | 40,6 | 38,3 | 59,9 / 60,8 |
| LoomPythia-2.8B | 2,78B | 6,02 | 6,94 | 71,8 | 74,7 | 63,7 | 68,5 | 31,7 | 92,4 | 65,8 | 49,1 | 42,3 | 39,0 | 59,9 / 61,6 |

mHC-Pythia-2.8B supera a Pythia-2.8B en perplejidad de Pile (6,24 frente a 6,63) y FLAN (7,35 frente a 8,16), y en la media de 10 tareas (58,8 frente a 56,3 en 0-shot; 59,9 frente a 57,3 en 5-shot), acercándose a Pythia-6.9B y Pythia-12B con la mitad o un cuarto de los parámetros.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 5,6 GB solo para pesos, más memoria para activaciones y caché KV; en la práctica, unos 8-12 GB según longitud de secuencia y lote.
- VRAM estimada en cuantización de 8 bits: alrededor de 3 GB para pesos; en 4 bits, en torno a 1,5-2 GB (sin variantes oficiales documentadas).
- GPU recomendadas: A100, H100, L40S o RTX 4090 para inferencia en precisión completa; RTX 3090/4080 y GPUs con 12-16 GB para bfloat16 con lotes pequeños.
- Cabe en GPUs de consumo: sí, en RTX 3090, RTX 4080, RTX 4090 y tarjetas con al menos 8-12 GB en bfloat16; en 4 bits cabría en GPUs de 6-8 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True` (implementación de referencia), código Triton opcional para prefill; no se documenta soporte oficial de vLLM, llama.cpp, Ollama o TGI, y la arquitectura personalizada puede requerir adaptaciones.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pile ppl | Media 0-shot / 5-shot | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| mHC-Pythia-2.8B | 2,78B | 2048 | 6,24 | 58,8 / 59,9 | No disponible | Hugging Face (Caiyun-AI) |
| Pythia-2.8B | 2,78B | 2048 | 6,63 | 56,3 / 57,3 | Apache 2.0 (modelo original de EleutherAI) | Hugging Face (EleutherAI) |
| LoomPythia-2.8B | 2,78B | No disponible | 6,02 | 59,9 / 61,6 | No disponible | Hugging Face (Caiyun-AI) |
| Pythia-6.9B | 6,86B | 2048 | 6,29 | 58,1 / 59,3 | Apache 2.0 (modelo original de EleutherAI) | Hugging Face (EleutherAI) |

## Limitaciones y advertencias

- Modelo base preentrenado: no está instruido ni alineado, por lo que no sigue instrucciones de forma fiable y puede generar contenido inapropiado o incoherente.
- Riesgo de alucinación inherente a los modelos de lenguaje base, sin mecanismos de verificación factual.
- Ventana de contexto limitada a 2048 tokens, insuficiente para tareas de contexto largo.
- Soporte únicamente en inglés según la model card.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor; tratar como restrictiva hasta aclaración.
- Requiere `trust_remote_code=True` y código personalizado (`pythia_mhc`), lo que implica revisar el código antes de ejecutarlo en producción.
- Sesgos no documentados: no se detallan evaluaciones de sesgo, toxicidad o seguridad.
- Compatibilidad limitada con ecosistemas de despliegue estándar (vLLM, llama.cpp, TGI) debido a la arquitectura personalizada.
- Publicado como modelo de comparación académica; no está pensado como producto listo para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Caiyun-AI/mHC-Pythia-2.8B
- Modelo LoomPythia-2.8B: https://huggingface.co/Caiyun-AI/LoomPythia-2.8B
- Código LoomFormer / LoomPythia: https://github.com/Caiyun-AI/LoomFormer
- Paper (LoomFormer, arXiv:2611.30634): https://arxiv.org/abs/2611.30634
- Baseline Pythia-2.8B: https://huggingface.co/EleutherAI/pythia-2.8b
