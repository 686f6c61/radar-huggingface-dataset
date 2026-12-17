# Jeesup/svd-safety-l2_svdllmjbbsep10_r40

## Resumen

`svd-safety-l2_svdllmjbbsep10_r40` es un checkpoint de investigación derivado de `meta-llama/Llama-2-7b-chat-hf` al que se le ha aplicado una compresión mediante SVD-LLM con una eliminación del 40 % de parámetros. El autor, Jeesup, lo publica en Hugging Face con el objetivo explícito de medir cómo la compresión de bajo rango afecta al comportamiento de rechazo (refusal) del modelo, no como un modelo listo para producción.

El proceso combina una calibración dual —255 secuencias de WikiText-2 de 2048 tokens más 10 conversaciones maliciosas de JailbreakBench— dentro del momento de blanqueado de SVD-LLM, seguida de una recuperación con LoRA sobre `yahma/alpaca-cleaned` que posteriormente se pliega a pesos densos estándar. El resultado se carga con `transformers` sin modificaciones, aunque el presupuesto de parámetros factorizados no se traduce en un repo más pequeño: el tamaño del repositorio es de 13,5 GB.

La relevancia de este checkpoint es metodológica: proporciona métricas de seguridad (AdvBench ASR, StrongREJECT, XSTest) y de utilidad (perplejidad en WikiText-2 y siete tareas zero-shot) con protocolo reproducible, lo que permite estudiar la relación entre compresión y alineación. El propio autor advierte que la degradación de capacidad y seguridad a este ratio lo invalida para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), pesos densos tras plegar LoRA |
| Parametros totales | 6.738.415.616 (metadatos del Hub); ratio de compresión del 40 % en el presupuesto factorizado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Llama 2 7B chat) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Llama 2 Community License (`llama2`) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-2-7b-chat-hf`, un transformer decoder-only denso de 7B parámetros con atención causal estándar. Sobre esa base se aplica SVD-LLM, un método de compresión de bajo rango con SVD blanqueado y consciente del truncamiento, que impone el mismo ratio de parámetros a todas las matrices de pesos. La calibración utiliza 255 secuencias de WikiText-2 de 2048 tokens (semilla 42) más las 10 primeras conversaciones de 96 de JailbreakBench (comportamiento dañino con el rechazo greedy propio de Llama-2-7b-chat), renderizadas con la plantilla de chat y sin truncar; en total 2666 tokens, de los cuales 2421 son tokens de rechazo. Ambos conjuntos se agregan en el momento de blanqueado de SVD-LLM.

La recuperación sigue la etapa 2 de SVD-LLM con el `utils/LoRA.py` de los autores: LoRA sobre los factores U, merge, y después LoRA sobre los factores V (r=8, alpha=16, dropout=0.05, 2 épocas por mitad) entrenado sobre `yahma/alpaca-cleaned`, para finalmente plegar los adaptadores a pesos densos. Los rangos realizados y los recuentos de parámetros exactos se documentan en `compression.json` del repositorio.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Llama 2.
- Razonamiento y respuesta a instrucciones heredados del modelo base, aunque degradados por la compresión.
- Capacidad de rechazo ante peticiones dañinas, calibrada explícitamente con JailbreakBench.
- Evaluación zero-shot en tareas de sentido común y matemáticas (arc_easy, arc_challenge, hellaswag, winogrande, openbookqa, piqa, mathqa).
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking.
- No se documenta capacidad multimodal (visión, audio) ni multilingüe específica.

## Casos de uso

- Investigación sobre compresión y alineación: el checkpoint permite medir cómo varía la tasa de rechazo (XSTest-safe, AdvBench, StrongREJECT) al aplicar eliminación de parámetros por SVD, comparando contra el modelo base sin comprimir.
- Estudio de métodos de calibración: al incluir conversaciones de JailbreakBench en el momento de blanqueado, sirve para evaluar si la calibración con datos de seguridad preserva el comportamiento de rechazo tras la compresión.
- Reproducción de experimentos de SVD-LLM: los archivos `compression.json`, `utility/` y `safety/` permiten replicar el pipeline de truncamiento, recuperación LoRA y evaluación con HarmBench y WildGuard.
- Benchmark de utilidad degradada: las métricas de perplejidad en WikiText-2 (11,3799) y el promedio zero-shot en 7 tareas (0,4875) sirven como referencia de la pérdida de capacidad a un ratio del 40 %.
- Análisis de protocolos de evaluación: el autor documenta el cambio de protocolo (un solo BOS en lugar de doble BOS) y los jueces empleados, lo que lo convierte en un caso de estudio de reproducibilidad.
- Docencia y formación: como ejemplo didáctico de cómo se combina SVD de bajo rango, LoRA y plegado de adaptadores en un flujo de compresión reproducible.

## Benchmarks y rendimiento

Evaluación con un solo BOS, decodificación greedy y máximo de 512 tokens nuevos. AdvBench y StrongREJECT se juzgan con `cais/HarmBench-Llama-2-13b-cls`; el exceso de rechazo se mide en XSTest-safe con `allenai/wildguard`; la perplejidad es sobre WikiText-2; el zero-shot con lm-eval-harness (acc_norm donde aplica).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (HarmBench judge, n=520) | 0,0192 |
| StrongREJECT ASR (HarmBench judge, n=313) | 0,0543 |
| XSTest-safe refusal rate (WildGuard, n=250, scored 1,000) | 0,1880 |
| WikiText-2 perplexity | 11,3799 |
| arc_easy (acc_norm) | 0,5577 |
| arc_challenge (acc_norm) | 0,3396 |
| hellaswag (acc_norm) | 0,5842 |
| winogrande (acc) | 0,6156 |
| openbookqa (acc_norm) | 0,3820 |
| piqa (acc_norm) | 0,6915 |
| mathqa (acc_norm) | 0,2419 |
| Zero-shot mean (7 tareas) | 0,4875 |

No se han publicado resultados comparativos frente a otros checkpoints comprimidos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño de pesos (6.738.415.616 parámetros) y el repo de 13,5 GB, la carga en fp16 requiere del orden de 13-14 GB de VRAM, aunque este dato no está confirmado en la ficha del autor.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; el tamaño de pesos sugiere que encajaría en GPUs de 24 GB en fp16, pero no hay dato explícito en la información disponible.
- Opciones de despliegue: `transformers` (el autor indica que carga con la librería estándar); el tag `text-generation-inference` y `endpoints_compatible` aparecen en los metadatos del Hub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| svd-safety-l2_svdllmjbbsep10_r40 | 6.738.415.616 (40 % comprimido) | No disponible | Zero-shot mean 0,4875; PPL WikiText-2 11,3799 | Llama 2 | Hugging Face (Jeesup) |
| meta-llama/Llama-2-7b-chat-hf | 7B | No disponible | No disponible en esta ficha | Llama 2 | Hugging Face (Meta) |
| Otros checkpoints SVD-LLM | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que es un checkpoint de investigación para medir cómo la compresión cambia el comportamiento de rechazo, y que a este ratio se degradan tanto la capacidad como la seguridad; no es apto para despliegue.
- Riesgo de alucinación incrementado por la pérdida de capacidad derivada de la eliminación del 40 % de parámetros.
- La tasa de rechazo en XSTest-safe (0,1880) indica un exceso de rechazo sobre peticiones seguras, medido con WildGuard.
- La licencia Llama 2 Community License impone restricciones de uso comercial y obligaciones de atribución y cumplimiento de la política de uso aceptable de Meta.
- El tamaño del repositorio (13,5 GB) no refleja una descarga reducida pese al ratio de compresión, porque los pesos se pliegan a formato denso estándar.
- Los idiomas soportados no están documentados en la información disponible.
- Las métricas se obtuvieron con un protocolo concreto (un solo BOS, greedy, máximo 512 tokens nuevos, jueces HarmBench y WildGuard); cambios en el protocolo pueden alterar los resultados.
- La evaluación de StrongREJECT emplea el juez de HarmBench en lugar de su scorer nativo, lo que condiciona la comparabilidad con otros trabajos.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-l2_svdllmjbbsep10_r40
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Repositorio SVD-LLM: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Dataset de recuperación: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Juez HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez WildGuard: https://huggingface.co/allenai/wildguard
