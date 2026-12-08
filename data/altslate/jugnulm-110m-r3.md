# altslate/JugnuLM-110M-R3

## Resumen

JugnuLM-110M-R3 es un modelo de lenguaje de tipo base, desarrollado por altslate (AltSlate Labs), que forma parte de una escalera de ablaciones de fase 2 sobre la familia JugnuLM. Concretamente, R3 parte del checkpoint R2 (que introduce value residuals y el optimizador Muon) y modifica un unico factor: los datos de entrenamiento, sustituyendo el uso exclusivo de FineWeb-Edu por una mezcla ponderada de tres fuentes (55% FineWeb-Edu, 35% DCLM-baseline y 10% FineMath-4plus). El objetivo declarado es aislar el efecto de la diversidad de datos sobre las curvas de validacion, manteniendo fijas arquitectura, optimizador, schedule, tokens, batch y semilla.

El modelo emplea una arquitectura tipo Qwen3 de 23 capas con dimension oculta de 576, atencion GQA con 9 cabezas de consulta y 3 de clave/valor, RoPE, SwiGLU, RMSNorm, QK-Norm y embeddings atados, e incorpora una ruta de atencion personalizada denominada value residuals que requiere cargar el modelo con `trust_remote_code`. Con 109.737.302 parametros reales y ~8.4B tokens de entrenamiento, se posiciona en el regimen sub-150M, donde el interes no esta en capacidades de produccion sino en entender que decisiones de arquitectura y datos mueven las metricas a esa escala.

Su relevancia es fundamentalmente metodologica: la model card documenta un resultado negativo honesto (el blend mejora BLiMP y perplejidad pero degrada ARC-Easy en -2.48 puntos respecto a R2), lo que lo convierte en un artefacto util para investigadores que estudian mezclas de datos y compromisos entre fluidez y razonamiento en modelos diminutos. No esta pensado para uso en produccion ni para instrucciones; es un base model solo en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Qwen3 con value residuals (ruta de atencion personalizada) |
| Parametros totales | 109.737.302 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar via transformers, sin GGUF publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0.2 GB) |

Otros datos tecnicos: 23 capas, dimension oculta 576, GQA 9/3, tokenizer SmolLM2 con vocabulario de 49.152, z-loss 1e-4, entrenamiento en bf16 con DDP sobre 4x RTX PRO 4500 Blackwell.

## Arquitectura y entrenamiento

La arquitectura replica la de R2: un transformer decoder-only con 23 capas de 576 dimensiones, atencion con grouped-query attention (9 cabezas de consulta, 3 de clave/valor), RoPE, activacion SwiGLU, RMSNorm, QK-Norm y embeddings atados. La innovacion principal es la ruta de value residuals, una modificacion del camino de atencion que anade una conexion residual sobre los valores; al ser codigo personalizado, debe cargarse con `trust_remote_code=True`, ya que una carga estandar como Qwen3 descarta silenciosamente dicha residual y subestima la calidad del modelo.

El entrenamiento se realizo desde cero sobre aproximadamente 8.4B tokens de una mezcla ponderada por secuencia (55% FineWeb-Edu sample-10BT, 35% DCLM-baseline, 10% FineMath-4plus), muestreada de forma aleatoria ponderada en cada paso, no como curriculum por etapas. Se uso el optimizador Muon (pico 2e-2) combinado con AdamW (1.5e-3) sobre un schedule coseno compartido, batch global de ~0.5M tokens, bf16 y DDP en 4 GPU RTX PRO 4500 Blackwell. La validacion se mantuvo sobre un conjunto fijo reservado de FineWeb-Edu para permitir curvas comparables entre peldaños. No se menciona RLHF ni DPO; es un modelo base sin ajuste por instrucciones.

## Capacidades

- Generacion de texto en ingles con fluidez y gramatica destacadas dentro de la familia (mejor BLiMP de la escalera: 81.79).
- Modelado de lenguaje general con la menor perplejidad de la familia (WikiText-2 byte-ppl de 1.9092).
- Razonamiento matematico ligero, favorecido por el 10% de FineMath-4plus en la mezcla.
- Razonamiento de sentido comun y ciencia basica limitado (ARC-Easy 53.62, por debajo de R1 y R2).
- No soporta tool calling ni function calling de forma nativa (modelo base sin ajuste).
- No soporta agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingues: solo ingles.
- No dispone de modo thinking, vision ni audio.
- Repeticion ocasional en generaciones largas (se recomienda `repetition_penalty` en torno a 1.3).

## Casos de uso

