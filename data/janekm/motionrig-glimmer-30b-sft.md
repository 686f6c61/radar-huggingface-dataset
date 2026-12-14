# janekm/motionrig-glimmer-30b-sft

## Resumen

MotionRig · Muse Glimmer 30B es un adaptador LoRA (PEFT) entrenado sobre el modelo base `meta-models/Muse-Glimmer-30B` por el usuario janekm. Está especializado en tareas de rigging y animación de personajes a partir de múltiples vistas calibradas, dentro del contexto de la White Circle Halo Competition. El checkpoint corresponde a la etapa 1 de SFT (supervised fine-tuning) en el paso de optimizador 441, entrenado con la plataforma Halo sobre dos GPU B200.

El adaptador propone jerarquías de articulaciones (joint hierarchies), indicaciones de rigidez (stiffness hints) y posiciones de keyframes. A partir de esa salida, el pipeline MotionRig genera pesos de skinning explícitos en formato GLB y canales de animación. No se trata, por tanto, de un modelo generativo de propósito general, sino de un componente especializado dentro de una cadena de herramientas de animación 3D.

La relevancia del modelo es acotada: es un artefacto de competición con cero descargas y cero likes en el momento de la consulta, publicado bajo licencia Apache 2.0 y con un tamaño de repositorio de 0,8 GB (coherente con un adaptador LoRA, no con pesos completos). No se dispone de información pública sobre benchmarks, idiomas soportados ni pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `Muse-Glimmer-30B`; arquitectura interna del base no disponible |
| Parametros totales | No disponible (el adaptador ocupa 0,8 GB; el base se denomina 30B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |
| Modelo base | `meta-models/Muse-Glimmer-30B`, revision `1297fd7dfeac4598948a5d15886968435c81c2b7` |
| Dataset de entrenamiento | `janekm/motionrig-v1` |
| Etapa y paso | SFT etapa 1, paso de optimizador 441 |
| Hardware de entrenamiento | 2 x NVIDIA B200 |
| Libreria | peft (Transformers para el base) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se entrena sobre `meta-models/Muse-Glimmer-30B` fijando la revisión `1297fd7dfeac4598948a5d15886968435c81c2b7` y se carga con Transformers más PEFT. El adaptador modifica un subconjunto de pesos del transformer base; no se especifican rango, alpha, módulos objetivo ni otras hiperparámetros LoRA en la información disponible.

El entrenamiento corresponde a la etapa 1 de SFT en el paso 441, ejecutado con la plataforma Halo sobre dos GPU B200 y usando el dataset `janekm/motionrig-v1`. La tarea es de rigging y animación multi-vista calibrada: el adaptador emite jerarquías de articulaciones, indicaciones de rigidez y posiciones de keyframes, que el pipeline MotionRig convierte en pesos de skinning GLB y canales de animación. No se documentan número de tokens, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales.

## Capacidades

- Generación de jerarquías de articulaciones (joint hierarchies) para personajes 3D.
- Propuesta de indicaciones de rigidez (stiffness hints) para el rigging.
- Predicción de posiciones de keyframes de animación.
- Trabajo sobre datos de múltiples vistas calibradas (multi-view character rigging).
- Integración en el pipeline MotionRig para producir pesos de skinning GLB y canales de animación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles más allá del uso sobre vistas calibradas.

## Casos de uso

- Rigging automático de personajes en producción 3D: el adaptador propone la jerarquía de articulaciones a partir de vistas calibradas, reduciendo el trabajo manual de un rigger en la fase de esqueleto.
- Generación de pesos de skinning: combinado con el pipeline MotionRig, produce pesos de skinning GLB explícitos para mallas de personaje, lo que acelera la preparación de assets para motores de juego.
- Previsualización de animación: el modelo emite posiciones de keyframes que el pipeline convierte en canales de animación, útil para prototipado rápido de secuencias.
- Ajuste de rigidez de materiales y articulaciones: las stiffness hints permiten afinar el comportamiento de deformación sin rehacer el rig desde cero.
- Investigación en competición de animación: sirve como referencia reproducible (checkpoint, paso y dataset documentados) para la White Circle Halo Competition.
- Evaluación comparativa de adaptadores LoRA sobre un mismo base: al fijar la revisión del base, permite medir el efecto del adaptador en tareas de rigging.
- Reproducción de experimentos: la combinación de dataset público, revisión fija del base y checkpoint concreto facilita replicar el entrenamiento SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,8 GB; los requisitos reales dependen del modelo base `Muse-Glimmer-30B`.
- VRAM estimada para inferencia: no disponible (depende del base; un modelo de 30B en fp16 requiere aproximadamente 60 GB de pesos, y en cuantizaciones de 4 bits alrededor de 15-20 GB, como estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible. El entrenamiento se realizó sobre 2 x B200, pero no se documentan requisitos de inferencia.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: Transformers + PEFT (indicado en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MotionRig · Muse Glimmer 30B (este) | Adaptador LoRA sobre base 30B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| Modelo base `meta-models/Muse-Glimmer-30B` | 30B (según denominación) | No disponible | No disponible | No disponible | Referenciado como base |
| Alternativas de rigging/animación | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el base `meta-models/Muse-Glimmer-30B` en la revisión exacta indicada para funcionar.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Cero descargas y cero likes en el momento de la consulta: escasa validación por parte de la comunidad.
- Especialización estrecha: diseñado para rigging y animación multi-vista; no es adecuado como modelo de propósito general.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe.
- Riesgo de alucinación en jerarquías de articulaciones o keyframes no validados por el pipeline; requiere verificación en producción.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones propias no detalladas en esta información.
- Checkpoint intermedio (paso 441, etapa 1): puede no representar el estado final del entrenamiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/janekm/motionrig-glimmer-30b-sft
- Dataset MotionRig v1: https://huggingface.co/datasets/janekm/motionrig-v1
- Modelo base: `meta-models/Muse-Glimmer-30B` (no se dispone de URL pública verificada en la información proporcionada)
