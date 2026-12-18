# alphaend-labs/factorllm-1.0-qwen3.8-27b-library

## Resumen

FactorLLM 1.0 Library es un ajuste fino de Qwen3.8-27B orientado a la mineria de factores cuantitativos: convierte una idea de investigacion en una expresion de factor ejecutable y explica como se ha construido. Lo desarrolla alphaend-labs y forma parte de una familia de tres variantes (Library, Report y Distill) que comparten receta de entrenamiento y se diferencian unicamente en el origen de sus 200 ejemplos de entrenamiento. La variante Library se entrena con ejemplos del pool de generacion y composicion de libreria de factores, cubriendo tanto la creacion de un factor a partir de un objetivo de investigacion como la combinacion de dos componentes conocidos.

El modelo parte de Qwen3.8-27B, con 27.356.728.560 parametros y pesos en safetensors (54,7 GB en el repositorio). Mantiene la plantilla de chat de Qwen3.8 y su modo de razonamiento con etiquetas think, y esta pensado para integrarse en flujos de trabajo con Qlib y motores de backtest como Alpha-Kernel. Su relevancia actual radica en que ataca una tarea muy especializada del pipeline cuantitativo (la traduccion de hipotesis a formulas ejecutables) con un ajuste fino ligero sobre un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; detalles especificos de capas no disponibles) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion de despliegue recomendada (vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | chino (zh); prompts, razonamiento y respuestas en chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.8-27B y se ajusta mediante supervised fine-tuning con LlamaFactory: LoRA de rango 8 aplicado a todas las capas lineales y fusionado posteriormente en los pesos base en bf16. La configuracion de entrenamiento usa un corte de 8.192 tokens, batch size 1 con 4 pasos de acumulacion de gradiente, learning rate de 1e-4 con schedule coseno y 10% de warmup, durante 3 epocas. No se emplea ninguna etapa de refuerzo (RLHF ni DPO).

Un detalle metodologico relevante es que, antes del ajuste fino, el checkpoint base reescribio las respuestas de entrenamiento para mantenerlas cerca de su propio estilo de salida. Los elementos del benchmark se excluyeron de los datos de entrenamiento. El conjunto de datos de entrenamiento no se ha publicado, y el volumen es pequeno: 200 ejemplos en esta variante.

## Capacidades

- Generacion de expresiones de factor ejecutables a partir de un objetivo de investigacion, con explicacion de la construccion.
- Composicion de factores: combinacion de dos componentes conocidos en una nueva expresion.
- Generacion de expresiones compatibles con Qlib.
- Razonamiento en modo thinking (etiquetas think), heredado de Qwen3.8.
- Conversacion multi-turno con plantilla de chat de Qwen3.8.
- Capacidad de vision heredada del pipeline image-text-to-text del modelo base (no evaluada en la model card).
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Capacidades de agente multi-paso: no documentadas en la informacion disponible.
- Multilingue: solo chino documentado; no se garantiza calidad en otros idiomas.

## Casos de uso

- Mineria de factores en investigacion cuantitativa: dado un objetivo en lenguaje natural (por ejemplo, un factor de momento ponderado por volumen sobre Alpha158), el modelo genera la expresion Qlib correspondiente y explica su construccion, lo que acelera la iteracion del investigador.
- Composicion de senales existentes: combinar dos factores ya validados en una nueva expresion, util para ampliar una libreria de factores sin partir de cero.
- Generacion de candidatos para backtest automatizado: los factores extraidos de las respuestas se pueden pasar directamente al motor Alpha-Kernel y a Qlib para evaluarlos sobre CSI300 con un modelo LightGBM.
- Documentacion y explicabilidad de factores: el modelo produce explicaciones de la construccion del factor, utiles para informes internos de un equipo de quant o para revisiones de metodologia.
- Asistente de investigacion en un pipeline de CI: integrado via vLLM con el parser de razonamiento de Qwen3, puede servir como paso de generacion de candidatos dentro de un flujo de evaluacion por lotes.
- Prototipado de estrategias sobre datos historicos: con el modelo entrenado sobre 2016-2020 y evaluado en CSI300, sirve para explorar incrementos de Rank IC al anadir factores a Alpha158.
- Formacion y onboarding de analistas: las explicaciones generadas ayudan a entender la estructura de una expresion de factor y su logica economica.

## Benchmarks y rendimiento

Resultados de FactorLLM-Benchmark (100 preguntas Easy y 100 Medium de formulas, exactitud en %; 50 preguntas Hard abiertas juzgadas por DeepSeek-v4-pro en completitud y explicabilidad, escala 0-100; backtests sobre CSI300 con Qlib, LightGBM entrenado en 2016-2020 y motor Alpha-Kernel):

| Modelo | Easy | Medium | Completitud | Explicabilidad | Factores validos | Full IC | Full Rank IC | ARR (%) | IR | MDD (%) | Rank IC medio por factor |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3.8-27B (base) | 46 | 87 | 97,5 | 71,8 | 47/50 | 0,0158 | 0,0438 | 4,77 | 0,66 | 14,4 | 0,0186 |
| Library (este modelo) | 57 | 86 | 95,7 | 72,1 | 41/50 | 0,0170 | 0,0450 | 4,60 | 0,60 | 13,7 | 0,0177 |

Incremento al anadir un factor cada vez a Alpha158, frente a una linea base de Alpha158 con 10 semillas (Rank IC 0,0310, ARR 2,09%):

| Modelo | Delta Rank IC | Lift de Rank IC | Delta ARR (% +/- SE) | Lift de ARR |
|---|---|---|---|---|
| Qwen3.8-27B (base) | +0,0005 | 66% | +0,06 +/- 0,13 | 43% |
| Library (este modelo) | +0,0007 | 76% | +0,15 +/- 0,13 | 51% |

Entre el modelo base y las tres variantes, esta variante obtiene la mayor exactitud en Easy (11 puntos por encima del base) y los mayores IC y Rank IC de libreria completa. Cada cifra proviene de una unica ejecucion; las diferencias de uno o dos puntos en ARR de libreria completa y todas las diferencias incrementales de ARR estan dentro del ruido de semilla de LightGBM.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55 GB de pesos, mas el overhead de contexto y activaciones; se recomienda un minimo de 64-80 GB para contexto largo.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para servicio en produccion; configuraciones multi-GPU con tensor parallelism si se necesita contexto completo de 32.768 tokens con concurrencia.
- GPU de consumo: no cabe en GPUs consumer de 24 GB en bf16. No se documentan cuantizaciones oficiales; con cuantizacion de terceros (por ejemplo, 4 bits) podria reducirse a unos 15-18 GB, pero no esta soportado ni validado por el autor.
- Opciones de despliegue: vLLM (comando documentado con `--max-model-len 32768 --reasoning-parser qwen3`), transformers con `device_map="auto"`. No se documentan Ollama, llama.cpp ni TGI.
- Latencia y throughput: no disponibles.
- Parametros de muestreo recomendados: temperature 1.0, top_p 0.95, top_k 20, hasta 16.384 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Rendimiento (Easy / Medium) |
|---|---|---|---|---|---|
| Library (este modelo) | 27,36B | 32.768 (config. recomendada) | Apache-2.0 | Mineria de factores, datos de libreria | 57 / 86 |
| factorllm-1.0-qwen3.8-27b-report | 27,36B (base compartida) | 32.768 (config. recomendada) | Apache-2.0 | Mineria de factores, datos de informes | no disponible en esta ficha |
| factorllm-1.0-qwen3.8-27b-distill | 27,36B (base compartida) | 32.768 (config. recomendada) | Apache-2.0 | Mineria de factores, datos de destilacion | no disponible en esta ficha |
| Qwen3.8-27B (base) | 27,36B | no disponible | Apache-2.0 | Modelo generalista | 46 / 87 |

Las tres variantes FactorLLM comparten receta y modelo base; solo cambian los 200 ejemplos de entrenamiento. El modelo base supera a esta variante en Medium (87 frente a 86) y en numero de factores validos (47/50 frente a 41/50), mientras que esta variante lidera en Easy, Full IC y Rank IC.

## Limitaciones y advertencias

- Entrenado con solo 200 ejemplos: las mejoras sobre el modelo base son desiguales entre metricas y ninguna variante supera al base en todas las mediciones.
- Los backtests usan un unico mercado (CSI300), un unico periodo y un unico protocolo de cartera; no demuestran que los factores generados sean rentables en trading real. El modelo no constituye asesoramiento financiero.
- Las puntuaciones de las preguntas Hard provienen de un unico juez LLM que tambien es un modelo evaluado; no existe estudio de acuerdo con anotadores humanos.
- Algunas respuestas pueden truncarse en el limite de salida o no contener ningun factor extraible.
- Idioma: prompts, razonamiento y respuestas estan en chino; el rendimiento en castellano u otros idiomas no esta documentado.
- Las diferencias de ARR de libreria completa de uno o dos puntos y todas las diferencias incrementales de ARR estan dentro del ruido de semilla de LightGBM.
- Licencia Apache-2.0, la misma del modelo base Qwen3.8-27B; permite uso comercial con las obligaciones habituales de atribucion.
- Los datos de entrenamiento no se han publicado, lo que dificulta auditar la composicion del ajuste.
- No se documentan cuantizaciones oficiales ni soporte para motores distintos de vLLM y transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaend-labs/factorllm-1.0-qwen3.8-27b-library
- Variante Report: https://huggingface.co/alphaend-labs/factorllm-1.0-qwen3.8-27b-report
- Variante Distill: https://huggingface.co/alphaend-labs/factorllm-1.0-qwen3.8-27b-distill
- Benchmark y codigo de evaluacion: https://github.com/alphaend-labs/factorllm-benchmark
- Motor Alpha-Kernel: https://github.com/alphaend-labs/alpha-kernel
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
