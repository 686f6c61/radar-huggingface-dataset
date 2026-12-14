# masterlincs/inkling2-mini-minecraft-v3rft

## Resumen

Inkling-2-Mini Minecraft Builder LoRA (v3-c134) es un adaptador PEFT de tipo LoRA entrenado por el usuario masterlincs sobre el modelo base `thinkingmachines/Inkling-2-Mini` (revision `fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`). Su proposito es convertir capturas de pantalla frontales de construcciones de Minecraft y descripciones textuales en codigo voxel ejecutable del formato `mcb` (`fill`/`set`) sobre una rejilla de 32×32×32 bloques. El adaptador se creo para la competicion White Circle Halo Competition, en la pista `ft-inkling`.

El entrenamiento emplea Rejection Fine-Tuning (RFT) on-policy Best-of-N sobre 1.068 rollouts verbatim del modelo base con `reasoning_effort="minimal"`, recogidos en el dataset `masterlincs/halo-minecraft-v3rft-train`. El adaptador solo afecta a la torre de texto (self-attention), con rango 16 y alpha 16, y requiere fusionarse con el checkpoint base antes de servirse, ya que ningun motor sirve adaptadores LoRA del tipo `inkling2_loop` directamente.

La relevancia de esta ficha es doble: por un lado documenta un caso concreto de adaptacion vision-lenguaje a codigo estructurado (voxel building); por otro, el autor publica una evaluacion inusualmente honesta que muestra que el adaptador queda estadisticamente a la par del modelo base en el ajuste primario, con mejoras marginales solo en ajustes secundarios. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB (probablemente por metadatos incompletos o pesos no subidos aun).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer vision-lenguaje `thinkingmachines/Inkling-2-Mini`; adaptador aplicado solo a la torre de texto (self-attention: `q_proj`, `k_proj`, `v_proj`, `relative_position_bias`, `o_proj` `.linear`) |
| Parametros totales | no disponible (el adaptador LoRA con r=16 sobre 5 modulos de atencion; el modelo base no reporta cifra en la informacion disponible) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | `max_length=3328` usado en entrenamiento; contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se entrena en precision completa y se fusiona con el base; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la model card no especifica; el modelo base `Inkling-2-Mini` no detalla idiomas en la informacion proporcionada) |
| Licencia | Apache-2.0 (hereda la del modelo base) |
| Formato de pesos | safetensors (adaptador LoRA PEFT); requiere fusion con `merge_peft_adapters.py --streaming` para servir via vLLM |

## Arquitectura y entrenamiento

El adaptador es un LoRA PEFT con rango 16, alpha 16 (escala 1.0) y dropout 0.05, aplicado exclusivamente a la self-attention de la torre de texto del modelo base `Inkling-2-Mini`. Los modulos objetivo son `q_proj`, `k_proj`, `v_proj`, `relative_position_bias` y `o_proj` (variante `.linear`). No se adaptan capas de vision ni el resto de la red. La optimizacion usa `lr=2.5e-5`, schedule coseno, `warmup_steps=10`, batch efectivo 16, `max_length=3328`, 2 epocas (134 pasos) y semilla 42, sobre 1 GPU H200 en Modal.

El metodo de entrenamiento es Rejection Fine-Tuning (RFT) on-policy Best-of-N sobre 1.068 rollouts verbatim del modelo base con `reasoning_effort="minimal"`, almacenados en `masterlincs/halo-minecraft-v3rft-train`. Se parcheo el enmascaramiento de pensamiento de Halo 1.3.0 mediante `minecraft_build/pipeline/train/patches/think_loss.py` para que las etiquetas think (`<|content_thinking|>`) se entrenen junto a la respuesta `mcb` con peso uniforme 1.0. El entrenamiento se ejecuto con la imagen `public.ecr.aws/whitecircle/halo:hopper-1.3.0`. Para servir, el adaptador debe fusionarse con el checkpoint base mediante `scripts/after_training/merge_peft_adapters.py --streaming` y desplegarse con `public.ecr.aws/whitecircle/halo:vllm-0.34.0rc1.dev1133` sin parser de razonamiento.

