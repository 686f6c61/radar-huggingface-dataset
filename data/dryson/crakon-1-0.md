# dryson/Crakon-1.0

## Resumen

Crakon-1.0 es un modelo de generacion de imagenes a partir de texto (text-to-image) desarrollado por el usuario dryson y publicado en Hugging Face. Se trata de un fine-tuning del modelo SD-Turbo de Stability AI mediante LoRA de rango 8, entrenado con prompts condicionados por clases de ImageNet-1k. El resultado es un pipeline de difusion autonomo que genera imagenes de 512x512 en tan solo 4 pasos de inferencia.

El modelo resuelve el problema de generar imagenes fotorrealistas simples a partir de descripciones textuales breves, con especial enfasis en categorias de objetos presentes en ImageNet. Su relevancia radica en que demuestra un flujo de entrenamiento extremadamente ligero: 80 imagenes de entrenamiento, 100 pasos y una perdida final de aproximadamente 0,14, todo ello con una LoRA fusionada en la UNet y distribuida como pipeline independiente listo para cargar con la libreria diffusers.

El repositorio ocupa 2,6 GB e incluye tanto el pipeline fusionado como el adaptador LoRA original, el script de entrenamiento y 20 imagenes de muestra generadas por el modelo. La arquitectura subyacente es la de un modelo de difusion latente con codificador de texto CLIP ViT-Large/14, heredada directamente de SD-Turbo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion latente (UNet) con codificador de texto CLIP ViT-Large/14, derivado de SD-Turbo |
| Parametros totales | No disponible de forma explicita; el repo ocupa 2,6 GB en fp16 para el pipeline fusionado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; el prompt textual se procesa con CLIP) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente fp16; el ejemplo usa torch.float16) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache-2.0; aplican tambien las licencias del modelo base y del dataset |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Crakon-1.0 parte de `stabilityai/sd-turbo`, un modelo de difusion latente con arquitectura UNet y un codificador de texto CLIP (`openai/clip-vit-large-patch14`) integrado. Sobre esta base se aplico un fine-tuning con LoRA de rango 8 durante 100 pasos, con una tasa de aprendizaje de 1e-4 y resolucion de 512x512. El dataset de entrenamiento fue `ILSVRC/imagenet-1k`, con solo 80 imagenes de muestra y etiquetas convertidas en prompts del tipo "a high resolution photo of a [clase]".

La perdida final reportada es de aproximadamente 0,14. Tras el entrenamiento, la LoRA se fusiono en la UNet y se publico como un pipeline `StableDiffusionPipeline` autonomo en la carpeta `diffusion/`, de modo que no es necesario conectar el adaptador en tiempo de inferencia. La model card no menciona datos sobre numero de tokens, composicion del dataset en detalle ni uso de RLHF o DPO, por lo que no se dispone de esa informacion.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con el pipeline `StableDiffusionPipeline` de diffusers.
- Generacion rapida: el ejemplo publicado emplea `num_inference_steps=4` y `guidance_scale=0.0`, coherente con el comportamiento de SD-Turbo.
- Condicionamiento por clases de ImageNet: el modelo fue entrenado con prompts que describen categorias de objetos, por lo que responde bien a descripciones de objetos concretos ("a high resolution photo of a red sports car", "a high resolution photo of a [clase]").
- Resolucion nativa de 512x512.
- Interfaz estandar de diffusers con codificador CLIP incluido en el repo.
- Distribucion en dos formatos: pipeline fusionado (`diffusion/`) y adaptador LoRA (`lora/`) con su tokenizer.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio.

## Casos de uso

- Generacion de imagenes de catalogo para objetos simples: el modelo fue entrenado con prompts de categorias ImageNet, por lo que puede producir imagenes de productos u objetos individuales sobre las que iterar rapidamente dadas sus 4 pasos de inferencia.
- Pruebas de concepto y prototipado visual: con una LoRA fusionada y un pipeline listo para cargar, el coste de integracion es minimo, adecuado para validar ideas de interfaz o de producto sin montar un pipeline complejo.
- Educacion y demostraciones tecnicas: el repositorio incluye el script `train_crakon_sdturbo.py` y 20 imagenes de ejemplo, lo que lo convierte en un caso practico para explicar fine-tuning con LoRA sobre modelos de difusion.
- Generacion de datos sinteticos para pruebas: util para crear imagenes de objetos de categorias ImageNet en prototipos internos, siempre que no se dependa de fidelidad realista fina.
- Integracion en aplicaciones de entretenimiento ligero: generacion de imagenes rapidas (4 pasos) para demos web o aplicaciones interactivas donde la latencia importa mas que la calidad fotografica maxima.
- Investigacion en tecnicas de entrenamiento minimo: su regimen de 80 imagenes y 100 pasos sirve como referencia para estudiar cuanta capacidad se puede inyectar en SD-Turbo con una LoRA de rango 8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el pipeline completo pesa 2,6 GB en fp16, por lo que se espera un consumo de VRAM en el rango de 4-6 GB con `torch.float16` a 512x512 (estimacion; no hay datos publicados de consumo real).
- GPU recomendadas: cualquier GPU moderna con al menos 6 GB de VRAM; para comodidad, RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores; tambien A100/H100 para despliegues en servidor.
- Cabe en consumer GPU: si, previsiblemente en GPUs con 6 GB o mas. El ejemplo de la model card se ejecuta con `torch_dtype=torch.float16` y `.to("cuda")`.
- Opciones de despliegue: `diffusers` con PyTorch (uso documentado); conversiones a otros formatos no estan documentadas. La carpeta `lora/` permite cargar el adaptador sobre SD-Turbo si se prefiere.
- Latencia y throughput estimados: no disponibles; al emplear 4 pasos de inferencia la generacion deberia ser rapida, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|
| Crakon-1.0 | No disponible (repo 2,6 GB) | 512x512, 4 pasos | Apache-2.0 (con licencias upstream) | Hugging Face, diffusers |
| SD-Turbo (base) | No disponible en la info | Configuracion Turbo, pocos pasos | Licencia de Stability AI (no detallada aqui) | Hugging Face |
| Otros fine-tunes de SD-Turbo | No disponible | Variable | Variable | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada; la comparativa se limita al modelo base SD-Turbo y a otros fine-tunes no identificados.

## Limitaciones y advertencias

- Entrenado con apenas 80 imagenes y 100 pasos: la calidad y la fidelidad al prompt seran limitadas y heredara sesgos de las categorias de ImageNet.
- El prompt de entrenamiento sigue la plantilla "a high resolution photo of a [clase]"; prompts fuera de ese formato pueden dar resultados pobres.
- El ejemplo desactiva el safety checker (`safety_checker=None`, `requires_safety_checker=False`), por lo que no hay filtro de contenido por defecto en el pipeline.
- Licencia Apache-2.0 declarada por el autor, pero las licencias del modelo base (SD-Turbo) y del dataset ImageNet aplican igualmente; conviene revisarlas antes de uso comercial.
- No hay informacion sobre idiomas soportados; los prompts de ejemplo estan en ingles.
- La model card no especifica parametros totales ni datos de cuantizacion; las estimaciones de VRAM son orientativas.
- No se han publicado benchmarks, por lo que no se puede respaldar el rendimiento con numeros.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin comunidad ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/dryson/Crakon-1.0
- Modelo base: `stabilityai/sd-turbo` (referenciado en la model card)
- Codificador de texto: `openai/clip-vit-large-patch14` (referenciado en la model card)
- Dataset: `ILSVRC/imagenet-1k` (referenciado en la model card)
- Script de entrenamiento incluido en el repo: `train_crakon_sdturbo.py`
