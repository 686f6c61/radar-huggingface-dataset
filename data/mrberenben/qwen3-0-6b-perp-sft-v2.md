# mrberenben/qwen3-0.6b-perp-sft-v2

## Resumen

`qwen3-0.6b-perp-sft-v2` es un adaptador LoRA de PEFT (aproximadamente 38,5 MB) entrenado mediante Supervised Fine-Tuning sobre el modelo base `Qwen/Qwen3-0.6B`. Lo desarrolla el usuario mrberenben como componente del proyecto educativo Trading Agents, una plataforma de simulación de trading de perpetuos de criptomonedas en modo paper trading. Su función concreta es transformar un snapshot JSON de indicadores de mercado, desequilibrio del libro de órdenes, contexto de derivados y estado de una cartera simulada en una única decisión estructurada en JSON (`OPEN_LONG`, `OPEN_SHORT`, `CLOSE` o `HOLD`).

El modelo resuelve un problema muy acotado: generar decisiones de trading válidas como JSON, con baja latencia y sin necesidad de GPU de gama alta. Está pensado para integrarse en una aplicación anfitriona que aplica guardrails deterministas en Python (límites de balance, apalancamiento, comisiones, slippage y fallback a `HOLD` ante JSON inválido). Su relevancia es limitada fuera de ese ecosistema: no es un modelo de propósito general, sino un adaptador especializado para una tarea concreta de simulación.

