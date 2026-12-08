# kalia-lm/kalia-v012

## Resumen

KALIA v0.1.2 es un modelo de lenguaje decoder-only de 57,9 millones de parámetros entrenado desde cero por el proyecto independiente kalia-lm, sin pesos preentrenados, sin destilación y sin ajuste fino sobre modelos existentes. El objetivo declarado del proyecto es construir un modelo pequeño y completamente reproducible en GPUs de consumo (concretamente dos NVIDIA T4 en la capa gratuita de Kaggle), documentando cada decisión de entrenamiento en un diario público. La arquitectura es un transformer pre-norm convencional con RMSNorm, SwiGLU, RoPE, QK-Norm y soft-cap de logits, con 10 capas, 8 cabezas de atención y dimensión oculta de 512.

El modelo está especializado en texto narrativo corto en inglés, con un corpus dominado por FineWeb-Edu (60%) y TinyStories (20%). No es un asistente general ni sigue instrucciones: el post-entrenamiento se describe como una etapa planificada, no completada. Su relevancia es principalmente metodológica: sirve como banco de pruebas de bajo coste para técnicas de optimización (Muon con Newton-Schulz) y para métricas de asimetría entrada-salida definidas por el propio proyecto.

El contexto es de 1.024 tokens y el vocabulario de 50.257 entradas (BPE de GPT-2). Los pesos en fp16 ocupan aproximadamente 230 MB, lo que permite inferencia en CPU. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only pre-norm: RMSNorm, SwiGLU, RoPE, QK-Norm, logit soft-cap (τ = 30), embeddings atados |
| Parametros totales | 57.856.256 (según model card); el campo safetensors del repo indica 83.587.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (solo se documenta fp16; el checkpoint es `ckpt.pt` en fp16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`checkpoints/ckpt.pt`, dict con `model`, `optimizer`, `step`, `tokens`, `config`); no hay safetensors publicados pese al tag del repo |
| Capas / cabezas / dimension | 10 / 8 / 512 |
| Vocabulario | 50.257 (BPE de GPT-2) |
| Tokens de entrenamiento | 1,82B vistos (3.478 de 4.770 pasos planificados) |
| Precisión de entrenamiento | fp16 con gradient scaling, DDP sobre 2× NVIDIA T4 |
| Optimizador | Muon (Newton-Schulz) en matrices ocultas; AdamW en embeddings, cabeza y parámetros 1D |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar de 10 capas con normalización previa. Incorpora RMSNorm, activación SwiGLU, embeddings rotatorios (RoPE) y QK-Norm, una normalización aplicada a las consultas y claves antes del producto escalar que estabiliza el entrenamiento. Sobre los logits se aplica un soft-cap con τ = 30 y los embeddings de entrada y salida están atados. El vocabulario es el BPE de GPT-2 (50.257 tokens). El entrenamiento usó fp16 con gradient scaling y paralelismo de datos sobre dos T4.

La innovación principal documentada es el uso del optimizador Muon (basado en iteraciones de Newton-Schulz para ortogonalizar las actualizaciones) en las matrices ocultas, combinado con AdamW para el resto de parámetros. En micro-ablaciones a 30M de parámetros, con tokens y semilla iguales (1337), la pérdida pasó de 3,8041 con AdamW a 3,5937 con Muon y a 3,5103 con Muon + QK-Norm + soft-cap. A escala completa, el modelo con Muon superó la pérdida final del baseline AdamW con aproximadamente un 23% menos de tokens. El corpus de entrenamiento (`kalia-prep-v2`) mezcla FineWeb-Edu deduplicado (60%), TinyStories (20%), Cosmopedia (15%) y código de `codeparrot-clean` (5%), sobre 2,4B de tokens de entrenamiento. No se documenta RLHF ni DPO; el modelo es exclusivamente un modelo base. El entrenamiento se detuvo en el paso 3.478 (73% del schedule coseno) al agotarse la cuota semanal de GPU, con la validación plana dentro de ±0,1 durante 1.000 pasos.

## Capacidades

- Generación de texto narrativo corto en inglés, especialmente cuentos infantiles y prosa educativa sencilla.
- Continuación de texto a partir de un prompt (por ejemplo, "Once upon a time") mediante el script `sample.py` del repositorio.
- Razonamiento de sentido común básico, medido en tareas zero-shot como PIQA y ARC-Easy con resultados por encima del azar pero lejos de modelos de mayor tamaño.
- Capacidad limitada de modelado de lenguaje general (LAMBADA con 23,0% de accuracy y perplejidad 193,6).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión, audio ni ninguna modalidad adicional.
- No sigue instrucciones: no hay etapa de post-entrenamiento completada.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Generación de cuentos infantiles sintéticos: el modelo está entrenado con un 20% de TinyStories y produce narrativa corta coherente en inglés; encaja en pipelines de aumento de datos para entrenar modelos mayores o para investigación sobre narrativa simple.
- Banco de pruebas de optimizadores: su tamaño reducido y su entrenamiento documentado permiten reproducir experimentos con Muon frente a AdamW en hardware de consumo, comparando curvas de pérdida con semillas fijas.
- Investigación sobre asimetría entrada-salida: el proyecto define la métrica "Abhimanyu gap" (diferencia entre NLL directa e inversa) y publica resultados reproducibles; el modelo sirve como sujeto de experimentos sobre procesamiento bidireccional.
- Docencia y divulgación: un modelo de 57,9M de parámetros que corre en CPU y cuyo checkpoint completo (incluido el estado del optimizador) está publicado permite explicar el ciclo completo de entrenamiento sin infraestructura especializada.
- Generación de texto educativo de dominio acotado: con un 15% de Cosmopedia en la mezcla, puede producir explicaciones breves estilo web educativo, siempre con revisión humana por su tasa de error.
- Experimentos de tokenización y vocabulario: al usar el BPE de GPT-2 con contexto de 1.024 tokens, es útil para estudiar el efecto del vocabulario y la longitud de contexto en modelos pequeños.
- Prototipado de infraestructura de inferencia: sus 230 MB en fp16 permiten validar pipelines de carga de checkpoints PyTorch, scripts de sampling y entornos de evaluación en máquinas sin GPU.

