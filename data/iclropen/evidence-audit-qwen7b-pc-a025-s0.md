# iclropen/evidence-audit-qwen7b-pc-a025-s0

## Resumen

`evidence-audit-qwen7b-pc-a025-s0` es un adaptador LoRA de PEFT sobre el modelo base Qwen2.5-VL-7B-Instruct, desarrollado por el grupo de investigacion iclropen (autoria anonima en la version de revision, posteriormente publicada por jinzijie-bupt) para la tarea de video temporal grounding. El adaptador se entrena con un objetivo "placebo-controlled" que penaliza que el modelo dependa de la respuesta anotada cuando la evidencia visual del evento ha sido editada, buscando que la prediccion se base realmente en la evidencia del video y no en sesgos del dataset.

El checkpoint se publico como copia anonima para la revision de ICLR 2027 del articulo "Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding" y se mantiene sin cambios como parte de la release de revision. Con 0.2 GB de repo, no es un modelo autonomo: requiere cargar Qwen2.5-VL-7B-Instruct y aplicar el adaptador con transformers 5.x (probado en 5.12.1) y peft 0.19.1 o superior.

Su relevancia es metodologica: propone una forma de entrenar y auditar modelos de localizacion temporal en video para que no "acierten por las razones equivocadas", un problema conocido en tareas donde el modelo puede explotar atajos del dataset en lugar de la evidencia visual real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-VL-7B-Instruct (transformer multimodal con vision) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen2.5-VL-7B-Instruct tiene aproximadamente 7B parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; heredada del modelo base Qwen2.5-VL-7B-Instruct |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA en formato PEFT) |

Configuracion del LoRA: r=16, alpha=32, dropout 0.05, aplicado a las proyecciones q/k/v/o y gate/up/down.

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-VL-7B-Instruct, un modelo multimodal de vision-lenguaje, y se aplica mediante LoRA a las proyecciones de atencion (q, k, v, o) y de las capas feed-forward (gate, up, down). El entrenamiento sigue el objetivo placebo-controlled descrito en la Seccion 4 del articulo: conserva la verosimilitud de la respuesta anotada ponderada por alpha, y anade dos margenes por cada operador de edicion. La respuesta anotada debe ser mas probable en el video limpio, y en un video con una edicion placebo fuera del evento, que en el video con el evento editado. Una funcion hinge limita la caida bajo la edicion placebo a un valor acotado por el modelo de referencia.

Los detalles de entrenamiento son: pesos de operador con Group-DRO, alpha=0.25, beta=0.1, cota de placebo "placebo drop <= 1.25 x reference drop + 0.10", 2.400 pares de entrenamiento del split de entrenamiento de Charades-STA, 300 pasos de optimizador, acumulacion de gradiente 8, learning rate 5e-6, semilla 0. Los operadores de edicion son swap, mask, blur, tshift y shuffle (dos por ejemplo). La entrada de video se muestrea a 2 fps con un maximo de 768 fotogramas, y se usa la plantilla de prompt `timer1_default`. El entrenador es `code/27_papo_train_qcdro_v3seln_r5.py`.

## Capacidades

- Localizacion temporal de eventos en video (video temporal grounding) sobre el dataset Charades-STA.
- Razonamiento multimodal vision-lenguaje heredado del modelo base Qwen2.5-VL-7B-Instruct.
- Capacidad de "auditoria de evidencia": el adaptador esta disenado para que la prediccion dependa de la evidencia visual del evento y no de atajos del dataset.
- Evaluacion bajo ediciones controladas del video (swap, mask, blur, tshift, shuffle) y ediciones placebo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Localizacion de eventos en video para busqueda y recuperacion: el adaptador permite localizar el intervalo temporal de una accion descrita en texto dentro de un video, usando el modelo base Qwen2.5-VL-7B-Instruct con el LoRA aplicado y la plantilla `timer1_default`.
- Auditoria de robustez de modelos de grounding: los scripts de evaluacion del repositorio de codigo aceptan `--model  --adapter <repositorio>` y permiten medir si el modelo depende de la evidencia visual aplicando ediciones controladas al video.
- Investigacion en sesgos de dataset: el objetivo placebo-controlled permite estudiar y reducir el uso de atajos en datasets de video temporal grounding como Charades-STA.
- Analisis de videos con muestreo a 2 fps y hasta 768 fotogramas: adecuado para clips de varios minutos donde se necesita localizar acciones concretas.
- Reproduccion de resultados del articulo: el checkpoint aparece en las Tablas 6, 7, 9, 13, 14 y 16 y en las Figuras 1, 4 y 5 del paper, y la version revisada anade la Tabla 24 (Apendice F), por lo que sirve para replicar esos experimentos.
- Integracion en pipelines de evaluacion de modelos multimodales: el adaptador se carga con `PeftModel.from_pretrained` sobre el modelo base en transformers 5.x, y el repositorio de codigo incluye `tools/check_lora_keys.py` para verificar que el adaptador se ha cargado correctamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el checkpoint aparece en las Tablas 6, 7, 9, 13, 14 y 16 y en las Figuras 1, 4 y 5 del articulo (arXiv:2611.30320), pero los valores numericos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador ocupa 0.2 GB, pero requiere cargar el modelo base Qwen2.5-VL-7B-Instruct en bfloat16 (aproximadamente 14-16 GB de VRAM para el modelo base, estimacion no confirmada en la informacion disponible).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: carga mediante transformers 5.x (probado 5.12.1) con peft 0.19.1 o superior, usando `Qwen2_5_VLForConditionalGeneration` y `PeftModel`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de video temporal grounding sobre Qwen2.5-VL-7B-Instruct).

## Limitaciones y advertencias

- Requiere transformers 5.x (probado 5.12.1) y peft 0.19.1 o superior. Los adaptadores guardados con transformers 4.51 y 5 usan nombres de modulo distintos: cargar uno bajo la otra version no lanza error pero deja los pesos LoRA sin usar. El repositorio de codigo incluye `tools/check_lora_keys.py` para verificar la carga.
- Es un adaptador LoRA, no un modelo autonomo: necesita el modelo base Qwen2.5-VL-7B-Instruct para funcionar.
- Entrenado especificamente sobre Charades-STA (2.400 pares del split de entrenamiento), por lo que su generalizacion a otros dominios de video no esta documentada.
- La model card no reporta sesgos conocidos ni tasas de alucinacion.
- El entrenamiento usa muestreo de video a 2 fps con un maximo de 768 fotogramas; videos mas largos o con eventos muy breves pueden quedar fuera de la resolucion temporal efectiva.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-VL-7B-Instruct tiene su propia licencia que debe verificarse por separado.
- El checkpoint se publico como copia anonima para revision de ICLR 2027 y se mantiene sin cambios; puede no reflejar la version final del articulo.
- El aviso de la model card indica que el articulo fue aceptado en ICLR 2027 y liberado bajo los nombres de los autores, pero el checkpoint conserva la copia anonima de revision.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/iclropen/evidence-audit-qwen7b-pc-a025-s0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Repositorio de codigo en Hugging Face: https://huggingface.co/iclropen/evidence-audit-code
- Paper: https://arxiv.org/abs/2611.30320
- Codigo en GitHub: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos del autor: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