## Capacidades

- Generacion de codigo voxel `mcb` (`fill`/`set`) ejecutable sobre una rejilla de 32×32×32 a partir de descripciones textuales de construcciones.
- Conversion de capturas de pantalla frontales de builds de Minecraft en codigo voxel (capacidad vision-lenguaje heredada del base, no adaptada por el LoRA).
- Razonamiento con etiquetas think en modo `reasoning_effort="minimal"` (el adaptador entrena estas etiquetas junto a la respuesta).
- Generacion de disenos arquitectonicos simples (puertas, casas, estructuras) a partir de peticiones de diseno templadas o abiertas.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes multi-paso ni capacidades multilingues especificas.
- No se documentan capacidades de audio.

## Casos de uso

- Generacion automatizada de estructuras de Minecraft a partir de descripciones textuales: el modelo traduce una peticion como "casa con puerta al frente" en codigo `mcb` ejecutable sobre rejilla 32³, util para herramientas de construccion asistida.
- Conversion de capturas frontales a codigo voxel: dado un screenshot de una build, el modelo genera el codigo `fill`/`set` correspondiente, lo que permite reconstruir o versionar construcciones existentes en formato programatico.
- Benchmarking de adaptadores vision-lenguaje en tareas de codigo estructurado: el repositorio incluye un pipeline de evaluacion con 218 builds held-out de VoxHouse3D y 90 peticiones de diseno, reutilizable para comparar metodos de fine-tuning.
- Investigacion sobre RFT on-policy: el dataset de 1.068 rollouts y el parche de thinking-masking sirven como referencia reproducible para estudiar el efecto del RFT en modelos con modo de razonamiento.
- Generacion de variaciones de diseno: a partir de una peticion abierta, el modelo produce estructuras alternativas evaluables con metricas VBS-2 y Shape IoU, util en prototipado de niveles o contenido generativo.
- Educacion y demostraciones: el Space interactivo `masterlincs/halo-minecraft-inkling` permite probar el modelo sin infraestructura propia, adecuado para talleres o articulos tecnicos sobre fine-tuning de modelos vision-lenguaje.
- No se recomienda su uso en produccion de atencion al cliente, codigo generalista ni tareas fuera del dominio voxel, dado que el adaptador solo modifica la torre de texto y no supera al base en el ajuste primario.

## Benchmarks y rendimiento

Evaluacion del autor sobre 218 builds held-out de VoxHouse3D (mundos w14 y w25, sin solapamiento con entrenamiento) y 90 peticiones de diseno (60 templadas + 30 abiertas), parser estricto de 1.212 bloques, `max_tokens=8000`:

| Ajuste | Modelo | Builds validas | VBS-2 | Shape IoU | Diseno valido / calidad |
|---|---|---:|---:|---:|---:|
| Primario (`minimal`, T=1, 3 semillas) | Base | 0.855 | 0.359 | 0.238 | 0.793 / 0.712 |
| Primario (`minimal`, T=1, 3 semillas) | v3-c134 | 0.867 | 0.355 | 0.244 | 0.811 / 0.733 |
| Secundario (`effort=low`, T=1, semilla 0) | Base → v3-c134 | 0.835 → 0.890 | 0.352 → 0.370 | 0.238 → 0.254 | — |
| Secundario (`minimal`, T=0, semilla 0) | Base → v3-c134 | 0.867 → 0.904 | 0.362 → 0.377 | 0.242 → 0.250 | — |
| Chequeo general (60 items, T=0) | Base / v3-c134 | 60/60 / 60/60 | — | — | — |

