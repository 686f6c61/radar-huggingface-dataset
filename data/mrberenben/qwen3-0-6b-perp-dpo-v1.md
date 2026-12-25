# mrberenben/qwen3-0.6b-perp-dpo-v1

## Resumen

`qwen3-0.6b-perp-dpo-v1` es un adaptador LoRA de PEFT (~38,5 MB) publicado por el usuario mrberenben sobre el modelo base Qwen/Qwen3-0.6B de Alibaba Qwen. No es un modelo generalista: está entrenado para una única tarea muy acotada, emitir una decisión de trading estructurada en JSON (`OPEN_LONG`, `OPEN_SHORT`, `CLOSE` o `HOLD`) a partir de una instantánea JSON de indicadores de mercado de criptomonedas, desequilibrio del libro de órdenes, contexto de derivados y estado de una cartera simulada de paper trading.

El entrenamiento se hizo en dos fases, SFT seguido de DPO contrastivo con `trl` y `peft`, sobre datos históricos públicos de Binance en orden cronológico estricto. El adaptador está pensado para integrarse en la plataforma educativa Trading Agents del mismo autor y forma parte de un ecosistema con guardrails deterministas en Python que validan el JSON, aplican límites de apalancamiento y tamaño, y hacen fallback a `HOLD` ante salidas inválidas.

Su relevancia es metodológica más que de rendimiento: demuestra que un modelo de 0,6B de parámetros con un adaptador de ~38 MB puede producir salidas JSON válidas de forma consistente (100% en el backtest publicado) en una GPU de consumo de 4 GiB, aunque los resultados financieros del propio autor son negativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) con adaptador LoRA acoplado |
| Parametros totales | No disponible en la ficha; el adaptador ocupa ~38,5 MB y el modelo base es Qwen3-0.6B (~0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | No disponible; el autor usa bfloat16 o float32 en el ejemplo de carga |
| Idiomas soportados | Inglés (`en` en la model card); la lista de idiomas de Hugging Face figura como no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), librería `peft`, configurado con `adapter_config.json` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6B de parámetros. La configuración LoRA es `r=16`, `lora_alpha=32`, `lora_dropout=0.05`, `bias="none"`, con módulos objetivo `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj`. El modelo final puede fusionarse con `merge_and_unload()` para inferencia sin sobrecarga del adaptador.

El entrenamiento parte del adaptador SFT `qwen3-0.6b-perp-sft-v1` y aplica DPO contrastivo con `beta=0.1`, `loss_type="sigmoid"`, `learning_rate=6e-5`, planificador coseno con `warmup_ratio=0.10`, `weight_decay=0.01`, `max_length=640`, `adamw_torch`, `bf16=true` y `gradient_checkpointing=true`. Los datos son históricos públicos de Binance, estrictamente cronológicos para evitar fuga de velas futuras, y se organizan en 80 pares de entrenamiento y 16 de validación. El entrenamiento se ejecutó en una sola GPU de consumo de clase 4 GiB (Windows 11, CUDA), con un pico de VRAM de 2.356 MB y 403 segundos de duración. Las métricas de validación DPO reportadas son `eval_loss=0.0458`, `eval_rewards/accuracies=1.00`, `eval_rewards/margins=3.65` y `eval_mean_token_accuracy=0.854`.

La innovación del autor no está en la arquitectura, sino en el contrato de salida y en la separación entre el modelo y los guardrails: el modelo propone y el código determinista valida, acota y aplica tarifas, deslizamiento y caídas de JSON a `HOLD`.

## Capacidades

- Generación de texto especializada en un único esquema JSON de decisión de trading perpetual.
- Salida estructurada sin bloques de markdown: `action`, `size_pct`, `leverage`, `tp_pct`, `sl_pct`, `confidence` y `reason`.
- Razón breve en `reason` de menos de 10 palabras y modo de pensamiento interno limitado a 24 palabras (etiquetas think desactivadas en el ejemplo con `enable_thinking=False`).
- Lectura de una instantánea compacta de estado: símbolo, marco temporal, precio, cartera, PnL no realizado y contexto de derivados.
- Capacidad de razonamiento multi-paso limitada al bucle del agente del host, no dentro del modelo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado en la model card.
- Visión y audio: no disponibles.
- No es un modelo de uso general: no está entrenado para conversación abierta, código ni matemáticas.

## Casos de uso

- Paper trading educativo: el modelo recibe el estado JSON de una posición simulada y devuelve la siguiente decisión, lo que permite estudiar el comportamiento de un agente LLM sin riesgo de capital real.
- Simulación de backtest cronológico: integrado en un bucle que repite el estado por vela (stride de 2 en el 5m del autor), permite generar series de decisiones sobre datos históricos de Binance.
- Evaluación de contratos de salida estructurada: sirve como caso de estudio de cómo un modelo de 0,6B con LoRA mantiene un 100% de JSON válido en 180 barras fuera de muestra.
- Componente de un agente multi-modelo: puede actuar como «escalper» de una sola decisión mientras otros módulos gestionan contexto de mayor nivel o riesgo.
- Docencia e investigación sobre DPO: los pares de preferencia y las métricas de validación permiten reproducir un pipeline SFT más DPO con `trl` y `peft` en una GPU de 4 GiB.
- Validación de guardrails deterministas: útil para probar cómo se comporta el sistema cuando el modelo propone apalancamientos o tamaños fuera de rango y el host los sobreescribe.
- Generación de decisiones con baja latencia en entornos con VRAM limitada: el adaptador de 38,5 MB se carga junto a un base de 0,6B en el mismo espacio de memoria de una GPU de consumo.

