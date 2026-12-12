# madebyollin/taeqi2_1

## Resumen

TAEQI2.1 (Tiny AutoEncoder for Qwen Image 2.1) es un autoencoder de muy reducido tamano desarrollado por madebyollin que replica la "latent API" del VAE de Qwen Image 2.1. No es un modelo de lenguaje ni un modelo generativo completo: es un componente auxiliar que sustituye al VAE oficial de un pipeline de difusion para codificar y decodificar latentes de forma mucho mas rapida y con muchos menos parametros. Su proposito principal es la previsualizacion en tiempo real del proceso de generacion de Qwen Image 2.1, ademas de servir en escenarios con recursos limitados.

El modelo mantiene las mismas convenciones espaciales que el VAE de Qwen Image 2.1: compresion espacial de 16x, 64 canales latentes e imagenes en formato RGBA. El repositorio incluye los pesos en `.safetensors` tanto de la variante estandar TAEQI2.1 como de una variante "Tinier" con menos parametros, algo mas rapida y con calidad ligeramente inferior, pensada para entornos con restricciones de parametros.

Es relevante ahora porque permite acelerar el bucle de muestreo de los pipelines de Qwen Image 2.1 sin necesidad de ejecutar el VAE completo en cada paso, algo especialmente util para interfaces interactivas, depuracion de prompts y despliegues en hardware modesto. La integracion en Diffusers aun no es nativa y requiere codigo envoltorio, tal como se documenta en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder convolucional (TAESD) con compresion espacial 16x, 64 canales latentes, variante de arquitectura "f16" con 4 canales de imagen (RGBA) |
| Parametros totales | no disponible (la model card indica "muy pocos parametros" y una variante "Tinier" con aun menos, sin cifras) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el wrapper de ejemplo usa bfloat16) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

TAEQI2.1 sigue la familia de autoencoders Tiny AutoEncoder (TAESD) de madebyollin: una arquitectura convolucional compacta con un encoder y un decoder simetricos que operan sobre imagenes y latentes. En este caso, el encoder fue entrenado para imitar las salidas del encoder del VAE oficial de Qwen Image 2.1, de modo que el modelo produce latentes compatibles con el pipeline sin necesidad de reentrenar el modelo de difusion. La variante "f16" de la arquitectura TAESD se configura con 64 canales latentes y 4 canales de imagen para soportar RGBA.

El modelo consume y produce latentes ya normalizados directamente: el wrapper de ejemplo define `latents_mean` a cero y `latents_std` a uno para 64 canales, de forma que la escala y el desplazamiento del pipeline son una operacion nula. La compresion espacial es de 16x, por lo que una imagen de 1024x1024 se codifica en un latente de 64x64 con 64 canales. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un autoencoder).

## Capacidades

