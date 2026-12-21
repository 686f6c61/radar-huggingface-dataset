# apptrio/md-label-maker-sd15-outpaint

## Resumen

`apptrio/md-label-maker-sd15-outpaint` es un modelo derivado de Stable Diffusion 1.5 Inpainting empaquetado en formato ONNX para ejecutarse integramente en el navegador mediante ONNX Runtime Web y WebGPU. No es un modelo generativo de proposito general: forma parte de la aplicacion web MD Label Maker y su unica funcion es la extension de margenes (outpainting) de imagenes, con un prompt fijo (`scenery`) y sin codificador de texto. El bundle fusiona el UNet de SD Inpainting v1.5 con el LCM-LoRA para SD 1.5 (4 pasos de muestreo) y sustituye el VAE decoder por el decodificador TAESD.

El repositorio ocupa 1,8 GB y contiene cuatro ficheros: `vae_enc.onnx` (68,4 MB), `unet.onnx` (1,72 GB), `taesd_dec.onnx` (2,47 MB) y `scenery_emb.bin` (236 KB), que almacena el embedding CLIP del prompt fijo en float32 con forma `[1, 77, 768]`. La relevancia practica del modelo radica en que demuestra un patron de despliegue de difusion en cliente: pesos en float16, entradas y salidas en float32, sin salida de datos del dispositivo y con latencia reducida gracias a la destilacion LCM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de Stable Diffusion 1.5 Inpainting con LCM-LoRA fusionado, VAE encoder SD 1.5 y decodificador TAESD |
| Parametros totales | no disponible (el UNet en float16 pesa 1,72 GB; el total del bundle es 1,79 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion de imagenes); el embedding de texto tiene 77 tokens |
| Tipos de cuantizacion | no disponible; los pesos ONNX estan en float16 con E/S en float32 |
| Idiomas soportados | no disponible (prompt fijo en ingles: `scenery`) |
| Licencia | CreativeML Open RAIL-M (bundle), CreativeML Open RAIL++-M (parte LCM-LoRA), MIT (TAESD) |
| Formato de pesos | ONNX (float16) y un fichero binario float32 little-endian para el embedding CLIP |

## Arquitectura y entrenamiento

El modelo es un merge de tres componentes: el UNet de `stable-diffusion-v1-5/stable-diffusion-inpainting`, el LCM-LoRA de `latent-consistency/lcm-lora-sdv1-5` fusionado dentro del UNet, y el decodificador `madebyollin/taesd`. La convolucion de entrada del UNet se ha rellenado con ceros de 9 a 12 canales dentro del grafo, y el time embedding se mantiene en float32. El muestreo utiliza el scheduler LCM con 4 pasos y timesteps `999, 759, 499, 259` (equivalentes a 50 pasos originales), `timestep_scaling = 10`, `sigma_data = 0.5` y betas `scaled_linear` de SD 1.5, sin classifier-free guidance.

No se ha realizado entrenamiento adicional: el autor indica que se trata de una derivacion para la funcion de outpainting de la app, con las modificaciones documentadas en el fichero NOTICE. El contrato de entrada y salida es NCHW en float32, con `H` y `W` multiplos de 8: `vae_enc.onnx` recibe la imagen RGB en `[-1, 1]` con los pixeles a generar a cero y devuelve un latente `[1, 4, h, w]` ya escalado por 0,18215; `unet.onnx` recibe un tensor de 9 canales (latente ruidoso, mascara y latente de la imagen enmascarada) y predice el ruido; `taesd_dec.onnx` decodifica el latente a RGB en `[0, 1]`. La mascara vale `1` donde se genera contenido y `0` donde se conserva la imagen original, y la app vuelve a pegar los pixeles conocidos tras la decodificacion.

## Capacidades

- Outpainting de imagenes: extension de margenes con relleno generado condicionado por la region conservada.
- Inpainting derivado: al proceder del UNet de SD Inpainting, admite el mismo contrato de mascara a nivel de latente.
- Ejecucion en navegador con ONNX Runtime Web y WebGPU, sin enviar imagenes fuera del dispositivo.
- Inferencia en 4 pasos LCM, sin CFG, lo que reduce el coste computacional frente al muestreo estandar de SD 1.5.
- Prompt fijo (`scenery`): no hay codificador de texto ni soporte de prompts arbitrarios.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidades multilingues: no disponibles; el condicionamiento textual es un embedding fijo en ingles.

## Casos de uso

