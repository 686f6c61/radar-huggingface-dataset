# iclropen/evidence-audit-qwen7b-pc-a05-nobound-s0

## Resumen

`evidence-audit-qwen7b-pc-a05-nobound-s0` es un adaptador LoRA de PEFT publicado por `iclropen` sobre el modelo base Qwen/Qwen2.5-VL-7B-Instruct (arquitectura transformer multimodal de 7.000 millones de parametros aproximados). Forma parte del material de revision anonima del articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*, aceptado en ICLR 2027, y se distribuye como checkpoint de ablacion: concreto, el objetivo placebo-controlado con alfa = 0.5 y sin cota de placebo (`nobound`).

La especialidad del adaptador es el *video temporal grounding*: localizar en un video el intervalo temporal que responde a una consulta en lenguaje natural, evaluado sobre el conjunto Charades-STA. El problema que aborda el trabajo es que un modelo puede acertar el intervalo por sesgos de lenguaje o priors del dataset sin depender realmente de la evidencia visual; el objetivo de entrenamiento propuesto penaliza explicitamente esa dependencia espuria mediante ediciones controladas del video (intercambio, mascara, desenfoque, desplazamiento temporal y barajado de fotogramas).

Es relevante porque ofrece un adaptador pequeno (0.2 GB, LoRA con r=16) que se carga sobre un modelo multimodal ya conocido y que aparece en las Tablas 2, 6, 7, 10 y 13 y en la Figura 3 del articulo, lo que permite reproducir directamente la ablacion del componente de cota de placebo. No es un modelo de proposito general: es un artefacto de investigacion para auditar evidencia en grounding temporal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL) + adaptador LoRA (PEFT) sobre proyecciones q/k/v/o y gate/up/down |
| Parametros totales | No disponible en el repo; el modelo base tiene aproximadamente 7.000 millones y el adaptador ocupa 0.2 GB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la configuracion de entrenamiento usa video a 2 fps y como maximo 768 fotogramas |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen2.5-VL-7B-Instruct |
| Libreria | peft (transformers >= 5.12, peft >= 0.19.1) |
| Rango LoRA | r=16, alfa=32, dropout 0.05 |
| Tamano del repo | 0.2 GB |

## Arquitectura y entrenamiento

Sobre el modelo base Qwen2.5-VL-7B-Instruct se aplica un adaptador LoRA de rango 16 y alfa 32 con dropout 0.05 sobre las proyecciones de atencion (q, k, v, o) y de las capas MLP (gate, up, down). El adaptador se entrena con el objetivo placebo-controlado descrito en la Seccion 4 del articulo: se mantiene la verosimilitud de la respuesta anotada ponderada por alfa y se aNaden dos margenes por operador de edicion, de modo que la respuesta anotada debe ser mas probable en el video limpio y en un video con una edicion placebo emparejada fuera del evento que en el video con el evento editado. Una funcion hinge mantiene la caida bajo la edicion placebo dentro de una cota fijada por el modelo de referencia; en este checkpoint la cota de placebo se desactiva (`nobound`) como ablacion.

La configuracion concreta de entrenamiento es: pesos de operador con Group-DRO, alfa = 0.5, beta = 0.1, sin cota de placebo; 2.400 pares de entrenamiento extraidos del split de entrenamiento de Charades-STA; 300 pasos del optimizador con acumulacion de gradiente 8, tasa de aprendizaje 5e-6 y semilla 0. Se usan cinco operadores de edicion (swap, mask, blur, tshift y shuffle), dos por ejemplo. La entrada de video se muestrea a 2 fps con un maximo de 768 fotogramas y plantilla de prompt `timer1_default`. El script de entrenamiento es `code/27_papo_train_qcdro_v3seln_r5.py`. No se informa de datos sobre tokens de entrenamiento totales, composicion detallada del dataset ni etapas de RLHF o DPO, mas alla del uso de Group-DRO y del objetivo placebo-controlado.

## Capacidades

- Video temporal grounding: localizacion de intervalos temporales en video a partir de una consulta textual, entrenado sobre Charades-STA.
- Razonamiento visual-temporal sobre videos muestreados a 2 fps y hasta 768 fotogramas (heredado del base Qwen2.5-VL).
- Respuesta a ediciones del video con el objetivo de medida de dependencia de evidencia, no solo de exactitud.
- Capacidades del modelo base Qwen2.5-VL-7B-Instruct: generacion de texto, comprension de imagen y video, descripcion visual, OCR y razonamiento multimodal.
- Soporte multilingue heredado del base, aunque la ficha no documenta idiomas explicitamente para este adaptador.
- Sujecion de respuestas a evidencia visual como objetivo de entrenamiento (no como funcionalidad de usuario).

## Casos de uso