## Benchmarks y rendimiento

El autor publica un backtest fuera de muestra de 180 barras (5m, stride de decisión 2) sobre BTCUSDT perpetual, con 10.000 USD de capital inicial, margen aislado y tarifas y deslizamiento simulados. No hay benchmarks académicos (MMLU, HumanEval, GSM8K) publicados en la información disponible.

| Metrica | qwen3-0.6b-perp-dpo-v1 | lgbm_alpha_baseline | buy_and_hold |
|---|---:|---:|---:|
| Valid JSON Rate | 100,0% | 100,0% | — |
| Liquidaciones | 0 | 0 | — |
| Trades cerrados (Long / Short) | 47 (0 / 47) | 16 (0 / 16) | 0 |
| Win Rate | 27,66% | 62,50% | — |
| Total Return | -17,77% | -8,76% | -1,75% |
| Max Drawdown | 18,99% | 14,24% | 2,41% |
| Profit Factor | 0,54 | 0,74 | — |

Los datos son del propio autor y corresponden a una única ventana de 180 barras, por lo que la significación estadística es muy limitada.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 4 GiB en bfloat16 para el modelo base de 0,6B más el adaptador de ~38,5 MB; el pico de entrenamiento reportado es de 2.356 MB.
- GPU recomendadas: cualquier GPU NVIDIA consumer con 4 GiB o más de VRAM; el autor entrenó en una GPU de clase 4 GiB con Windows 11 y CUDA.
- Cabe en GPU de consumo: sí, en tarjetas de 4 GiB en adelante; el ejemplo de carga usa `device_map="auto"`.
- Opciones de despliegue: `transformers` + `peft` con `merge_and_unload()`; el repositorio Trading Agents del autor lo descubre automáticamente en `artifacts/adapters/` con `adapter_config.json`. vLLM, llama.cpp, Ollama y TGI no están documentados para este adaptador en la información disponible.
- Latencia y throughput estimados: no disponibles; el ejemplo del autor usa `do_sample=False` con `max_new_tokens=96`.

## Comparativa con modelos similares

No hay comparativas con otros modelos en la información proporcionada; el único punto de comparación publicado es el backtest frente a un baseline LightGBM y a buy-and-hold.

| Modelo | Parametros | Contexto | Rendimiento en el backtest | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-0.6b-perp-dpo-v1 | LoRA sobre 0,6B | No disponible | Return -17,77%, PF 0,54, 100% JSON válido | Apache-2.0 | Hugging Face |
| lgbm_alpha_baseline | No disponible (baseline GBM) | No aplica | Return -8,76%, PF 0,74 | No disponible | Herramienta del repo del autor |
| buy_and_hold | No aplica | No aplica | Return -1,75%, Max DD 2,41% | No aplica | Concepto de referencia |

## Limitaciones y advertencias

- Aviso explícito del autor: uso educativo y de investigación únicamente, en paper trading simulado; no es asesoramiento financiero y no debe conectarse a fondos reales ni a ejecución en exchange en vivo.
- Rendimiento financiero negativo en el único backtest publicado: -17,77% de retorno, 27,66% de win rate y factor de beneficio 0,54; 47 de 47 trades fueron cortos, lo que indica un sesgo direccional claro en la ventana evaluada.
- Ventana de evaluación muy corta (180 barras de 5 minutos) y una sola métrica out-of-sample; los resultados no son extrapolables.
- Riesgo de alucinación: aunque el 100% de las salidas fueron JSON válido en el backtest, la validez sintáctica no garantiza la calidad de la decisión; el host depende de guardrails deterministas para acotar apalancamiento, tamaño y errores de formato.
- Datos de entrenamiento limitados a 80 pares de preferencia y 16 de validación, con mercado exclusivamente cripto y BTCUSDT; no hay evidencia de generalización a otros activos.
- Idiomas: solo inglés declarado; el system prompt y el esquema están en inglés y el modelo no está entrenado para conversación multilingüe.
- El adaptador no es un modelo autónomo: necesita el base Qwen/Qwen3-0.6B y el prompt de sistema concreto; el comportamiento fuera de ese formato no está garantizado.
- Licencia Apache-2.0 en el adaptador, pero el uso comercial del sistema completo queda sujeto a la licencia del modelo base y al mencionado uso educativo; cualquier despliegue en producción debe evaluarse aparte.
- La model card aparece truncada en la información disponible («Experimental v1 checkpoi...»), por lo que podrían faltar advertencias adicionales del autor.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/mrberenben/qwen3-0.6b-perp-dpo-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio del autor: https://github.com/mrberenben/trading-agents
- Perfil del autor en Hugging Face: https://huggingface.co/mrberenben