## Benchmarks y rendimiento

Evaluación zero-shot con lm-evaluation-harness, 0-shot, 500 muestras (error estándar aproximado de 2,0–2,2 puntos):

| Tarea | Resultado | Azar |
|---|---|---|
| PIQA (acc) | 61,4% | 50% |
| ARC-Easy (acc) | 45,8% | 25% |
| HellaSwag (acc_norm) | 36,8% | 25% |
| WinoGrande (acc) | 50,2% | 50% |
| LAMBADA (acc / perplejidad) | 23,0% / 193,6 | — |

Pérdidas de validación (protocolo determinista de 819.200 tokens, semilla 1234):

| Métrica | Valor |
|---|---|
| Validation loss — conjunto original `kalia-prep` | 2,4366 |
| Bits per byte — conjunto original | 0,8184 |
| Validation loss — `kalia-prep-v2b` (canónico) | 3,0533 |
| Bits per byte — v2b | 0,9992 |
| Probe held-out loss (20 frases) | 3,2303 |
| Bits per byte — probe | 0,9415 |
| Abhimanyu gap (NLL inversa − directa) | 6,06 nats (directa 3,23; inversa 9,29; azar ≈ 10,8) |

Micro-ablaciones a 30M de parámetros (semilla 1337, mismos tokens): AdamW 3,8041; Muon 3,5937; Muon + QK-Norm + soft-cap 3,5103. Como contexto de escala, la model card cita tablas de terceros con OPT-125M (125M parámetros, 300B tokens) en PIQA 63,0, ARC-Easy 43,5 y HellaSwag 29,2, advirtiendo que las versiones del harness difieren y no constituyen una comparación directa.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 230 MB en fp16; menos de 1 GB en cualquier configuración práctica, incluida CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el entrenamiento se realizó en 2× NVIDIA T4 (16 GB cada una) con DDP y fp16.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 3060, RTX 4090) y también en CPU.
- Opciones de despliegue: el repositorio oficial proporciona `sample.py` con PyTorch y `tiktoken`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos en GGUF ni safetensors, estos motores no pueden cargarlo sin conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, la inferencia en CPU es viable para generación interactiva de textos cortos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| KALIA v0.1.2 | 57,9M | 1.024 | Apache 2.0 | Entrenado desde cero, solo inglés, sin post-entrenamiento, pesos en `ckpt.pt` |
| OPT-125M | 125M | 2.048 | Apache 2.0 (según model card de Meta) | Referencia citada en la model card: PIQA 63,0, ARC-Easy 43,5, HellaSwag 29,2 (tablas de terceros) |
| TinyStories (modelos del paper) | ~1M–33M | 512–1.024 | no disponible | Entrenados sobre el mismo corpus de cuentos; comparación cualitativa, sin datos de benchmark en la información disponible |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Modelo pequeño de HuggingFaceTB; su corpus (smollm-corpus) es una de las fuentes de KALIA, pero no se dispone de comparación directa en la información proporcionada |

## Limitaciones y advertencias

- Modelo pequeño y de dominio estrecho: produce inglés coherente de forma corta, no es un asistente general.
- La consistencia de entidades se degrada en salidas largas; los nombres derivan.
- No sigue instrucciones; el post-entrenamiento está planificado pero no realizado.
- Memoria a largo plazo débil y medida: solo el 17,7% de los tokens de entrenamiento pertenecen a documentos de al menos 1.024 tokens, y TinyStories aporta el 0,01% de ellos; LAMBADA es la tarea peor equipada del corpus.
- El entrenamiento llegó a meseta: la pérdida de validación es plana en los últimos 1.500 de 4.770 pasos; el último 31% no produjo ganancia medible.
- Puede generar texto inexacto o sesgado; no debe usarse para decisiones de producción.
- Los benchmarks zero-shot tienen errores estándar de 2,0–2,2 puntos con 500 muestras; las cifras son estimaciones, no rankings precisos.
- Las dos filas de validación no son comparables entre sí (conjuntos distintos con los mismos pesos, diferencia de +0,62 nats); la referencia canónica es v2b.
- El experimento pre-registrado para cerrar el Abhimanyu gap fracasó (5,25 nats frente a 5,11 del control), por lo que no se sostiene ninguna afirmación sobre esa métrica.
- Licencia Apache 2.0 permite uso comercial, pero el estado del modelo (base, sin alineación) hace desaconsejable su uso en producción sin post-entrenamiento y evaluación adicionales.
- Discrepancia de parámetros: la model card declara 57.856.256 y el campo safetensors del repo indica 83.587.840; conviene verificar el checkpoint antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kalia-lm/kalia-v012
- Repositorio de código: https://github.com/subhajitlucky/kalia
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset smollm-corpus (FineWeb-Edu dedup): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset codeparrot-clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
