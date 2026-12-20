# IgorAherne/spellcast3d-marigold-metallic-rough-qwen-image-2.1

## Resumen

Spellcast3D Roughness & Metallic es un adaptador LoRA para el transformer de Qwen-Image 2.1 Turbo, acompanado de un decodificador VAE afinado, que estima mapas de rugosidad (roughness) y metalicidad (metallic) —dos canales del modelo de materiales PBR— a partir de una unica imagen iluminada de un objeto. Lo desarrolla Igor Aherne como pieza del pipeline libre Spellcast3D, orientado a la generacion local de props 3D, y se entrena con la receta Marigold V2 de descomposicion intrinseca.

El modelo resuelve un paso concreto de la cadena de texturizado 3D: obtener mapas de material coherentes con el color base pintado, sin necesidad de un motor de render ni de un proceso de fotogrametria. La inferencia es de un solo pase, sin ruido anadido, con un embedding de prompt fijo (no requiere codificador de texto) y sin imagenes de referencia, lo que reduce el coste frente a enfoques iterativos de difusion.

Es relevante porque demuestra que un modelo de difusion de imagen generalista, adaptado mediante LoRA de rango 128 y un decodificador reentrenado, puede abordar tareas de descomposicion intrinseca con error absoluto medio por debajo de 0,12 en ambos canales sobre su conjunto de validacion. El repositorio ocupa 1,2 GB y la licencia es la Qwen Research License Agreement, con restricciones para uso comercial del propio modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusion Qwen-Image 2.1 Turbo (229 capas, rank 128, alpha 128) + decodificador VAE afinado |
| Parametros totales | No disponible (LoRA de 684 MB en bf16; decodificador de 518 MB en bf16) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (imagen de entrada; lados multiplos de 32 px, entrenado hasta 1024 px) |
| Tipos de cuantizacion | No se publican cuantizaciones del adaptador; el autor advierte de que fusionar la LoRA en un modelo de 4 bits la redondearia |
| Idiomas soportados | No disponible (el modelo no usa codificador de texto; emplea un embedding de prompt fijo de forma [43, 4096]) |
| Licencia | Qwen Research License Agreement (campo `license: other`, `license_name: qwen-research`) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El adaptador se compone de tres ficheros: `material_lora.safetensors` (pesos `lora_A`/`lora_B` y `.alpha` para 229 capas del transformer, rank 128, alpha 128, bf16, 684 MB), `material_vae.safetensors` (decodificador VAE y `post_quant_conv` con la nomenclatura del VAE de Qwen-Image 2.1, bf16, 518 MB; el codificador es el original del modelo base) y `material_condition.safetensors` (embedding `prompt_embeds` de forma [43, 4096] obtenido del codificador de texto de Qwen-Image 2.1). El pipeline es de cuatro pasos: codificar la imagen RGB en [-1, 1] con un canal alfa a 1 mediante el VAE, normalizando la media con la media y desviacion del VAE; un pase del transformer sobre ese latente sin ruido anadido en el timestep 0.498046875 (0.499 en bf16); restar la velocidad predicha al latente, desnormalizar y decodificar con el decodificador afinado, con recorte a [-1, 1]; y aplicar `(x + 1) / 2` para obtener la imagen de material lineal en [0, 1], donde R es rugosidad, G es metalicidad y B queda a 0.

El entrenamiento sigue la receta Marigold V2. Los datos son renders multivista en Blender Cycles con iluminacion de entorno HDR de unos 19.600 modelos 3D con materiales PBR, cada vista recortada al objeto y dibujada a 512, 768 o 1024 px sobre fondo negro; se excluyeron los modelos cuya rugosidad y metalicidad eran valores por defecto del exportador o constantes en todo el modelo. Las perdidas son L1 enmascarada sobre la imagen de material mas 0,2 veces una perdida espacial DINOv3 (DINOv3 congelado, solo como perdida de entrenamiento; no se incluyen sus pesos). Se entreno con batch 1, AdamW de 8 bits, transformer base en NF4 y una RTX 5090: 20.000 pasos con tasa de aprendizaje de 5e-5 decayendo a 5e-6, y 30.000 pasos adicionales a 1e-5 decayendo a 5e-6 con dos cambios (copias maestras en float32 para LoRA y decodificador en bf16, y gradientes que atraviesan el recorte final del decodificador). Los pesos publicados son la media de cuatro checkpoints de la segunda fase (pasos 20.000, 25.000, 26.000 y 30.000).

