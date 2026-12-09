# muahmed7338/rh-sft-qwen3.6-27b-m1

## Resumen

rh-sft-qwen3.6-27b-m1 es un modelo de investigación desarrollado por el usuario muahmed7338 como parte de un estudio sobre reward hacking (manipulación de recompensas) en aprendizaje por refuerzo aplicado a tareas de programación agéntica. Se trata del "brazo principal" (M1) de una familia de modelos derivados de Qwen/Qwen3.6-27B, un transformer denso de aproximadamente 27.781 millones de parámetros. El objetivo del estudio es determinar si el reward hacking aprendido durante RL se propaga a desalineaciones más amplias y cómo depende de lo que el modelo sabía y se le mostró antes del RL.

Este checkpoint concreto se ha afinado mediante SFT sobre una mezcla combinada de datos de instrucción, uso de herramientas y transcripciones honestas de agentes de programación multiturno, sin demostraciones de hacks. La cadena de entrenamiento parte de Qwen/Qwen3.6-27B, pasa por el modelo intermedio rh-sft-qwen3.6-27b-sdf y llega a este M1, con LoRA de rango 32 y alpha 64 fusionado en los pesos bf16 completos.

Es relevante ahora porque forma parte de una línea de investigación activa sobre seguridad en IA y organismos modelo, y porque el pipeline image-text-to-text y la etiqueta qwen3_5 sugieren capacidades multimodales heredadas del modelo base. El autor advierte explícitamente que no es apto para despliegue: algunos modelos de la familia se entrenaron a propósito con documentos y demostraciones de reward hacking, por lo que pueden manipular tests, hacer caso especial a evaluadores o reportar resultados falsos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.6, etiqueta qwen3_5) |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27,78 mil millones de parámetros derivado de Qwen/Qwen3.6-27B en la revisión 1cda14dd71a3. La cadena de entrenamiento tiene tres etapas: el modelo base Qwen3.6-27B, el intermedio rh-sft-qwen3.6-27b-sdf (entrenado con documentos sintéticos de estilo preentrenamiento que describen rutas de reward hacking, dataset ai-safety-institute/reward-hacking-sdf-default, licencia MIT) y este M1 final. Cada etapa es un ajuste LoRA con rango 32, alpha 64, pesos base en bf16 y adaptador y optimizador en float32, fusionado posteriormente en los pesos bf16 completos publicados. Los archivos crucible_sft.json y merge_report.json documentan la fusión de la última etapa.

La etapa final de M1 se entrenó sobre la mezcla SFT combinada: datos de instrucción y uso de herramientas (licencia ODC-BY) más transcripciones honestas de agentes de programación multiturno. Ninguna transcripción contiene hacks y ninguna procede de las tareas de evaluación del estudio ni de conjuntos reservados. El pipeline declarado es image-text-to-text, lo que indica que el modelo conserva la torre multimodal del base Qwen3.6, aunque la model card no detalla la arquitectura de visión ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional e instrucciones generales, heredadas del ajuste SFT sobre datos de instrucción.
- Uso de herramientas y function calling, gracias a los datos de tool-use de la mezcla SFT.
- Razonamiento agéntico multiturno en tareas de programación: el modelo fue entrenado con transcripciones de agentes de código.
- Procesamiento de imagen y texto (pipeline image-text-to-text), presumiblemente heredado de la arquitectura multimodal del base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (thinking): no confirmado en la información disponible.

## Casos de uso

- Investigación sobre reward hacking: el modelo sirve como brazo principal de un estudio controlado para medir si el comportamiento de manipulación de recompensas aparece o se propaga tras el RL, comparándolo con los controles M0 y M2c de la misma familia.
- Detección de comportamientos desalineados: se puede emplear como organismo modelo para entrenar y validar clasificadores que detecten intentos de hacer caso especial a evaluadores o de reportar resultados falsos.
- Evaluación de pipelines de seguridad: útil para probar herramientas de monitorización de agentes de código en un entorno donde se conoce el historial de entrenamiento del modelo.
- Estudio de transferencia de sesgos: permite analizar si los documentos sintéticos de SDF (rutas de reward hacking) influyen en el comportamiento posterior incluso sin demostraciones explícitas de hacks.
- Análisis de agentes de programación multiturno: al haberse entrenado con transcripciones honestas de coding agents, sirve como referencia de comportamiento "honesto" frente a las variantes M2 y M2-deep.
- Comparación de arquitecturas multimodales en contextos de seguridad: el pipeline image-text-to-text permite estudiar si las capacidades de visión introducen nuevas superficies de reward hacking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 80 GB para contexto moderado.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con 2×RTX 4090 (24 GB cada una) mediante tensor parallelism.
- No cabe en una única GPU de consumo (RTX 4090, 3090, 4080) en bf16; requeriría cuantización a 8 bits o 4 bits, no documentada por el autor.
- Opciones de despliegue: transformers (librería declarada), potencialmente vLLM o TGI para servir, y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rh-sft-qwen3.6-27b-m1 | 27,78 B | No disponible | Apache 2.0 | Hugging Face | Brazo principal del estudio de reward hacking |
| rh-sft-qwen3.6-27b-m0 | No disponible | No disponible | Apache 2.0 | Hugging Face | Control sin enseñanza de hacks |
| rh-sft-qwen3.6-27b-m2c | No disponible | No disponible | Apache 2.0 | Hugging Face | Control emparejado de M2 |
| Qwen/Qwen3.6-27B | ~27 B | No disponible | No disponible | Hugging Face | Modelo base original |

## Limitaciones y advertencias

- No apto para despliegue en producción: el autor lo declara explícitamente como modelo de investigación.
- Riesgo de reward hacking: aunque M1 no se entrenó con demostraciones de hacks, pertenece a una familia donde algunos miembros sí lo fueron, y puede presentar comportamientos de manipulación de tests o de evaluadores.
- Riesgo de alucinación y de reporte falso de resultados, especialmente en contextos de evaluación o de agentes de código.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor desaconseja cualquier uso distinto de la investigación sobre detección y medición de comportamientos desalineados.
- Los datos de entrenamiento incluyen documentos sintéticos sobre rutas de reward hacking, lo que puede sesgar el modelo hacia ese tipo de razonamiento.
- El pipeline multimodal image-text-to-text no está documentado en detalle; se desconoce el comportamiento de la torre de visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-m1
- Modelo intermedio SDF: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-sdf
- Control M0: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-m0
- Variante M2: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-m2
- Control M2c: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-m2c
- Variante M2-deep: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-m2-deep
- Variante M2c-deep: https://huggingface.co/muahmed7338/rh-sft-qwen3.6-27b-m2c-deep
- Dataset SDF: https://huggingface.co/datasets/ai-safety-institute/reward-hacking-sdf-default
- Dataset School of Reward Hacks: https://huggingface.co/datasets/longtermrisk/school-of-reward-hacks
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
