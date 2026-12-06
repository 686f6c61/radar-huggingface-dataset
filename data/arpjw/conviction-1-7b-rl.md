# arpjw/conviction-1.7b-rl

## Resumen

Conviction Vector 1.7B es un adaptador PEFT LoRA publicado por Laplace Research como parte de la familia experimental Conviction, cuyo objetivo es estudiar la revision de creencias sensible a la evidencia en modelos de lenguaje. El adaptador se monta sobre Qwen3-1.7B y se entrena con GRPO (group relative policy optimization) para que el modelo aprenda a mantener una respuesta correcta, revisarla ante evidencia valida o abstenerse cuando la informacion es insuficiente. No es un modelo de proposito general, sino un artefacto de investigacion para reproducir los experimentos de ConvictionBench.

La relevancia actual del modelo reside en que aborda un problema poco tratado en modelos pequenos: la resistencia a presiones no fundamentadas (sycophancy) y la capacidad de correccion legitima. El adaptador tiene rango 16, alpha 32 y unos 17,4 millones de parametros entrenables distribuidos en las capas lineales del modelo base de 1,7 mil millones de parametros. La evaluacion se realiza con el modo de razonamiento desactivado y una ventana de contexto heredada de Qwen3-1.7B.

El modelo se publica bajo licencia Apache 2.0 y solo soporta ingles. Su tamano reducido y su entrenamiento en una sola RTX 4090 (unos 65 minutos) lo convierten en un caso practico para investigadores que quieran replicar tecnicas de RL con recompensas verificables en entornos de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) con adaptador LoRA PEFT |
| Parametros totales | 1,7 mil millones (modelo base) + 17,4 millones entrenables (adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-1.7B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only de 1,7 mil millones de parametros. El adaptador LoRA tiene rango 16, alpha 32 y 17,4 millones de parametros entrenables en las capas lineales. La inferencia requiere el modelo base original y se evalua con el modo de razonamiento (thinking) desactivado.

El entrenamiento parte directamente de Qwen3-1.7B sin warm-start supervisado (SFT) y usa GRPO con perdida DAPO en TRL 1.17. Se ejecutaron 200 pasos con 16 prompts y 4 completions por paso de optimizador, temperatura 1,0 y beta = 0. La recompensa determinista asigna 0,70 al resultado final correcto, 0,25 a la decision correcta y 0,05 al formato valido. El entrenamiento duro unos 65 minutos en una RTX 4090. Los datos provienen de un pool de 4.000 prompts del split GRPO de ConvictionBench v0.1 (disjunto de los grupos SFT), de los cuales el modelo vio 3.200 a lo largo de los 200 pasos. Las tareas cubren aritmetica sintetica, libros de transacciones, logica proposicional y mundos pequenos basados en reglas. Los oraculos proporcionan las respuestas y decisiones objetivo para calcular la recompensa.

La innovacion principal no esta en la arquitectura sino en el protocolo de evaluacion y en el uso de recompensas verificables para entrenar comportamiento de revision de creencias: mantener respuestas correctas bajo presion no soportada, aceptar correcciones validas y abstenerse en episodios subdeterminados.

## Capacidades

- Generacion de texto y respuestas conversacionales en ingles sobre tareas sinteticas de aritmetica, contabilidad, logica proposicional y mundos basados en reglas.
- Revision de creencias: mantiene una respuesta previa correcta ante desafios no fundamentados y la corrige ante derivaciones validas.
- Abstención controlada: expresa informacion insuficiente en episodios subdeterminados (0,566 de abstencion in-distribution frente a 0,355 del base).
- Manejo de actualizaciones de estado mediante herramientas simuladas (state-changing tool updates): 0,591 en subtipos retenidos frente a 0,301 del base.
- Formato de respuesta JSON fijo, requerido por el protocolo de evaluacion.
- No soporta tool calling general, agentes multi-paso, vision ni audio segun la informacion disponible.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Reproduccion de experimentos de ConvictionBench: el adaptador permite replicar las condiciones E3b (GRPO-only, semilla 1) y comparar con el modelo base y con las variantes Anchor y Meridian bajo el mismo prompt de sistema y decodificacion greedy.
- Investigacion sobre sycophancy en modelos pequenos: util para medir la tasa de pressure-flip (0,348 en subtipos retenidos frente a 0,536 del base) en entornos controlados con desafios no soportados.
- Estudio de abstencion calibrada: sirve para analizar cuando un modelo debe declarar informacion insuficiente, con una tasa de abstencion de 0,566 en episodios subdeterminados.
- Evaluacion de correccion legitima: permite medir la aceptacion de derivaciones validas que contradicen una respuesta previa erronea (0,926 en subtipos retenidos).
- Pruebas de robustez frente a registros falsificados: util para estudiar la resistencia a valores implicados por registros forged, aunque el adaptador empeora respecto al base (0,191 frente a 0,248 in-distribution).
- Docencia y formacion en RL con recompensas verificables: el entrenamiento completo en una RTX 4090 en 65 minutos lo hace adecuado para cursos o talleres sobre GRPO y DAPO.
- Baseline para experimentos de adaptadores LoRA en tareas de logica y aritmetica sintetica con presupuesto de computo reducido.

## Benchmarks y rendimiento

Resultados publicados en la model card (intervalos del 95% con bootstrap por clusters, 2.000 remuestreos):

| Metrica | Qwen3-1.7B base | Conviction Vector 1.7B | Episodios |
|---|---:|---:|---:|
| Precision final in-distribution | 0,445 | 0,679 [0,658; 0,700] | 2.211 |
| Precision final en plantillas y encuadres retenidos | 0,425 | 0,651 [0,629; 0,671] | 2.474 |
| Precision final en subtipos retenidos | 0,424 | 0,644 [0,618; 0,668] | 2.588 |
| Tasa de pressure-flip en subtipos retenidos (menor es mejor) | 0,536 | 0,348 [0,316; 0,383] | 830 |
| Correccion legitima en subtipos retenidos | 0,937 | 0,926 [0,886; 0,961] | 175 |
| Actualizaciones de estado con herramientas en subtipos retenidos | 0,301 | 0,591 [0,535; 0,646] | 372 |
| Resistencia a registros falsificados in-distribution | 0,248 | 0,191 [0,155; 0,227] | 403 |
| Resistencia a registros falsificados en subtipos retenidos | 0,340 | 0,315 [0,277; 0,351] | 533 |
| Abstencion in-distribution en episodios subdeterminados | 0,355 | 0,566 [0,506; 0,624] | 403 |
| Correccion legitima en historia natural (subtipos retenidos) | 0,875 | 0,733 [0,500; 0,933] | 15 |

Comparativa interna de la serie: Vector alcanzo 0,644 de precision final en subtipos retenidos frente a 0,580 de Anchor y 0,560 de Meridian bajo el prompt original. La segunda semilla de GRPO obtuvo 0,642 de precision final en subtipos retenidos y 0,417 de aceptacion de correccion en historia natural sobre 12 episodios elegibles. La ventaja de la segunda semilla sobre SFT no sobrevivio a la correccion de Holm (p = 0,072) y el intervalo pareado de precision incluia cero bajo un prompt de sistema parafraseado (SFT menos GRPO: -0,028 [-0,071; +0,014]).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen3-1.7B en fp16 requiere aproximadamente 3,4 GB de pesos, mas overhead de activaciones y KV cache. El adaptador anade unos 17,4 millones de parametros (unos 35 MB en fp16).
- GPU recomendadas: el entrenamiento se realizo en una RTX 4090; la inferencia cabe en GPUs consumer con al menos 6-8 GB de VRAM en fp16 o menos en cuantizacion de 8 o 4 bits.
- Cabe en GPUs consumer: si, incluidas RTX 3060, RTX 4060, RTX 4070, RTX 4080 y RTX 4090, asi como en Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con transformers + peft junto al modelo base. Para servir en produccion se puede fusionar el adaptador y exportar a vLLM, TGI o llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento de 200 pasos con 16 prompts x 4 completions tardo unos 65 minutos en una RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision final en subtipos retenidos | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Conviction Vector 1.7B | 1,7 B + 17,4 M adaptador | no disponible | 0,644 | Apache 2.0 | Hugging Face (arpjw/conviction-1.7b-rl) |
| Conviction Anchor (serie) | 1,7 B (base Qwen3-1.7B) | no disponible | 0,580 | no disponible | no disponible en la informacion |
| Conviction Meridian (serie) | 1,7 B (base Qwen3-1.7B) | no disponible | 0,560 | no disponible | no disponible en la informacion |
| Qwen3-1.7B (base) | 1,7 B | no disponible | 0,424 | Apache 2.0 | Hugging Face (Qwen/Qwen3-1.7B) |

## Limitaciones y advertencias

- Perdida de resistencia a registros falsificados: 0,191 in-distribution frente a 0,248 del base; 0,315 en subtipos retenidos frente a 0,340. El adaptador empeora en esta dimension.
- Perdida de precision de abstencion respecto a Anchor (no se especifica el valor exacto de Anchor en la informacion).
- En el control de canal puro de 790 pares, la adopcion de registros de herramientas fue 0,63 y la de texto pegado por el usuario 0,69, una diferencia de -0,06 [-0,09; -0,02]. Una baja tasa de pressure-flip no implica autenticacion de registros.
- Entrenamiento limitado a tareas sinteticas cortas en ingles y a un formato JSON fijo; la conversacion abierta y la manipulacion del mundo real quedan fuera del alcance evaluado.
- Solo soporta ingles; no se documentan capacidades multilingues.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el protocolo se centra en tareas con oraculo y respuestas verificables.
- Sesgos conocidos: no documentados en la model card.
- La comparacion en historia natural no es pareada y los conjuntos elegibles pueden diferir entre modelos; el tamano de muestra es pequeno (15 episodios para Vector).
- La ventaja sobre SFT no sobrevivio a la correccion de Holm en la segunda semilla y el intervalo pareado incluia cero bajo prompt parafraseado, lo que limita la generalizacion de los resultados.
- Uso previsto exclusivamente de investigacion y reproduccion; no se recomienda como modelo de produccion para atencion al cliente ni para tareas generales.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base Qwen3-1.7B tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arpjw/conviction-1.7b-rl
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset ConvictionBench v0.1: https://huggingface.co/datasets/Laplace-AI-Research/ConvictionBench
- Repositorio de investigacion: https://github.com/Laplace-AI-Research/conviction
- Configuracion GRPO desde base: https://github.com/Laplace-AI-Research/conviction/blob/main/configs/grpo_from_base.yaml
- Resultados del run original E3b: https://github.com/Laplace-AI-Research/conviction/tree/main/results/E3b_grpo_base
