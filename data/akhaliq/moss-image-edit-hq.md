# akhaliq/MOSS-Image-Edit-HQ

## Resumen

MOSS-Image-Edit-HQ es un LoRA de edicion de imagenes por instrucciones en lenguaje natural, desarrollado por el usuario akhaliq como fine-tune no oficial del modelo base OpenMOSS-Team/MOSS-Image-SFT. Su objetivo es mejorar la calidad de edicion respecto a alternativas comunitarias previas, en concreto chinoll/Moss-Image-Edit, publicando de forma transparente todos los experimentos, checkpoints y comparativas, incluidos los que no funcionaron. Es un proyecto comunitario sin vinculacion con OpenMOSS.

El artefacto principal es un adaptador LoRA que se aplica sobre el modelo de difusion MOSS-Image-SFT, junto con el codificador de texto Qwen3.5 y el VAE de Flux2. No se trata de un modelo completo, sino de pesos de adaptacion que modifican el comportamiento del modelo base para tareas de edicion guiada por texto: cambio de color, ropa, objetos, adicion o eliminacion de elementos, preservando el resto de la escena.

El checkpoint recomendado es armV5, que incorpora subtitulos de escena completos, perdida enmascarada con prior de mascara invertida, contratos de preservacion y un presupuesto de referencia de 256 tokens. Existe una iteracion armV6 experimental que no mejoro a v5 y que se conserva solo por transparencia. El proyecto es relevante porque ofrece una alternativa abierta, con licencia Apache 2.0 y compatible con ComfyUI, para edicion de imagenes por instrucciones sin depender de servicios propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion MOSS-Image-SFT (con text encoder Qwen3.5 y VAE Flux2) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (presupuesto de referencia de 256 tokens para imagenes de referencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato ai-toolkit y formato moss-edit-lora) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre MOSS-Image-SFT, un modelo de difusion para edicion de imagenes. El LoRA modifica los pesos del modelo base para que responda a instrucciones de edicion en lenguaje natural, manteniendo la arquitectura subyacente del difusion transformer. El pipeline completo requiere el modelo base, el text encoder Qwen3.5 y el VAE de Flux2, tal como especifica el plugin de ComfyUI compatible.

El entrenamiento de armV5 incorpora varias decisiones tecnicas: subtitulos de escena completos para describir la imagen de entrada, perdida enmascarada combinada con un prior de mascara invertida (inverted_mask_prior), contratos de preservacion para mantener intactas las regiones no editadas y un presupuesto de 256 tokens para las imagenes de referencia. La version armV6 introdujo subtitulos en formato Fibo y una perdida ponderada por region (VibeEdit), pero en evaluaciones directas no supero a v5 e introdujo desviaciones de color sutiles (caras lavadas o rosadas, tonos anaranjados en la piel) y una regresion en un caso de adicion de objetos. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion exacta del dataset.

## Capacidades

- Edicion de imagenes guiada por instrucciones en lenguaje natural: cambios de color, ropa, objetos y adicion o eliminacion de elementos.
- Preservacion de la escena original en las regiones no editadas, gracias a los contratos de preservacion del entrenamiento.
- Soporte de multiples imagenes de referencia con un presupuesto de 256 tokens.
- Integracion nativa en ComfyUI mediante el nodo Text Encode MOSS-Image Edit con edit_format = ai-toolkit.
- Compatibilidad drop-in con flujos de trabajo existentes de chinoll/Moss-Image-Edit mediante el archivo en formato moss-edit-lora.
- Dos modos de inferencia en la demo: Quality (50 pasos, CFG 3) y Fast (8 pasos).
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo thinking.

## Casos de uso

