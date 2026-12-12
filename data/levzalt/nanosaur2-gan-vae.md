# levzalt/Nanosaur2-GAN-VAE

## Resumen

Nanosaur2-GAN-VAE es un ajuste fino del VAE (autoencoder variacional) del modelo de difusion Nanosaur2-670M, desarrollado por el usuario levzalt y publicado en Hugging Face bajo licencia MIT. No se trata de un modelo de lenguaje ni de un modelo generativo completo, sino de un componente de decodificacion: un VAE de decodificador completo entrenado con un objetivo adversarial (GAN) para mejorar la reconstruccion visual de las imagenes decodificadas a partir de los latentes de Nanosaur2. El modelo base, well9472/Nanosaur2-670M, es el punto de partida y define el espacio latente de 64 canales con un factor de downsampling espacial de 16x.

La relevancia de esta ficha es acotada y especifica: el artefacto sirve para sustituir el VAE original de Nanosaur2 dentro de flujos de trabajo en ComfyUI, manteniendo compatibilidad total con los latentes existentes (el encoder y la normalizacion latente permanecen congelados). El ajuste se limita a las etapas del decodificador, aproximadamente 41,6 millones de parametros, y se entrena sobre un conjunto pequeno de imagenes de ilustracion, por lo que sus mejoras deben interpretarse como incrementos modestos de reconstruccion y no como una mejora general del modelo de difusion.

El repositorio ocupa 0,5 GB y contiene el checkpoint en formato safetensors, junto con ficheros de configuracion de entrenamiento, metricas de validacion y sumas SHA-256. No se dispone de informacion sobre pipeline, idiomas soportados ni benchmarks estandar, ya que el artefacto no es un modelo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE (autoencoder variacional) con decodificador completo y objetivo GAN de dos escalas PatchGAN; basado en Nanosaur2-670M |
| Parametros totales | no disponible (el ajuste entrena aproximadamente 41,6M en el decodificador) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision generativa, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Canales latentes | 64 |
| Factor de downsampling espacial | 16x |
| Modelo base | well9472/Nanosaur2-670M (relacion: finetune) |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo es un VAE de decodificador completo que conserva el formato de state-dict original de Nanosaur2, con 64 canales latentes y un factor de reduccion espacial de 16x. El ajuste se inicializo a partir de una release previa con decodificador parcial y entreno todas las etapas del decodificador (aproximadamente 41,6M de parametros), manteniendo congelados el encoder y la normalizacion latente. Esto garantiza que los latentes generados por Nanosaur2 sigan siendo compatibles sin necesidad de recodificar imagenes ni modificar el nodo de carga en ComfyUI.

El entrenamiento utilizo 14.595 imagenes de entrenamiento y 64 imagenes de validacion reservadas, procedentes de dos colecciones locales de ilustracion no distribuidas. Se aplicaron recortes aleatorios de 512x512, batch size 1 con acumulacion de gradiente 4, learning rate de 1e-5 para el generador y 5e-5 para el discriminador. La funcion de perdida combina reconstruccion, VGG LPIPS y un objetivo PatchGAN de dos escalas con normalizacion espectral y regularizacion R1 perezosa, con un peso GAN que escala hasta 0,05. El discriminador solo se emplea durante el entrenamiento y no es necesario para inferencia. El checkpoint publicado corresponde al mejor paso 3.500 (EMA) de una ejecucion detenida en el paso 4.584.

## Capacidades

- Decodificacion de latentes de Nanosaur2 a imagenes RGB con el decodificador mejorado.
- Compatibilidad directa con latentes existentes: no requiere recodificar ni recalcular la normalizacion latente.
- Integracion en ComfyUI mediante el nodo Load Nanosaur2, seleccionando el fichero en `ComfyUI/models/vae/`.
- Uso en flujos de inpainting de Nanosaur2 junto con el paquete de nodos y el adaptador Nanosaur2-Inpaint-ControlNet.
- Mejora de reconstruccion medida por LPIPS, L1 y PSNR respecto a la release anterior del mismo autor.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es un componente de vision, no un modelo linguistico.
- No incorpora modo thinking, vision por prompt ni audio.

## Casos de uso

