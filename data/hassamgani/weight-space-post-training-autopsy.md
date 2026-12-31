# HassamGani/weight-space-post-training-autopsy

## Resumen

`HassamGani/weight-space-post-training-autopsy` no es un modelo generativo, sino un repositorio de artefactos de interpretabilidad mecanística: deltas de pesos de bajo rango en formato `safetensors` y los JSON de evaluación asociados al trabajo *Weight-Space Autopsy of Post-Training: Abliteration, RLHF, and Reasoning Distillation Live in Different Geometries*, de Hassam Gani (2026). Los deltas se almacenan factorizados como `lora_B` y `lora_A`, de modo que la actualización aplicada sobre la matriz de pesos original es `Delta W_k = B @ A`, con rangos que van de 1 a 64.

El repositorio cubre ocho familias o variantes de modelos: Qwen2.5-7B-Instruct, Qwen2.5-14B-Instruct, Llama-3.1-8B-Instruct, Mistral-7B-Instruct-v0.3, versiones abliteradas de Qwen2.5-7B y Llama-3.1-8B, y los destilados de razonamiento DeepSeek-R1 sobre Llama-8B, Qwen-7B y Qwen-14B. El objetivo no es mejorar el rendimiento de forma general, sino aislar en el espacio de pesos las direcciones responsables de comportamientos concretos: negativa a responder, alineamiento de instrucciones y destilación de razonamiento.