- Extension de margenes en la app MD Label Maker: el bundle se descarga en el navegador y ejecuta el outpainting sobre la imagen del usuario con el contrato de mascara descrito, sin salida de datos.
- Ampliacion de etiquetas o disenos para impresion: se generan margenes coherentes alrededor de una etiqueta existente conservando los pixeles originales mediante el pegado posterior a la decodificacion.
- Prototipado de funciones de outpainting en cliente: sirve como referencia de integracion de SD 1.5 Inpainting + LCM + TAESD en ONNX Runtime Web con WebGPU.
- Aplicaciones de privacidad estricta: cualquier flujo donde no se permita subir imagenes a un servidor puede reutilizar este patron de inferencia local en el navegador.
- Redimensionado creativo de capturas o fotografias para formatos de relacion de aspecto distinta, rellenando las bandas laterales con contenido generado.
- Demostraciones educativas de difusion en el navegador: el bundle permite mostrar el pipeline completo (VAE encoder, UNet con LCM, decodificador TAESD) con pesos de tamano manejable y 4 pasos de muestreo.
- Generacion de fondos de relleno para composiciones graficas: el prompt fijo `scenery` produce fondos de escenario que se pueden combinar con el contenido original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el bundle completo pesa 1,79 GB en disco; los pesos del UNet en float16 ocupan aproximadamente 1,72 GB, por lo que se necesita del orden de 2 a 3 GB de memoria disponible en el dispositivo, dependiendo de la resolucion de la imagen y de los tensores intermedios en float32.
- GPU recomendadas: no se especifican modelos concretos; el autor indica ejecucion con ONNX Runtime Web y WebGPU, lo que requiere un navegador con soporte WebGPU.
- Compatibilidad con GPU de consumo: no disponible; al ejecutarse en el navegador, la disponibilidad depende de la GPU del cliente y del soporte WebGPU del navegador.
- Opciones de despliegue: ONNX Runtime Web con WebGPU (diseno previsto por el autor). Al estar en formato ONNX, los ficheros podrian cargarse con ONNX Runtime en otros entornos, aunque el contrato de E/S esta pensado para la app.
- Latencia y throughput estimados: no disponibles; dependen de la GPU del cliente, de la resolucion y del soporte WebGPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `apptrio/md-label-maker-sd15-outpaint` | no disponible (bundle de 1,79 GB) | no aplica; H y W multiplos de 8 | sin benchmarks publicados | CreativeML Open RAIL-M / RAIL++-M / MIT | ONNX, ejecucion en navegador |
| `stable-diffusion-v1-5/stable-diffusion-inpainting` | no disponible en la informacion | no aplica | sin datos en la informacion | CreativeML Open RAIL-M | pesos originales de SD 1.5 |
| `latent-consistency/lcm-lora-sdv1-5` | LoRA (no disponible) | no aplica | sin datos en la informacion | CreativeML Open RAIL++-M | LoRA para SD 1.5 |
| `madebyollin/taesd` | no disponible (decodificador de 2,47 MB en ONNX) | no aplica | sin datos en la informacion | MIT | decodificador TAESD |

La comparativa se limita a los componentes declarados como `base_model` en la model card; no se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Prompt fijo: no existe codificador de texto y el condicionamiento es el embedding `scenery`; no se pueden usar prompts arbitrarios.
- Modelo de proposito especifico: el autor advierte explicitamente de que no es un modelo general de text-to-image ni de inpainting, sino una derivacion para el outpainting de la app MD Label Maker.
- Riesgo de alucinacion visual: como cualquier modelo de difusion, puede generar contenido incoherente en las zonas extendidas; el pegado posterior de los pixeles originales mitiga, pero no elimina, las costuras.
- Restricciones de licencia: CreativeML Open RAIL-M y RAIL++-M imponen restricciones de uso (Attachment A) que deben propagarse a cualquier redistribucion o derivado, junto con las copias de las licencias y el aviso de modificacion del fichero NOTICE.
- Usos prohibidos por licencia: entre otros, generacion de informacion falsa, datos personales identificables, difamacion, discriminacion, consejo medico, decisiones automatizadas con efectos legales y usos en justicia, fuerzas de seguridad, inmigracion o asilo.
- Idiomas: no disponibles; el unico condicionamiento textual esta en ingles.
- Entorno de ejecucion: requiere un navegador con WebGPU; en dispositivos sin soporte no es viable.
- Sin benchmarks publicados: no hay datos de calidad objetiva para evaluar el resultado del outpainting.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/apptrio/md-label-maker-sd15-outpaint
- Modelo base SD Inpainting: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-inpainting
- LCM-LoRA SD 1.5: https://huggingface.co/latent-consistency/lcm-lora-sdv1-5
- Decodificador TAESD: https://huggingface.co/madebyollin/taesd
- Ficheros de licencia y NOTICE referenciados en la model card: LICENSE, LICENSE-LCM-LoRA, LICENSE-TAESD y NOTICE dentro del repositorio.
