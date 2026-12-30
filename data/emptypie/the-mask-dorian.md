# emptypie/The-Mask-Dorian

## Resumen

The-Mask-Dorian es un LoRA de texto a imagen publicado por el usuario emptypie en Hugging Face, destinado a representar al personaje Dorian Tyrell tras ponerse la mascara, con el pelo engominado hacia atras y la cara verde. El repositorio se presenta en formato safetensors y ocupa 2,0 GB, con dos variantes denominadas V3 HomoSimile y V3 Realistic NoobMix. El entrenamiento se ha orientado a resultados fotorrealistas y la model card recomienda usarlo con el checkpoint HomoSimile de civitai, aunque tambien indica que otros checkpoints fotorrealistas relacionados pueden funcionar.

Los tags del repositorio lo etiquetan como LoRA, text-to-image, stable-diffusion-xl y z-image, por lo que se trata de un adaptador de bajo rango para modelos de difusion de la familia SDXL, con soporte indicado tambien para Z-Image en ComfyUI. La utilidad practica reside en la generacion controlada de un personaje concreto con prompts cortos y ajustes de muestreo bien definidos, lo que permite reproducir retratos y planos corporales consistentes.

La relevancia actual es limitada en terminos de investigacion: es un adaptador de caracter con 0 descargas y 0 likes en el momento de la consulta, sin idiomas declarados ni datos de benchmarks o de hardware. Resulta relevante para quien necesite integrar una estetica o un personaje concreto en flujos de generacion de imagenes con ComfyUI o Automatic1111/Forge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre checkpoint de difusion fotorrealista; tags indican stable-diffusion-xl y z-image |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica a modelos de difusion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada, texto no disponible en la informacion proporcionada) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 2,0 GB |
| Version | V3 (variantes HomoSimile y Realistic NoobMix) |
| Instancia / trigger prompt | `drnmsk, 1boy, male focus, brown hair, hair slicked back, green face` |
| Tamano de imagen recomendado | 832x1216, 896x1152 y 1024x1024 |
| Tamano del repositorio | 2,0 GB |

## Arquitectura y entrenamiento

El artefacto es un LoRA de texto a imagen (pipeline text-to-image) que modifica los pesos de un modelo base de difusion mediante adaptadores de bajo rango. Los tags del repositorio mencionan stable-diffusion-xl y z-image, y la model card indica que la variante V3 HomoSimile esta entrenada para imagenes fotorrealistas con el checkpoint HomoSimile, con la recomendacion de mantener la misma base y de usar otros checkpoints fotorrealistas relacionados como alternativa. No se proporciona informacion sobre el modelo base exacto, el rango del LoRA, la resolucion de entrenamiento, el numero de imagenes, las epocas ni los tokens o pasos totales de entrenamiento.

Tampoco hay datos sobre tecnicas de entrenamiento especificas, regularizacion, uso de captaciones sinteticas o metodos de alineacion como RLHF o DPO, que no aplican en este tipo de adaptadores. La model card si documenta el procedimiento de inferencia recomendado, lo que describe implicitamente el comportamiento del adaptador: fuerza 0.8, sampler Euler a, 25 pasos, CFG 4.5, prompt negativo orientado a eliminar estilos dibujados y anime, y un segundo paso de reescalado con Hires fix (escala 1.2, 10 pasos, denoising 0.49) usando el upscaler 8x_NMKD-Superscale_150000_G. Para planos donde la cabeza es pequena, propone un pase adicional con ADetailer o FaceDetailer y el detector yolov11l-face.pt.

## Capacidades

