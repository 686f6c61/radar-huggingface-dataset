# Comfy-Org/Direct3D-v3

## Resumen

Direct3D-v3 es un modelo de difusion para reconstruccion y generacion de geometria 3D a partir de una unica imagen (image-to-3D). El modelo original lo desarrolla wushuang98 y esta publicado bajo licencia MIT; esta ficha concreta es un repackaging de Comfy-Org que agrupa los pesos en ficheros unicos (single-file) listos para cargarse en ComfyUI. El repositorio incluye variantes a tres resoluciones (512, 1024 y 1536) y dos generaciones de pesos (v3 y v3.1), en fp16/bf16 e int8.

El modelo se apoya en un codificador visual DINOv3 ViT-H/16+ (facebook/dinov3-vith16plus-pretrain-lvd1689m) para extraer las caracteristicas de la imagen de entrada, y en un backbone de difusion que genera la representacion 3D. Es relevante para flujos de trabajo de artistas tecnicos y desarrolladores que necesitan convertir fotografias o renders en mallas o representaciones 3D dentro del ecosistema ComfyUI, sin depender de servicios en la nube.

La publicacion de este repackaging facilita el despliegue local: los ficheros se colocan en `models/diffusion_models/` y el codificador en `models/clip_vision/`, y el modelo queda disponible como nodo de image-to-3D en ComfyUI. El repo pesa 27,1 GB e incluye 12 variantes de pesos de difusion mas el codificador DINOv3 en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para image-to-3D con codificador visual DINOv3 ViT-H/16+ |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion, no de texto) |
| Tipos de cuantizacion | fp16, bf16, int8 (variante int8_convrot) |
| Idiomas soportados | no disponible (entrada visual, sin procesamiento de lenguaje) |
| Licencia | MIT (modelo); DINOv3 bajo DINOv3 License |
| Formato de pesos | safetensors (single-file para ComfyUI) |

Variantes de pesos incluidas en el repo:

| Variante | Resolucion | Precision |
|---|---|---|
| direct3d_v3_512_fp16 | 512 | fp16 |
| direct3d_v3_512_int8_convrot | 512 | int8 |
| direct3d_v3_1024_fp16 | 1024 | fp16 |
| direct3d_v3_1024_int8_convrot | 1024 | int8 |
| direct3d_v3_1536_fp16 | 1536 | fp16 |
| direct3d_v3_1536_int8_convrot | 1536 | int8 |
| direct3d_v3_1.1_512_bf16 | 512 | bf16 |
| direct3d_v3_1.1_512_int8_convrot | 512 | int8 |
| direct3d_v3_1.1_1024_bf16 | 1024 | bf16 |
| direct3d_v3_1.1_1024_int8_convrot | 1024 | int8 |
| direct3d_v3_1.1_1536_bf16 | 1536 | bf16 |
| direct3d_v3_1.1_1536_int8_convrot | 1536 | int8 |
| dino_v3_vit_h_bf16 (clip_vision) | no aplica | bf16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del backbone de difusion ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO u otras tecnicas de alineacion). Lo que si se documenta es la dependencia de un codificador visual DINOv3 ViT-H/16+ preentrenado, que actua como extractor de caracteristicas de la imagen de entrada antes de que el modulo de difusion genere la representacion 3D.

El modelo se distribuye en tres resoluciones nominales (512, 1024 y 1536), lo que sugiere que la resolucion condiciona el nivel de detalle geometrico generado. Existen dos generaciones de pesos: la serie v3 original y la serie v3.1, esta ultima en bf16, lo que apunta a una revision con mejoras de estabilidad o calidad numerica. La cuantizacion int8_convrot indica el uso de rotacion de convoluciones para reducir el error de cuantizacion en las capas convolucionales.

## Capacidades

- Generacion de geometria 3D a partir de una unica imagen de entrada (image-to-3D).
- Tres niveles de resolucion de salida: 512, 1024 y 1536.
- Dos generaciones de pesos (v3 y v3.1) para comparar calidad y estabilidad.
- Variantes cuantizadas int8 para reducir requisitos de memoria en inferencia.
- Integracion nativa como nodo en ComfyUI dentro del ecosistema de difusion.
- Uso de caracteristicas DINOv3 para condicionamiento visual de alta calidad.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingues ni de procesamiento de texto.
- No se documentan modos especiales como thinking mode, vision o audio mas alla de la entrada de imagen.

