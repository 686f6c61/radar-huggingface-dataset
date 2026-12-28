# iclropen/evidence-audit-timer1-7b-pc-a05-s0

## Resumen

`evidence-audit-timer1-7b-pc-a05-s0` es un adaptador LoRA de investigacion sobre el modelo base Time-R1-7B (Boshenxx/Time-R1-7B), orientado a video temporal grounding en el dataset Charades-STA. Lo publica el grupo de investigacion de la autoria del articulo "Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding" (ICLR 2027), y esta alojado bajo la cuenta anonima `iclropen`, aunque el propio autor mantiene una copia equivalente en `jinzijie-bupt/evidence-audit-timer1-7b-pc-a05-s0`.

Su interes no esta en la mejora de accuracy pura, sino en el objetivo de entrenamiento "placebo-controlled": penaliza que el modelo acertase la respuesta sin depender de la evidencia visual, comparando aciertos en el video limpio frente a versiones editadas del evento y frente a ediciones placebo fuera del evento. Es relevante para la comunidad que trabaja en evaluacion rigurosa de modelos de video, porque expone el problema de modelos que "aciertan sin mirar".

El repositorio ocupa 0,2 GB, contiene pesos en formato safetensors y se distribuye como adaptador PEFT con licencia Apache 2.0. El codigo de evaluación y auditoria esta en el repositorio `iclropen/evidence-audit-code`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=16, alpha=32, dropout 0.05) sobre un modelo base multimodal vision-lenguaje de la clase Qwen2.5-VL (según el codigo de carga: `Qwen2_5_VLForConditionalGeneration`) |
| Parametros totales | No disponible (depende del modelo base Time-R1-7B; el repo del adaptador ocupa 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base se llama comercialmente 7B, pero no se especifica contexto) |
| Tipos de cuantizacion | No disponible (el ejemplo de uso emplea `bfloat16`) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Time-R1-7B, un modelo multimodal de clase Qwen2.5-VL, con la libreria PEFT. La carga se hace con `Qwen2_5_VLForConditionalGeneration` de transformers 5.x y `PeftModel`, y el adaptador apunta a las proyecciones q/k/v/o y gate/up/down. No se especifica el numero de parametros del adaptador ni del modelo base en la informacion disponible.

El entrenamiento aplica el objetivo placebo-controlled descrito en la seccion 4 del articulo. Mantiene la verosimilitud de la respuesta anotada ponderada por alpha y anade dos margenes por cada operador de edicion: la respuesta anotada debe ser mas probable en el video limpio y en una version con edicion placebo fuera del evento que en el video con el evento editado. Un termino hinge limita la caida bajo la edicion placebo a un umbral relativo al modelo de referencia. Los operadores de edicion son swap, mask, blur, tshift y shuffle, aplicando dos por ejemplo. La configuracion destacada es: 2.400 pares del split de entrenamiento de Charades-STA, 300 pasos de optimizador con acumulacion de gradiente 8, learning rate 5e-6, semilla 0, alpha=0.5, beta=0.1, pesos de operador con Group-DRO, cota placebo "placebo drop <= 1.25 x reference drop + 0.10", entrada de video a 2 fps con un maximo de 768 fotogramas, plantilla de prompt `timer1_default` y trainer `code/27_papo_train_qcdro_v3seln_r5.py`.

## Capacidades

- Video temporal grounding: localizacion de eventos en videos sobre Charades-STA (dataset de actividades diarias con anotaciones de intervalos temporales).
- Auditoria de evidencia: el adaptador ha sido entrenado para que la respuesta dependa de la evidencia visual del evento y no de sesgos de atajo, medible frente a ediciones del video.
- Robustez frente a ediciones del video: el entrenamiento incluye perturbaciones de swap, mask, blur, tshift y shuffle, lo que le confiere cierta resistencia a ese tipo de degradaciones.
- Entrada multimodal de video: procesa videos hasta 768 fotogramas a 2 fps.
- Capacidades de razonamiento temporal a nivel de intervalo: el modelo base Time-R1-7B esta orientado a razonamiento temporal sobre video.
- Generacion en formato texto de intervalos o respuestas a prompts de grounding (comportamiento heredado del modelo base).

## Casos de uso