- Investigacion en mezclas de datos: R3 sirve como punto de comparacion controlado frente a R2 para medir el efecto de sustituir una fuente unica por un blend ponderado, manteniendo todo lo demas fijo.
- Estudios de ablacion de arquitectura: al compartir arquitectura con R0, R1 y R2, permite aislar la contribucion de los value residuals y de Muon frente al cambio de datos.
- Evaluacion de fluidez gramatical: su BLiMP de 81.79 lo hace util como checkpoint de referencia para tareas de aceptabilidad gramatical en ingles a escala diminuta.
- Benchmarking de perplejidad: con la menor byte-ppl de la familia en WikiText-2, es adecuado para validar pipelines de evaluacion con `lm-evaluation-harness`.
- Docencia y divulgacion: su tamano (0.2 GB, ~110M parametros) permite ejecutarlo y analizarlo en entornos academicos con recursos limitados.
- Pruebas de infraestructura de carga personalizada: sirve para validar flujos que requieren `trust_remote_code` y verificar que la ruta de value residuals se carga correctamente.
- Generacion de texto exploratoria en ingles: util para prototipos de continuacion de texto donde la fluidez importa mas que el razonamiento, siempre fuera de produccion.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con EleutherAI `lm-evaluation-harness`:

| Peldaño (110M) | BLiMP ↑ | ARC-Easy ↑ | WikiText-2 byte-ppl ↓ |
|---|---|---|---|
| R0 — baseline | 81.25 | 52.48 | 1.95 |
| R1 — + value residuals | 81.10 | 54.67 | 1.94 |
| R2 — + Muon | 80.78 | 56.10 | 1.932 |
| R3 — + data blend | 81.79 | 53.62 | 1.9092 |

R3 obtiene el mejor BLiMP y la mejor perplejidad de la escalera, pero cae -2.48 puntos en ARC-Easy respecto a R2 (56.10 a 53.62). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en safetensors ocupa 0.2 GB en bf16; en fp32 rondaria 0.44 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el entrenamiento se realizo en 4x RTX PRO 4500 Blackwell, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia no interactiva.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via soportada; no se han publicado pesos GGUF, por lo que llama.cpp y Ollama requeririan conversion previa y verificacion de la ruta de value residuals. vLLM y TGI no estan confirmados como compatibles con el codigo personalizado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLiMP | ARC-Easy | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| JugnuLM-110M-R3 | 109.7M | no disponible | 81.79 | 53.62 | Apache 2.0 | Hugging Face |
| JugnuLM-110M-R2 | 109.7M (misma arquitectura) | no disponible | 80.78 | 56.10 | Apache 2.0 | Hugging Face |
| JugnuLM-110M (R0) | 109.7M | no disponible | 81.25 | 52.48 | Apache 2.0 | Hugging Face |

La comparacion mas directa es interna a la escalera JugnuLM, ya que todos los peldaños comparten arquitectura y regimen de entrenamiento. R3 se distingue por su mejor fluidez y perplejidad, mientras que R2 sigue siendo el checkpoint recomendado para tareas de razonamiento tipo ARC. No se dispone de datos de benchmarks frente a modelos externos de tamano similar (por ejemplo, variantes de SmolLM2 o Qwen2.5-0.5B) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable y no debe usarse como asistente directo.
- Solo ingles: no soporta otros idiomas.
- Razonamiento cientifico debil: ARC-Easy cae a 53.62, por debajo de R1 y R2, lo que lo hace inadecuado para tareas que dependan de conocimiento cientifico basico.
- Repeticion ocasional en generaciones largas; se recomienda aplicar penalizacion de repeticion.
- Riesgo de alucinacion alto por su escala y por ser un modelo base entrenado con ~8.4B tokens.
- Requiere `trust_remote_code=True`: cargarlo como Qwen3 estandar descarta la ruta de value residuals y produce resultados de calidad inferiores a los reportados.
- No apto para produccion segun el propio autor.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de ajuste y las limitaciones tecnicas desaconsejan ese uso en la practica.
- No se han publicado datos sobre sesgos especificos, contexto maximo ni comportamiento en dominios especializados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/JugnuLM-110M-R3
- Peldaño anterior (mejor ARC): https://huggingface.co/altslate/JugnuLM-110M-R2
- Baseline de la familia: https://huggingface.co/altslate/JugnuLM-110M
- Codigo de entrenamiento y escalera de ablaciones: https://github.com/AltSlate-Labs/jugnu
- Paper (arXiv:2609.14715): https://arxiv.org/abs/2609.14715
- Paper en HF Papers: https://huggingface.co/papers/2609.14715
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset DCLM-baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
