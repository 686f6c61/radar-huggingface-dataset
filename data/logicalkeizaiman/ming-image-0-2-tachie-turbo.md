# LogicalKeizaiMan/Ming-Image-0.2-Tachie-Turbo

## Resumen

Ming-Image-0.2-Tachie-Turbo es un conjunto de adaptadores LoRA, checkpoints fusionados y flujos de trabajo para ComfyUI, construido sobre inclusionAI/Ming-Image-0.2-Design-Layer. Lo desarrolla el usuario LogicalKeizaiMan y resuelve un problema muy concreto del pipeline de produccion de personajes 2D: descomponer una ilustracion de personaje de pie (tachie, en la terminologia japonesa) en capas RGBA limpias y con oclusion rellenada, listas para rigging en Live2D, VTuber o PSD por partes. La innovacion principal es la destilacion Turbo (4-6 pasos, CFG 1.0) que permite separar capas en una sola pasada rapida sin perder el enrutado de partes.

El modelo base es un DiT (diffusion transformer) con VAE RGBA de 4 canales y un text encoder Ling Mini 2.0, del que este repositorio hereda la arquitectura y anade adaptadores especificos para tachie. La version Turbo logra una aceleracion de 3,9x a 5,8x frente a la inferencia multi-paso estandar, y la variante int8_convrot reduce el checkpoint a 5,75 GiB, lo que lo hace viable en GPUs consumer de 12-24 GB.

Es relevante ahora porque automatiza una tarea que tradicionalmente requiere horas de trabajo manual de separacion de capas en Photoshop, y porque el ecosistema ComfyUI lo hace desplegable de inmediato. El repositorio ocupa 12,5 GB e incluye tanto adaptadores ligeros (75,8 MB) como checkpoints completos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) sobre Ming-Image-0.2-Design-Layer, con VAE RGBA de 4 canales |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8_convrot (Walsh-Hadamard, tensorwise, convrot_groupsize=256), BF16 |
| Idiomas soportados | en, ja |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoints fusionados y LoRA), JSON de workflow ComfyUI |

## Arquitectura y entrenamiento

El modelo se apoya en el DiT de Ming-Image-0.2-Design-Layer, un transformer de difusion que opera sobre latentes de un VAE de 4 canales (RGBA), lo que permite generar capas con canal alfa directamente. Sobre esa base se anaden dos LoRA (r=16, alpha=16): una especifica de tachie para la descomposicion en 10 capas con inpainting de oclusion, y una segunda de destilacion Turbo que combina destilacion de trayectoria y de CFG. El entrenamiento de destilacion Turbo se realizo en 160 pasos.

La innovacion tecnica destacable es la doble destilacion (trajectory + CFG), que permite inferencia en 4-6 pasos Euler con CFG 1.0 sin la perdida de enrutado de capas que sufre la inferencia ingenua a pocos pasos (que hace desaparecer mangas enteras o corta el pelo trasero por la mitad). Ademas, la cuantizacion int8_convrot aplica rotacion de Walsh-Hadamard que reduce el checkpoint a 5,75 GiB y suprime sombras residuales entre partes oscuras solapadas. No se detalla la composicion del dataset de entrenamiento ni el numero de tokens o imagenes utilizadas.

## Capacidades

- Descomposicion de ilustraciones de personajes 2D en hasta 10 capas RGBA con oclusion rellenada (inpainting).
- Generacion de capa base de cara sin rasgos (head_base limpio, sin ojos ni boca huecos) lista para rigging.
- Separacion disentangled de pelo frontal, cuello, mangas y torso, evitando sangrado entre capas.
- Inferencia Turbo en 4-6 pasos con CFG 1.0 y sin pase de prompt negativo, con la mitad de VRAM de activaciones.
- image-to-image: parte de una ilustracion existente y devuelve las capas separadas.
- Integracion nativa con ComfyUI mediante workflow preconfigurado.
- Soporte de instrucciones por prompt con plantilla de 10 capas y delimitacion explicita de fronteras entre partes.
- Idiomas de prompt: ingles y japones.

## Casos de uso

