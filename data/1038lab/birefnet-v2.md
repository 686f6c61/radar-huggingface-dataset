# 1038lab/BiRefNet-v2

## Resumen

BiRefNet V2 es un modelo de segmentacion de imagenes y generacion de mascaras orientado a la eliminacion de fondos (background removal) y a la deteccion de objetos, desarrollado originalmente por ZhengPeng7 y empaquetado en este repositorio por 1038lab en formato de fichero unico BF16 safetensors para su uso en ComfyUI y en la extension ComfyUI-RMBG. El modelo resuelve el problema de separar el sujeto principal del fondo en imagenes de alta resolucion, incluyendo casos dificiles como pelo, cables y estructuras finas, objetos camuflados o sujetos destacados en fotografias de gran tamano.

La arquitectura se basa en un backbone DINOv3 (de Meta) combinado con el diseno BiRefNet V2, que emplea supervision de alta resolucion y un modulo de refinamiento de detalles. El repositorio distribuye cuatro variantes: DIS5K (recomendada, uso general), DIS5K lite (aproximadamente 2 veces mas rapida y con menor consumo de VRAM), COD (deteccion de objetos camuflados) y HRSOD (deteccion de objetos salientes en alta resolucion). El peso principal ocupa 596 MB en BF16; la variante lite ocupa 68 MB.

