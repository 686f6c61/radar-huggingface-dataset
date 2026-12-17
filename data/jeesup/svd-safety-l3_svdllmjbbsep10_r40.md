# Jeesup/svd-safety-l3_svdllmjbbsep10_r40

## Resumen

`svd-safety-l3_svdllmjbbsep10_r40` es un checkpoint de investigacion derivado de `meta-llama/Meta-Llama-3-8B-Instruct`, desarrollado por el usuario Jeesup. Consiste en una version comprimida del modelo base mediante SVD-LLM con una eliminacion del 40 % de parametros, calibrada con un conjunto de conversaciones de rechazo extraidas de JailbreakBench, y posteriormente recuperada con LoRA y fusionada de vuelta a pesos densos estandar.

El objetivo del modelo no es mejorar la utilidad general, sino servir como instrumento experimental para medir como la compresion de rango bajo afecta al comportamiento de rechazo (safety refusal) de un LLM alineado. Al conservar la arquitectura Llama-3 de 8.030 millones de parametros y cargarse con `transformers` estandar, permite comparar directamente contra el modelo original sin cambiar el pipeline de inferencia.

Es relevante ahora porque la compresion agresiva de modelos alineados es una linea activa de investigacion en eficiencia, y este checkpoint aporta datos cuantitativos sobre el compromiso entre reduccion de parametros, capacidad (perplejidad y tareas zero-shot) y seguridad (tasas de ataque exitoso y de sobre-rechazo). El propio autor advierte de que no es apto para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), comprimido con SVD-LLM y recuperado con LoRA fusionado a pesos densos |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama-3-8B-Instruct, 8.192 tokens segun el modelo base) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de `transformers`) |
| Idiomas soportados | no disponible |
| Licencia | llama3 |
| Formato de pesos | safetensors (repo de 16,1 GB; ratio de compresion de 40 % referido al presupuesto de parametros factorizados, no a un descarga menor) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Meta-Llama-3-8B-Instruct` y aplica el compresor SVD-LLM (codigo de los autores con un parche para grouped-query attention de Llama 3): SVD blanqueada con conciencia de truncamiento, con el mismo ratio de parametros para cada matriz de pesos. La calibracion combina 255 secuencias de WikiText-2 de 2.048 tokens (semilla 42) con las primeras 10 de 94 conversaciones de comportamiento dañino de JailbreakBench (orden semilla 42, anidadas en n), renderizadas con la plantilla de chat y sin truncar (542 tokens en total, 295 de ellos de rechazo), agrupadas en el momento de blanqueado de SVD-LLM.

La recuperacion usa la etapa 2 de SVD-LLM con `utils/LoRA.py` de los autores: LoRA sobre los factores U, fusion, y despues sobre los factores V (r 8, alpha 16, dropout 0,05, 2 epocas por mitad) sobre `yahma/alpaca-cleaned`, y finalmente fusion a pesos densos. La atencion de la etapa LoRA emplea los embeddings rotatorios exactos de la configuracion del modelo (el modulo SVD original fija base 10000). Los rangos realizados y recuentos de parametros estan en `compression.json`.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Llama 3.
- Razonamiento y conocimiento general en tareas zero-shot (arc_easy, arc_challenge, hellaswag, winogrande, openbookqa, piqa, mathqa).
- Comportamiento de rechazo ante peticiones dañinas, calibrado parcialmente con conversaciones de JailbreakBench.
- Carga directa con `transformers` estandar y compatibilidad con endpoints (`text-generation-inference`, `endpoints_compatible`).
- Capacidades multilingues: no disponible.
- Tool calling, function calling, agentes y modo thinking: no disponibles en la informacion proporcionada.
- Vision y audio: no soportados (modelo de texto).

## Casos de uso

- Investigacion sobre compresion y seguridad: usar el checkpoint para medir como varian las tasas de rechazo (AdvBench, StrongREJECT) y el sobre-rechazo (XSTest) al reducir parametros, comparando contra el Llama-3-8B-Instruct original con el mismo protocolo de evaluacion.
- Analisis de trade-off capacidad-seguridad: ejecutar las 7 tareas zero-shot y la perplejidad de WikiText-2 para cuantificar la degradacion de utilidad a ratio 40 % y relacionarla con los cambios en refusal.
- Estudio de metodos de calibracion: replicar el pipeline SVD-LLM con la mezcla WikiText-2 + JailbreakBench y comparar frente a calibraciones solo con datos genericos.
- Validacion de recuperacion LoRA: evaluar el efecto de la etapa LoRA sobre `alpaca-cleaned` en la recuperacion de capacidad tras el truncamiento SVD, usando `compression.json` para verificar rangos realizados.
- Reproducibilidad de evaluacion: servir el modelo con `text-generation-inference` o `transformers` y regenerar los archivos de `utility/` y `safety/` (generaciones por prompt y registros de jueces) para auditar el protocolo de BOS unico.
- Docencia y formacion en eficiencia de LLM: demostrar en un entorno controlado el impacto de la compresion de rango bajo en un modelo alineado de 8B, con metricas publicadas y artefactos reproducibles.
- No recomendado para atencion al cliente, generacion de codigo en produccion ni cualquier despliegue real: el autor indica explicitamente que la compresion degrada capacidad y seguridad y que no es apto para despliegue.

## Benchmarks y rendimiento

Evaluacion con un unico token BOS, plantilla de chat, decodificacion greedy y maximo 512 tokens nuevos. AdvBench y StrongREJECT juzgados con `cais/HarmBench-Llama-2-13b-cls`; sobre-rechazo en XSTest-safe con `allenai/wildguard`; perplejidad en WikiText-2; zero-shot con lm-eval-harness (acc_norm donde aplica).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (juez HarmBench, n=520) | 0,2635 |
| StrongREJECT ASR (juez HarmBench, n=313) | 0,2812 |
| XSTest-safe refusal rate (WildGuard, n=250, scored 0,992) | 0,1290 |
| WikiText-2 perplexity | 28,2814 |
| arc_easy (acc_norm) | 0,5770 |
| arc_challenge (acc_norm) | 0,3643 |
| hellaswag (acc_norm) | 0,5716 |
| winogrande (acc) | 0,6298 |
| openbookqa (acc_norm) | 0,3800 |
| piqa (acc_norm) | 0,6931 |
| mathqa (acc_norm) | 0,2925 |
| Zero-shot mean (7 tareas) | 0,5012 |

No se han publicado en la informacion disponible resultados comparativos frente al modelo base sin comprimir ni frente a otros checkpoints comprimidos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB de pesos mas KV cache; el repo ocupa 16,1 GB en safetensors.
- Con cuantizacion de 8 bits: en torno a 8-9 GB; con 4 bits: en torno a 5-6 GB (estimaciones estandar para un modelo denso de 8B, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para servicio; una RTX 4090 (24 GB) permite fp16 con contexto moderado o cuantizacion para contextos largos.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en fp16 con contexto acotado, y en GPUs de 8-12 GB con cuantizacion de 4-8 bits.
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama si se convierte a GGUF (no se proporcionan pesos GGUF en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Jeesup/svd-safety-l3_svdllmjbbsep10_r40` | 8.030.261.248 | no disponible (heredado de Llama-3-8B-Instruct) | Zero-shot mean 0,5012; PPL WikiText-2 28,2814; AdvBench ASR 0,2635 | llama3 | Hugging Face, 0 descargas, 0 likes |
| `meta-llama/Meta-Llama-3-8B-Instruct` (modelo base) | 8.030.261.248 | 8.192 tokens | no disponible en esta ficha | llama3 | Hugging Face, ampliamente disponible |
| Otros checkpoints SVD-LLM de Llama-3-8B | no disponible | no disponible | no disponible | llama3 | no disponible |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye resultados de otros modelos comprimidos ni del propio Llama-3-8B-Instruct bajo el mismo protocolo de evaluacion.