- Generacion de imagenes fotorrealistas de un personaje concreto mediante el trigger prompt, incluyendo retratos, planos medios y cuerpo entero.
- Control de apariencia del sujeto: pelo engominado hacia atras, cara verde y foco en personaje masculino. La model card indica que se puede omitir "hair slicked back" y describir otro peinado.
- Vestuario libre: tuxedo, chaqueta negra, abrigo largo, traje gris, camisa blanca, pajarita negra.
- Control de pose, expresion, localizacion e iluminacion mediante descripcion textual (sonrisa maligna, dientes apretados, perfil, cuerpo entero, luz de neon azul, noche con lluvia).
- Generacion condicionada a prompt negativo orientado a eliminar anime, ilustracion, dibujo, pintura, boceto, comic, cartoon, 3D, lineart y marcas de agua.
- Soporte de refinado de cara por pasos sucesivos: ADetailer o FaceDetailer con inpaint de solo mascara y denoising 0.4 para ojos nitidos en planos con cabeza pequena.
- Compatibilidad con flujos de ComfyUI (nodos nativos e Impact Pack) y con Automatic1111/Forge.
- No dispone de tool calling, generacion de codigo, matematicas, razonamiento multi-paso, vision entrada, audio ni capacidades multilingues de texto a texto: es un modelo puramente de generacion de imagen.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Ilustracion de personaje para proyectos audiovisuales: el LoRA genera retratos consistentes del personaje con el trigger prompt y una configuracion de muestreo fija (Euler a, 25 pasos, CFG 4.5), util para crear hojas de personaje y planos de continuidad visual.
- Creacion de carteles y portadas de estilo cinematografico: los prompts de ejemplo con tuxedo, luz de neon azul o callejon lluvioso permiten producir imagenes a 896x1152 o 1024x1024 con acabado de fotografia de pelicula.
- Generacion de escenas de cuerpo completo: con 832x1216 y el pase de FaceDetailer o ADetailer se obtienen planos de cuerpo entero sin perdida de nitidez facial, indicados para composicion de escenas.
- Prototipado rapido en ComfyUI: los workflows incluidos (simple y face-pass) permiten arrastrar, modificar las cajas Shot y Scene y ejecutar la generacion sin reescribir el prompt, lo que acelera la iteracion.
- Integracion de un personaje concreto en pipelines de generacion por lotes: al estar en formato safetensors y con parametros de inferencia documentados, puede automatizarse la produccion de variaciones cambiando unicamente la descripcion de ropa, pose y escenario.
- Investigacion de adaptadores de bajo rango: el repositorio sirve como ejemplo reproducible de entrenamiento de LoRA sobre un checkpoint fotorrealista con prompts de activacion y parametros de muestreo especificados, util para comparar tecnicas de personalizacion de modelos de difusion.
- Refinado de caras en imagenes generadas: el uso documentado de yolov11l-face.pt con deteccion 0.3, ratio de mascara maxima 0.15, dilatacion 4, desenfoque 4 y denoising 0.4 es aplicable como receta generica de postproceso facial en flujos de SDXL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 2,0 GB en disco, lo que corresponde a los archivos safetensors del LoRA o del conjunto de variantes; no se indica el peso de inferencia exacto.
- No se especifica VRAM de inferencia del adaptador. Como referencia general de la categoria, un LoRA se carga junto al checkpoint base, por lo que la VRAM depende de ese checkpoint y no del adaptador.
- No se indican GPU recomendadas (A100, H100, RTX 4090 u otras) en la informacion proporcionada.
- No se indica si cabe en GPU de consumo ni en cuales, aunque la resolucion recomendada de 832x1216 a 1024x1024 sugiere hardware de gama consumo-media con suficiente memoria para el modelo base.
- Opciones de despliegue documentadas: ComfyUI (nodos nativos e Impact Pack, Impact Subpack), Automatic1111/Forge con ADetailer. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de este tipo.
- Latencia y throughput: no disponibles. Los parametros de muestreo (25 pasos, Hires fix de 10 pasos) determinan el coste por imagen, pero no se publican tiempos medidos.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada; la comparativa se limita a atributos declarados del propio repositorio.

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| The-Mask-Dorian V3 (HomoSimile / Realistic NoobMix) | LoRA de texto a imagen con trigger prompt | no disponible | no disponible | no disponible | other | Hugging Face, 0 descargas, 0 likes |
| Checkpoint HomoSimile (modelo 964011 en civitai) | Checkpoint fotorrealista | no disponible | no disponible | no disponible | no disponible | Referenciado en la model card |
| Otros LoRA de personajes para SDXL | LoRA de texto a imagen | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al ser un adaptador sobre un checkpoint fotorrealista, hereda los sesgos del modelo base, que no se describen en el repositorio.
- Riesgo de alucinacion: no aplica como texto generado, pero si el riesgo de artefactos visuales en manos, anatomia y ojos; la model card incluye "bad hands" y "bad anatomy" en el prompt negativo y recomienda un pase de refinado facial.
- Limitacion de resolucion: la propia model card advierte de que tamanos mucho menores que 832x1216, 896x1152 o 1024x1024 desenfocan la cara, y que en planos de cuerpo entero la cara tiene demasiado pocos pixeles y debe redibujarse en un segundo pase.
- Dependencia del checkpoint base: el autor indica que funciona mejor con HomoSimile; con otros checkpoints fotorrealistas el resultado puede variar y no hay garantia documentada de compatibilidad.
- Fuerza del LoRA: por encima de 0.8 la pose o la ropa pueden volverse rigidas; el autor recomienda bajar en pasos de 0.1.
- Restricciones de licencia: la licencia es "other" y no se incluye el texto de licencia en la informacion proporcionada, por lo que el uso comercial no puede darse por permitido sin consultar la licencia original en el repositorio.
- Idiomas no disponibles: no se declara el idioma de los prompts; toda la documentacion y los prompts de ejemplo estan en ingles.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia (2026-12-30), lo que indica una publicacion muy reciente sin validacion externa publicada.
- Seguridad de contenido: no se indican filtros ni salvaguardas adicionales mas alla del modelo base; la generacion de imagenes fotorrealistas de personas conlleva implicaciones de uso responsable.
- El tag "license:other" y la ausencia de datos de cuantizacion impiden planificar despliegues optimizados sin informacion adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/emptypie/The-Mask-Dorian
- Checkpoint HomoSimile (civitai): https://civitai.com/models/964011
- Upscaler 8x_NMKD-Superscale_150000_G: https://huggingface.co/uwg/upscaler/blob/main/ESRGAN/8x_NMKD-Superscale_150000_G.pth
- Detector facial yolov11l-face.pt: https://github.com/akanametov/yolo-face/releases/download/1.0.0/yolov11l-face.pt
- Workflow ComfyUI simple: comfyui/The_Mask_Dorian_V3_HomoSimile_simple.json (ruta relativa dentro del repositorio)
- Workflow ComfyUI con pase de cara: comfyui/The_Mask_Dorian_V3_HomoSimile_face-pass.json (ruta relativa dentro del repositorio)
- Imagenes de vista previa: images/themask_dorian_v3/ (carpeta dentro del repositorio)
