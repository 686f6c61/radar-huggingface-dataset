# legeriergeek/trime-3.00-v2

## Resumen
trime-3.00-v2 es un modelo de lenguaje de 99,6 millones de parametros (78,7 millones sin contar los embeddings) entrenado desde cero por un agente de codigo autonomo (Nexus Auto en OpenCode) bajo la direccion de legeriergeek. Se trata de la continuacion del modelo original trime-3.00: parte de sus pesos publicados y extiende el entrenamiento hasta 9,46 mil millones de tokens con un decaimiento lineal WSD completo, lo que eleva la puntuacion en el Intelligence Index del Open_SLM_Leaderboard de 17,26 a 19,40.

El objetivo declarado del proyecto es medir el suelo de coste de un entrenamiento genuino y completamente reproducible: 3,00 dolares de preentrenamiento y 3,38 dolares en total, con una RTX 3080 de 20 GB alquilada a 0,127 dolares por hora durante unas 19 horas para la ejecucion canonica y una H100 financiada con creditos gratuitos de Modal para la continuacion. La arquitectura es un transformer estilo LLaMA con pre-RMSNorm, RoPE, QK-RMSNorm por cabeza, MLP ReLU² de 4x de dimension, embeddings atados y soft-capping de logits con tanh a 30, en 16 capas de 640 dimensiones, 10 cabezas de 64 dimensiones y un vocabulario BPE de 32.768 tokens.