## Casos de uso

- Conversion de fotografia a malla 3D: a partir de una unica foto de un objeto, el modelo genera una representacion 3D que puede exportarse a un pipeline de modelado. La variante 1024 o 1536 es adecuada cuando se necesita detalle geometrico.
- Prototipado rapido en videojuegos: artistas tecnicos pueden generar assets 3D preliminares desde concept art o capturas y refinarlos despues en Blender, reduciendo el tiempo de bloqueo inicial.
- Realidad aumentada y virtual: generacion de modelos 3D ligeros para catalogos de productos o experiencias AR, usando la variante 512 con cuantizacion int8 para minimizar el coste de inferencia.
- Escaneo inverso asistido: reconstruccion de geometria a partir de imagenes de referencia cuando no se dispone de escaner 3D fisico, util en arqueologia, arquitectura o ingenieria inversa de piezas.
- E-commerce: generacion de vistas 3D de productos a partir de una foto de catalogo, para visores interactivos o configuradores.
- Docencia y divulgacion: creacion de modelos 3D ilustrativos para materiales educativos a partir de imagenes de referencia, con despliegue local en ComfyUI.
- Integracion en pipelines de ComfyUI: uso como nodo dentro de flujos de trabajo que combinan generacion de imagen y modelado 3D, aprovechando la carga single-file y el codificador DINOv3 incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repo completo pesa 27,1 GB, pero cada variante individual de difusion es un subconjunto; las variantes int8 reducen la huella frente a fp16/bf16.
- GPU recomendadas: no disponible. Por el tamano de las variantes de mayor resolucion, se recomienda una GPU con al menos 16-24 GB de VRAM para las variantes 1024/1536 en fp16/bf16; las variantes int8 y la resolucion 512 son las mas ligeras.
- Cabe en GPU de consumo: probable en las variantes 512 e int8; las variantes 1536 en fp16/bf16 requieren GPU de gama alta o profesional.
- Opciones de despliegue: ComfyUI (soporte nativo mediante `diffusion_models/` y `clip_vision/`). No se documentan otros runners (vLLM, llama.cpp, TGI, Ollama) por tratarse de un modelo de difusion 3D.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos image-to-3D comparables (parametros, contexto, rendimiento, licencia) que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo visual, puede heredar sesgos del dataset de entrenamiento original, no detallado.
- Riesgo de alucinacion geometrica: la reconstruccion 3D desde una unica vista es ambiguia por naturaleza; las caras ocultas del objeto pueden generarse de forma plausible pero incorrecta.
- Limitaciones de idioma: no aplica, ya que no procesa texto; la entrada es exclusivamente visual.
- Restricciones de licencia: el modelo se distribuye bajo MIT, pero el codificador DINOv3 incluido esta sujeto a la DINOv3 License de Meta, con condiciones propias que deben revisarse antes de uso comercial.
- Caveat de produccion: la calidad depende fuertemente de la resolucion elegida y de la variante (v3 frente a v3.1); conviene validar ambas en el caso de uso concreto.
- El repo es un repackaging de Comfy-Org; para detalles de entrenamiento y limitaciones oficiales debe consultarse el repositorio original de wushuang98.
- No se documentan requisitos minimos de hardware ni tiempos de inferencia, lo que dificulta el dimensionamiento previo de infraestructura.

## Enlaces

- Hugging Face (repackaging ComfyUI): https://huggingface.co/Comfy-Org/Direct3D-v3
- Modelo original: https://huggingface.co/wushuang98/Direct3D-V3
- Codificador DINOv3 ViT-H/16+: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Licencia MIT: https://huggingface.co/datasets/choosealicense/licenses/blob/main/markdown/mit.md
- Repositorio ComfyUI: https://github.com/Comfy-Org/ComfyUI