En el ajuste primario de 3 semillas con `minimal T=1`, el adaptador queda estadisticamente a la par del base: todos los intervalos de confianza bootstrap pareados al 95% cruzan cero (validas +0.012 [-0.018, +0.043], VBS-2 -0.004 [-0.021, +0.012], Shape IoU +0.007 [-0.004, +0.018]). En 75 pares ciegos evaluados por humanos, el base gano al adaptador 6–1 (20 empates). El autor documenta dos lagunas en las metricas de evaluacion (exploit de caja solida en `shape_iou_best` y huecado interior oculto en VBS-2) y una ambiguedad en el prompt de puerta que explica el 93% de los errores de media puerta del base.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador (el modelo base `Inkling-2-Mini` no reporta cifra de parametros en la informacion proporcionada; el adaptador LoRA con r=16 sobre 5 modulos de atencion es de pocos MB en safetensors).
- GPU de entrenamiento: 1× H200 en Modal (documentado por el autor).
- GPU recomendadas para inferencia: no disponible; el autor sirve el checkpoint fusionado con vLLM 0.34.0rc1.dev1133 sobre imagen `public.ecr.aws/whitecircle/halo:vllm-0.34.0rc1.dev1133`, sin especificar GPU.
- Cabida en GPU consumer: no disponible (depende del modelo base, cuyo tamano no se detalla).
- Opciones de despliegue: vLLM (imagen Halo especifica) tras fusionar el adaptador con `merge_peft_adapters.py --streaming`; no se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inkling2-mini-minecraft-v3rft (este) | Adaptador LoRA sobre Inkling-2-Mini | 3328 (entrenamiento) | RFT sobre rollouts, dominio voxel Minecraft | Apache-2.0 | Hugging Face (0 descargas) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | Vision-lenguaje generalista | Apache-2.0 (heredada) | Hugging Face |
| Alternativas de generacion voxel Minecraft | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicos de benchmarks de modelos comparables de generacion voxel Minecraft en la informacion proporcionada. La comparacion directa mas relevante es contra el modelo base, cuyos resultados se incluyen en la seccion de benchmarks.

## Limitaciones y advertencias

- En el ajuste primario de evaluacion (3 semillas, `minimal T=1`), el adaptador no supera estadisticamente al modelo base; las mejoras solo aparecen en ajustes secundarios (`effort=low` y `T=0`).
- En 75 pares ciegos evaluados por humanos, el modelo base gano al adaptador 6–1 (20 empates), lo que sugiere que la mejora percibida no es consistente.
- El autor documenta lagunas en las metricas de evaluacion (`shape_iou_best` explotable con cajas solidas y VBS-2 con huecado interior oculto), por lo que los numeros de benchmarks deben interpretarse con cautela.
- El adaptador solo modifica la torre de texto; las capacidades de vision no se adaptan y dependen integramente del modelo base.
- El dominio esta restringido a rejillas de 32×32×32 y al formato `mcb` (`fill`/`set`); no se documenta generalizacion a otros formatos voxel o tamanos de rejilla.
- No se documentan idiomas soportados; el modelo base no detalla cobertura multilingue en la informacion disponible.
- Riesgo de alucinacion en la generacion de codigo `mcb` no evaluado explicitamente; el autor reporta tasas de builds validas del 0.867, lo que implica que ~13% de las generaciones no son parseables.
- El repositorio tiene 0.0 GB y 0 descargas; no se confirma que los pesos del adaptador esten efectivamente subidos.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar los terminos del base `thinkingmachines/Inkling-2-Mini` antes de desplegar en produccion.
- Requiere un proceso de fusion previo (`merge_peft_adapters.py --streaming`) y una imagen vLLM especifica de Halo; no es desplegable directamente con motores estandar.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/masterlincs/inkling2-mini-minecraft-v3rft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/masterlincs/halo-minecraft-v3rft-train
- Space interactivo (showcase): https://huggingface.co/spaces/masterlincs/halo-minecraft-inkling
- Codigo (rama `work`): https://github.com/Masterlincs/halo/tree/work
- Imagen de entrenamiento Halo 1.3.0: `public.ecr.aws/whitecircle/halo:hopper-1.3.0`
- Imagen de serving vLLM: `public.ecr.aws/whitecircle/halo:vllm-0.34.0rc1.dev1133`