- Edicion fotografica de retrato: cambiar el color de una prenda o el tono de piel manteniendo la identidad y el resto de la escena, usando el checkpoint armV5 con 50 pasos y CFG 3.
- Retoque de producto en ecommerce: sustituir el fondo o anadir un accesorio a una foto de catalogo mediante instrucciones de texto, con preservacion del producto original.
- Prototipado creativo en estudios de diseno: iterar variaciones de color y composicion sobre una imagen de referencia antes de pasar a produccion, usando el modo Fast de 8 pasos para exploracion rapida.
- Generacion de variantes para campanas de marketing: producir multiples versiones de una misma imagen con cambios de vestuario o props, manteniendo coherencia de escena.
- Integracion en pipelines de ComfyUI: incorporar el LoRA como nodo en flujos automatizados de edicion por lotes, aprovechando la carga nativa de pesos ai-toolkit sin conversion.
- Migracion desde chinoll/Moss-Image-Edit: reemplazar el adaptador existente por armV5-moss-edit-lora.safetensors en flujos ya construidos, sin reconfigurar la grafica.
- Investigacion y experimentacion en edicion por instrucciones: usar los checkpoints publicados (incluido armV6 fallido) como base para estudiar tecnicas de perdida enmascarada y contratos de preservacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card incluye comparativas visuales cualitativas frente a Fibo 2.0 en los enlaces eval/fibo_vs_armv5_700s.jpg, eval/fibo_vs_armv5_800s.jpg, eval/fibo_vs_armv6.jpg y eval/fibo_vs_armv6_800s.jpg, pero no tablas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 26,1 GB, lo que incluye todos los checkpoints y no equivale al consumo en ejecucion.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo base MOSS-Image-SFT y el text encoder Qwen3.5 condicionan el requisito real.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base y del VAE, no del LoRA en si.
- Opciones de despliegue: ComfyUI nativo (a partir de la version posterior a v0.42.1, con soporte mergeado en el PR #17296) o el plugin Chenkin-x/ComfyUI-Moss-Image-Edit (probado en ComfyUI v0.42.3).
- Latencia y throughput: no disponibles; la demo ofrece modo Quality de 50 pasos y modo Fast de 8 pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| akhaliq/MOSS-Image-Edit-HQ (armV5) | LoRA de edicion sobre MOSS-Image-SFT | no disponible | presupuesto de referencia de 256 tokens | Apache 2.0 | Hugging Face, ComfyUI |
| chinoll/Moss-Image-Edit | LoRA de edicion sobre MOSS-Image-SFT | no disponible | no disponible | no disponible en la informacion | Hugging Face, ComfyUI |
| OpenMOSS-Team/MOSS-Image-SFT | Modelo base de difusion | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Fibo 2.0 | Modelo de edicion (referencia comparativa) | no disponible | no disponible | no disponible | citado en evaluaciones de la model card |

La comparativa cualitativa publicada por el autor situa a armV5 por delante de chinoll/Moss-Image-Edit en calidad de edicion y frente a Fibo 2.0 en las rejillas de evaluacion enlazadas. No se dispone de metricas numericas para cuantificar la diferencia.

## Limitaciones y advertencias

- Es un fine-tune no oficial y no esta afiliado ni respaldado por OpenMOSS.
- armV6 no mejoro a armV5 e introdujo desviaciones de color (caras lavadas o rosadas, tonos anaranjados) y una regresion en adicion de objetos; se recomienda usar armV5.
- Riesgo de alucinacion visual: el modelo puede alterar regiones que deberian preservarse, aunque los contratos de preservacion reducen este riesgo.
- El plugin Chenkin-x requiere ComfyUI v0.42.3; otras versiones pueden fallar con el error 'MOSSImage' object has no attribute 'pe_embedder'.
- La ruta nativa de ComfyUI requiere una version posterior a v0.42.1 (master o nightly), ya que el PR se mergeo despues del tag.
- El archivo para el plugin debe colocarse en models/model_patches/, no en models/loras/; confundir la ruta impide la carga.
- Las imagenes de referencia se reducen automaticamente a 384x384 como maximo, lo que limita el detalle en referencias de alta resolucion.
- No se documentan sesgos, idiomas soportados ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.
- El repositorio incluye checkpoints fallidos y material de evaluacion; conviene seleccionar explicitamente armV5 y no otros pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akhaliq/MOSS-Image-Edit-HQ
- Pesos armV5 (ai-toolkit): https://huggingface.co/akhaliq/MOSS-Image-Edit-HQ/blob/main/weights/armV5/armV5.safetensors
- Pesos armV5 (moss-edit-lora): https://huggingface.co/akhaliq/MOSS-Image-Edit-HQ/blob/main/armV5-moss-edit-lora.safetensors
- Demo Space: https://huggingface.co/spaces/akhaliq/moss-image-edit-hq-demo
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Alternativa comparada: https://huggingface.co/chinoll/Moss-Image-Edit
- Pesos MOSS-Image para ComfyUI: https://huggingface.co/Comfy-Org/MOSS-Image
- Plugin ComfyUI: https://github.com/Chenkin-x/ComfyUI-Moss-Image-Edit
- PR nativo de ComfyUI: https://github.com/Comfy-Org/ComfyUI/pull/17296
- Workflow single reference: https://huggingface.co/akhaliq/MOSS-Image-Edit-HQ/blob/main/workflows/armV5_workflow_single.json
- Dataset de evaluacion: https://huggingface.co/datasets/akhaliq/wiki-eval-images
- Evaluacion v5 vs Fibo 2.0 (700s): https://huggingface.co/akhaliq/MOSS-Image-Edit-HQ/blob/main/eval/fibo_vs_armv5_700s.jpg
- Evaluacion v5 vs Fibo 2.0 (800s): https://huggingface.co/akhaliq/MOSS-Image-Edit-HQ/blob/main/eval/fibo_vs_armv5_800s.jpg
- Evaluacion v6 vs Fibo 2.0 (700s): https://huggingface.co/akhaliq/MOSS-Image-Edit-HQ/blob/main/eval/fibo_vs_armv6.jpg
- Evaluacion v6 vs Fibo 2.0 (800s): https://huggingface.co/akhaliq/MOSS-Image-Edit-HQ/blob/main/eval/fibo_vs_armv6_800s.jpg
- Paper citado (arXiv:2610.23374): https://arxiv.org/abs/2610.23374
- Paper citado (arXiv:2608.16812): https://arxiv.org/abs/2608.16812