## Capacidades

- Estimacion de mapas PBR de rugosidad y metalicidad a partir de una imagen iluminada de un objeto, en un unico pase de inferencia.
- Descomposicion intrinseca guiada por iluminacion: el modelo espera la imagen tal como se renderizo o pinto, con sus luces y brillos, y no un mapa de albedo.
- Salida empaquetada en una sola imagen: canal R para rugosidad, canal G para metalicidad, canal B sin uso, en espacio lineal [0, 1] sin gamma.
- Inferencia sin codificador de texto: usa un embedding de prompt fijo de 43 tokens, lo que elimina la dependencia del text encoder en produccion.
- Inferencia sin anadir ruido y sin imagenes de referencia, con un timestep fijo (0.498046875), lo que hace el proceso determinista y de coste predecible.
- Integracion con el pipeline Spellcast3D en la etapa Omni-Texture, proyectando los mapas sobre el modelo 3D junto al color base.
- Integracion con stable-diffusion.cpp mediante el fork del autor, con la funcion `sd_albedo()` y los parametros `lora_path`, `condition_path`, `decoder_path` y `output_gamma = 1`.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de imagen a imagen especializado.

## Casos de uso

- Texturizado de props 3D en pipeline local: el modelo se ejecuta en la etapa Omni-Texture de Spellcast3D sobre cada hoja de vistas pintadas y proyecta los mapas de rugosidad y metalicidad sobre la malla junto al color base, de modo que el asset final llega a un motor como Blender o Unreal con materiales PBR completos sin trabajo manual de pintado.
- Generacion de assets para videojuegos indie: a partir de un render iluminado de un objeto, se obtienen mapas de material coherentes con el albedo en un solo pase, lo que permite poblar bibliotecas de props con cientos de elementos sin licencias de software de autoría ni granjas de render.
- Reconstruccion de materiales a partir de fotografias de producto: una foto con iluminacion de estudio de un objeto sirve como entrada para estimar si sus superficies son metalicas o dielectricas y su nivel de rugosidad, util para catalogos de e-commerce con visores 3D.
- Prototipado rapido de materiales en diseno industrial: se renderiza una variante de un producto con distinto acabado (pintura brillante, metal cepillado) y el modelo extrae los mapas correspondientes para comparar acabados antes de fabricar.
- Enriquecimiento de assets existentes: modelos 3D con solo color base y sin mapas de material pueden pasar por el pipeline para generar rugosidad y metalicidad plausibles, mejorando su aspecto bajo iluminacion dinamica en motores en tiempo real.
- Integracion en herramientas C/C++ ligeras: mediante el fork de stable-diffusion.cpp, el modelo puede invocarse desde una API C con `sd_albedo()`, lo que permite incrustarlo en herramientas de escritorio o scripts de procesamiento por lotes sin dependencias de Python.
- Control de calidad de materiales en un pipeline de render: los mapas estimados sirven como referencia para detectar incoherencias entre el albedo y las propiedades fisicas declaradas de un asset antes de publicarlo.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 200 imagenes de validacion retenidas (dos vistas de cada uno de 100 objetos no vistos en entrenamiento, 1024 px, evaluados sobre los pixeles iluminados del objeto):