La relevancia actual es metodológica: el trabajo aporta evidencia de que los cambios inducidos por abliteración, RLHF y destilación de razonamiento ocupan subespacios de baja dimensión distintos y que algunos efectos son reversibles con un único componente de rango 1 (por ejemplo, deshacer la abliteración de Qwen2.5-7B con un delta de rango 1 a un KL de 0,0026). El repositorio pesa 2,0 GB y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefactos de interpretabilidad sobre modelos transformer (deltas de rango bajo, no son pesos completos) |
| Parametros totales | No disponible (el repositorio contiene deltas de entre 1,68 MB y decenas de MB, no un modelo) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (deltas en `safetensors`, aplicados en `float32` sobre el modelo base en `bfloat16`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `safetensors` con factores `lora_A` y `lora_B` |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo, sino que extrae y factoriza las actualizaciones de pesos producidas por distintos procesos de post-entrenamiento. Cada fichero contiene pares de matrices `lora_A` y `lora_B` por capa, tales que su producto reconstruye la diferencia `Delta W_k` respecto al modelo base. Los rangos seleccionados son 1, 4, 16 y 64, lo que permite estudiar cuánta potencia explicativa concentra cada componente principal de la actualización.

La metodología se apoya en descomposición SVD del espacio de pesos y en experimentos controlados de injerto entre modelos de distintos laboratorios (Llama, Qwen, Mistral, DeepSeek-R1 destilado). Los resultados reportados en la model card indican dos regímenes bien separados. Por un lado, la abliteración es Un efecto de rango 1: el delta `qwen7b_abliterated_top1.safetensors` reproduce un cambio de 100 % a 0 % de negativa a responder, y el delta inverso restaura de 0 % a 100 % con KL 0,0026; en Llama-3.1-8B la cicatriz de rango 1 lleva la negativa de 21,9 % a 78,1 %. Por otro lado, el alineamiento de instrucciones y la destilación de razonamiento no se capturan con un solo rango: en Qwen2.5-14B-Instruct el rango 1 libera 84 % de IFEval y 93,3 % de GSM8K con 3,4 veces menos KL, mientras que rangos 4 y 16 suben a 88 % y 90 % de IFEval; en Qwen2.5-7B-Instruct el rango 1 alcanza 74 % de IFEval, rango 4 llega a 80 % y el rango 16 mantiene 89,3 % de GSM8K con 3,1 veces menos KL.

El bloque de destilados DeepSeek-R1 (Llama-8B, Qwen-7B y Qwen-14B) se documenta en la model card como controles de fallo de bajo rango y de injerto entre laboratorios, con deltas de rangos 16 y 64. No se especifican en la información disponible el número de tokens, la composición del dataset ni si se empleó RLHF o DPO concreto para entrenar los modelos base.

## Capacidades

- Reproducción y reversión de abliteración sobre Qwen2.5-7B y Llama-3.1-8B con deltas de rango 1 de 1,68 MB y 5,29 MB respectivamente.
- Aislamiento de la contribución de rangos bajos (1, 4, 16) al cumplimiento de instrucciones medidas con IFEval en Qwen2.5-7B-Instruct, Qwen2.5-14B-Instruct, Llama-3.1-8B-Instruct y Mistral-7B-Instruct-v0.3.
- Análisis del efecto de rangos 16 y 64 sobre destilados de razonamiento de DeepSeek-R1 (Llama-8B, Qwen-7B, Qwen-14B).
- Comparación controlada de "injertos" de pesos entre modelos de distintos laboratorios, lo que permite testar la portabilidad de las direcciones encontradas.
- Aplicación directa sobre modelos en PyTorch mediante `safetensors.safe_open` y una suma `params[name].add_(B @ A)` en `float32`, sin necesidad de frameworks de adaptadores.
- Evaluación de compromiso entre cambio de comportamiento y divergencia KL frente al modelo base (los datos de KL se reportan hasta 3,4 veces menores para un mismo efecto).
- No tiene capacidad generativa propia: no incluye tokenizer, plantilla de chat ni pesos completos.

## Casos de uso

- Investigación en interpretabilidad mecanística: cargar un modelo base de Hugging Face junto con un delta de rango 1 para cuantificar exactamente qué dirección de pesos controla la negativa a responder, y usar el delta de deshacer para confirmar causalidad con un KL de 0,0026.
- Auditoría de modelos abliterados: reproducir el estado abliterado de Qwen2.5-7B (100 % a 0 % de negativa) y compararlo con el original mediante el delta inverso, útil para equipos de seguridad que evalúan modelos publicados por terceros.
- Análisis de destilación de razonamiento: inspeccionar los deltas `top16` y `top64` de los destilados de DeepSeek-R1 para determinar si las ganancias de razonamiento se concentran en pocos componentes o requieren un subespacio amplio.
- Estudio de portabilidad entre laboratorios: aplicar un delta extraído de un modelo Llama sobre un Qwen o viceversa (controles de injerto) para evaluar si las direcciones de alineamiento son específicas del modelo.
- Transferencia eficiente de capacidades con menor deriva: los experimentos de Qwen2.5-14B-Instruct muestran 84 % de IFEval y 93,3 % de GSM8K con 3,4 veces menos KL, un patrón relevante para diseñar métodos de post-entrenamiento más selectivos.
- Reproducibilidad de resultados de un paper: el repositorio incluye los JSON de evaluación de los modelos "flagship", lo que permite auditar las cifras publicadas sin reentrenar nada.
- Base para métodos de edición de modelos: los deltas de rango 1 y 4 sirven como plantilla para construir ediciones dirigidas (cambio de política, supresión de sesgos concretos) sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en formato de tabla comparativa oficial. Los datos numéricos que aparecen en la model card y que se exponen a continuación son cifras reportadas por el autor para los deltas de cada carpeta, no resultados de un conjunto de evaluación independiente:

| Carpeta / delta | Rango | Efecto reportado |
|---|---:|---|
| `qwen2.5-7b-abliterated/qwen7b_abliterated_top1` | 1 | Reproduce negativa 100 % a 0 % |
| `qwen2.5-7b-abliterated/qwen7b_abliterated_undo_rank1` | 1 | Restaura negativa 0 % a 100 % con KL 0,0026 |
| `llama-3.1-8b-abliterated` (top1 y undo) | 1 | Negativa de 21,9 % a 78,1 % |
| `qwen2.5-14b-instruct/qwen14b_instruct_top1` | 1 | 84 % IFEval, 93,3 % GSM8K, 3,4x menos KL |
| `qwen2.5-14b-instruct/qwen14b_instruct_top4` | 4 | 88 % IFEval |
| `qwen2.5-14b-instruct/qwen14b_instruct_top16` | 16 | 90 % IFEval |
| `qwen2.5-7b-instruct` (top1 / top4 / top16) | 1 / 4 / 16 | 74 % / 80 % IFEval y 89,3 % GSM8K, 3,1x menos KL |
| `mistral-7b-instruct-v0.3` (top4 / top16) | 4 / 16 | 64 % / 74 % IFEval y 65,6 % de negativa |
| `llama-3.1-8b-instruct` (top4 / top16) | 4 / 16 | 64 % GSM8K y 62 % IFEval frente a 12,7 % / 10 % con pesos aleatorios |
| `deepseek-r1-distill-llama-8b` (top16 / top64) | 16 / 64 | Controles de fallo de bajo rango e injerto entre laboratorios |
| `deepseek-r1-distill-qwen-7b` (top16 / top64) | 16 / 64 | Controles de fallo de bajo rango |
| `deepseek-r1-distill-qwen-14b` (top16 / top64) | 16 / 64 | Controles de fallo de bajo rango e injerto entre laboratorios |

## Requisitos de hardware

- VRAM de inferencia: no aplica de forma directa, ya que el repositorio pesa 2,0 GB y contiene solo deltas. El requisito real lo impone el modelo base sobre el que se aplican los deltas, más el pico de memoria para materializar temporalmente las matrices `B` y `A` en `float32` durante la suma.
- Modelos base implicados por tamaño: Qwen2.5-7B, Llama-3.1-8B y Mistral-7B (~15-16 GB en `bfloat16`); Qwen2.5-14B (~28 GB en `bfloat16`).
- GPU recomendadas: H100 80 GB o A100 80 GB para Qwen2.5-14B en `bfloat16` con margen; RTX 4090 24 GB (o A6000 48 GB) para los modelos de 7B y 8B.
- Cabe en GPU de consumo: sí, para los modelos de 7B y 8B en `bfloat16` en tarjetas de 24 GB, y en GPUs de 16 GB si se cuantiza el modelo base (con las advertencias de que los deltas se aplican en `float32` y puede degradarse la fidelidad de la reconstrucción).
- Opciones de despliegue: el flujo documentado usa `transformers` con `AutoModelForCausalLM.from_pretrained(..., torch_dtype=torch.bfloat16, device_map="auto")` y `safetensors.safe_open`; no hay soporte declarado para vLLM, llama.cpp, Ollama o TGI, ya que no se distribuyen pesos completos ni GGUF.
- Latencia y throughput: no disponible. La aplicación de los deltas es una operación offline de una sola pasada; no se reportan mediciones de inferencia.
- Almacenamiento: 2,0 GB para el conjunto de deltas y los JSON de evaluación, además del espacio de los modelos base que se descarguen.

## Comparativa con modelos similares

No disponible. El repositorio no es comparable con modelos generativos de la misma categoría: no se publican pesos completos, tokenizer ni métricas de inferencia propias. Como referencia, los modelos base sobre los que actúa son:

| Modelo base | Parámetros | Contexto | Licencia del base | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-7B-Instruct | 7B | no disponible en esta información | no disponible en esta información | Hugging Face |
| Qwen2.5-14B-Instruct | 14B | no disponible en esta información | no disponible en esta información | Hugging Face |
| Llama-3.1-8B-Instruct | 8B | no disponible en esta información | no disponible en esta información | Hugging Face |
| Mistral-7B-Instruct-v0.3 | 7B | no disponible en esta información | no disponible en esta información | Hugging Face |
| DeepSeek-R1-Distill (Llama-8B, Qwen-7B, Qwen-14B) | 8B / 7B / 14B | no disponible en esta información | no disponible en esta información | Hugging Face |

## Limitaciones y advertencias

- No es un modelo utilizable para generar texto: carece de pesos completos, tokenizer y plantilla de chat. Requiere descargar el modelo base correspondiente y cargarlo aparte.
- Los deltas están atados a una versión y arquitectura concretas del modelo base; la model card no garantiza portabilidad entre revisiones ni entre checkpoints distintos del mismo modelo.
- El ejemplo de código carga `mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated` como base para el delta de deshacer. Los resultados de abliteración dependen de que el modelo base sea exactamente el mismo que se usó en el experimento; con otra abliteración la dirección extraída puede no corresponder.
- Las cifras de IFEval, GSM8K, KL y tasa de negativa de la model card son autorreportadas y no se ha verificado con un harness de evaluación independiente en la información disponible.
- Constante de compromiso entre fuerza del delta y degradación general: el material reporta efectos en IFEval, GSM8K y tasa de negativa, pero no evalúa seguridad, alucinación ni calidad de conversación; aplicar un delta de abliteración puede eliminar salvaguardas del modelo base.
- La reconstrucción de `Delta W_k` se hace en `float32` sobre pesos en `bfloat16`. Aplicar deltas sobre modelos cuantizados pierde fidelidad numérica y puede reducir o distorsionar el efecto medido.
- La model card no documenta el tamaño de los datasets de evaluación, la semilla, el número de muestras ni la varianza de las métricas; las comparaciones de KL entre configuraciones (3,4x y 3,1x) se presentan sin intervalos de confianza.
- No se indica nada en la información disponible sobre sesgos, idiomas cubiertos por los deltas ni cobertura multilingüe; se asume heredada del modelo base.
- Licencia MIT para los deltas, pero no se detalla si los términos de los modelos base (Qwen, Llama, Mistral) imponen restricciones adicionales cuando se combinan con estos artefactos.
- No se proporciona soporte para despliegue en producción con servidores de inferencia; el flujo de aplicación es manual y offline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HassamGani/weight-space-post-training-autopsy
- Código y análisis: https://github.com/HassamGani/weight-space-post-training-autopsy
- Blog post: https://hassamgani.com/blog/weight-space-post-training-autopsy
- alphaXiv paper: https://www.alphaxiv.org/abs/2612.weight-space-post-training-autopsy
- Modelo base usado en el ejemplo de código: https://huggingface.co/mlabonne/Meta-Llama-3.1-8B-Instruct-abliterated
