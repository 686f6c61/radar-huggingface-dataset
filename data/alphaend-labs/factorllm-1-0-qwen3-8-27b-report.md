# alphaend-labs/factorllm-1.0-qwen3.8-27b-report

## Resumen

FactorLLM 1.0 Report es una de las tres variantes de la familia FactorLLM 1.0, un ajuste fino de Qwen3.8-27B (27.356.728.560 parámetros) orientado a la minería de factores cuantitativos: convertir una idea de investigación financiera en una expresión de factor ejecutable y explicar su construcción. Lo desarrolla alphaend-labs y se publica el 18 de diciembre de 2026 bajo licencia Apache-2.0.

La variante Report se entrena con 200 ejemplos extraídos de un pool de minería de factores con informe completo: una pregunta de investigación derivada de un informe financiero, una derivación paso a paso y una respuesta con razonamiento de diseño, expresión de factor y explicación. Las tres variantes comparten receta y solo cambian la procedencia de los 200 ejemplos. El modelo conserva la plantilla de chat de Qwen3.8 y su modo de pensamiento, y está pensado para integrarse con Qlib y con el motor de backtesting Alpha-Kernel.

Su relevancia actual radica en que, dentro de la familia, esta variante obtiene la puntuación más alta de explicabilidad (77,5 sobre 100) y el mayor Rank IC medio por factor individual (.0195) frente al modelo base, aunque las ganancias son desiguales entre métricas y el propio autor advierte de que las diferencias de ARR quedan dentro del ruido de semilla de LightGBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen3.8); detalles internos no disponibles |
| Parametros totales | 27.356.728.560 (≈27,4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el ejemplo de despliegue con vLLM; corte de entrenamiento de 8.192 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; no se documentan formatos cuantizados) |
| Idiomas soportados | Chino (zh): prompts, razonamiento y respuestas en chino |
| Licencia | Apache-2.0 (heredada del modelo base Qwen3.8-27B) |
| Formato de pesos | safetensors (librería transformers); repositorio de 54,7 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer decoder-only denso de aproximadamente 27,4B parámetros. El ajuste se realiza mediante supervisión fina (SFT) con LlamaFactory usando LoRA de rango 8 en todas las capas lineales, posteriormente fusionado en los pesos base en bf16. La configuración de entrenamiento es: corte de 8.192 tokens, batch size 1 con 4 pasos de acumulación de gradiente, tasa de aprendizaje 1e-4 con planificador coseno y 10 % de warmup, durante 3 épocas.

No hay etapa de aprendizaje por refuerzo (ni RLHF ni DPO). Antes del ajuste fino, el checkpoint base reescribió las respuestas de entrenamiento para acercarlas a su propio estilo de salida. Los ítems del benchmark están excluidos de los datos de entrenamiento y los datos de entrenamiento no se publican. El conjunto de 200 ejemplos procede de un pool de minería de factores con informe completo, donde cada ejemplo contiene pregunta de investigación basada en un informe financiero, derivación paso a paso y respuesta con expresión de factor y justificación de diseño.

## Capacidades

- Generación de texto en chino con razonamiento paso a paso (modo de pensamiento de Qwen3.8 mediante etiquetas think).
- Minería de factores cuantitativos: conversión de una idea de investigación en una expresión de factor ejecutable con sintaxis compatible con Qlib.
- Explicación de la construcción del factor: razonamiento de diseño y justificación, métrica donde esta variante obtiene su mejor puntuación (77,5/100).
- Derivación intermedia dentro del bucle de investigación: el modelo genera la cadena desde la pregunta hasta la expresión final.
- Integración con el ecosistema Qlib y con el motor de backtesting Alpha-Kernel para validar los factores extraídos.
- Evaluación sobre preguntas de tipo fórmula (niveles Easy y Medium del benchmark) y preguntas abiertas de minería de factores (nivel Hard).
- Plantilla de chat de Qwen3.8 preservada; se recomienda temperatura 1.0, top_p 0.95, top_k 20 y hasta 16.384 tokens nuevos.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible (aunque el pipeline del Hub figura como image-text-to-text por la configuración heredada del base, la model card no describe uso multimodal).

## Casos de uso

- Generación de factores alfa para Qlib: dado un enunciado de investigación en chino (por ejemplo, un factor de impulso ponderado por volumen basado en el ROC de Alpha158), el modelo produce la expresión de factor y su justificación. Es el caso de uso central para el que se entrenó.
- Investigación cuantitativa asistida por LLM: convertir informes financieros en hipótesis verificables, usando el modo de pensamiento para la derivación intermedia y la salida en formato de expresión ejecutable.
- Backtesting automatizado de factores: encadenar la generación del factor con el motor Alpha-Kernel y un modelo LightGBM entrenado sobre CSI300 (2016-2020) para medir Rank IC, ARR, IR y MDD sobre los factores extraídos.
- Explicabilidad de carteras y estrategias: como esta variante maximiza la puntuación de explicabilidad, es adecuada para documentar por qué se construyó un factor concreto de cara a revisión interna o comité de inversión.
- Prototipado de ideas en el bucle de investigación: el modelo puede generar variantes de un factor (por ejemplo, cambios de ponderación o ventanas) antes de validarlas con backtest, reduciendo el tiempo de iteración.
- Generación de documentación financiera en chino: redactar la memoria de construcción de un factor, con razonamiento de diseño y explicación de los componentes, para trazabilidad en un equipo de quant.
- Complemento incremental sobre una biblioteca existente (Alpha158): el benchmark evalúa la adición de un factor individual a la biblioteca y su efecto en Rank IC y ARR, que es el escenario de uso incremental que documenta el autor.

