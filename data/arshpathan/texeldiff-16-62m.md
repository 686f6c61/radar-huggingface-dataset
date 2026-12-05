# ArshPathan/TexelDiff-16-62M

## Resumen

TexelDiff-16-62M es un modelo de difusion texto-a-imagen de pequeno tamano (61.916.932 parametros reales, ~62M) especializado en la generacion de texturas de estilo Minecraft de 16x16 pixeles con canal alfa. Lo desarrolla el usuario ArshPathan y se distribuye en Hugging Face bajo licencia "other" pendiente de concretar. Resuelve un problema muy acotado: producir texturas de bloques e items coherentes con el formato y la paleta del juego a partir de una descripcion textual, algo que los modelos generativos de proposito general no hacen bien por la resolucion tan baja y el estilo pixel-art.

Tecnicamente es una UNet convolucional con atencion propia y cruzada, condicionada por caracteristicas de texto congeladas de CLIP ViT-B/32 y por la resolucion de la textura. Se entrena con DDPM (schedule coseno, prediccion de ruido) y se muestrea con DDIM y classifier-free guidance. La relevancia es practica para modders y creadores de contenido que necesitan prototipar texturas rapidamente, aunque el alcance esta muy limitado por el vocabulario de entrenamiento y la resolucion fija.

El modelo es de nicho, con 144 descargas y 1 like en el momento de la consulta, y su model card admite tareas pendientes (licencia final, atribucion del dataset) antes de considerarlo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet convolucional con self-attention y cross-attention; difusion en espacio de pixeles |
| Parametros totales | 61.916.932 (~62M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por CLIP ViT-B/32, sin ventana de contexto de texto larga) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible; los prompts funcionan mejor en el formato de entrenamiento en ingles |
| Licencia | other (pendiente de decision final segun la model card) |
| Formato de pesos | safetensors (model.safetensors), mas model.py y config.json; libreria pytorch |

## Arquitectura y entrenamiento

La arquitectura es una UNet convolucional con mecanismos de atencion propia y cruzada, condicionada por caracteristicas de texto congeladas de `openai/clip-vit-base-patch32` y por la resolucion de la textura. El proceso de difusion usa DDPM con schedule coseno y prediccion de ruido; la inferencia emplea DDIM y classifier-free guidance. La salida es exactamente de 16x16 pixeles con canal alfa.

El entrenamiento se realizo sobre un subconjunto del dataset `NathMen12/16xModdedMinecraft-TextToImage`, filtrando solo filas con licencias permisivas (MIT, Apache, BSD, CC0, CC-BY y similares) y excluyendo "All Rights Reserved", no comerciales y GPL. Tras eliminar duplicados, imagenes casi vacias y de color plano, y limitar captions casi identicas, se conservaron hasta 50.000 texturas. Se entrenaron 40 epocas (~31.000 pasos) con AdamW, learning rate 2e-4 con warm-up y decaimiento coseno, EMA 0.999, precision mixta y 10% de text dropout para classifier-free guidance, en una unica T4 de Kaggle durante unas 9,5 horas. Los pesos publicados son los de EMA.

## Capacidades

- Generacion de texturas 16x16 con canal alfa a partir de un prompt de texto.
- Generacion de texturas de bloques (con opcion `opaque=True`) y de items o sprites.
- Generacion de overlays (por ejemplo, menas de minerales) que se pueden componer sobre un bloque base generado.
- Control de la fuerza de condicionamiento mediante `guidance` (valores recomendados 3-5) y del numero de pasos (50 por defecto).
- Generacion por lotes (`n=8` en el ejemplo de la model card).
- Condicionamiento por resolucion de textura (aunque los pesos solo soportan 16x16).
- No documenta tool calling, function calling, capacidades de agente, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Prototipado rapido de texturas para mods de Minecraft: un modder puede generar variantes de un item (por ejemplo, "minecraft item texture: gold ingot") en segundos para evaluar direcciones artisticas antes de encargar el trabajo final a un artista.
- Generacion de packs de texturas tematicos: producir lotes de texturas de bloques e items coherentes en estilo 16x16 para un pack personalizado, usando `guidance` bajo para obtener mas variedad.
- Creacion de overlays de minerales: generar la capa de gema sin `opaque` y componerla sobre un bloque base generado (stone, deepslate), replicando el patron de las menas del juego.
- Iteracion de diseno en pipelines de contenido: integrar el modelo en un script que genere candidatos, aplique `Image.quantize` para limpiar la paleta y exporte PNG con escalado nearest-neighbour para revision.
- Material educativo y demos de difusion: servir como ejemplo compacto (~62M) de difusion texto-a-imagen condicionada por CLIP que cabe en una GPU consumer y se puede estudiar o modificar.
- Generacion de assets para juegos con estetica voxel o pixel-art fuera de Minecraft: reutilizar el modelo como base para texturas 16x16 de otros proyectos con estetica similar, aceptando el sesgo hacia el estilo de mods.
- Pruebas de aumento de datos: generar variantes de texturas para aumentar datasets de clasificacion o segmentacion de pixel-art.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamano del modelo (~62M parametros, repo de 0,7 GB); cabe holgadamente en GPUs consumer, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; el entrenamiento se hizo en una unica T4 de Kaggle.
- Cabe en GPU consumer: si, con margen amplio; tambien es viable en CPU para inferencia puntual, aunque mas lenta.
- Opciones de despliegue: el repositorio incluye `model.py` con la clase `TextureGenerator`; se usa con PyTorch, `transformers` (para CLIP), `safetensors`, `huggingface_hub`, `pillow` y `numpy`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; la model card solo indica `steps=50` como valor por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TexelDiff-16-62M | ~62M | 16x16 fijo | Texto a textura Minecraft | other (pendiente) | Hugging Face |
| Stable Diffusion 1.5 | ~860M (UNet) | 512x512 | Texto a imagen general | CreativeML OpenRAIL-M | Amplia |
| Pixel art diffusion (genericos) | variable | variable | Pixel-art generico | variable | variable |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas; la comparativa anterior es cualitativa y basada en categoria y tamano.

## Limitaciones y advertencias

- Solo genera 16x16; otras resoluciones no estan soportadas por estos pesos.
- Comprension de texto limitada al vocabulario de entrenamiento: prompts libres que no se parezcan a las captions de entrenamiento producen mezclas de las texturas conocidas mas cercanas.
- Riesgo de memorizacion: los items comunes tienen muchas variantes casi identicas en el dataset, por lo que las salidas pueden parecerse mucho entre si y a texturas de entrenamiento.
- El estilo refleja texturas de mods, que difieren del look vanilla de Minecraft.
- Licencia "other" sin decision final: la model card indica como TODO elegir licencia, acreditar el dataset y sus fuentes (las licencias CC-BY y similares exigen atribucion) y confirmar que las condiciones de acceso del dataset permiten publicar un modelo derivado. Antes de uso comercial hay que verificar estos puntos.
- Las texturas del dataset original tienen sus propias licencias; aunque se filtraron filas no permisivas, persiste el riesgo de atribucion.
- No afiliado ni respaldado por Mojang o Microsoft.
- No se documentan sesgos demograficos ni linguisticos porque el dominio es texturas, pero el sesgo hacia el estilo de mods y el vocabulario acotado son limitaciones reales en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArshPathan/TexelDiff-16-62M
- Dataset de entrenamiento: https://huggingface.co/datasets/NathMen12/16xModdedMinecraft-TextToImage
- CLIP ViT-B/32 (condicionamiento de texto): https://huggingface.co/openai/clip-vit-base-patch32