Es relevante ahora porque BiRefNet V2 incorpora el backbone DINOv3, que mejora la calidad de las mascaras en bordes finos frente a versiones anteriores, y porque su empaquetado en safetensors de fichero unico simplifica su integracion en flujos de trabajo de ComfyUI sin dependencias adicionales de carga de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet V2 con backbone DINOv3 (red de segmentacion binaria de alta resolucion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | BF16 (pesos distribuidos en safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | dinov3-license (backbone DINOv3, Meta); codigo de arquitectura BiRefNet V2 bajo MIT |
| Formato de pesos | safetensors (fichero unico, BF16) |
| Tamano del repositorio | 1.9 GB |
| Variantes incluidas | DIS5K (596 MB), lite DIS5K (68 MB), COD (596 MB), HRSOD (596 MB) |
| Pipeline | mask-generation |
| Libreria | birefnet |

## Arquitectura y entrenamiento

BiRefNet V2 es una red de segmentacion de imagen disenada para producir mascaras binarias de alta calidad. Emplea un backbone DINOv3, un modelo de vision auto-supervisado de Meta, como extractor de caracteristicas, y sobre el construye el decodificador BiRefNet V2 con supervision multi-escala y refinamiento de bordes. El objetivo es preservar estructuras finas (pelo, cables, ramas) que los modelos de segmentacion clasicos tienden a perder.

El entrenamiento se realizo sobre distintos conjuntos de datos segun la variante: DIS5K (segmentacion dicotoma de imagenes, uso general), COD (deteccion de objetos camuflados), HRSOD (deteccion de objetos salientes en alta resolucion) y una version lite de DIS5K con menor coste computacional. No se dispone en la informacion proporcionada del numero de tokens, composicion exacta del dataset ni de si se aplicaron tecnicas de RLHF/DPO (no aplicables a un modelo de segmentacion). El repositorio de 1038lab no aporta detalles adicionales de entrenamiento; solo empaqueta los pesos originales de ZhengPeng7 en formato safetensors de fichero unico.

## Capacidades

- Generacion de mascaras binarias de primer plano/fondo (background removal) a partir de una imagen de entrada.
- Segmentacion de objetos salientes en imagenes de alta resolucion (variante HRSOD).
- Deteccion de objetos camuflados que se confunden con el fondo (variante COD).
- Preservacion de detalles finos como pelo, cables y estructuras delgadas (variante DIS5K).
- Variante lite optimizada para procesamiento por lotes con menor consumo de VRAM y aproximadamente el doble de velocidad.
- Integracion nativa con ComfyUI mediante el nodo `BiRefNet V2 (RMBG)` de ComfyUI-RMBG o el cargador nativo `Load Background Removal Model` + `Remove Background`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision.

## Casos de uso

- Eliminacion de fondos en fotografia de producto: el modelo genera una mascara precisa del producto sobre fondos complejos, lo que permite sustituir el fondo por blanco puro o por escenas de marketing sin intervencion manual.
- Recorte de retratos y personas: la variante DIS5K preserva el pelo y los bordes finos, adecuada para avatares, fotografias de perfil y material editorial.
- Procesamiento por lotes de catalogos de e-commerce: la variante lite (68 MB, aproximadamente 2 veces mas rapida) permite procesar miles de imagenes con menor VRAM en un pipeline automatizado.
- Segmentacion de objetos camuflados en imagen cientifica o de vigilancia: la variante COD esta entrenada para separar sujetos que se confunden con el entorno, util en analisis de fauna, inspeccion industrial o imagenes aereas.
- Extraccion de sujetos en fotografias de alta resolucion: la variante HRSOD recorta el sujeto principal de imagenes de gran tamano para composicion, archivo o impresion.
- Integracion en flujos de ComfyUI para generacion de imagen: el nodo `BiRefNet V2 (RMBG)` permite encadenar la eliminacion de fondo con modelos de difusion para inpainting, composicion o cambios de escena.
- Preprocesado para entrenamiento de modelos de vision: generar mascaras de alta calidad para datasets de segmentacion o para aumentar datos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los pesos (596 MB en BF16 para DIS5K, COD y HRSOD; 68 MB para lite), el modelo cabe holgadamente en GPUs de consumo, aunque el consumo real depende de la resolucion de la imagen de entrada y del backend de ejecucion.
- GPU recomendadas: no se especifican en la informacion proporcionada. Por tamano de pesos, cualquier GPU consumer con al menos 4-6 GB de VRAM deberia poder ejecutar la variante lite; las variantes de 596 MB requieren mas VRAM segun la resolucion de entrada.
- Cabe en GPU consumer: si, previsiblemente en GPUs como RTX 3060, RTX 4060, RTX 4090 y similares; no se documentan requisitos minimos exactos.
- Opciones de despliegue: ComfyUI (nodo `BiRefNet V2 (RMBG)` de ComfyUI-RMBG o cargador nativo `Load Background Removal Model` + `Remove Background`); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles; la model card solo indica que la variante lite es aproximadamente 2 veces mas rapida que la variante DIS5K estandar.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks ni de comparativas con otros modelos de eliminacion de fondos (como RMBG, U2Net, ISNet o versiones anteriores de BiRefNet). La unica comparativa interna disponible es entre las cuatro variantes del propio repositorio:

| Variante | Precision | Tamano | Uso recomendado |
|---|---|---|---|
| birefnet_v2_dis5k | BF16 | 596 MB | Uso general, preserva detalles finos (pelo, cables) |
| birefnet_v2_lite_dis5k | BF16 | 68 MB | Procesamiento por lotes, ~2x mas rapida, menor VRAM |
| birefnet_v2_cod | BF16 | 596 MB | Objetos camuflados |
| birefnet_v2_hrsod | BF16 | 596 MB | Objetos salientes en alta resolucion |

## Limitaciones y advertencias

- La licencia del backbone DINOv3 es la Meta DINOv3 License, que impone restricciones de uso comercial; es necesario revisar sus terminos antes de desplegar el modelo en produccion. El codigo de arquitectura BiRefNet V2 es MIT, pero los pesos heredan la licencia DINOv3.
- No se documentan sesgos conocidos ni tasas de alucinacion (no aplica al ser un modelo de segmentacion, aunque puede producir mascaras incorrectas en escenas ambiguas).
- El rendimiento en imagenes con fondos muy complejos, transparencias o sujetos parcialmente ocluidos no esta cuantificado en la informacion disponible.
- El modelo no procesa texto ni lenguaje; no debe usarse para tareas de NLP.
- El repositorio de 1038lab es un empaquetado de terceros de los pesos originales de ZhengPeng7; para uso en produccion conviene verificar la paridad con los repositorios upstream.
- No se documentan requisitos minimos de hardware ni latencias medidas, por lo que las estimaciones de despliegue deben validarse en el entorno objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1038lab/BiRefNet-v2
- Repositorio upstream BiRefNet V2: https://github.com/ZhengPeng7/BiRefNet-V2
- ComfyUI-RMBG: https://github.com/1038lab/ComfyUI-RMBG
- Modelo base DIS5K: https://huggingface.co/ZhengPeng7/BiRefNet-V2-DIS5K
- Modelo base lite DIS5K: https://huggingface.co/ZhengPeng7/BiRefNet-V2_lite-DIS5K
- Modelo base COD: https://huggingface.co/ZhengPeng7/BiRefNet-V2-COD
- Modelo base HRSOD: https://huggingface.co/ZhengPeng7/BiRefNet-V2-HRSOD
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license
