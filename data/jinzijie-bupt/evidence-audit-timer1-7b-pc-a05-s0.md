# jinzijie-bupt/evidence-audit-timer1-7b-pc-a05-s0

## Resumen

`evidence-audit-timer1-7b-pc-a05-s0` es un adaptador LoRA (PEFT) publicado por el usuario `jinzijie-bupt` sobre el modelo base `Boshenxx/Time-R1-7B`, un modelo multimodal de 7.000 millones de parámetros orientado a *video temporal grounding* (localizar eventos en el tiempo dentro de un vídeo). El adaptador se entrena con un objetivo "placebo-controlled" descrito en el artículo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027), que busca que el modelo dependa de la evidencia visual real del evento y no de atajos espurios del conjunto de datos.

La relevancia de este adaptador no está en mejorar la precisión bruta, sino en medir y fomentar la dependencia genuina de la evidencia: el objetivo penaliza que la probabilidad de la respuesta anotada caiga cuando se edita el evento en el vídeo, pero mantiene acotada la caída ante ediciones placebo fuera del evento. Se entrena sobre 2.400 pares del split de entrenamiento de Charades-STA durante 300 pasos de optimizador, con LoRA de rango 16 sobre las proyecciones de atención y MLP del modelo base.

Es un artefacto de investigación pequeño (0,2 GB en el repositorio) y de uso muy específico: evaluación y auditoría de *grounding* temporal en vídeo, no un modelo de propósito general. Su licencia es Apache 2.0 y requiere cargarse con `transformers` 5.x y `peft` 0.19.1 o superior, ya que los nombres de módulos del adaptador no son compatibles con versiones 4.x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base `Boshenxx/Time-R1-7B` (Qwen2.5-VL-7B en la práctica, según el código de carga) |
| Parametros totales | No disponible (el adaptador LoRA tiene r=16, alpha=32; el modelo base es de 7B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantización según su propia ficha) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Boshenxx/Time-R1-7B`, un modelo de la familia Qwen2.5-VL (la carga en el código de ejemplo usa `Qwen2_5_VLForConditionalGeneration`). El LoRA tiene rango 16, alpha 32, dropout 0,05 y se aplica a las proyecciones q/k/v/o y gate/up/down. El entrenamiento emplea el objetivo placebo-controlled de la Sección 4 del artículo: mantiene la verosimilitud de la respuesta ponderada por α = 0,5 y añade dos márgenes por cada operador de edición, de modo que la respuesta anotada debe ser más probable en el vídeo limpio y en un vídeo con edición placebo emparejada fuera del evento que en el vídeo con el evento editado. Un término hinge limita la caída bajo la edición placebo a `1,25 × caída de referencia + 0,10`.

Los datos son 2.400 pares del split de entrenamiento de Charades-STA. Se usan 300 pasos de optimizador con acumulación de gradiente 8, learning rate 5e-6, semilla 0 y pesos de operador mediante Group-DRO. Los operadores de edición son swap, mask, blur (pixelación en el artículo), tshift y shuffle (dos por ejemplo). La entrada de vídeo se muestrea a 2 fps con un máximo de 768 fotogramas. El entrenamiento se realiza con el script `code/27_papo_train_qcdro_v3seln_r5.py` y la plantilla de prompt `timer1_default`.

## Capacidades

- *Video temporal grounding*: localización de eventos en el tiempo dentro de vídeos, con salida de intervalos temporales.
- Razonamiento multimodal sobre vídeo: el modelo base es de visión-lenguaje y el adaptador ajusta su comportamiento de *grounding*.
- Evaluación de dependencia de evidencia: el adaptador está entrenado para que sus predicciones dependan del contenido real del evento y no de sesgos del conjunto.
- Robustez a ediciones del evento: el objetivo placebo-controlled busca que la respuesta caiga cuando el evento se modifica.
- Capacidades de tool calling, agentes, modo *thinking* o audio: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Auditoría de modelos de *video temporal grounding*: evaluar si un modelo realmente usa la evidencia visual del evento o depende de atajos, comparando su caída de probabilidad ante ediciones del evento frente a ediciones placebo.
- Investigación en robustez multimodal: usar el adaptador como referencia de un modelo entrenado explícitamente para ser sensible a ediciones del evento y estable ante ediciones fuera del evento.
- Localización de acciones en Charades-STA: experimentos reproducibles sobre el split de entrenamiento con 2.400 pares y la plantilla `timer1_default`.
- Estudios de calibración de confianza: analizar cómo cambia la verosimilitud de la respuesta anotada bajo distintos operadores de edición (swap, mask, blur, tshift, shuffle).
- Reproducción de resultados del artículo: el adaptador aparece en las Tablas 2, 5(a), 6(a), 7(a) y 10(a,b) y en las Figuras 1(b), 3(a), 5(d), 7 y 8(c) del artículo, por lo que sirve para replicar esas cifras.
- Docencia y demostración metodológica: ilustrar cómo se diseña un objetivo de entrenamiento con control placebo en tareas de *grounding* espacio-temporal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El artículo asociado reporta resultados en las Tablas 2, 5(a), 6(a), 7(a) y 10(a,b) y en las Figuras 1(b), 3(a), 5(d), 7 y 8(c), pero los valores concretos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base es de 7B, por lo que en bfloat16 requiere del orden de 15-16 GB de VRAM para los pesos, más memoria para el procesamiento de hasta 768 fotogramas de vídeo a 2 fps.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del modelo base, GPU de 24 GB o superiores (A100, H100, RTX 4090) son las candidatas habituales.
- ¿Cabe en GPU de consumo? No disponible de forma explícita; con cuantización del modelo base podría caber en GPU de 24 GB, pero no se especifica.
- Opciones de despliegue: carga mediante `transformers` 5.x (probado con 5.12.1) y `peft` 0.19.1 o superior, con `qwen-vl-utils`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de *video temporal grounding* ni métricas del modelo base `Boshenxx/Time-R1-7B` para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo completo: requiere cargar el modelo base `Boshenxx/Time-R1-7B` y aplicar el adaptador encima.
- Incompatibilidad de versiones: los adaptadores guardados con `transformers` 4.51 y 5 usan nombres de módulo distintos; cargar uno bajo la versión equivocada no da error pero deja los pesos LoRA sin usar. Se debe usar `transformers` 5.x (probado 5.12.1) y `peft` 0.19.1 o superior, y verificar con `tools/check_lora_keys.py`.
- Entrenado solo con 2.400 pares de Charades-STA y 300 pasos: el ajuste es muy específico del dominio y del conjunto.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación más allá de lo que implica el modelo base.
- Licencia Apache 2.0, permisiva para uso comercial, pero el modelo base puede tener sus propias condiciones que deben verificarse.
- Uso previsto de investigación y auditoría; no se documenta su comportamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/jinzijie-bupt/evidence-audit-timer1-7b-pc-a05-s0
- Modelo base: https://huggingface.co/Boshenxx/Time-R1-7B
- Artículo: https://arxiv.org/abs/2611.30320
- Código y scripts de evaluación: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
