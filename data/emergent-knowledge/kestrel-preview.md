# Emergent-Knowledge/kestrel-preview

## Resumen

Kestrel Preview es un modelo de lenguaje base en ingles de 98,6 millones de parametros desarrollado por Emergent-Knowledge. Se trata de un checkpoint experimental y temprano de la arquitectura Kestrel, entrenado desde cero en una unica ejecucion de aproximadamente 8 horas sobre una GPU RTX PRO 6000 Blackwell. Su proposito es validar si una columna vertebral hibrida recurrente, una memoria de n-gramas tensorizada y el entrenamiento con superposicion de tokens permiten extraer mas capacidad de un presupuesto de tokens limitado antes de escalar al modelo Kestrel completo.

El modelo emplea una arquitectura hibrida de 24 capas que combina Gated DeltaNet-2 (recurrencia con estado) y atencion con query agrupada en una proporcion 3:1, con residuales de atencion por bloques y embeddings de n-gramas tensorizados (TN-gram) de ordenes 2 a 5. Solo ha visto 7,85 mil millones de tokens brutos (3,15 mil millones de posiciones hacia delante), por lo que su fluidez en sentido comun es todavia limitada.

Es relevante ahora como checkpoint transparente y reproducible que demuestra que los sesgos inductivos hibridos aportan senal temprana: supera un Indice de Inteligencia de 20 con apenas unos 8 mil millones de tokens. Esta pensado para investigacion sobre arquitecturas hibridas y eficiencia de tokens, no para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas, 3:1 Gated DeltaNet-2 / atencion GQA, con TN-gram y residuales de atencion por bloques |
| Parametros totales | 98.631.096 (embeddings de entrada y salida atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

Kestrel Preview es un modelo hibrido de 24 capas con tamano oculto 576. Dieciocho capas usan Gated DeltaNet-2 (4 cabezas de 128 dimensiones) y seis capas usan atencion con query agrupada (9 cabezas de query, 3 de clave-valor, 64 dimensiones, RoPE, QK-norm y mezcla de residuales de valor), en una proporcion 3:1. La red feed-forward es SwiGLU con tamano oculto 1.088. Los residuales se organizan como Block Attention Residuals en 8 bloques de 3 capas. Ademas incorpora memoria TN-gram (embeddings de n-gramas tensorizados de ordenes 2, 3, 4 y 5 con rango CP 224) insertada antes de las capas 2 y 18. El tokenizador es el de MinimaLabs/KLM-1.6 (4.100 tokens, 4.160 con padding, Apache-2.0).

El entrenamiento cubrio 12.000 pasos con lotes de 128 × 2.048 en unas 8,1 horas sobre una RTX PRO 6000 Blackwell. Los pasos 0-2.999 aplicaron una fase de superposicion de tokens (s = 7, unos 5,50B tokens brutos de ClimbMix) con TN-gram desactivado; los pasos 3.000-11.999 usaron prediccion estandar del siguiente token con decaimiento de learning rate `1 − √t` sobre una mezcla equilibrada y descontaminada (ClimbMix, FinePhrase, Cosmopedia v2, FineWeb-Edu, Dolmino Q&A y flashcards, WikiHow, Pretrain-Behaviors, FineMath-4+, OpenMathInstruct-2, Dolmino math, SciQ/QASC y aritmetica procedural), con activacion progresiva de TN-gram durante 763 pasos. La optimizacion uso MuonEq-R (lr 0,01, weight decay 0,05) para pesos 2D y AdamW (lr 3e-3) para embeddings, normas, convoluciones y factores de memoria. Esta escrito en PyTorch puro para inferencia portable (CUDA, Apple Silicon o CPU sin kernels personalizados).

## Capacidades

- Generacion de texto autoregresiva en ingles como modelo base (no ajustado por instrucciones).
- Razonamiento aritmetico basico, apoyado por la mezcla de datos matematicos y aritmetica procedural del entrenamiento.
- Memoria de n-gramas tensorizada para capturar patrones locales de orden 2 a 5.
- Inferencia portable sin kernels personalizados en CUDA, Apple Silicon y CPU.
- Capacidades multilingues: solo ingles.
- No dispone de tool calling, function calling, modo de razonamiento extendido, vision ni audio.
- No dispone de soporte de agentes ni razonamiento multi-paso fiable por su tamano y etapa de entrenamiento.

## Casos de uso

- Investigacion sobre arquitecturas hibridas: permite estudiar el comportamiento de la combinacion Gated DeltaNet-2 / GQA y de TN-gram en un modelo pequeno y reproducible en una sola GPU.
- Experimentos de eficiencia de tokens: sirve como referencia para medir cuanto rendimiento se obtiene por token con superposicion de tokens frente a entrenamiento estandar.
- Pruebas de inferencia portable: al ejecutarse en CPU y Apple Silicon sin kernels personalizados, es util para validar pipelines de despliegue ligeros y prototipos de `transformers` con `trust_remote_code`.
- Base para fine-tuning academico: con 98,6M de parametros y licencia Apache-2.0, es adecuado para experimentos de ajuste supervisado en tareas de ingles con presupuesto de computo reducido.
- Evaluacion comparativa de checkpoints tempranos: util para estudiar la curva de aprendizaje de un modelo base y correlacionar presupuesto de tokens con benchmarks como ARC o PIQA.
- Docencia y reproduccion: su ejecucion unica de 8 horas en una GPU facilita reproducir el entrenamiento y analizar cada componente de la arquitectura.
- Generacion de texto exploratoria en ingles: puede usarse para tareas de continuacion de texto en entornos controlados, asumiendo su limitada fluidez.

## Benchmarks y rendimiento

Evaluacion zero-shot en el suite Open SLM Leaderboard (`lm-eval` 0.4.13, `acc_norm` en ARC, HellaSwag y PIQA; log-verosimilitud de continuacion oficial en ArithMark-3):

| Benchmark | Kestrel Preview (98,6M, 7,85B brutos) |
|---|---:|
| ARC-Easy | 52,53% |
| ARC-Challenge | 26,11% |
| HellaSwag | 34,50% |
| PIQA | 63,76% |
| ArithMark-3 | 41,00% |
| Indice de Inteligencia | 20,04 |

No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp16/bf16 (98,6M de parametros) y en torno a 0,2 GB en int8; el repo pesa 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizo en una RTX PRO 6000 Blackwell.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en iGPU con suficiente memoria.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; no hay pesos GGUF publicados, por lo que llama.cpp u Ollama requeririan conversion previa. vLLM y TGI no estan confirmados para esta arquitectura personalizada.
- Latencia y throughput: no disponibles en la informacion proporcionada; con 98,6M de parametros y contexto de 2.048 tokens se espera una latencia muy baja en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kestrel Preview | 98,6M | 2.048 | Apache-2.0 | Hugging Face (transformers, custom code) |
| MinimaLabs/KLM-1.6 | No disponible | No disponible | Apache-2.0 | Hugging Face (tokenizador e inspiracion arquitectonica) |
| Kestrel (completo) | No disponible | No disponible | No disponible | Hugging Face (referenciado, run completo) |

No se dispone de datos de rendimiento comparables de modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni mantiene dialogos coherentes.
- Entrenado solo con 7,85B tokens brutos: fluidez en sentido comun claramente insuficiente (HellaSwag 34,50%, PIQA 63,76%).
- Solo ingles; sin capacidades multilingues.
- Ventana de contexto muy corta (2.048 tokens), que limita tareas de contexto largo.
- Riesgo elevado de alucinacion y de generacion incoherente por su etapa temprana de entrenamiento.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene auditar antes de desplegar.
- No apto para produccion ni para decisiones automatizadas sin supervision humana.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre mezclas web (ClimbMix, FineWeb-Edu) es probable que herede sesgos de esos corpus.
- Licencia Apache-2.0: permite uso comercial, pero el modelo no esta preparado para ello por su calidad y etapa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Emergent-Knowledge/kestrel-preview
- Modelo Kestrel completo: https://huggingface.co/Emergent-Knowledge/kestrel
- Tokenizador MinimaLabs/KLM-1.6: https://huggingface.co/MinimaLabs/KLM-1.6
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Paper Gated DeltaNet-2: arXiv:2605.22791
- Paper Attention Residuals: arXiv:2603.15031
- Paper TN-gram: arXiv:2606.08347
- Paper Token-Superposition Training: arXiv:2605.06546
- Paper MuonEq: arXiv:2603.28254