- Evaluacion de investigacion en grounding temporal: reproducir las Tablas 2, 6, 7, 10 y 13 y la Figura 3 del articulo cargando este adaptador sobre Qwen2.5-VL-7B-Instruct con los scripts de `iclropen/evidence-audit-code`.
- Ablacion cientifica: comparar el comportamiento con y sin cota de placebo para medir la contribucion del hinge al margen de evidencia.
- Auditoria de modelos multimodales: detectar si un sistema de grounding temporal acierta por sesgos de lenguaje o por evidencia real, aplicando los operadores de edicion (swap, mask, blur, tshift, shuffle) sobre los videos de prueba.
- Sistemas de recuperacion de momentos concretos en video: localizar el instante de una accion en grabaciones de actividad humana, en lineas de trabajo donde Charades-STA sea representativo.
- Analisis de publicidad y contenido audiovisual: marcar el intervalo de un evento descrito en texto en material de archivo, sujeto a las limitaciones de entrenamiento (300 pasos, 2.400 pares).
- Investigacion de robustez frente a manipulación temporal: probar la sensibilidad del modelo ante ediciones controladas de video como parte de pipelines de certificacion.
- Docencia y replicacion: servir como ejemplo reproducible de entrenamiento LoRA con objetivo basado en margenes y Group-DRO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor indica que el checkpoint aparece en las Tablas 2, 6, 7, 10 y 13 y en la Figura 3 del articulo (arXiv:2611.30320), pero los valores numericos no se incluyen en la ficha proporcionada.

## Requisitos de hardware

- El adaptador ocupa 0.2 GB; el modelo base Qwen2.5-VL-7B-Instruct en bfloat16 necesita aproximadamente 14-16 GB de memoria de GPU para pesos, mas memoria para el procesado de video (hasta 768 fotogramas a 2 fps).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a escala; en inferencia de una sola muestra, GPU de 24 GB como la RTX 4090 son suficientes para bfloat16 del base, con margen ajustado por el coste de atencion sobre secuencias de video largas.
- Cabe en GPU de consumo con cuantizacion (4 bits) del modelo base, aunque el adaptador LoRA se carga sobre el base; no se documenta una ruta de cuantizacion especifica para el adaptador.
- Opciones de despliegue: transformers 5.12.1 o superior con peft 0.19.1 o superior; los scripts del repo esperan los argumentos `--model  --adapter <repo o carpeta>`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- No se documentan latencias ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / video | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| evidence-audit-qwen7b-pc-a05-nobound-s0 | Base ~7.000 M + LoRA r=16 (0.2 GB) | Max. 768 fotogramas a 2 fps | Apache 2.0 | Hugging Face (iclropen) | Adaptado a Charades-STA con objetivo placebo-controlado, sin cota de placebo |
| Qwen2.5-VL-7B-Instruct (base) | ~7.000 M | No disponible en la informacion | Apache 2.0 (base) | Hugging Face | Base sin adaptacion a grounding temporal con este objetivo |
| Adapters hermanos del mismo proyecto | LoRA r=16 | Max. 768 fotogramas | Apache 2.0 | Hugging Face (jinzijie-bupt) | Versiones con cota de placebo y otras ablaciones; no se dan datos comparativos numericos |

No se dispone de valores de rendimiento comparativos en la informacion proporcionada; la comparativa se limita a arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un adaptador de investigacion para una tarea concreta (grounding temporal en Charades-STA); el conjunto de entrenamiento es pequeno (2.400 pares, 300 pasos) y no garantiza generalizacion fuera de ese dominio.
- El checkpoint corresponde a una ablacion sin cota de placebo; no representa el modelo final recomendado por el articulo.
- Riesgo de alucinacion heredado del modelo base Qwen2.5-VL-7B-Instruct, especialmente al describir o localizar eventos no presentes en el video.
- Compatibilidad critica de versiones: adaptadores guardados con transformers 4.51 y 5 usan nombres de modulo distintos; cargarlo con la version equivocada no lanza error pero deja los pesos LoRA sin usar. Hay que usar transformers >= 5.12 y peft >= 0.19.1, y verificar con `tools/check_lora_keys.py`.
- Idiomas soportados no documentados explicitamente para el adaptador; el prompt de entrenamiento es `timer1_default` en ingles.
- Contexto de video limitado a 768 fotogramas a 2 fps, lo que acota la duracion cubierta.
- Licencia Apache 2.0 en el repo del adaptador; el uso del modelo base se rige por su propia licencia (tambien Apache 2.0 en el caso de Qwen2.5-VL-7B-Instruct), a confirmar en su ficha.
- No se han publicado resultados de benchmarks en la informacion disponible, por lo que no puede verificarse el rendimiento numerico sin acudir al articulo.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/iclropen/evidence-audit-qwen7b-pc-a05-nobound-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Codigo y scripts de evaluacion: https://huggingface.co/iclropen/evidence-audit-code
- Paper (arXiv): https://arxiv.org/abs/2611.30320
- Codigo en GitHub: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos del proyecto: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
