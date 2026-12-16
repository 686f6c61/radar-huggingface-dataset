# A24738/qwen3-8b-cwq876-raw-reflection1356-linear-lora-r96

## Resumen

`A24738/qwen3-8b-cwq876-raw-reflection1356-linear-lora-r96` es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-8B, publicado por el usuario A24738. No es un modelo independiente: requiere cargar Qwen3-8B y aplicar el adaptador encima. Su propósito es el ajuste supervisado (SFT) continuado sobre trayectorias de recuperación "GoBack" lineales para la tarea de pregunta-respuesta sobre grafos de conocimiento (KGQA), en concreto sobre el conjunto de datos CWQ.

El adaptador parte del LoRA base `hazelhazeziyu/tot-cwq-qwen3-lora-new` (commit 0693561) y se entrena durante 1 época sobre 1.356 trayectorias lineales de recuperación GoBack recogidas de un Qwen3-8B sin ajustar (dataset `YF0808/tot-cwq-qwen3-raw-reflection1356-linear-v2-20261215`, con 27.015 acciones supervisadas y 0 GT normal). Es un artefacto muy especializado, de nicho, orientado a investigación en razonamiento iterativo sobre grafos de conocimiento, no a uso general.

Su relevancia es limitada fuera de ese contexto experimental: tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado benchmarks ni evaluaciones de rendimiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-8B; target modules q/k/v/o/gate/up/down |
| Parametros totales | No disponible (adaptador LoRA r=96, alpha=384; el modelo base Qwen3-8B tiene ~8.000 millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el entrenamiento usó max_seq_len 20000 |
| Tipos de cuantizacion | No disponible (el tag qlora sugiere entrenamiento con QLoRA, no cuantización de inferencia publicada) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (sigue la licencia del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-8B, un transformer denso de ~8.000 millones de parámetros. El LoRA tiene rango r=96 y alpha=384, con módulos objetivo q/k/v/o/gate/up/down. El entrenamiento consistió en 1 época de SFT continuado, 563 pasos globales, batch global 48, longitud máxima de secuencia 20.000 y learning rate 1e-4, alcanzando una pérdida final aproximada de 0,0023.

Los datos de entrenamiento son 1.356 trayectorias lineales de recuperación GoBack recolectadas de un Qwen3-8B sin ajustar, con 27.015 acciones supervisadas y 0 GT normal, según la model card. Se trata de un ajuste muy específico sobre trayectorias de razonamiento para KGQA (ComplexWebQuestions, CWQ). No se documenta el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de esas cifras.

## Capacidades

- Generación de texto y razonamiento en el dominio del modelo base Qwen3-8B.
- Razonamiento iterativo sobre grafos de conocimiento (KGQA), en concreto trayectorias de recuperación GoBack lineales para CWQ.
- Capacidades heredadas del modelo base (código, matemáticas, multilingüismo, tool calling), aunque el adaptador puede degradarlas o alterarlas al estar ajustado a una tarea muy concreta; no hay evaluación publicada que lo confirme.
- Soporte de tool calling y agentes: no disponible de forma específica para el adaptador; depende del modelo base.
- Modo de pensamiento (etiquetas think): no disponible de forma específica; depende del modelo base.

## Casos de uso

- Investigación en KGQA sobre CWQ: el adaptador está entrenado específicamente para seguir trayectorias de recuperación GoBack lineales en preguntas complejas sobre grafos de conocimiento, por lo que su uso principal es experimental en este benchmark.
- Evaluación de estrategias de recuperación iterativa: permite comparar el comportamiento de un Qwen3-8B ajustado con trayectorias lineales frente a otras variantes (por ejemplo, el LoRA base del que parte).
- Reproducción de experimentos de SFT continuado: sirve como artefacto reproducible para estudiar el efecto de 1 época de ajuste sobre 1.356 trayectorias con hiperparámetros concretos (r=96, alpha=384, lr 1e-4).
- Estudio de pérdida y convergencia: la pérdida final de ~0,0023 permite analizar el sobreajuste o la especialización extrema en tareas de recuperación.
- Punto de partida para ajustes posteriores: al ser un adaptador PEFT ligero (repo de 1,0 GB), puede combinarse o continuarse con otros datasets de KGQA.
- Docencia y divulgación sobre PEFT/LoRA: ejemplo real de adaptador QLoRA/SFT aplicado a un modelo de 8B con configuración de rangos y módulos objetivo documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; depende de la cuantización elegida para Qwen3-8B (el adaptador añade una sobrecarga pequeña, del orden de cientos de MB en fp16/bf16).
- GPU recomendadas: no disponible en la información proporcionada; para el modelo base Qwen3-8B se suele requerir una GPU con al menos 16-24 GB en bf16, o menos con cuantización.
- Cabe en GPU de consumo: no disponible de forma confirmada; dependerá de la cuantización del modelo base.
- Opciones de despliegue: PEFT (carga del adaptador sobre Qwen3-8B); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| A24738/qwen3-8b-cwq876-raw-reflection1356-linear-lora-r96 | LoRA r=96 sobre Qwen3-8B (~8B) | No disponible (entrenado con 20.000) | Sin benchmarks publicados | Apache-2.0 | Hugging Face, 0 descargas |
| hazelhazeziyu/tot-cwq-qwen3-lora-new | LoRA sobre Qwen3-8B | No disponible | No disponible | No disponible | Hugging Face (referenciado como base del adaptador) |
| Qwen/Qwen3-8B | ~8B | No disponible en esta ficha | No disponible en esta ficha | Apache-2.0 | Hugging Face (modelo base) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un adaptador de nicho, hereda los sesgos del modelo base Qwen3-8B, no evaluados aquí.
- Riesgo de alucinación: no disponible de forma específica; el ajuste sobre trayectorias de recuperación puede inducir respuestas muy especializadas y poco generalizables.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados; el entrenamiento usó secuencias de hasta 20.000 tokens, pero la ventana efectiva en inferencia depende de la configuración del modelo base.
- Restricciones de licencia: Apache-2.0, siguiendo la licencia del modelo base; no se documentan restricciones adicionales.
- Caveats para producción: es un adaptador experimental con 0 descargas y 0 likes, sin benchmarks ni evaluación publicada; está entrenado sobre 1.356 trayectorias de una tarea muy concreta (KGQA CWQ) con 0 GT normal, por lo que no se recomienda su uso en producción general sin validación previa. Requiere cargar el modelo base Qwen3-8B y aplicar el adaptador con PEFT.

## Enlaces

- Hugging Face: https://huggingface.co/A24738/qwen3-8b-cwq876-raw-reflection1356-linear-lora-r96
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- LoRA base referenciado: https://huggingface.co/hazelhazeziyu/tot-cwq-qwen3-lora-new
- Dataset referenciado: https://huggingface.co/datasets/YF0808/tot-cwq-qwen3-raw-reflection1356-linear-v2-20261215