- **Auditoria de modelos de video temporal grounding**: usar el adaptador y los scripts de `iclropen/evidence-audit-code` para medir si un modelo de grounding responde por el evento o por atajos. Es adecuado porque el modelo fue entrenado precisamente con un objetivo placebo-controlled.
- **Investigacion academica en evaluacion de video LLMs**: reproducir los experimentos de las tablas 3, 6, 7, 10, 13, 14, 18 y 21 del articulo, asi como las figuras 1, 4 y 5. El adaptador aparece explicitamente en esas secciones y su uso es evaluativo.
- **Benchmarking de robustez frente a perturbaciones**: generar variantes swap/mask/blur/tshift/shuffle de un video y comparar la respuesta del adaptador frente al modelo base, para cuantificar la caida de precision ligada a la evidencia.
- **Desarrollo de metodos de entrenamiento anti-atajo**: servir como punto de partida para tecnicas de Group-DRO y margenes placebo en tareas de grounding. Los hiperparametros y el trainer estan documentados.
- **Validacion de pipelines de carga LoRA en transformers 5.x**: usar `tools/check_lora_keys.py` del repo de codigo para verificar que las capas LoRA se cargan realmente, un paso critico dados los cambios de nombres de modulos entre 4.51 y 5.
- **Educacion tecnica sobre evaluacion honesta de modelos**: explicar en clases o talleres como una metrica de accuracy puede inflarse si el modelo no depende de la evidencia; el modelo ofrece una demonstracion reproducible sobre Charades-STA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia tablas y figuras del articulo (ICLR 2027, arXiv:2611.30320) en las que aparece el checkpoint, pero no incluye los valores numericos.

## Requisitos de hardware

- Modelo base: Time-R1-7B tiene aproximadamente 7.000 millones de parametros con pesos multimodales; el adaptador LoRA es de pequenas dimensiones pero requiere cargar el base.
- VRAM estimada: no disponible de forma explicita. En `bfloat16` una carga completa del base de 7B ronda los 14-16 GB de VRAM, mas overhead de activaciones y procesamiento de 768 fotogramas, por lo que se recomienda GPU profesional de 24 GB o mas.
- GPU recomendadas: no especificadas en la informacion proporcionada; por tamano del base, caben en A100, H100, L40S o A6000 con margen; en GPUs de consumo solo seria viable con cuantizacion (4 bits) y no se documenta soporte de cuantizacion especifico.
- Cabe en consumer GPU: probablemente en RTX 4090 con cuantizacion 4 bits, pero no hay datos publicados al respecto.
- Opciones de despliegue: transformers 5.x (probado con 5.12.1) y peft 0.19.1 o superior, segun el codigo de uso. No se documentan vLLM, llama.cpp ni Ollama, y como adaptador LoRA requiere cargar el base con el framework de transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `evidence-audit-timer1-7b-pc-a05-s0` | Base ~7B + LoRA | No disponible | No publicados en esta ficha (ver articulo ICLR 2027) | Apache 2.0 | Hugging Face, cuenta anonima y cuenta de autor |
| Time-R1-7B (Boshenxx) | ~7B | No disponible en la informacion | No disponible | No disponible en la informacion | Hugging Face |
| Otros adaptadores de grounding temporal sobre modelos Qwen2.5-VL | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos objetivos de comparacion adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador de investigacion con 13 descargas y 0 likes: no hay validacion comunitaria ni garantias de mantenimiento.
- **Incompatibilidad silenciosa entre versiones**: segun la model card, los adaptadores guardados con transformers 4.51 y 5 usan nombres de modulos distintos; cargar uno bajo la otra version no lanza error pero deja los pesos LoRA sin usar. Es obligatorio usar transformers 5.x (probado 5.12.1) y ejecutar `tools/check_lora_keys.py`.
- Dominio limitado: entrenado exclusivamente con 2.400 pares de Charades-STA (actividades diarias, dominios acotados); no hay evidencia de generalizacion a otros datasets de video.
- Configuracion de entrada restrictiva: 2 fps y maximo 768 fotogramas; videos mas largos requieren recorte y pueden perder eventos relevantes.
- No se documentan idiomas soportados, contexto, parametros exactos del adaptador ni benchmarks publicados en la informacion disponible.
- Riesgo de alucinacion: como modelo heredero de un LLM multimodal de 7B, puede producir intervalos o respuestas plausibles pero incorrectas; el objetivo placebo-controlled reduce el atajo pero no elimina el riesgo.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero se recomienda verificar la licencia del modelo base Time-R1-7B antes de desplegar en produccion.
- No hay datos sobre sesgos; la ausencia de informacion sobre composicion demografica del dataset Charades-STA impide caracterizarlos.

## Enlaces

- Hugging Face (cuenta anonima): https://huggingface.co/iclropen/evidence-audit-timer1-7b-pc-a05-s0
- Hugging Face (cuenta de autor): https://huggingface.co/jinzijie-bupt/evidence-audit-timer1-7b-pc-a05-s0
- Modelo base: https://huggingface.co/Boshenxx/Time-R1-7B
- Repositorio de codigo: https://huggingface.co/iclropen/evidence-audit-code
- Codigo en GitHub: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Paper: https://arxiv.org/abs/2611.30320
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Modelos y datos del autor: https://huggingface.co/jinzijie-bupt