- Codificacion de imagenes RGBA a latentes con compresion espacial 16x y 64 canales.
- Decodificacion de latentes a imagenes RGBA en el rango [-1, 1].
- Sustitucion del VAE de Qwen Image 2.1 dentro de `QwenImage21Pipeline` de Diffusers mediante un wrapper personalizado.
- Previsualizacion en tiempo real del proceso de generacion de imagenes de Qwen Image 2.1.
- Codificacion y decodificacion en entornos con recursos limitados.
- Variante "Tinier" con menos parametros, algo mas rapida y con calidad ligeramente reducida.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Previsualizacion interactiva de generacion: durante el muestreo de Qwen Image 2.1, decodificar latentes intermedios con TAEQI2.1 permite mostrar una imagen aproximada en cada paso sin pagar el coste del VAE completo, lo que mejora la experiencia en interfaces tipo Gradio o ComfyUI.
- Depuracion de prompts y seeds: al decodificar rapidamente los latentes intermedios se puede inspeccionar como evoluciona la imagen paso a paso y ajustar el prompt o la semilla sin esperar al VAE completo.
- Despliegue en hardware modesto: en GPUs con poca VRAM, sustituir el VAE por este autoencoder reduce la memoria y el tiempo de decodificacion, permitiendo ejecutar el pipeline en equipos de gama consumer.
- Generacion de miniaturas y previews en servidores: para servicios que muestran una vista previa antes de la imagen final, el coste computacional de decodificar con TAEQI2.1 es menor que con el VAE oficial.
- Investigacion sobre latentes: al compartir la latent API de Qwen Image 2.1, permite experimentar con manipulacion de latentes, interpolaciones y analisis del espacio latente sin cargar el VAE completo.
- Entornos con restricciones de parametros: la variante "Tinier" encaja en despliegues donde el presupuesto de parametros es muy ajustado y se acepta una ligera perdida de calidad.
- Pipelines de CI/CD para pruebas de imagen: usar el autoencoder ligero en tests automatizados que verifican que el pipeline genera imagenes coherentes sin incurrir en el coste del VAE completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye comparaciones cualitativas de calidad mediante imagenes y enlaces a hilos de GitHub, pero no cifras de metricas como FID, PSNR o SSIM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con cifras; al ser un autoencoder "muy pequeno", el consumo es muy inferior al del VAE de Qwen Image 2.1, pero no se publican numeros.
- GPU recomendadas: cualquier GPU con soporte para bfloat16; el wrapper de ejemplo usa `torch.bfloat16` y `device = "cuda"`.
- Cabe en GPU consumer: si, por su reducido tamano; la model card no especifica modelos concretos.
- Opciones de despliegue: Diffusers con codigo envoltorio (requiere instalar Diffusers desde el repositorio de GitHub para soporte de Qwen Image 2.1), mas `taesd.py` y los pesos safetensors descargados aparte. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles con cifras; la model card indica que la variante "Tinier" es "ligeramente mas rapida" que la estandar.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TAEQI2.1 | Autoencoder ligero para Qwen Image 2.1 | no disponible (muy pocos) | no aplica | MIT | Hugging Face (madebyollin/taeqi2_1) |
| TAEQI2.1-Tinier | Variante con menos parametros del anterior | aun menos que TAEQI2.1 (sin cifra) | no aplica | MIT | Incluida en el mismo repositorio |
| VAE oficial de Qwen Image 2.1 | VAE completo del pipeline | no disponible | no aplica | la del modelo Qwen Image 2.1 | Hugging Face (Qwen/Qwen-Image-2.1) |
| TAEF2 (familia TAESD) | Autoencoder ligero para Flux | no disponible | no aplica | MIT | Hugging Face (madebyollin) |

La comparativa con modelos de lenguaje no aplica: TAEQI2.1 es un componente de un pipeline de difusion, no un modelo generativo de texto.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- La integracion en Diffusers no es nativa; requiere codigo envoltorio y una version de Diffusers instalada desde el repositorio de GitHub para soporte de Qwen Image 2.1.
- La calidad de reconstruccion es inferior a la del VAE oficial de Qwen Image 2.1; la variante "Tinier" reduce aun mas la calidad.
- El encoder fue entrenado para imitar al VAE de Qwen Image 2.1, por lo que no es directamente sustituible en otros pipelines sin verificar la compatibilidad de la latent API.
- El wrapper de ejemplo asume latentes normalizados con media cero y desviacion uno; un uso incorrecto de la escala o el desplazamiento del pipeline puede degradar los resultados.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo no procesa texto.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo Qwen Image 2.1 con el que se combina.
- El repositorio muestra 0 descargas y 26 likes en el momento de la consulta; es un proyecto reciente y con adopcion limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/madebyollin/taeqi2_1
- Repositorio TAESD: https://github.com/madebyollin/taesd
- Hilo sobre integracion en Diffusers: https://github.com/madebyollin/taesd/issues/35#issuecomment-3765620926
- Hilo de comparaciones de calidad: https://github.com/madebyollin/taesd/issues/38#issuecomment-5824669672
- Script taesd.py: https://raw.githubusercontent.com/madebyollin/taesd/refs/heads/main/taesd.py
- Pesos safetensors: https://huggingface.co/madebyollin/taeqi2_1/resolve/main/taeqi2_1.safetensors
- Modelo Qwen Image 2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