## Benchmarks y rendimiento

FactorLLM-Benchmark: 100 preguntas Easy y 100 Medium de fórmula (precisión, %), 50 preguntas Hard abiertas de minería de factores juzgadas por DeepSeek-v4-pro (0-100), y backtests de los factores extraídos sobre CSI300 con datos de Qlib, un modelo LightGBM entrenado en 2016-2020 y el motor Alpha-Kernel.

| Modelo | Easy | Medium | Completitud | Explicabilidad | Factores válidos | Full IC | Full Rank IC | ARR (%) | IR | MDD (%) | Rank IC medio por factor |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3.8-27B (base) | 46 | 87 | 97,5 | 71,8 | 47/50 | .0158 | .0438 | 4,77 | 0,66 | 14,4 | .0186 |
| Report (este modelo) | 46 | 85 | 95,9 | 77,5 | 43/50 | .0162 | .0422 | 3,79 | 0,56 | 12,1 | .0195 |

Adición de un factor cada vez a Alpha158, frente a una línea base Alpha158 con 10 semillas (Rank IC 0,0310, ARR 2,09 %):

| Modelo | ΔRank IC | Mejora de Rank IC | ΔARR (% ± SE) | Mejora de ARR |
|---|---|---|---|---|
| Qwen3.8-27B (base) | +0,0005 | 66 % | +0,06 ± 0,13 | 43 % |
| Report (este modelo) | +0,0005 | 60 % | -0,10 ± 0,16 | 42 % |

Cada cifra proviene de una única ejecución. Las diferencias de ARR de uno o dos puntos en la biblioteca completa y todas las diferencias de ARR incrementales quedan dentro del ruido de semilla de LightGBM.

## Requisitos de hardware

- VRAM estimada para inferencia: ~55 GB en bf16 para los 27,4B parámetros (coherente con el tamaño del repositorio de 54,7 GB); la cuantización no está documentada en la model card y no se ofrecen pesos cuantizados oficiales.
- GPU recomendadas: no se documentan recomendaciones oficiales; por tamaño de modelo, la familia A100 80 GB, H100 80 GB o una configuración multi-GPU con reparto por tensor es necesaria para bf16.
- Cabe en GPU de consumo: no en bf16 con un único acelerador de 24 GB; sin pesos cuantizados publicados no hay una ruta confirmada para consumer GPU (se podría recurrir a cuantización externa, no soportada ni verificada por el autor).
- Opciones de despliegue: vLLM (ejemplo oficial con `--max-model-len 32768 --reasoning-parser qwen3`), transformers con `AutoModelForCausalLM` y `device_map="auto"`. No se documentan soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Salida máxima recomendada: hasta 16.384 tokens nuevos; algunas respuestas pueden truncarse en ese límite.

## Comparativa con modelos similares

No se han documentado comparativas con modelos externos en la información disponible. La única comparación publicada es con el modelo base y las dos variantes hermanas de la familia:

| Modelo | Extremable | Base | Origen de los 200 ejemplos | Explicabilidad | Rank IC medio por factor | ΔARR incremental |
|---|---|---|---|---|---|---|
| Qwen3.8-27B (base) | — | — | Sin ajuste | 71,8 | .0186 | +0,06 ± 0,13 |
| Report (este modelo) | 27,4B | Qwen3.8-27B | Pool de informe completo | 77,5 | .0195 | -0,10 ± 0,16 |
| Variante library | 27,4B | Qwen3.8-27B | No detallado en esta ficha | No disponible | No disponible | No disponible |
| Variante distill | 27,4B | Qwen3.8-27B | No detallado en esta ficha | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado solo con 200 ejemplos: las mejoras sobre el base son desiguales entre métricas y ninguna variante supera al base en todas las mediciones.
- Los backtests usan un único mercado (CSI300), un único periodo y un único protocolo de cartera; no demuestran que los factores generados sean rentables en trading real. El modelo no constituye asesoramiento financiero.
- Las puntuaciones de las preguntas Hard proceden de un único juez LLM que además es un modelo evaluado; no existe estudio de concordancia humana.
- Algunas respuestas pueden truncarse en el límite de salida o no contener un factor extraíble (43/50 factores válidos frente a 47/50 del base).
- Factor discriminante de idioma: el modelo está entrenado y evalúa en chino; el rendimiento en otros idiomas no está documentado.
- Datos de entrenamiento no publicados; sin etapa de RL, por lo que el alineamiento de salida depende del checkpoint base reescrito durante la preparación.
- Licencia Apache-2.0 heredada del modelo base; revisar LICENSE y NOTICE del repositorio para obligaciones de atribución.
- Cada cifra de benchmark proviene de una única ejecución; las diferencias de ARR están dentro del ruido de semilla de LightGBM.
- Uso en producción: el modelo mantiene el modo de pensamiento, lo que implica generar hasta 16.384 tokens nuevos por respuesta y, por tanto, coste de inferencia elevado.

## Enlaces

- Hugging Face: https://huggingface.co/alphaend-labs/factorllm-1.0-qwen3.8-27b-report
- Informe técnico: https://arxiv.org/abs/2612.41077
- Código de benchmark y evaluación: https://github.com/alphaend-labs/factorllm-benchmark
- Motor de backtesting Alpha-Kernel: https://github.com/alphaend-labs/alpha-kernel
- Variante library: https://huggingface.co/alphaend-labs/factorllm-1.0-qwen3.8-27b-library
- Variante distill: https://huggingface.co/alphaend-labs/factorllm-1.0-qwen3.8-27b-distill