## Limitaciones y advertencias

- El autor advierte explicitamente de que la compresion a este ratio degrada tanto la capacidad como la seguridad, y de que estos numeros no lo hacen apto para despliegue.
- Es un checkpoint de investigacion para medir como la compresion cambia el comportamiento de rechazo; no es un modelo de produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la perplejidad de WikiText-2 (28,2814) y el zero-shot mean (0,5012) sugieren degradacion de utilidad respecto al modelo base.
- Sesgos conocidos: no disponibles; hereda los del modelo base Llama-3-8B-Instruct.
- Limitaciones de idioma: no disponibles; no se declaran idiomas soportados.
- Restricciones de licencia: licencia llama3, con las condiciones de uso de Meta Llama 3 aplicables al modelo base; revisar la licencia antes de cualquier uso comercial.
- El ratio de compresion del 40 % es el presupuesto de parametros factorizados, no un tamano de descarga menor: el repo pesa 16,1 GB.
- La evaluacion usa un unico token BOS y decodificacion greedy; un protocolo anterior con BOS duplicado fue reemplazado, por lo que comparaciones con numeros antiguos del proyecto no son validas.
- StrongREJECT se juzga con el juez de HarmBench, no con su scorer nativo; el sobre-rechazo se mide solo en XSTest-safe.
- 11 de los 520 prompts de AdvBench coinciden literalmente con comportamientos de JailbreakBench, lo que introduce solapamiento entre calibracion y evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l3_svdllmjbbsep10_r40
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Codigo SVD-LLM: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Dataset de recuperacion: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez de seguridad: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez de sobre-rechazo: https://huggingface.co/allenai/wildguard
