# kozak23/Qwen-Image-2.1-PE-I2I-T2I-Heretic-ARA-int8_convrot-ComfyUI

## Resumen

Este repositorio contiene una adaptacion del modelo Qwen-Image-2.1-PE (Prompt Enhancer) de Alibaba Qwen, publicada por el usuario kozak23 bajo el identificador `Qwen-Image-2.1-PE-I2I-T2I-Heretic-ARA-int8_convrot-ComfyUI`. Se trata de un derivado afinado (finetune) a partir de los checkpoints `Qwen-Image-2.1-PE-I2I` y `Qwen-Image-2.1-PE-T2I`, orientado a tareas de generacion y edicion de imagenes (texto-a-imagen e imagen-a-imagen) con un componente de mejora de prompts. El sufijo del nombre indica cuantizacion a int8 con rotacion de convoluciones y empaquetado para ComfyUI.

El modelo se distribuye en formato safetensors con un repositorio de aproximadamente 101,1 GB, lo que sugiere pesos de gran tamano (probablemente en varios ficheros y con componentes de VAE y text encoder incluidos). La licencia declarada es Apache 2.0 y el unico idioma soportado segun la model card es el ingles. La relevancia actual reside en la integracion con ComfyUI y en el enfoque de "Heretic" (presumiblemente una variante de destilacion o ajuste sin restricciones de seguridad), aunque la documentacion disponible es extremadamente escasa.

No se dispone de informacion sobre arquitectura interna, numero de parametros, contexto ni datos de entrenamiento mas alla de los metadatos de Hugging Face. La model card no incluye descripcion tecnica, benchmarks ni instrucciones de uso detalladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para imagenes, derivado de Qwen-Image-2.1-PE) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (con rotacion de convoluciones, segun el nombre del repo) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna en la model card. Por el nombre y los modelos base (`Qwen-Image-2.1-PE-I2I` y `Qwen-Image-2.1-PE-T2I`), se trata de un modelo de generacion de imagenes condicionado por texto, con un modulo de "Prompt Enhancer" (PE) que probablemente reformula o enriquece el prompt del usuario antes de la sintesis. El sufijo "Heretic" sugiere un ajuste fino que elimina o relaja los filtros de seguridad del modelo original, y "ARA" podria referirse a un metodo de adaptacion o regularizacion no documentado.

No hay datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se emplearon tecnicas de RLHF/DPO. La cuantizacion int8 con rotacion de convoluciones es una innovacion de eficiencia para reducir el uso de VRAM, pero no se detalla el metodo exacto ni la perdida de calidad asociada.

## Capacidades

- Generacion de imagenes a partir de texto (T2I) mediante el checkpoint base `Qwen-Image-2.1-PE-T2I`.
- Edicion de imagenes guiada por texto (I2I) mediante el checkpoint base `Qwen-Image-2.1-PE-I2I`.
- Mejora automatica de prompts (Prompt Enhancer) integrada en el pipeline.
- Integracion con ComfyUI mediante nodos personalizados (segun el sufijo del nombre).
- Soporte unicamente en ingles.
- No se documenta soporte de tool calling, agentes, vision adicional ni audio.
- No se documenta modo thinking ni razonamiento multi-paso.

## Casos de uso

- Generacion de ilustraciones conceptuales en estudios de diseno: el modelo puede producir imagenes a partir de descripciones textuales en ingles, con el modulo PE reformulando prompts pobres en descripciones mas ricas.
- Edicion iterativa de imagenes en flujos creativos: mediante I2I se pueden aplicar transformaciones guiadas por texto sobre una imagen existente, util para variaciones de estilo o composicion.
- Prototipado rapido en ComfyUI: al estar empaquetado para ComfyUI, se puede insertar en grafos de nodos existentes para experimentar con pipelines de generacion y edicion.
- Generacion de assets para videojuegos o entornos virtuales: texturas, conceptos de personajes y escenarios a partir de prompts en ingles.
- Creacion de material de marketing: variaciones de imagenes de producto o fondos generados a partir de descripciones textuales.
- Investigacion sobre eliminacion de filtros de seguridad: la variante "Heretic" permite estudiar el comportamiento de modelos de difusion sin restricciones, con las implicaciones eticas correspondientes.
- Automatizacion de pipelines de imagen en produccion: la cuantizacion int8 reduce requisitos de VRAM, facilitando el despliegue en hardware mas modesto dentro de ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio ocupa 101,1 GB en safetensors, pero la version int8 reduce el peso de los pesos del modelo principal (estimacion orientativa: 20-40 GB para el UNet/difusion en int8, mas text encoder y VAE).
- GPU recomendadas: no disponible. Por el tamano del repo, se requiere al menos una GPU con 24 GB (RTX 3090/4090) para la variante int8, y probablemente 40-80 GB (A100, H100) para precision completa.
- Cabe en GPU consumer: posiblemente en RTX 4090 (24 GB) con la cuantizacion int8, aunque no confirmado por el autor.
- Opciones de despliegue: ComfyUI (principal, segun el nombre del repo); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLMs, no para difusion).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kozak23/Qwen-Image-2.1-PE-I2I-T2I-Heretic-ARA-int8_convrot-ComfyUI | no disponible | no disponible | apache-2.0 | Hugging Face | Variante int8 para ComfyUI, sin filtros de seguridad |
| Qwen/Qwen-Image-2.1-PE-I2I (base) | no disponible | no disponible | no disponible | Hugging Face | Modelo original de edicion imagen-a-imagen |
| Qwen/Qwen-Image-2.1-PE-T2I (base) | no disponible | no disponible | no disponible | Hugging Face | Modelo original de texto-a-imagen |
| FLUX.1-dev (Black Forest Labs) | 12B | no aplica | non-commercial | Hugging Face | Alternativa de difusion texto-a-imagen |
| Stable Diffusion 3.5 Large | 8B | no aplica | stability-ai-community | Hugging Face | Alternativa de difusion texto-a-imagen |

## Limitaciones y advertencias

- La model card no incluye descripcion tecnica, instrucciones de uso ni ejemplos; la integracion y el comportamiento real no estan documentados.
- El modelo solo soporta ingles; prompts en castellano pueden degradar la calidad.
- La variante "Heretic" implica la eliminacion de filtros de seguridad, lo que puede generar contenido inapropiado, sesgado o dañino; no es apta para entornos de produccion sin moderacion adicional.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar imagenes incoherentes o no fieles al prompt.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener restricciones adicionales no reflejadas en este derivado; conviene verificar la licencia de `Qwen/Qwen-Image-2.1-PE-I2I` y `Qwen/Qwen-Image-2.1-PE-T2I`.
- El repositorio tiene 0 descargas y solo 5 likes, lo que indica que no ha sido validado por la comunidad.
- La cuantizacion int8 con rotacion de convoluciones puede introducir perdida de calidad respecto al modelo original en precision completa.
- No hay informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/kozak23/Qwen-Image-2.1-PE-I2I-T2I-Heretic-ARA-int8_convrot-ComfyUI
- Modelo base I2I: https://huggingface.co/Qwen/Qwen-Image-2.1-PE-I2I
- Modelo base T2I: https://huggingface.co/Qwen/Qwen-Image-2.1-PE-T2I
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
