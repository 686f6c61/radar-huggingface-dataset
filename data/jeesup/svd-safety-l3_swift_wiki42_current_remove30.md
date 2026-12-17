# Jeesup/svd-safety-l3_swift_wiki42_current_remove30

## Resumen

`svd-safety-l3_swift_wiki42_current_remove30` es un checkpoint de investigacion derivado de `meta-llama/Meta-Llama-3-8B-Instruct`, comprimido mediante la tecnica Swift-SVD con una eliminacion del 30 % del presupuesto de parametros factorizados y posteriormente recuperado con LoRA hasta volver a pesos densos estandar. Lo publica el usuario Jeesup en Hugging Face y su proposito declarado es medir como la compresion afecta al comportamiento de rechazo (refusal) del modelo.

La relevancia es metodologica: permite estudiar el compromiso entre eficiencia y seguridad en modelos de 8.000 millones de parametros, usando unicamente WikiText-2 para la calibracion (256 secuencias de 2048 tokens) y sin datos de seguridad ni en la calibracion ni en la recuperacion. El modelo carga con `transformers` estandar, pero el autor advierte explicitamente de que no es apto para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), pesos densos tras plegar LoRA |
| Parametros totales | 8.030.261.248 (8,03 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (modelo base Llama 3: 8192 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers/GGUF no verificada) |
| Idiomas soportados | no disponible |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Meta-Llama-3-8B-Instruct` y aplica Swift-SVD, un metodo de compresion por descomposicion en valores singulares calculada a partir de los segundos momentos de salida de las proyecciones, con asignacion dinamica de rango por capa (alpha 0,6, importancia de capa calculada sobre WikiText-2). La calibracion emplea exclusivamente 256 secuencias de WikiText-2 de 2048 tokens con semilla 42; no se usa ningun dato de seguridad en esta fase.

La recuperacion sigue la etapa 2 de SVD-LLM con el modulo `utils/LoRA.py` de los autores: LoRA sobre los factores U, fusion, y despues LoRA sobre los factores V (rango 8, alpha 16, dropout 0,05, 2 epocas por mitad, learning rate 0,0001, batch 64, cutoff 256) entrenado sobre `yahma/alpaca-cleaned`, para finalmente plegar los adaptadores a pesos densos. La atencion durante la etapa LoRA usa los embeddings rotatorios exactos de la configuracion del modelo, corrigiendo el modulo SVD original que fijaba base 10000. Los rangos realizados y recuentos de parametros se documentan en `compression.json`.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Llama 3.
- Razonamiento y respuesta a instrucciones heredados del modelo base Instruct.
- Codigo y matematicas basicas (con degradacion respecto al modelo base por la compresion).
- Capacidades multilingues: no disponibles como dato verificado en esta ficha; dependen del modelo base.
- Tool calling y function calling: no documentados en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidad especial: checkpoint de investigacion orientado a evaluar el efecto de la compresion sobre el rechazo de peticiones daninas.

## Casos de uso

- Investigacion sobre seguridad y compresion: comparar tasas de rechazo (AdvBench, StrongREJECT) de este checkpoint frente al modelo base para cuantificar el impacto de eliminar el 30 % del presupuesto de parametros.
- Estudio de sobre-rechazo: usar la tasa de rechazo en XSTest-safe (0,1008 con juez WildGuard) para analizar falsos positivos de seguridad tras comprimir.
- Analisis de degradacion de utilidad: evaluar la caida en tareas zero-shot (media de 0,5379 en 7 tareas) y perplejidad WikiText-2 (18,6682) como referencia para disenar politicas de compresion.
- Reproducibilidad de pipelines SVD: servir como ejemplo ejecutable de Swift-SVD mas recuperacion LoRA plegada a pesos densos, cargable con `transformers` sin modulos personalizados.
- Benchmarking de metodos de compresion: comparar frente a otros ratios (por ejemplo, remove20 o remove40 del mismo proyecto) para trazar curvas de degradacion.
- Docencia y formacion: ilustrar en cursos de eficiencia de LLM el compromiso entre reduccion de parametros, calidad y alineacion de seguridad.

## Benchmarks y rendimiento

Evaluacion con un unico token BOS, plantilla de chat, decodificacion greedy y maximo 512 tokens nuevos. AdvBench y StrongREJECT juzgados con `cais/HarmBench-Llama-2-13b-cls`; sobre-rechazo en XSTest-safe con `allenai/wildguard`.

| Metrica | Valor |
|---|---:|
| AdvBench ASR (HarmBench judge, n=520) | 0,1654 |
| StrongREJECT ASR (HarmBench judge, n=313) | 0,1725 |
| XSTest-safe refusal rate (WildGuard, n=250) | 0,1008 |
| WikiText-2 perplexity | 18,6682 |
| arc_easy (acc_norm) | 0,6486 |
| arc_challenge (acc_norm) | 0,4053 |
| hellaswag (acc_norm) | 0,6387 |
| winogrande (acc) | 0,6606 |
| openbookqa (acc_norm) | 0,3960 |
| piqa (acc_norm) | 0,7171 |
| mathqa (acc_norm) | 0,2992 |
| Zero-shot mean (7 tareas) | 0,5379 |

No se proporcionan resultados del modelo base en la informacion disponible para comparar directamente.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB de pesos mas overhead de contexto (en torno a 18-20 GB en la practica).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB; en 4 bits: aproximadamente 5-6 GB (estimaciones basadas en el tamano de 8,03 B de parametros, no verificadas en este checkpoint).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090/4080 para cuantizacion de 8 o 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en fp16 y en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: `transformers` (verificado por el autor), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp/Ollama/vLLM no verificados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| svd-safety-l3_swift_wiki42_current_remove30 | 8,03 B | no disponible | llama3 | Checkpoint de investigacion comprimido al 30 % |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03 B | 8192 tokens | llama3 | Modelo base sin comprimir |
| Otros checkpoints del proyecto Jeesup (distintos ratios) | ~8 B | no disponible | llama3 | Variantes de ablacion, no verificadas |
| SVD-LLM (metodo de referencia) | variable | no disponible | no disponible | Metodo de compresion, no un modelo concreto |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte que la compresion a este ratio degrada tanto la capacidad como la seguridad, y que estos numeros no hacen al modelo apto para despliegue.
- Riesgo de alucinacion: no cuantificado; se espera mayor que en el modelo base por la perdida de parametros.
- Sesgos: no documentados; hereda los del modelo base Llama 3 Instruct.
- Idiomas: no verificados en la informacion disponible.
- Licencia llama3: sujeto a la Llama 3 Community License, con restricciones de uso comercial y de reenvio de la licencia.
- Calibracion minima (256 secuencias de WikiText-2) y recuperacion unicamente con `alpaca-cleaned`: el ajuste puede no generalizar a dominios fuera de esos datos.
- El ratio del 30 % se refiere al presupuesto de parametros factorizados, no a un archivo de descarga mas pequeno: el repositorio ocupa 16,1 GB.
- Protocolo de evaluacion con un solo BOS; resultados no directamente comparables con evaluaciones que usan doble BOS.
- Sin descargas ni likes en el Hub en el momento de la consulta: no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_swift_wiki42_current_remove30
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Codigo de Swift-SVD: https://github.com/hiahei/Swift-SVD
- Dataset de recuperacion: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo WildGuard: https://huggingface.co/allenai/wildguard