- Produccion de VTuber: a partir de una ilustracion del personaje se obtienen las capas necesarias para el rigging en Live2D, reduciendo el trabajo manual de separacion en Photoshop.
- Pipeline de PSD por partes: el modelo genera las capas (pelo frontal, ojos, ropa, brazos, etc.) que luego se exportan como grupos de un PSD para animacion.
- Prototipado rapido de personajes: con 4-6 pasos y CFG 1.0 se obtiene una previsualizacion de capas en segundos, util para iterar sobre disenos antes del trabajo fino.
- Automatizacion en estudio de arte: integrado en ComfyUI, permite procesar lotes de tachie de forma desatendida en GPUs de 12-24 GB.
- Reutilizacion de assets existentes: al ser image-to-image, se aplica sobre ilustraciones ya terminadas para extraer capas sin redibujar.
- Investigacion en descomposicion de capas: sirve como referencia de destilacion Turbo aplicada a un DiT con VAE RGBA, comparando variantes destilada y no destilada.
- Ajuste fino por el usuario: la LoRA independiente de 75,8 MB permite modular la fuerza (0,6-0,7 con 8-10 pasos y CFG 1,5) para casos fuera de distribucion como tocados o velos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de velocidad relativas: aceleracion de 3,9x a 5,8x de la version Turbo (4-6 pasos) frente a la inferencia estandar de 12 pasos, y tiempos de 4-6 segundos por pasada unica en la variante int8_convrot.

## Requisitos de hardware

- VRAM estimada: la variante int8_convrot de 5,75 GiB esta pensada para GPUs de 12-24 GB; el checkpoint BF16 requiere mas memoria.
- Ademas del DiT se necesita el text encoder Ling Mini 2.0: version w4a8 de 12,8 GB (recomendada para poca VRAM) o int8_convrot de 18,2 GB.
- VAE RGBA BF16 de 242 MB.
- GPU recomendadas: RTX 4090, RTX 3090, A100 y H100; cabe en GPUs consumer de 12 GB o mas con la variante int8 y el text encoder w4a8.
- Despliegue: ComfyUI (workflow nativo incluido); no se mencionan vLLM, llama.cpp ni TGI por tratarse de un modelo de difusion de imagen.
- Latencia: 4-6 segundos por generacion en configuracion Turbo (6 pasos, CFG 1.0); el throughput por lotes no esta disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Ming-Image-0.2-Tachie-Turbo | DiT + LoRA Turbo | no disponible | no disponible | MIT | Descomposicion de tachie en capas RGBA |
| Ming-Image-0.2-Design-Layer (base) | DiT | no disponible | no disponible | no disponible en la informacion | Descomposicion de capas de diseno generica, sin Turbo ni especializacion tachie |
| Ming-Image-0.2-Tachie (variante no destilada del mismo repo) | DiT + LoRA | no disponible | no disponible | MIT | Misma tarea con 12 pasos y CFG 2.0, mayor fidelidad multi-paso pero 3,9x-5,8x mas lento |

No se dispone de datos de benchmarks ni de especificaciones de parametros para establecer una comparacion cuantitativa con alternativas externas.

## Limitaciones y advertencias

- Solo soporta prompts en ingles y japones; el castellano no esta cubierto.
- Es un modelo especializado en tachie de anime; no es un modelo generativo de proposito general.
- La inferencia ingenua a pocos pasos sin destilacion rompe el enrutado de capas, por lo que es obligatorio usar los adaptadores Turbo con los ajustes indicados.
- La cuantizacion int8 puede introducir artefactos menores; para maxima fidelidad se recomienda la variante BF16 no destilada.
- Casos fuera de distribucion (tocados, velos grandes) requieren ajuste manual de fuerza de LoRA y pasos.
- Riesgo de sangrado entre capas si el prompt no delimita explicitamente las fronteras de cada parte.
- Licencia MIT, lo que permite uso comercial, pero se debe verificar la licencia del modelo base Ming-Image-0.2-Design-Layer, no detallada en la informacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/LogicalKeizaiMan/Ming-Image-0.2-Tachie-Turbo
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Text encoder y VAE: https://huggingface.co/Comfy-Org/Ming-Image