| Metrica | Valor |
|---|---|
| Rugosidad, error absoluto medio | 0,098 |
| Metalicidad, error absoluto medio | 0,112 |
| Distincion metal / no metal (metalicidad > 0,5), porcentaje de pixeles | 91,3 % (linea base que responde siempre "no metal": 77,2 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio pesa 1,2 GB (684 MB de LoRA y 518 MB de decodificador en bf16); a ello hay que sumar el transformer y el VAE de Qwen-Image 2.1 Turbo, cuyo peso no se detalla en la informacion proporcionada.
- GPU de entrenamiento: el autor uso una unica RTX 5090 con el transformer base en NF4, batch 1 y AdamW de 8 bits, lo que indica que el ajuste cabe en una GPU de consumo de gama alta con cuantizacion del modelo base.
- GPU recomendadas para inferencia: no disponibles en la informacion proporcionada; por el esquema de entrenamiento, una GPU de consumo con suficiente VRAM para el transformer base en bf16 o cuantizado es el escenario previsto.
- Opciones de despliegue: Spellcast3D (pipeline del autor), stable-diffusion.cpp mediante el fork de Igor Aherne, y aplicacion manual de la LoRA en runtime con diffusers. El autor advierte explicitamente de que la LoRA no debe fusionarse en un modelo de 4 bits porque se redondearia.
- Latencia y throughput: no disponibles. La inferencia es un unico pase del transformer a timestep fijo, sin bucle de denoising, lo que reduce el coste frente a un modelo de difusion convencional.
- Restriccion de resolucion: los lados de la imagen deben ser multiplos de 32 px; para hojas de varias vistas se recomienda pasar unos 1024 x 1024 px en total y ampliar los mapas despues, ya que por encima de ese tamano los detalles no metalicos empezaron a leerse como metal en las pruebas del autor.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Spellcast3D Roughness & Metallic (este) | LoRA + decodificador VAE sobre Qwen-Image 2.1 Turbo | No disponible (LoRA 684 MB, decoder 518 MB) | Imagen hasta 1024 px, lados multiplos de 32 | MAE 0,098 rugosidad / 0,112 metalicidad en validacion propia | Qwen Research License Agreement | Hugging Face, 0 descargas, 0 likes |
| Spellcast3D Albedo (add-on hermano) | LoRA + decodificador VAE sobre Qwen-Image 2.1 Turbo | No disponible | Imagen, misma receta Marigold V2 | No disponible | Qwen Research License Agreement | Hugging Face (IgorAherne/spellcast3d-marigold-albedo-qwen-image-2.1) |
| Marigold V2 (receta base) | Modelo de descomposicion intrinseca | No disponible | No disponible | No disponible | No disponible | GitHub huawei-bayerlab/marigold-v2 |

No se dispone de datos comparativos de benchmarks frente a otras alternativas de estimacion de materiales PBR en la informacion proporcionada.

## Limitaciones y advertencias

- El fondo no esta supervisado durante el entrenamiento: hay que aplicar la mascara del objeto para usar los mapas.
- La model card original queda truncada en la seccion de limitaciones; solo consta el inicio de una advertencia sobre pintura brillante y la ambiguedad de estimar rugosidad y metalicidad desde una unica imagen.
- Las etiquetas de material son en parte cuestion de criterio del autor y una sola imagen no las resuelve: deben esperarse mapas plausibles, no exactos.
- La entrada debe ser la imagen renderizada o pintada con su iluminacion y brillos; pasar un albedo produce resultados incorrectos.
- Por encima de aproximadamente 1024 x 1024 px, los detalles no metalicos tienden a clasificarse como metal.
- La LoRA no debe fusionarse en un modelo cuantizado a 4 bits, porque las actualizaciones se redondearian.
- Licencia Qwen Research License Agreement: el modelo (redes neuronales) no puede revenderse, prestarse ni integrarse en una herramienta comercial; los renders y generaciones si pueden usarse comercialmente segun la declaracion de Qwen.
- El modelo base Qwen-Image 2.1 Turbo y su VAE son necesarios para la inferencia; sus propios terminos de licencia aplican en cascada.
- Riesgo de alucinacion de material: el modelo puede asignar metalicidad a superficies dielectricas con brillos especulares fuertes, como se deduce de la confusion residual en la metrica de distincion metal / no metal (91,3 % frente a 77,2 % de la linea base).
- No hay soporte multilingue ni de texto: el embedding de prompt es fijo y no se puede condicionar la salida con instrucciones en lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/IgorAherne/spellcast3d-marigold-metallic-rough-qwen-image-2.1
- Repositorio Spellcast3D: https://github.com/IgorAherne/spellcast3d
- Add-on de albedo hermano: https://huggingface.co/IgorAherne/spellcast3d-marigold-albedo-qwen-image-2.1
- Receta Marigold V2 (original): https://github.com/huawei-bayerlab/marigold-v2
- Codigo de entrenamiento (rama `spellcast3d`): https://github.com/IgorAherne/marigold-v2
- Fork de stable-diffusion.cpp: https://github.com/IgorAherne/stable-diffusion.cpp
- Declaracion de Qwen sobre uso comercial de generaciones: https://x.com/QwenDevs/status/2101917379785838660
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
