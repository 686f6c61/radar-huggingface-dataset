# adrianrob/qwen3-30m-evon-base

## Resumen

Qwen3-30M (EVON Base) es un modelo de lenguaje de 32.259.328 parámetros desarrollado por el usuario adrianrob, derivado de la arquitectura Qwen3 y entrenado desde cero con el optimizador EVON Base sobre el corpus FineWeb-Edu 350BT. No es un modelo de la familia oficial de Qwen, sino un checkpoint experimental de investigación centrado en el entrenamiento bayesiano: incorpora un prior BLR (Bayesian Linear Regression) dentro de un esquema de blanqueamiento Newton-Schulz de 5 pasos y conserva el estado posterior completo en `optimizer.pt` para permitir Bayesian Model Averaging (BMA).

El modelo se entrenó hasta 80 tokens por parámetro (TPP), lo que equivale a aproximadamente 2.580 millones de tokens, con una longitud de secuencia de 512 y un scheduler WSD con una fracción de decaimiento del 30 %. El resultado reportado es una pérdida de validación en FineWeb-Edu de 3,2890 evaluando los pesos medios.

Su relevancia es fundamentalmente metodológica: sirve como banco de pruebas reproducible de EVON frente a AdamW en un régimen de escala pequeño, y como base para estudiar muestreo posterior y promediado bayesiano de modelos. No está pensado como modelo de producción ni como asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), entrenado con Megatron-LM |
| Parametros totales | 32.259.328 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (entrenado con `sequence_length=512`; la config no se detalla) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponibles (entrenado sobre FineWeb-Edu, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint crudo Megatron-LM), mas `optimizer.pt`, `training_state.json`, `rng_state_rank*.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuracion densa y pequena (32,3 M de parametros), implementada en Megatron-LM. El entrenamiento emplea el optimizador EVON Base, que introduce un prior BLR dentro de un blanqueamiento Newton-Schulz de 5 pasos, con los hiperparametros `evon_adam`, `total_batch_size=512`, `samebatch4+declrcov`, `lr=0.03`, `wd=3.0e-7`, `ess=4.0e9`, `lr_cov=1.0e-3` y `hess_init=2.5e-6`.

Los datos de entrenamiento son FineWeb-Edu 350BT, con secuencias de 512 tokens y un presupuesto de 80 tokens por parametro, es decir, en torno a 2.580 millones de tokens. El scheduler es WSD con una fraccion de decaimiento del 30 %. No se documenta en la informacion disponible ninguna fase de RLHF, DPO o ajuste supervisado: se trata de un checkpoint exclusivamente preentrenado. La innovacion tecnica principal es la preservacion del estado posterior (covarianza y precondicionador aprendidos) en `optimizer.pt`, que habilita el muestreo posterior para BMA.

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el reducido tamano del modelo y el escaso presupuesto de entrenamiento (80 TPP).
- Modelado de lenguaje sobre dominio educativo en ingles (FineWeb-Edu).
- Muestreo posterior bayesiano mediante BMA a partir del estado en `optimizer.pt`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el corpus de entrenamiento es predominantemente anglofono.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion sobre optimizadores bayesianos: replicar el entrenamiento EVON Base y comparar la perdida de validacion (3,2890) frente a AdamW con el mismo presupuesto de tokens, sirviendo como referencia reproducible a escala de 30 M de parametros.
- Estudio de Bayesian Model Averaging: usar `optimizer.pt` para extraer muestras del posterior, promediar predicciones y medir la ganancia en calibracion y perdida frente a los pesos medios.
- Analisis de calibracion e incertidumbre: el modelo permite comparar la incertidumbre predictiva de un unico checkpoint frente a la del ensemble posterior, un experimento dificil de montar con modelos grandes.
- Docencia y prototipado rapido: al ocupar 1,1 GB en el repositorio y ser ejecutable en CPU, sirve para demostrar pipelines completos de Megatron-LM a Hugging Face en un aula o portatil.
- Test de infraestructura de entrenamiento: validar configuraciones de Megatron-LM, schedulers WSD y reanudacion desde `training_state.json` y `rng_state_rank*.json` sin coste de GPU significativo.
- Fine-tuning exploratorio sobre dominios educativos: partir de este checkpoint para tareas de clasificacion o generacion muy acotadas en ingles, midiendo cuanto del rendimiento proviene del preentrenamiento.

## Benchmarks y rendimiento

| Metrica | Pesos medios |
|---|---:|
| FineWeb-Edu Validation Loss (T80) | 3,2890 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU viable: 32,3 M de parametros en fp32 ocupan aproximadamente 130 MB de pesos; en bf16, unos 65 MB.
- VRAM estimada para inferencia en GPU: menos de 1 GB incluyendo cache de activaciones para secuencias de 512 tokens.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en iGPU y Raspberry Pi.
- Despliegue: al publicarse como checkpoint crudo Megatron-LM, requiere conversion a formato Hugging Face antes de usar vLLM, TGI, llama.cpp u Ollama; no hay GGUF publicado.
- Latencia y throughput: no disponibles; a este tamano el cuello de botella sera el overhead del runtime, no el computo.
- Entrenamiento reproducible: el estado del optimizador (`optimizer.pt`) anade varios cientos de MB adicionales en memoria durante el reentrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---:|---|---|---|
| adrianrob/qwen3-30m-evon-base | 32,3 M | no disponible (entrenado a 512) | Apache 2.0 | Preentrenamiento con optimizador bayesiano EVON |
| Qwen3 oficial (variantes pequenas) | desde ~0,6 B | 32.768 tokens (segun familia) | Apache 2.0 | Asistente preentrenado y alineado |
| Modelos tipo TinyLlama / SmolLM (rango 100-135 M) | 100-135 M | 2.048 tokens | Apache 2.0 | Preentrenamiento a gran escala de tokens |
| GPT-2 small | 124 M | 1.024 tokens | MIT | Referencia historica de preentrenamiento |

La comparacion directa con estos modelos no es homogenea: el checkpoint EVON se entreno con 80 TPP, muy por debajo de los presupuestos habituales (cientos o miles de TPP), por lo que su perdida y capacidades no son comparables en igualdad de condiciones. Su interes es el metodo de optimizacion, no el rendimiento absoluto.

## Limitaciones y advertencias

- Modelo de investigacion sin alineacion: no ha pasado por RLHF ni DPO, por lo que puede generar contenido toxico, sesgado o incoherente.
- Riesgo elevado de alucinacion y de texto gramaticalmente plausible pero sin sentido, dado el bajo presupuesto de entrenamiento (80 TPP).
- Ventana de contexto efectiva limitada a 512 tokens durante el entrenamiento; no se garantiza generalizacion a secuencias mayores.
- Sesgos derivados de FineWeb-Edu: sobrerrepresentacion de contenido educativo en ingles y sesgo de seleccion del filtro de calidad.
- Idiomas distintos del ingles no soportados de forma fiable.
- El checkpoint es crudo de Megatron-LM: no es cargable directamente con `AutoModelForCausalLM` sin conversion previa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no es apto para produccion por su calidad y falta de alineacion.
- No hay garantia de mantenimiento, versionado ni soporte por parte del autor; el repositorio tiene cero descargas y cero likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adrianrob/qwen3-30m-evon-base
- Tokenizer utilizado: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Megatron-LM: https://github.com/NVIDIA/Megatron-LM
