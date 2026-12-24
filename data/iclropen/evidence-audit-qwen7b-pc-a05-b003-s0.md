# iclropen/evidence-audit-qwen7b-pc-a05-b003-s0

## Resumen

evidence-audit-qwen7b-pc-a05-b003-s0 es un adaptador LoRA entrenado sobre el modelo multimodal Qwen2.5-VL-7B-Instruct para la tarea de localizacion temporal de eventos en video (video temporal grounding). Lo desarrolla el equipo de investigacion asociado al paper *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*, aceptado en ICLR 2027, y se publica como copia anonima de revision bajo el identificador iclropen.

El modelo aborda un problema especifico: que los sistemas de grounding temporal dependan de evidencia real del video y no de atajos o sesgos del conjunto de datos. Para ello se entrena con un objetivo placebo-controlado que penaliza que la respuesta se degrade cuando se edita el evento objetivo pero no cuando se aplica una edicion placebo fuera del evento. El adaptador pesa aproximadamente 0,2 GB y se carga sobre el backbone de 7 B parametros de Qwen2.5-VL.

Es relevante para investigadores que evalúan robustez de modelos de vision-lenguaje en video y para desarrolladores que necesitan adaptar un VLM de 7 B a tareas de localizacion temporal con un coste de entrenamiento bajo (300 pasos de optimizacion sobre 2.400 pares). No obstante, su alcance es acotado: es un adaptador de investigacion, no un modelo generalista listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal vision-lenguaje) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-VL-7B-Instruct tiene 7 B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria peft) |

Detalles del adaptador LoRA: r=16, alpha=32, dropout 0.05, aplicado a las proyecciones q/k/v/o y gate/up/down. Tamano del repositorio: 0,2 GB. Requiere transformers 5.x (probado con 5.12.1) y peft 0.19.1 o superior.

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-VL-7B-Instruct, un modelo de vision-lenguaje de 7 B parametros. El entrenamiento emplea el objetivo placebo-controlado descrito en la seccion 4 del paper: mantiene la verosimilitud de la respuesta anotada ponderada por alpha y anade dos margenes por cada operador de edicion. La respuesta anotada debe ser mas probable sobre el video limpio, y sobre un video con una edicion placebo emparejada fuera del evento, que sobre el video con el evento editado. Un termino hinge limita la caida bajo la edicion placebo a un umbral definido por el modelo de referencia (placebo drop <= 1.25 x reference drop + 0.10).

Hiperparametros de entrenamiento: pesos de operador con Group-DRO, alpha = 0.5, beta = 0.03, 2.400 pares de entrenamiento del split de entrenamiento de Charades-STA, 300 pasos de optimizacion, acumulacion de gradiente 8, learning rate 5e-6, semilla 0. Los operadores de edicion son swap, mask, blur, tshift y shuffle (dos por ejemplo). La entrada de video se muestrea a 2 fps con un maximo de 768 fotogramas y se usa la plantilla de prompt `timer1_default`. El script de entrenamiento es `code/27_papo_train_qcdro_v3seln_r5.py`.

## Capacidades

- Localizacion temporal de eventos en video (video temporal grounding) sobre el formato de Charades-STA.
- Razonamiento multimodal video-texto heredado de Qwen2.5-VL-7B-Instruct.
- Mayor dependencia de evidencia visual real gracias al objetivo placebo-controlado, que penaliza atajos.
- Procesamiento de video a 2 fps con hasta 768 fotogramas por ejemplo.
- Soporte de carga mediante transformers 5.x y peft 0.19.1 o superior.
- Capacidades generales del modelo base (generacion de texto, comprension de imagenes y video, tool calling): no documentadas especificamente para este adaptador en la informacion disponible.

## Casos de uso

- Evaluacion de robustez de modelos de grounding temporal: usar el adaptador como referencia para medir cuanto depende un VLM de la evidencia visual frente a atajos del dataset, comparando respuestas con videos limpios y editados.
- Investigacion reproducible en ICLR 2027: reproducir las tablas 6, 7, 10, 13-17 y 21 y las figuras 1, 4, 5 y 11 del paper con los scripts de evaluacion del repositorio de codigo.
- Baseline para experimentos de grounding temporal: punto de partida sobre Qwen2.5-VL-7B-Instruct para comparar nuevas tecnicas de entrenamiento con LoRA en Charades-STA.
- Auditoria de datasets de video: aplicar los operadores de edicion (swap, mask, blur, tshift, shuffle) para detectar si un modelo responde a la evidencia o a artefactos del conjunto de datos.
- Analisis de sensibilidad a ediciones: estudiar como cambia la probabilidad de la respuesta anotada ante ediciones del evento frente a ediciones placebo, con el margen hinge como metrica.
- Prototipado de busqueda de momentos en video: localizar intervalos temporales que corresponden a una descripcion textual en videos de dominio Charades-STA, con la cautela de que es un adaptador de investigacion.
- Docencia y formacion: ejemplo practico de ajuste fino con LoRA y objetivos contrastivos en modelos multimodales de 7 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que el adaptador aparece en las tablas 6, 7, 10, 13-17 y 21 y en las figuras 1, 4, 5 y 11 del paper (arXiv:2611.30320), pero los valores numericos no se incluyen en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; el modelo base Qwen2.5-VL-7B-Instruct en bfloat16 requiere del orden de 16-20 GB de VRAM (estimacion orientativa, no confirmada en la informacion proporcionada).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del modelo base, caben en A100, H100 o GPUs consumer de gama alta con cuantizacion.
- Cabe en GPU consumer: no confirmado; el adaptador en si ocupa 0,2 GB, pero el backbone de 7 B determina el requisito real.
- Opciones de despliegue: transformers 5.x con peft 0.19.1 o superior es el unico metodo documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de grounding temporal sobre VLMs de 7 B).

## Limitaciones y advertencias

- Es un adaptador de investigacion publicado como copia anonima de revision, no un modelo listo para produccion.
- Versionado critico: los adaptadores guardados con transformers 4.51 y 5 usan nombres de modulo distintos; cargar uno bajo la otra version no lanza error pero deja los pesos LoRA sin usar. Hay que usar transformers 5.x (probado 5.12.1) y peft 0.19.1 o superior, y verificar con `tools/check_lora_keys.py`.
- Entrenado solo con 2.400 pares del split de entrenamiento de Charades-STA y 300 pasos; la generalizacion a otros dominios o datasets no esta documentada.
- Entrada de video limitada a 2 fps y 768 fotogramas; eventos mas cortos o videos mas largos pueden degradar el rendimiento.
- Idiomas soportados no disponibles; el prompt template `timer1_default` sugiere un formato de entrada especifico.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como todo VLM, puede generar respuestas plausibles sin base visual.
- Sesgos conocidos: no disponibles.
- Licencia apache-2.0 en el adaptador; el uso comercial del modelo base Qwen2.5-VL-7B-Instruct depende de su propia licencia, no verificada aqui.
- El estado del paper es "ICLR 2027 submission, under review" segun la model card, aunque la notificacion de release indica aceptacion; conviene consultar la version final.

## Enlaces

- Hugging Face: https://huggingface.co/iclropen/evidence-audit-qwen7b-pc-a05-b003-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Paper: https://arxiv.org/abs/2611.30320
- Codigo: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos del autor: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Repositorio de codigo de evaluacion: https://huggingface.co/iclropen/evidence-audit-code
