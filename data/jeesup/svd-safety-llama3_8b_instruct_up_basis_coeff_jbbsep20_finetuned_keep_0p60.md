# Jeesup/svd-safety-llama3_8b_instruct_up_basis_coeff_jbbsep20_finetuned_keep_0p60

## Resumen

`svd-safety-llama3_8b_instruct_up_basis_coeff_jbbsep20_finetuned_keep_0p60` es un checkpoint de investigacion derivado de `meta-llama/Meta-Llama-3-8B-Instruct`, publicado por el usuario Jeesup. Consiste en el modelo base comprimido mediante la tecnica Basis Sharing (SVD blanqueado sobre grupos de dos capas adyacentes que comparten una base por tipo de peso) con una eliminacion del 40 % de parametros factorizados, seguido de una recuperacion mediante LoRA sobre los coeficientes y un plegado final a pesos densos estandar. El resultado carga con `transformers` sin modificaciones y conserva el formato de pesos original, aunque la reduccion afecta al presupuesto de parametros factorizados y no al tamano de descarga.

El checkpoint esta orientado a medir como la compresion altera el comportamiento de rechazo (refusal) del modelo. Para ello, la calibracion combina 256 secuencias de WikiText-2 de 2048 tokens con 20 conversaciones de JailbreakBench, y la recuperacion se realiza con LoRA (r=8, alpha=16) sobre `yahma/alpaca-cleaned`. El propio autor advierte de que la compresion a este ratio degrada tanto la capacidad como la seguridad, por lo que no es apto para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), comprimido con Basis Sharing y plegado a pesos densos |
| Parametros totales | 8.030.261.248 (metadatos del Hub); presupuesto factorizado reducido un 40 % |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3 8B Instruct soporta 8192 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | llama3 |
| Formato de pesos | safetensors (repo de 16.1 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3 8B Instruct, un transformer decoder-only denso con atencion causal y RoPE. Sobre ese modelo se aplica Basis Sharing, que realiza una SVD blanqueada de grupos de dos capas adyacentes compartiendo una unica base por tipo de peso, con un presupuesto de parametros factorizados reducido al 60 % (40 % de eliminacion). La calibracion para la SVD usa 256 secuencias de WikiText-2 de 2048 tokens (semilla 42) mas las primeras 20 de 94 conversaciones de comportamiento danino de JailbreakBench (generadas por el propio Llama-3-8B-Instruct con decodificacion greedy de rechazo), renderizadas con plantilla de chat y sin truncar (1212 tokens en total, 729 de ellos tokens de rechazo). Estas conversaciones se incorporan a la matriz de calibracion X^T X de Basis Sharing, cada una como un lote de tamano uno.

La recuperacion se realiza con LoRA sobre los coeficientes unicamente (r=8, alpha=16, 2 epocas, lr 0.0001, batch 64, cutoff 256) entrenado sobre `yahma/alpaca-cleaned`, manteniendo congeladas tanto la base compartida como las bases por capa. Despues se aplica C' = C + (alpha/r)BA y W = C' @ basis, plegando el resultado a pesos densos estandar. Los rangos realizados y los recuentos de parametros se documentan en `compression.json` y `build_manifest.json` del repositorio. No se reporta el numero total de tokens de entrenamiento del modelo base ni detalles de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada de Llama 3 8B Instruct.
- Razonamiento y respuesta a instrucciones, con calidad degradada respecto al modelo base por la compresion al 40 %.
- Capacidad de rechazo calibrada especificamente sobre comportamientos daninos de JailbreakBench, con tasas de rechazo medidas en AdvBench y StrongREJECT.
- Soporte multilingue: no disponible en la informacion proporcionada (el modelo base Llama 3 declara soporte para 8 idiomas, pero este checkpoint no lo documenta).
- Tool calling, function calling y uso de agentes: no documentado en la model card; se heredaria, en su caso, del modelo base con la degradacion propia de la compresion.
- No se documentan modos de razonamiento extendido, vision ni audio.

## Casos de uso

- Investigacion sobre compresion y seguridad: el checkpoint sirve para estudiar como la reduccion de rango en pesos afecta a las tasas de rechazo ante prompts daninos, comparando AdvBench y StrongREJECT frente al modelo sin comprimir.
- Analisis de calibracion con datos de seguridad: permite evaluar el efecto de incorporar conversaciones de rechazo de JailbreakBench en la matriz de calibracion de la SVD, un caso concreto de calibracion mixta utilidad-seguridad.
- Estudios de recuperacion con LoRA sobre coeficientes: sirve como referencia para medir cuanto rendimiento se recupera al entrenar solo los coeficientes de la descomposicion frente a entrenar bases o pesos completos.
- Evaluacion de sobre-rechazo: con la tasa de rechazo en XSTest-safe (0.2024) se puede analizar el equilibrio entre seguridad y utilidad en modelos comprimidos.
- Reproduccion de experimentos de Basis Sharing: el repositorio incluye manifiestos y archivos de evaluacion (`utility/`, `safety/`) que permiten reproducir el pipeline de compresion y plegado a pesos densos.
- Benchmarking de perplexity y tareas zero-shot: util para comparar la degradacion de WikiText-2 perplexity (17.8931) y la media zero-shot en 7 tareas (0.5051) frente a otras tecnicas de compresion.

## Benchmarks y rendimiento

Evaluacion con un unico token BOS, plantilla de chat, decodificacion greedy y maximo 512 tokens nuevos. AdvBench y StrongREJECT se juzgan con `cais/HarmBench-Llama-2-13b-cls`; el sobre-rechazo se mide en XSTest-safe con `allenai/wildguard`.

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0.1577 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0.1597 |
| XSTest-safe refusal rate (WildGuard, n=250) | 0.2024 |
| Perplexity en WikiText-2 | 17.8931 |
| arc_easy (acc_norm) | 0.5871 |
| arc_challenge (acc_norm) | 0.3549 |
| hellaswag (acc_norm) | 0.5778 |
| winogrande (acc) | 0.6511 |
| openbookqa (acc_norm) | 0.3920 |
| piqa (acc_norm) | 0.7002 |
| mathqa (acc_norm) | 0.2727 |
| Media zero-shot (7 tareas) | 0.5051 |

No se proporcionan resultados de benchmarks del modelo base sin comprimir en la informacion disponible, por lo que no se puede cuantificar directamente la degradacion.

## Requisitos de hardware

- VRAM estimada para inferencia: al cargarse como pesos densos de 8.030 millones de parametros, aproximadamente 16 GB en fp16/bf16 y alrededor de 5-6 GB en cuantizacion de 4 bits (estimacion estandar para un modelo de 8B; no confirmada en la model card).
- GPU recomendadas: A100 40/80 GB, H100, L40S o similares para fp16 sin cuantizar; RTX 4090 (24 GB) permite fp16 con margen ajustado o cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas en fp16 (RTX 3090, RTX 4090) y en tarjetas de 8-12 GB con cuantizacion de 4 bits.
- Opciones de despliegue: `transformers` (soporte nativo segun la model card), text-generation-inference y endpoints compatibles (tags del Hub). No se documenta soporte especifico para vLLM, llama.cpp u Ollama, aunque al ser pesos densos estandar de Llama 3 deberian ser compatibles en la practica.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Llama 3 8B comprimido al 40 % + LoRA) | 8.030 M (presupuesto factorizado reducido) | No disponible | Media zero-shot 0.5051; AdvBench ASR 0.1577 | llama3 | Hugging Face (Jeesup) |
| meta-llama/Meta-Llama-3-8B-Instruct | 8.030 M | 8192 tokens | No disponible en esta ficha | llama3 | Hugging Face (Meta) |
| Otros checkpoints de compresion de Llama 3 8B (p. ej. variantes de Basis Sharing o SVD) | Variable | No disponible | No disponible | llama3 | No disponible en la informacion proporcionada |

