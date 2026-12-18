# alphaend-labs/factorllm-1.0-qwen3.8-27b-distill

## Resumen

FactorLLM 1.0 Qwen3.8-27B Distill es un ajuste fino de Qwen/Qwen3.8-27B orientado a la mineria de factores cuantitativos: convierte una idea de investigacion en una expresion de factor ejecutable y explica su construccion. Lo desarrolla alphaend-labs y forma parte de una familia de tres variantes (report, library y distill) que comparten receta de entrenamiento y solo difieren en el origen de sus 200 ejemplos de entrenamiento.

El modelo tiene 27.356.728.560 parametros en pesos bf16 (repo de 54,7 GB) y hereda la plantilla de chat y el modo de razonamiento de Qwen3.8, con prompts, razonamiento y respuestas en chino. Su interes practico es acotado pero concreto: es un modelo pequeno de dominio que produce expresiones de factor compatibles con Qlib y que, segun la evaluacion del autor, mejora ligeramente a la base en cobertura de factores validos, ARR e IR en backtests sobre CSI300.

La relevancia ahora es metodologica: demuestra que un SFT de LoRA (rango 8) con solo 200 ejemplos filtrados por backtest puede desplazar el comportamiento de un modelo base de 27B en una tarea de nicho, aunque las ganancias son desiguales y algunas diferencias caen dentro del ruido de semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; tag de Hub `qwen3_5`), no disponible el detalle interno |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 32768` |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16/safetensors) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 (la del modelo base Qwen3.8-27B) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y se ajusta mediante SFT supervisado con LlamaFactory: LoRA de rango 8 aplicado a todas las capas lineales y fusionado posteriormente en los pesos base en bf16. La configuracion de entrenamiento es de corte a 8.192 tokens, batch size 1 con 4 pasos de acumulacion de gradiente, learning rate 1e-4 con schedule coseno y 10% de warmup, durante 3 epocas. No hay etapa de refuerzo (RLHF/DPO). Los datos de entrenamiento no se publican.

El conjunto de entrenamiento de la variante Distill son 200 ejemplos seleccionados aleatoriamente de propuestas de modelos fuertes que fueron parseadas, calculadas y conservadas solo tras pasar un filtro de backtest; cada ejemplo empareja una consulta de mineria de factores con la expresion aceptada y su razonamiento. Antes del ajuste, el checkpoint base reescribio las respuestas de entrenamiento para mantenerlas cerca de su propio estilo de salida, y los items del benchmark quedaron excluidos del conjunto de entrenamiento. El modelo conserva la plantilla de chat de Qwen3.8 y el modo de razonamiento (etiquetas think).

## Capacidades

- Generacion de expresiones de factor cuantitativo a partir de descripciones en lenguaje natural, en formato compatible con Qlib.
- Razonamiento explicito en modo thinking sobre la construccion del factor (justificacion de la formula).
- Resolucion de preguntas tipo formula (niveles Easy y Medium del benchmark propio) y de preguntas abiertas de mineria de factores (nivel Hard).
- Generacion de texto conversacional dentro de la plantilla de chat de Qwen3.8.
- Capacidad multimodal declarada por el tag `image-text-to-text` del Hub, aunque la model card solo documenta uso de texto.
- Soporte de tool calling y de agentes multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: limitadas al chino segun la model card (prompts, razonamiento y respuestas en chino).

## Casos de uso

- Investigacion de factores en un pipeline Qlib: el modelo recibe una idea (por ejemplo, un factor de momentum ponderado por volumen basado en el ROC de Alpha158) y devuelve la expresion Qlib lista para evaluar, lo que acelera la iteracion sobre Alpha158/Alpha360.
- Generacion masiva de candidatos para cribado por backtest: se lanzan cientos de consultas y solo se retienen las expresiones que parsean y superan el filtro de backtest, replicando el protocolo con el que se construyeron los datos de entrenamiento.
- Documentacion y explicabilidad de factores: el modelo produce la justificacion de la construccion del factor, util para informes de investigacion o revision interna de senales.
- Prototipado de estrategias en un entorno de investigacion con LightGBM: los factores extraidos se incorporan como features incrementales sobre Alpha158, escenario en el que el autor reporta un lift de Rank IC del 71% y de ARR del 50% (diferencias dentro del ruido de semilla).
- Formacion y onboarding de analistas cuantitativos: como asistente en chino que traduce intuiciones economicas a formulas verificables y explicadas.
- Automatizacion de la fase de ideacion en un equipo de research: generar y descartar rapidamente familias de factores antes de dedicar tiempo de computo a backtests completos.

## Benchmarks y rendimiento

Evaluacion FactorLLM-Benchmark: 100 preguntas Easy y 100 Medium de tipo formula (exactitud, %), 50 preguntas Hard abiertas juzgadas por DeepSeek-v4-pro en completitud y explicabilidad (0-100), y backtests de los factores extraidos sobre CSI300 con datos de Qlib, un modelo LightGBM entrenado en 2016-2020 y el motor Alpha-Kernel.

| Modelo | Easy | Medium | Completitud | Explicabilidad | Factores validos | Full IC | Full Rank IC | ARR (%) | IR | MDD (%) | Rank IC medio por factor |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3.8-27B (base) | 46 | 87 | 97.5 | 71.8 | 47/50 | 0.0158 | 0.0438 | 4.77 | 0.66 | 14.4 | 0.0186 |
| Distill (este modelo) | 45 | 88 | 97.8 | 68.6 | 48/50 | 0.0148 | 0.0401 | 5.28 | 0.74 | 12.4 | 0.0171 |

Anadiendo un factor cada vez sobre Alpha158, frente a una linea base Alpha158 de 10 semillas (Rank IC 0.0310, ARR 2.09%):

| Modelo | ΔRank IC | Lift de Rank IC | ΔARR (% ± SE) | Lift de ARR |
|---|---|---|---|---|
| Qwen3.8-27B (base) | +0.0005 | 66% | +0.06 ± 0.13 | 43% |
| Distill (este modelo) | +0.0006 | 71% | +0.14 ± 0.13 | 50% |

El autor indica que cada cifra proviene de una sola ejecucion y que las diferencias de ARR de uno o dos puntos en la libreria completa, asi como todas las diferencias incrementales de ARR, estan dentro del ruido de semilla de LightGBM.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55 GB solo para pesos, mas overhead de KV cache; el repo ocupa 54,7 GB.
- GPU recomendadas para bf16: A100 80 GB, H100 80 GB o configuraciones multi-GPU con `device_map="auto"`.
- Cabe en GPU de consumo (RTX 4090 de 24 GB) solo con cuantizacion agresiva (por ejemplo, 4 bits), no disponible como checkpoint oficial en el repo.
- Despliegue: vLLM (`vllm serve ... --max-model-len 32768 --reasoning-parser qwen3`) y transformers con `AutoModelForCausalLM`. No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.
- Parametros de muestreo recomendados: temperature 1.0, top_p 0.95, top_k 20, hasta 16.384 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| factorllm-1.0-qwen3.8-27b-distill | 27,36 B | no disponible (ejemplo con 32768) | Mineria de factores cuantitativos (SFT sobre 200 ejemplos) | Apache-2.0 | Hugging Face |
| Qwen3.8-27B (base) | 27 B | no disponible | Modelo generalista de Qwen | Apache-2.0 | Hugging Face |
| factorllm-1.0-qwen3.8-27b-report | 27 B (familia) | no disponible | Misma receta, datos de la variante report | Apache-2.0 | Hugging Face |
| factorllm-1.0-qwen3.8-27b-library | 27 B (familia) | no disponible | Misma receta, datos de la variante library | Apache-2.0 | Hugging Face |

Frente a la base, el modelo Distill obtiene mayor exactitud en Medium (88 frente a 87), mayor completitud (97,8 frente a 97,5), mas factores validos (48/50 frente a 47/50), mayor ARR (5,28% frente a 4,77%) e IR (0,74 frente a 0,66), pero menor exactitud en Easy (45 frente a 46), menor explicabilidad (68,6 frente a 71,8) y peores Full IC, Full Rank IC y Rank IC medio por factor.

## Limitaciones y advertencias

- Entrenado con solo 200 ejemplos: las ganancias sobre el modelo base son desiguales entre metricas y ninguna variante supera a la base en todas las mediciones.
- Los backtests usan un unico mercado (CSI300), un unico periodo y un unico protocolo de cartera; no demuestran rentabilidad en trading real. El modelo no constituye asesoramiento financiero.
- Las puntuaciones de preguntas Hard provienen de un unico juez LLM que tambien es un modelo evaluado, sin estudio de acuerdo con anotadores humanos.
- Algunas respuestas pueden truncarse por el limite de salida o no contener ningun factor extraible.
- Idioma: prompts, razonamiento y respuestas estan en chino; no se documenta rendimiento en castellano ni en otros idiomas.
- Cada cifra de benchmark procede de una sola ejecucion; las diferencias de ARR de uno o dos puntos y todas las diferencias incrementales estan dentro del ruido de semilla de LightGBM.
- Los datos de entrenamiento no se publican, lo que limita la reproducibilidad del ajuste.
- Licencia Apache-2.0 (la del modelo base): permite uso comercial con las obligaciones de atribucion y aviso correspondientes; conviene revisar tambien los terminos de Qwen3.8-27B.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaend-labs/factorllm-1.0-qwen3.8-27b-distill
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante report: https://huggingface.co/alphaend-labs/factorllm-1.0-qwen3.8-27b-report
- Variante library: https://huggingface.co/alphaend-labs/factorllm-1.0-qwen3.8-27b-library
- Benchmark y codigo de evaluacion: https://github.com/alphaend-labs/factorllm-benchmark
- Motor Alpha-Kernel: https://github.com/alphaend-labs/alpha-kernel