Al estar construido sobre Qwen3-0.6B, hereda la arquitectura y el contexto del modelo base, aunque la model card no detalla parámetros totales ni longitud de contexto del adaptador. La licencia es Apache-2.0 y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-0.6B; `r=16`, `lora_alpha=32`, `lora_dropout=0.05`, módulos objetivo `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj` |
| Parametros totales | No disponible (adaptador de ~38,5 MB; el modelo base Qwen3-0.6B tiene 0,6B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantización según su propia documentación) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-0.6B` mediante LoRA con rango 16 y alpha 32, con dropout de 0,05 y sin bias. Los módulos objetivo cubren las proyecciones de atención y las proyecciones del MLP (`gate_proj`, `up_proj`, `down_proj`). El entrenamiento se realizó con `trl` y `peft` mediante SFT, con `learning_rate=2.5e-4`, schedule coseno con `warmup_ratio=0.08`, `weight_decay=0.01`, `max_length=640`, `completion_only_loss=true`, optimizador `adamw_torch`, `bf16=true` y `gradient_checkpointing=true`, durante 30 pasos de optimización.

Los datos provienen de históricos públicos de Binance (spot y futuros) procesados de forma estrictamente cronológica para evitar fuga de información futura. El conjunto consta de 320 ejemplos de entrenamiento y 40 de validación, balanceados por acción de trading (`train_sft_v2_fast.jsonl`). El entrenamiento se ejecutó en una única GPU de consumo de clase 4 GiB (Windows 11, CUDA), con un pico de VRAM de 2.321 MB y una duración de 1.131 segundos. Las métricas reportadas son `training_loss` de 0,1733, `eval_loss` de 0,2474, `eval_mean_token_accuracy` de 93,13 % y `eval_entropy` de 0,1938.

## Capacidades

- Generación de decisiones de trading estructuradas en JSON con el esquema `action`, `size_pct`, `leverage`, `tp_pct`, `sl_pct`, `confidence` y `reason`.
- Cumplimiento de contrato JSON del 100 % según la evaluación del autor (sin fences de Markdown).
- Interpretación de snapshots JSON de mercado: indicadores, desequilibrio del libro de órdenes, contexto de derivados, probabilidades alpha opcionales de LightGBM y estado de cartera simulada.
- Razonamiento acotado con etiquetas think (la model card menciona "Think<=24w" en el prompt de sistema).
- Soporte de modo sin thinking mediante `enable_thinking=False` en el chat template de Qwen3.
- Capacidad multilingüe limitada al inglés declarado.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni matemáticas generales más allá de la tarea de trading.

## Casos de uso

- Simulación de paper trading de perpetuos: el adaptador recibe el estado de mercado y cartera en JSON y devuelve una decisión estructurada que la aplicación anfitriona ejecuta sobre una cartera simulada, con guardrails deterministas que limitan apalancamiento y tamaño.
- Integración en la estación de trabajo Trading Agents: al descargar el adaptador en `artifacts/adapters/`, el backend lo descubre automáticamente y lo registra en el selector de modelos de la interfaz.
- Evaluación educativa de estrategias: sirve para comparar decisiones generadas por un LLM pequeño frente a baselines como LightGBM o buy-and-hold en ventanas cronológicas out-of-sample.
- Prototipado de pipelines de decisión con JSON estricto: el contrato de salida y el fallback a `HOLD` ante JSON inválido lo hacen adecuado para experimentar con integración de LLM en sistemas de reglas.
- Despliegue en hardware modesto: con un pico de VRAM de 2.321 MB durante entrenamiento, es viable en GPUs de consumo de 4 GiB para inferencia con el modelo base en bf16 o cuantizado.
- Investigación sobre SFT de modelos pequeños en dominios financieros simulados: el adaptador documenta hiperparámetros, datos y métricas, lo que facilita reproducir el experimento.

## Benchmarks y rendimiento

La model card incluye una evaluación de backtest cronológico out-of-sample sobre 180 barras de 5 minutos (stride de decisión 2) en BTCUSDT perpetuo simulado, con capital inicial de 10.000 USD, margen aislado y comisiones y slippage simulados. La tabla proporcionada está incompleta en la información disponible:

| Metrica | qwen3-0.6b-perp-sft-v2 | qwen3-0.6b-perp-dpo-v1 | lgbm_alpha_baseline | buy_and_hold |
|---|---:|---:|---:|---:|
| Valid JSON Rate | 100,0 % | 100,0 % | 100,0 % | — |
| Liquidations | 0 | 0 | no disponible | no disponible |

No se han publicado en la información disponible el resto de métricas del backtest (rentabilidad, drawdown, ratio de acierto u otras) ni resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento consumió un pico de 2.321 MB en una GPU de clase 4 GiB, por lo que la inferencia con el modelo base en bf16 o cuantizado cabe holgadamente en GPUs de consumo de 4 GiB.
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GiB de VRAM; el autor reporta entrenamiento en una GPU de consumo de clase 4 GiB bajo Windows 11 con CUDA.
- Cabe en GPU de consumo: sí, en tarjetas de 4 GiB o superiores.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador y `merge_and_unload`), y la aplicación Trading Agents mediante `hf download` del adaptador a `artifacts/adapters/`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles; la model card menciona "low latency" sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-0.6b-perp-sft-v2 | Adaptador LoRA sobre 0,6B | No disponible | 100 % JSON válido, 0 liquidaciones en el backtest reportado | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| qwen3-0.6b-perp-dpo-v1 | Adaptador sobre el mismo base | No disponible | 100 % JSON válido, 0 liquidaciones en el backtest reportado | No disponible | Mencionado en la model card |
| lgbm_alpha_baseline | Modelo LightGBM (no LLM) | No aplica | 100 % JSON válido; resto de métricas no disponibles | No disponible | Baseline del proyecto Trading Agents |
| Qwen/Qwen3-0.6B (base) | 0,6B | No disponible en esta ficha | No especializado en la tarea de trading | Apache-2.0 | Hugging Face |

La comparación con modelos de propósito general de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente educativo y de investigación: el adaptador está entrenado para paper trading simulado y no debe conectarse a fondos reales ni a ejecución en exchanges en vivo. No constituye asesoramiento financiero.
- Conjunto de entrenamiento muy pequeño (320 ejemplos de entrenamiento y 40 de validación), lo que limita la generalización fuera de la ventana histórica utilizada.
- Dependencia de guardrails externos: la aplicación anfitriona debe aplicar límites de balance, apalancamiento, comisiones, slippage y fallback a `HOLD` ante JSON inválido.
- Sesgos conocidos: no documentados; el modelo puede reflejar los sesgos de los datos históricos de Binance empleados.
- Riesgo de alucinación en el campo `reason` y en decisiones fuera de distribución; el contrato JSON reduce el riesgo de formato, no el de contenido.
- Limitación de idioma: solo inglés declarado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el aviso del autor restringe el uso a fines educativos y de investigación y prohíbe su conexión a fondos reales.
- Longitud de contexto no documentada en la model card; depende del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción externa.

## Enlaces

- Hugging Face: https://huggingface.co/mrberenben/qwen3-0.6b-perp-sft-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio del proyecto: https://github.com/mrberenben/trading-agents