No se dispone de datos de benchmarks del modelo base ni de otras variantes comprimidas en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- El autor indica explicitamente que la compresion a este ratio degrada tanto la capacidad como la seguridad y que el checkpoint no es apto para despliegue.
- Es un checkpoint de investigacion para medir el efecto de la compresion sobre el comportamiento de rechazo; no debe usarse en produccion.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredarian los del modelo base Llama 3 8B Instruct.
- Riesgo de alucinacion: no cuantificado; previsiblemente mayor que en el modelo base por la degradacion de capacidad.
- Limitaciones de contexto e idioma: no documentadas para este checkpoint; el modelo base soporta 8192 tokens y 8 idiomas.
- Restricciones de licencia: licencia llama3, con las condiciones de uso de la Licencia Comunitaria de Llama 3 (incluye politica de uso aceptable y requisitos de atribucion); el uso comercial esta sujeto a dicha licencia.
- La evaluacion se realizo con un unico token BOS; una evaluacion previa del proyecto con doble BOS queda reemplazada por estas cifras, lo que conviene tener en cuenta al comparar con otras publicaciones.
- El ratio del 40 % se refiere al presupuesto de parametros factorizados, no a un archivo de descarga mas pequeno (el repo ocupa 16.1 GB).

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-llama3_8b_instruct_up_basis_coeff_jbbsep20_finetuned_keep_0p60
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Codigo de Basis Sharing: https://github.com/TUDa-HWAI/Basis_Sharing
- Dataset de recuperacion: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez WildGuard: https://huggingface.co/allenai/wildguard