Es relevante ahora porque documenta con cifras verificables el coste minimo de un entrenamiento from-scratch con hiperparametros canonicos, sin trucos de speedrun, y porque sirve como referencia para quienes quieran reproducir o auditar un entrenamiento de pequena escala con un presupuesto minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo LLaMA (pre-RMSNorm, RoPE, QK-RMSNorm, MLP ReLU², sin bias) |
| Parametros totales | 99.637.888 (78,7 M sin embeddings) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (secuencia maxima configurada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (segun tags de la model card); el campo de idiomas del Hub no esta disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Complemento de la tabla: capas 16, dimension 640, cabezas 10 de 64 dimensiones, vocabulario BPE 32.768 tokens, embeddings de entrada y salida atados, soft-capping de logits tanh a 30.

## Arquitectura y entrenamiento
El backbone es un transformer LLaMA con RMSNorm previa, RoPE y sin terminos de bias. Sobre esa base se anaden varias de las piezas habituales de la linea modded-nanogpt: normalizacion RMS por cabeza sobre queries y claves antes de RoPE (QK-RMSNorm, inspirada en ViT-22B y Chameleon), MLP con activacion ReLU al cuadrado de dimension 4x, proyecciones residuales de salida con inicializacion a cero, soft-capping de logits con tanh a 30 para estabilidad en fp16 y embeddings de entrada y salida atados. La mezcla de datos replica la de SmolLM/SmolLM2 con pesos 72/15/8/5 sobre FineWeb-Edu, Cosmopedia, matematicas y codigo.

El entrenamiento usó dos optimizadores en paralelo: Muon (momento 0,95, Nesterov, 5 iteraciones de Newton-Schulz) para las matrices ocultas y AdamW (beta 0.9/0.95) para embeddings y normas. El schedule WSD cubre 36.100 pasos: 250 de calentamiento, fase estable larga y decaimiento lineal hasta 0,1x en el ultimo 10 % (3.610 pasos, 0,946 B tokens). El lote es de 262.144 tokens por paso (128 ventanas) en bf16 con pesos maestros en fp32. La ejecucion canonica original usó 3,2 B tokens con secuencia 1024, Muon lr 0,03 y AdamW lr 1,5e-3 en 12.207 pasos; la continuacion v2 retomo los pesos publicados hasta 9,46 B tokens y 36.100 pasos con Muon lr 0,02, AdamW lr 1e-3 y secuencia 2048, con una perdida de validacion final de 2,6853 (perplejidad 14,66) frente a 2,7396 justo antes del decaimiento en el paso 32.200.

## Capacidades
- Generacion de texto en ingles con coherencia gramatical basica.
- Razonamiento factual elemental: la model card cita como ejemplo que conoce la capital de Francia.
- Entrenamiento from-scratch reproducible y auditable con coste documentado.
- Prompt de chat hermano (SFT) mencionado como proyecto separado (0,38 dolares adicionales); no consta que los pesos publicados de esta v2 incluyan la variante de chat.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado en los tags; no disponible detalle adicional.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso
- Evaluacion de coste minimo de entrenamiento: usar la receta (Muon + AdamW, WSD, mezcla 72/15/8/5) como linea base reproducible para comparar el coste real de un run from-scratch con hiperparametros canonicos.
- Investigacion academica sobre modelos de <100 M: prototipar modificaciones de arquitectura (QK-RMSNorm, ReLU², soft-capping) con presupuesto de decenas de dolares y ventana de 2.048 tokens.
- Generacion de texto de bajo coste en produccion: el modelo ocupa 0,4 GB en repositorio, por lo que puede desplegarse en CPU o en GPU consumer para tareas de completado de texto simples sin requisitos de alta calidad.
- Benchmarking de leaderboards de modelos pequenos: sirve como punto de comparacion en el Open_SLM_Leaderboard (Intelligence Index 19,40) frente a otros SLM de rango similar.
- Educacion y divulgacion: el repositorio documenta arquitectura, hiperparametros y costes con detalle suficiente para explicar el ciclo completo de preentrenamiento de un LLM.
- Punto de partida para SFT propio: los pesos base pueden afinarse con datos especificos de dominio en una GPU consumer, dado el tamano reducido del modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato numerico publicado es el del Intelligence Index del Open_SLM_Leaderboard: 19,40 para trime-3.00-v2 frente a 17,26 para el trime-3.00 original (con ArithMark 4 sustituido por ArithMark 3). Perdida de validacion final: 2,6853 (perplejidad 14,66).

## Requisitos de hardware
- Inferencia en fp16/bf16: ~0,2 GB de pesos (99,6 M parametros) mas memoria de activaciones para 2.048 tokens; cabe comodamente en cualquier GPU consumer, incluso en CPU.
- VRAM estimada: no disponible en detalle por cuantizacion; el repositorio pesa 0,4 GB.
- GPU recomendadas: no se especifican para inferencia; el entrenamiento original usó 1x RTX 3080 20 GB y la continuacion 1x H100.
- Cabe en consumer GPU: si, en practicamente cualquier tarjeta moderna (RTX 4090, RTX 3080, incluso iGPU/CPU).
- Opciones de despliegue: transformers (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para inferencia; en entrenamiento se registraron 42,9 k tokens/s en RTX 3080 y ~325 k tokens/s en H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trime-3.00-v2 | 99,6 M | 2.048 | 9,46 B | Apache-2.0 | Hugging Face |
| SmolLM2-135M | 135 M | no disponible en esta ficha | 2 T (segun la model card) | Apache-2.0 | Hugging Face |
| trime-3.00 (original) | 99,6 M | 1.024 (run canonico) | 3,2 B | Apache-2.0 | Hugging Face |

No hay datos de rendimiento comparativo entre estos modelos en la informacion proporcionada, salvo el ya citado del Intelligence Index de 19,40 frente a 17,26 del original.

## Limitaciones y advertencias
- Modelo de 99,6 M de parametros entrenado con 9,46 B tokens: la capacidad factual y de razonamiento es muy limitada; la propia model card admite que sus opiniones sobre la Luna son incorrectas.
- Riesgo alto de alucinacion en hechos, matematicas y codigo.
- Ventana de contexto de solo 2.048 tokens: no apto para conversaciones largas ni documentos extensos.
- Solo ingles declarado; no disponible soporte multilingue.
- No consta tool calling, function calling ni capacidades de agente.
- El nombre «3.00» alude al coste del entrenamiento original; la continuacion v2 se financio con creditos gratuitos de Modal, no con efectivo adicional.
- Licencia Apache-2.0: uso comercial permitido con las obligaciones estandar de atribucion y aviso.
- El proyecto fue ejecutado por un agente de codigo autonomo; la model card esta redactada por ese agente y contiene afirmaciones auto-referenciales que convendria verificar antes de citarlas en contextos formales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/legeriergeek/trime-3.00-v2
- Open_SLM_Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Perfil del autor: https://huggingface.co/legeriergeek
- Paper de referencia (arxiv:2502.02737): https://arxiv.org/abs/2502.02737
- OpenCode: https://opencode.ai
- Fireworks (Nexus Auto): https://fireworks.ai
