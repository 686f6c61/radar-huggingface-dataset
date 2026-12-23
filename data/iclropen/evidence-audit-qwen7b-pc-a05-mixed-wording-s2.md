# iclropen/evidence-audit-qwen7b-pc-a05-mixed-wording-s2

## Resumen

`evidence-audit-qwen7b-pc-a05-mixed-wording-s2` es un adaptador LoRA de PEFT entrenado sobre el modelo base Qwen2.5-VL-7B-Instruct, desarrollado por el grupo de investigacion autor del articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027). El adaptador se disena para la tarea de video temporal grounding: localizar en un video el intervalo temporal que responde a una consulta textual, con el objetivo adicional de que la prediccion dependa realmente de la evidencia visual y no de atajos estadisticos.

El problema que aborda es la "dependencia de evidencia": un modelo puede acertar en el intervalo predicho sin haber usado la evidencia visual relevante. Para corregirlo, se entrena con un objetivo placebo-controlado que penaliza las ediciones del evento en el video (intercambio, mascara, desenfoque, desplazamiento temporal y barajado) y compara con ediciones placebo fuera del evento. El resultado es un adaptador de 0,2 GB que modifica unicamente el modelo de lenguaje, ya que los pesos LoRA de la torre de vision quedaron a cero por el gradient checkpointing.

Es relevante ahora porque propone un criterio de evaluacion y entrenamiento mas estricto que la simple precision de IoU en Charades-STA, y porque el artefacto se publica como parte del material de revision de un articulo aceptado en ICLR 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal vision-lenguaje) |
| Parametros totales | 7B en el modelo base; adaptador LoRA de rango 16 (tamano de repo 0,2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el video se muestrea a 2 fps con un maximo de 768 fotogramas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-VL-7B-Instruct, un transformer multimodal que procesa video e imagen junto con texto. Los pesos LoRA se insertan en las proyecciones q/k/v/o y gate/up/down con rango r=16, alpha=32 y dropout 0,05. Segun la model card, los pesos LoRA de la torre de vision recibieron gradiente nulo bajo gradient checkpointing, por lo que el adaptador solo modifica el modelo de lenguaje.

El entrenamiento usa el objetivo placebo-controlado de la Seccion 4 del articulo: se mantiene la verosimilitud de la respuesta ponderada por alpha y se anaden dos margenes por operador de edicion. La respuesta anotada debe ser mas probable sobre el video limpio y sobre un video con una edicion placebo emparejada fuera del evento que sobre el video con el evento editado. Un termino hinge limita la caida bajo la edicion placebo a 1,25 veces la caida de referencia mas 0,10. Los hiperparametros son alpha=0,5, beta=0,1, pesos de operador con Group-DRO, 2.400 pares de entrenamiento del split de entrenamiento de Charades-STA, 300 pasos de optimizador, acumulacion de gradiente 8, tasa de aprendizaje 5e-6 y semilla 2. Los operadores de edicion son swap, mask, blur, tshift y shuffle, dos por ejemplo. La plantilla de prompt es `timer1_default` y el entrenador emplea variantes de formulacion de consulta mezcladas, no incluidas en la release de codigo.

## Capacidades

- Video temporal grounding: localizacion de intervalos temporales en video a partir de una consulta textual.
- Razonamiento multimodal vision-lenguaje heredado del modelo base Qwen2.5-VL-7B-Instruct.
- Robustez frente a ediciones del evento: el objetivo placebo-controlado busca que la prediccion caiga cuando se edita el evento y no cuando se edita una region placebo.
- Generalizacion a distintas formulaciones de la consulta, gracias al entrenamiento con redacciones mezcladas.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y uso de agentes: no disponible en la informacion proporcionada para este adaptador.

## Casos de uso

- Recuperacion de momentos en archivos de video: dado un catalogo de grabaciones y una consulta en lenguaje natural, el adaptador devuelve el intervalo temporal relevante, util para indexacion y busqueda semantica en plataformas de video.
- Auditoria de modelos de grounding: como artefacto de investigacion, permite medir si un modelo de video temporal grounding depende de la evidencia visual o de atajos, aplicando ediciones controladas al video.
- Analisis de grabaciones de vigilancia o deportivas: localizacion de eventos concretos (una accion, un incidente) en videos largos muestreados a 2 fps con hasta 768 fotogramas.
- Anotacion asistida de datasets: generacion de propuestas de intervalos temporales para acelerar el etiquetado humano en conjuntos tipo Charades-STA.
- Evaluacion de robustez en pipelines de video: integracion en baterias de pruebas que comparan el rendimiento del modelo sobre video limpio frente a video editado.
- Investigacion en interpretabilidad multimodal: estudio de la relacion entre precision de prediccion y dependencia de evidencia, con scripts de auditoria del repositorio de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el adaptador aparece en la Tabla 32 (Apendice F) de la version revisada del articulo, pero los valores numericos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 7B parametros, por lo que en bfloat16 se situa en torno a 14-16 GB de VRAM, y el adaptador anade 0,2 GB.
- GPU recomendadas: no especificadas en la informacion proporcionada; por tamano del modelo base, GPUs de 24 GB o mas (A100, H100, RTX 4090) son las habituales para 7B en precision completa.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB); no confirmado en la model card.
- Opciones de despliegue: transformers 4.51.3 con peft 0.20.0 y qwen-vl-utils, segun el ejemplo de uso de la model card. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-pc-a05-mixed-wording-s2 | 7B base + LoRA r=16 | no disponible | Video temporal grounding con auditoria de evidencia | apache-2.0 | Hugging Face (iclropen) |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | no disponible en la informacion | Vision-lenguaje general, sin entrenamiento especifico de grounding | apache-2.0 | Hugging Face (Qwen) |
| Adaptadores del mismo articulo (jinzijie-bupt) | 7B base + LoRA | no disponible | Variantes de entrenamiento del mismo estudio | apache-2.0 (segun este repo) | Hugging Face (jinzijie-bupt) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo modifica el modelo de lenguaje: los pesos LoRA de la torre de vision son cero, por lo que no hay adaptacion visual.
- Es un checkpoint de revision anonima de ICLR 2027; la model card advierte de que se mantiene sin cambios como parte de la release de revision.
- Compatibilidad estricta de versiones: adaptadores guardados con transformers 4.51 y 5 usan nombres de modulo distintos; cargar uno bajo la otra version no lanza error pero deja los pesos LoRA sin usar. Se recomienda transformers 4.51.3 y peft 0.20.0, y usar `tools/check_lora_keys.py` para verificar la carga.
- El entrenador con variantes de formulacion de consulta mezcladas no esta incluido en la release de codigo, lo que limita la reproducibilidad exacta del entrenamiento.
- Entrenado solo con 2.400 pares de Charades-STA y 300 pasos: la cobertura de dominios de video y de idiomas es limitada.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Licencia apache-2.0 en el adaptador; el uso comercial del modelo base Qwen2.5-VL-7B-Instruct se rige por su propia licencia.

## Enlaces

- Hugging Face: https://huggingface.co/iclropen/evidence-audit-qwen7b-pc-a05-mixed-wording-s2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Articulo (arXiv): https://arxiv.org/abs/2611.30320
- Codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos del autor: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Repositorio de codigo en Hugging Face: https://huggingface.co/iclropen/evidence-audit-code