- Restauracion de detalle en ilustraciones generadas con Nanosaur2: al sustituir el VAE por este checkpoint en ComfyUI, las imagenes decodificadas presentan menor LPIPS (0,085472 frente a 0,088095 a 512 px), lo que se traduce en una reconstruccion mas fiel de texturas y bordes finos en ilustracion.
- Flujos de inpainting sobre latentes de Nanosaur2: el VAE actualizado se selecciona en el loader del workflow de Nanosaur2-Inpaint-ControlNet, permitiendo rellenar regiones enmascaradas y decodificar el resultado con el decodificador entrenado con GAN.
- Produccion de ilustracion a 1024 px: la mejora relativa de LPIPS es mayor a 1024 (5,80% frente a 2,98% a 512), por lo que el checkpoint resulta mas adecuado para decodificar salidas de alta resolucion en pipelines de generacion de arte.
- Evaluacion comparativa de decodificadores: investigadores pueden usar el par de checkpoints (release anterior y actual) para medir el efecto del ajuste GAN sobre la reconstruccion, con metricas ya publicadas en `validation_metrics.json`.
- Integracion en herramientas de edicion basadas en latentes: al mantener el encoder y la normalizacion, se puede insertar en cadenas existentes de ComfyUI sin reentrenar ni recalibrar el resto del pipeline.
- Prototipado de pipelines de difusion con requisitos de licencia permisiva: la licencia MIT del checkpoint y del modelo base facilita su inclusion en productos comerciales y en repositorios abiertos, siempre que se respeten las condiciones de atribucion.

## Benchmarks y rendimiento

Evaluacion del autor sobre imagenes reservadas identicas y latentes identicos, comparando la release anterior con la nueva. Menor LPIPS es mejor.

| Resolucion | Imagenes | LPIPS anterior | LPIPS nuevo | Reduccion relativa |
|---|---:|---:|---:|---:|
| 512 | 64 | 0,088095 | 0,085472 | 2,98% |
| 1024 | 8 | 0,099396 | 0,093628 | 5,80% |

El autor indica que LPIPS mejoro en 62 de 64 imagenes a 512 (dos empates) y en 8 de 8 a 1024, y que L1 medio y PSNR tambien mejoraron. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto, ya que el artefacto no es un modelo linguistico. Tampoco hay una ablacion con el termino GAN desactivado que aislé su contribucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,5 GB y el decodificador ajustado ronda 41,6M de parametros, por lo que la huella de pesos es reducida, pero la VRAM real depende de la resolucion de decodificacion y del resto del pipeline de Nanosaur2.
- GPU recomendadas: no disponible; al tratarse de un componente de un pipeline de difusion, la GPU debe dimensionarse para el modelo base Nanosaur2-670M completo, no solo para el VAE.
- Compatibilidad con GPU de consumo: probable en funcion del modelo base y de la resolucion; no se documenta una cifra concreta de VRAM.
- Opciones de despliegue: ComfyUI con el nodo Load Nanosaur2; el autor no menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros ajustados | Contexto latente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanosaur2-GAN-VAE (levzalt) | VAE con decodificador completo y GAN | ~41,6M en decodificador | 64 canales, 16x downsampling | MIT | Hugging Face |
| Nanosaur2-670M (well9472) | Modelo base de difusion | 670M (total del modelo base) | 64 canales, 16x downsampling | MIT | Hugging Face |
| texture-fix-vae-for-qwen-image-2.1 (madebyollin) | VAE con correccion de texturas, inspiracion del enfoque | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos artefactos mas alla de la evaluacion interna del autor frente a su release anterior.

## Limitaciones y advertencias

- Las mejoras de reconstruccion son modestas y se midieron sobre un holdout pequeno (64 imagenes a 512 y 8 a 1024) que ademas se uso para seleccionar el checkpoint, por lo que no demuestran generalizacion amplia.
- No existe una ablacion con el termino GAN desactivado; no se puede afirmar que el GAN aporte textura significativa y las diferencias visuales pueden ser sutiles.
- El conjunto de entrenamiento son dos colecciones locales de ilustracion no distribuidas, lo que puede introducir sesgos de estilo y dominio hacia ese tipo de imagenes.
- El checkpoint publicado corresponde al paso 3.500 (EMA) de una ejecucion detenida en el paso 4.584; no es el resultado de un entrenamiento completado segun el plan original.
- El encoder y la normalizacion latente estan congelados: el modelo no puede adaptarse a cambios en el espacio latente del modelo base.
- El discriminador no se distribuye para inferencia; no es posible reproducir el entrenamiento adversarial solo con este repositorio.
- Licencia MIT: permite uso comercial con atribucion, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre derechos de las imagenes de entrenamiento.
- No hay informacion sobre sesgos, alucinacion o limitaciones de idioma porque el artefacto no genera texto; esas categorias no aplican.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/levzalt/Nanosaur2-GAN-VAE
- Modelo base Nanosaur2-670M: https://huggingface.co/well9472/Nanosaur2-670M
- Paquete de nodos y adaptador de inpainting: https://huggingface.co/levzalt/Nanosaur2-Inpaint-ControlNet
- VAE de referencia que inspiro el enfoque: https://huggingface.co/madebyollin/texture-fix-vae-for-qwen-image-2.1
- Perfil del autor del ajuste: https://huggingface.co/levzalt
