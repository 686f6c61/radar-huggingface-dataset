# Lunargod88/nayakyoka-flux3-klein-lora

## Resumen

Nayakyoka Flux3 Klein LoRA es un adaptador LoRA de tipo DreamBooth entrenado sobre el modelo base black-forest-labs/flux-3-image-klein-base, un modelo de difusion texto-a-imagen de la familia FLUX.3 de Black Forest Labs. Lo desarrolla el usuario Lunargod88 y su proposito es fijar la identidad visual de un personaje concreto llamado Nayakyoka (cabello verde lima con mechas rosas y una trenza gruesa, junto con estilos de vestuario presentes en el dataset) de modo que el modelo base pueda reproducir esa apariencia de forma consistente al recibir la palabra de activacion.

El adaptador se entrena con el trainer oficial de LoRA para FLUX.3 Klein de diffusers (version 0.43.0) sobre un dataset de 50 imagenes con captions individuales, usando rango 16 y alpha 16, 1500 pasos en BF16 sobre una A100 de 80 GB en aproximadamente 29 minutos de entrenamiento. El repositorio ocupa 0,3 GB e incluye checkpoints intermedios en los pasos 500, 1000 y 1500, ademas de los logs de TensorBoard.

Es relevante porque ejemplifica el flujo actual de personalizacion de modelos de difusion de gran tamano: un adaptador ligero que se carga sobre el checkpoint base sin reentrenar el modelo completo, con un coste de computo bajo y un formato compatible con la libreria diffusers. No es un modelo autonomo: requiere el checkpoint base de FLUX.3 Klein para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (DreamBooth) sobre modelo de difusion FLUX.3 Klein base |
| Parametros totales | no disponible (adaptador LoRA; el repo pesa 0,3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible; entrenado en BF16 |
| Idiomas soportados | no disponible (los prompts se procesan en el text encoder del modelo base) |
| Licencia | other (sujeta a los terminos de la licencia FLUX del modelo base) |
| Formato de pesos | safetensors (pytorch_lora_weights.safetensors y checkpoints adapter-only) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 16 aplicado sobre el modelo base FLUX.3 Klein en su variante no destilada (se indica explicitamente que no es el checkpoint de edicion destilado). El entrenamiento usa DreamBooth con el trainer oficial de diffusers para FLUX.3 Klein, en precision BF16, con gradient checkpointing, latents cacheados, offload de VAE y text encoder, optimizador AdamW de 8 bits y TF32. La configuracion es de 1024 px, batch size 1, learning rate constante de 1e-4 sin warmup, 1500 pasos (30 epocas) y semilla 42.

El dataset consta de 50 imagenes, cada una con su propia caption en metadata.jsonl, y la palabra de activacion Nayakyoka aparece en las 50 captions. El entrenamiento completo se ejecuto en una A100 de 80 GB en unos 29 minutos (37,5 minutos de tiempo total del job incluyendo configuracion), con la perdida estabilizada en una banda de 0,35 a 0,5 (oscilaciones de hasta 0,8 en pasos individuales por el batch size 1). Se publicaron checkpoints adapter-only en los pasos 500, 1000 y 1500; el archivo raiz corresponde al paso final.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el modelo base FLUX.3 Klein.
- Reproduccion de la identidad visual del personaje Nayakyoka mediante la palabra de activacion.
- Captura de rasgos concretos: cabello verde lima con mechas rosas, una trenza gruesa y estilos de vestuario del dataset.
- Composicion de la escena mediante prompts de texto que acompanan a la palabra de activacion.
- Carga y combinacion con otros LoRA mediante las utilidades de diffusers (weighting, merging, fusing).
- No soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento: es exclusivamente un adaptador de generacion de imagen.

## Casos de uso

- Generacion de ilustraciones consistentes de un personaje: usar la palabra Nayakyoka al inicio del prompt para obtener variaciones de la misma identidad en distintas poses y escenas, gracias al entrenamiento DreamBooth sobre 50 imagenes.
- Creacion de assets para narrativa visual o comic: el adaptador mantiene el diseno del personaje entre paneles, lo que reduce la deriva visual en series de imagenes.
- Pruebas de concepto de personalizacion: servir de plantilla para evaluar el flujo de entrenamiento LoRA sobre FLUX.3 Klein con el trainer oficial de diffusers antes de escalar a otros personajes.
- Prototipado de campanas creativas: generar bocetos de un personaje concreto para validacion de direccion de arte antes de producir material final.
- Investigacion sobre overfitting en DreamBooth: comparar los checkpoints 500, 1000 y 1500 para estudiar el equilibrio entre fidelidad al personaje y flexibilidad del prompt.
- Integracion en pipelines de diffusers: cargar el adaptador con load_lora_weights y combinarlo con otros LoRA para experimentar con mezclas de estilos.
- Docencia y demostraciones: ilustrar como funciona un LoRA de identidad con un caso reproducible de bajo coste (menos de 30 minutos en A100).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del checkpoint base FLUX.3 Klein y de la precision usada (el adaptador se entrena en BF16). El adaptador en si ocupa 0,3 GB.
- GPU recomendadas: el entrenamiento se realizo en una A100 Large de 80 GB; para inferencia se requiere capacidad suficiente para el modelo base, no cuantificada en la informacion disponible.
- Cabe en GPU consumer: no disponible; depende del modelo base y de las tecnicas de offload o cuantizacion que se apliquen.
- Opciones de despliegue: diffusers (ModularPipeline con load_lora_weights); otras opciones no disponibles en la informacion.
- Latencia y throughput: no disponibles; el tiempo de entrenamiento fue de aproximadamente 29 minutos para 1500 pasos en A100 de 80 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lunargod88/nayakyoka-flux3-klein-lora | LoRA DreamBooth sobre FLUX.3 Klein | no disponible (0,3 GB) | no aplica | other (FLUX) | Hugging Face, 21 descargas |
| black-forest-labs/flux-3-image-klein-base | Modelo base de difusion texto-a-imagen | no disponible | no aplica | FLUX | Hugging Face (modelo base) |
| Otros LoRA de personaje sobre FLUX.3 Klein | LoRA DreamBooth | no disponible | no aplica | segun autor | no disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre solo 50 imagenes de un unico personaje: riesgo de overfitting y de que el adaptador reproduzca poses o fondos del dataset.
- La fidelidad del parecido y la consistencia del trigger deben revisarse con generaciones de muestra antes de cualquier uso en produccion.
- Sesgos: no documentados; al derivar de un dataset pequeno de un personaje, puede amplificar sesgos presentes en el modelo base y en las imagenes de entrenamiento.
- Riesgo de alucinacion visual: el modelo base puede generar detalles anatomicos o de vestuario incorrectos, especialmente fuera de las condiciones vistas en entrenamiento.
- Limitaciones de idioma: no disponibles; el comportamiento multilingue depende del text encoder del modelo base.
- Restricciones de licencia: la licencia es "other" y remite a los terminos de la licencia FLUX del modelo base; es necesario revisarlos antes de uso comercial.
- No es un modelo autonomo: requiere cargar el checkpoint base black-forest-labs/flux-3-image-klein-base (variante no destilada).
- Los checkpoints intermedios publicados pueden presentar distinto grado de fidelidad; el archivo raiz corresponde al paso 1500.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lunargod88/nayakyoka-flux3-klein-lora
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- Dataset de entrenamiento: https://huggingface.co/datasets/Lunargod88/nayakyoka-flux3-klein-training
- Trainer oficial FLUX.3 Klein LoRA (diffusers): https://github.com/huggingface/diffusers/blob/main/examples/dreambooth/train_dreambooth_lora_flux3_klein.py
- Documentacion de carga de LoRA en diffusers: https://huggingface.co/docs/diffusers/main/en/using-diffusers/loading_adapters
- DreamBooth (paper/proyecto): https://dreambooth.github.io/
