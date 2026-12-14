# adrianrob/qwen3-300m-evon

## Resumen

Qwen3-300M (EVON) es un modelo de lenguaje de 321 millones de parámetros (325,0M según la model card) derivado de la arquitectura Qwen3 y preentrenado desde cero por el usuario adrianrob con el optimizador bayesiano EVON (`evon_adam`) sobre el corpus FineWeb-Edu 350BT. No es un modelo instruct ni un chat model: es un checkpoint de preentrenamiento en bruto en formato Megatron-LM, pensado para investigación sobre entrenamiento bayesiano y promediado de modelos (BMA), no para uso conversacional directo.

La relevancia del artefacto no está en su calidad como modelo de propósito general —con 300M de parámetros y 80 tokens por parámetro (unos 26.000 millones de tokens vistos) queda muy por debajo de los regímenes de entrenamiento habituales— sino en que incluye el estado posterior completo de EVON en `optimizer.pt`, lo que permite muestrear de la posterior y aplicar Bayesian Model Averaging. La model card reporta ganancias marginales pero medibles frente a los pesos medios y frente a un baseline AdamW de 300M.

El modelo se distribuye con licencia Apache 2.0, en safetensors más un `optimizer.pt` de gran tamaño (el repo ocupa 28,3 GB, muy por encima de los ~0,6 GB de pesos en fp32), y utiliza el tokenizador `HuggingFaceTB/cosmo2-tokenizer`. No hay pipeline declarado en el Hub ni idiomas especificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), checkpoint Megatron-LM |
| Parametros totales | 321.059.712 (325,0M segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana de inferencia; entrenado con `sequence_length=512` |
| Tipos de cuantizacion | no disponible (solo safetensors en fp32/bf16; sin GGUF publicado) |
| Idiomas soportados | no disponible (entrenado sobre FineWeb-Edu, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), mas `optimizer.pt` (estado posterior EVON), `training_state.json`, `rng_state_rank*.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuración pequeña (aproximadamente 300M de parámetros, sin capas MoE). El entrenamiento se realizó con Megatron-LM modificado (`team-approx-bayes/evon-megatron`) usando el optimizador EVON con los siguientes hiperparámetros declarados: `evon_adam`, `total_batch_size=2048`, `evon_split_prior_whiten`, variante `samebatch4+declrcov`, `wd=8.0e-8`, `ess=4.5e9`, `lr_cov=2.0e-4`, `hess_init=2.5e-5`. El presupuesto fue de 80 tokens por parámetro (aproximadamente 26.000 millones de tokens) sobre FineWeb-Edu 350BT, con `sequence_length=512` y schedule WSD con fracción de decaimiento del 30%.

La innovación técnica es el propio EVON: un optimizador bayesiano aproximado que mantiene una posterior gaussiana sobre los pesos (media y covarianza/precondicionador), en lugar de un único punto estimado. El checkpoint conserva ese estado en `optimizer.pt`, lo que habilita Bayesian Model Averaging mediante muestreo de la posterior y calibración de temperatura (la model card reporta `T* = 1.5719` para BMA@128). No se documenta RLHF, DPO ni ajuste por instrucciones: es exclusivamente preentrenamiento.

## Capacidades

- Generación de texto autoregresiva a nivel de modelo base (continuación de texto, no instrucciones).
- Razonamiento y conocimiento factual limitados por el tamaño (300M) y el presupuesto de entrenamiento (80 TPP).
- Capacidad de código y matemáticas: no evaluada en la información disponible; esperable baja en un modelo de este tamaño sin ajuste.
- Tool calling / function calling: no soportado de forma nativa (no es un modelo instruct).
- Agentes y razonamiento multi-paso: no soportado sin un post-entrenamiento adicional.
- Multilingüe: no documentado; el corpus FineWeb-Edu es mayoritariamente inglés.
- Capacidad especial: muestreo de la posterior y BMA mediante el estado EVON en `optimizer.pt`, con calibración de temperatura.
- Sin modo thinking, visión ni audio.

## Casos de uso

- Investigación en optimizadores bayesianos: reproducir el entrenamiento EVON y comparar la posterior frente a AdamW en un régimen controlado de 300M de parámetros y 80 TPP.
- Bayesian Model Averaging experimental: muestrear múltiples pesos de `optimizer.pt`, promediar predicciones y medir la ganancia en NLL y accuracy sobre tareas de elección múltiple.
- Estudio de calibración y incertidumbre: usar la covarianza posterior para estimar incertidumbre predictiva en clasificación de texto o evaluación de likelihood.
- Baseline de referencia para ablaciones: punto de partida AdamW-equivalente (pesos medios) para comparar variantes de optimizador en el mismo corpus y tokenizador.
- Fine-tuning académico de bajo coste: al ser un modelo de 300M con licencia Apache 2.0, sirve para ajustar clasificadores o modelos de dominio en una sola GPU consumer.
- Extracción de características y perplejidad: evaluar la calidad del preentrenamiento sobre dominios educativos midiendo loss en FineWeb-Edu y corpus relacionados.

## Benchmarks y rendimiento

Resultados reportados en la model card (evaluación a 80 TPP):

| Metrica | Pesos medios | EVON BMA@128 calibrado (T* = 1.5719) |
|---|---:|---:|
| FineWeb-Edu validation loss (T80) | 2,6412 | 2,6403 (-0,000928 nats) |
| MARS-M 8 tareas, two-shot macro accuracy | 49,34% | 49,42% (+0,74% vs AdamW 300M) |
| MARS-M 6 tareas, accuracy normalizada | 56,59% | 56,55% (+0,69% vs AdamW 300M) |
| MARS-M 8 tareas, mean choice NLL | 4,4376 | 4,4322 (-0,0055 BMA; -0,0997 vs AdamW 300M) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 1,3 GB en fp16/bf16 para los pesos (0,64 GB en fp32); el estado EVON en `optimizer.pt` requiere del orden de 25-27 GB adicionales si se carga para BMA.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (RTX 3060, RTX 4060, RTX 4090) para inferencia de los pesos medios; para BMA con muestreo de la posterior se recomienda al menos 24-32 GB (RTX 4090, A100 40GB, H100).
- Cabe en GPU consumer: sí, para inferencia de pesos medios; el BMA completo es ajustado en 24 GB.
- Despliegue: al ser un checkpoint Megatron-LM en bruto, requiere conversión a formato Hugging Face (`transformers`) o carga con Megatron-LM; no hay GGUF ni soporte directo en llama.cpp/Ollama publicado. vLLM/TGI requerirían conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-300M EVON (este) | 321M | 512 (entrenamiento) | 80 TPP, FineWeb-Edu, EVON bayesiano | Apache 2.0 | safetensors + optimizer.pt |
| Qwen3-0.6B (oficial) | ~600M | hasta 32K (segun variante) | preentrenamiento + post-entrenamiento | Apache 2.0 | transformers, GGUF, amplio ecosistema |
| SmolLM2-360M | 360M | 8K | ~4T tokens, instruct disponible | Apache 2.0 | transformers, GGUF, Ollama |
| Pythia-410M | 410M | 2K | 300B tokens (Pile) | Apache 2.0 | transformers, amplio soporte |

La comparativa de rendimiento frente a estos modelos no está disponible en la información proporcionada; las cifras de la model card solo comparan contra el baseline AdamW de 300M del propio autor.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue instrucciones ni mantiene formato conversacional de forma fiable.
- Riesgo elevado de alucinación y de texto incoherente en generaciones largas por el tamaño reducido y el presupuesto de entrenamiento (80 TPP).
- Ventana de contexto efectiva de 512 tokens durante el entrenamiento; no hay evidencia de extrapolación a contextos mayores.
- Idiomas: no documentados; el corpus FineWeb-Edu es predominantemente inglés, por lo que el rendimiento en castellano será previsiblemente bajo.
- Sesgos: no evaluados; hereda los sesgos de FineWeb-Edu (contenido educativo filtrado, sobrerrepresentación de ciertos dominios).
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para producción y carece de garantías de calidad.
- El repo incluye `optimizer.pt` de gran tamaño (28,3 GB totales); descargarlo completo es necesario solo para BMA, no para inferencia.
- Requiere conversión desde formato Megatron-LM; no hay integración directa con ecosistemas estándar (transformers, llama.cpp, vLLM) publicada.
- Las ganancias de BMA reportadas son marginales (del orden de 0,001 nats en loss), por lo que no debe esperarse una mejora sustancial de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/adrianrob/qwen3-300m-evon
- Repositorio de entrenamiento: https://github.com/team-approx-bayes/evon-megatron
- Tokenizador: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- Dataset: FineWeb-Edu 350BT (HuggingFaceTB)
- Paper de EVON, blog o demo: no disponible
