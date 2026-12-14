# jaygensi/sd-vae-encoder-npu

## Resumen

`sd-vae-encoder-npu` es un artefacto derivado de Stable Diffusion 1.5 que contiene únicamente la mitad codificadora del VAE (`AutoencoderKL`), convertida a un context binary de QNN para la NPU Hexagon de los Snapdragon recientes. Lo publica el autor de la aplicación Android LATAS (jaygensi) para habilitar el modo image-to-image sobre modelos SD 1.5, SD 2.1 y DreamShaper 8 ejecutados en la NPU del teléfono: la app descarga este archivo solo la primera vez que se envía una foto y lo carga en la NPU únicamente durante esa operación, de modo que no consume recursos cuando no se usa image-to-image.

No es un modelo generativo completo ni un LLM: es un componente de inferencia cuantizado (pesos de 8 bits, activaciones de 16 bits) que transforma una imagen RGB de 512×512 en su latente de 64×64×4 ya escalado por 0,18215, que es el espacio en el que trabaja el UNet. El repositorio pesa 0,2 GB e incluye un binario distinto por generación de chip (SM8550, SM8650, SM8750 y SM8850), porque un context binary de QNN solo carga en la generación de NPU para la que fue compilado. Su relevancia es práctica: permite reutilizar un único encoder para tres checkpoints de SD y demuestra un flujo de exportación, cuantización y compilación reproducible para NPU móvil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE de Stable Diffusion 1.x (`AutoencoderKL`), mitad encoder, exportado a ONNX con wrapper NHWC y compilado a context binary de QNN (HTP) |
| Parametros totales | no disponible (el repositorio pesa 0,2 GB; no se publica el recuento de parámetros del encoder) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 512×512 píxeles) |
| Tipos de cuantizacion | w8a16: pesos de 8 bits por fila, activaciones de 16 bits en punto fijo (uint16, escala 1/65535); calibración min-max sobre 32 muestras |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CreativeML Open RAIL-M (con restricciones de uso del párrafo 5 y del anexo A) |
| Formato de pesos | Context binary de QNN (`.bin`) por chip: `vae-encoder-sm8550.bin`, `vae-encoder-sm8650.bin`, `vae-encoder-sm8750.bin`, `vae-encoder-sm8850.bin` |

Interfaz declarada:

| Tensor | Forma | Tipo |
|---|---|---|
| Entrada `image` | `[1, 512, 512, 3]` NHWC, RGB en [0, 1] (el grafo lo reescala a [-1, 1]) | uint16 en punto fijo (escala 1/65535) |
| Salida `latent` | `[1, 64, 64, 4]` NHWC, media de la distribución latente multiplicada por 0,18215 | uint16 en punto fijo |

## Arquitectura y entrenamiento

El artefacto parte del VAE de Stable Diffusion 1.5 y conserva solo el encoder. La conversión se hizo exportando los pesos de `diffusers` a ONNX con un wrapper NHWC que reescala la imagen de [0, 1] a [-1, 1] y multiplica la media latente por el factor de escala 0,18215. Después se cuantizó con las herramientas QAIRT 2.51 de Qualcomm (pesos de 8 bits por fila, activaciones de 16 bits, calibración min-max con 32 muestras: 16 imágenes, en original y espejadas, de las cuales 14 las generó DreamShaper 8 y 2 son imágenes de demostración de Qualcomm) y se compiló a context binaries HTP para Hexagon v73, v75, v79 y v81.

No hay entrenamiento ni fine-tuning: el modelo es una derivación cuantizada y compilada del VAE original. La salida es determinista (devuelve la media, no una muestra) y la resolución está fijada a 512×512. Según el autor, un mismo encoder sirve para SD 1.5, SD 2.1 (cuyo VAE encoder es idéntico byte a byte al de SD 1.5) y DreamShaper 8 (difiere un 0,13 % en el latente, 66 dB de PSNR tras decodificar). El decoder correspondiente no está aquí: va dentro del zip de cada modelo (`vae.bin`).

## Capacidades

- Codificación de imágenes a latentes: convierte una imagen RGB de 512×512 en un latente de 64×64×4 en el espacio del UNet de SD 1.x.
- Soporte de image-to-image: es la pieza que permite iniciar una generación a partir de una foto en los flujos de la app LATAS.
- Compatibilidad con varios checkpoints: SD 1.5, SD 2.1 y DreamShaper 8 con el mismo archivo.
- Ejecución en NPU Hexagon: inferencia acelerada en Snapdragon 8 Gen 2, 8 Gen 3, 8 Elite y 8 Elite Gen 5 mediante QNN.
- Salida determinista: devuelve la media latente, lo que simplifica la reproducibilidad del pipeline.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente, multilingüismo ni modalidades de audio o vídeo.

## Casos de uso

- Image-to-image en aplicaciones Android: la app LATAS descarga este binario la primera vez que el usuario envía una foto y lo carga en la NPU solo para esa operación, de forma que el coste de memoria es cero cuando no se usa image-to-image.
- Edición de fotos en el dispositivo: al codificar la foto en el latente del UNet, el pipeline puede aplicar un prompt y un strength de denoising para retocar, estilizar o variar la imagen sin salir del teléfono.
- Privacidad en el procesamiento local: al ejecutar el encoder en la NPU del propio dispositivo, la imagen no necesita enviarse a un servidor, lo que es adecuado para fotos personales.
- Integración en pipelines SD 1.x existentes: cualquier flujo que ya use el UNet y el decoder de SD 1.5 puede sustituir el encoder fp32 por este binario para la fase de codificación.
- Prototipado de despliegues QNN: los scripts de exportación y compilación del repositorio LATAS sirven de plantilla para llevar otros componentes de difusión a context binaries HTP.
- Reutilización multi-modelo: un único archivo cubre SD 1.5, SD 2.1 y DreamShaper 8, lo que reduce el tamaño de descarga y el mantenimiento de la app.
- Evaluación de cuantización en NPU móvil: permite medir el impacto de w8a16 y de la calibración min-max en la calidad final de la imagen generada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. El autor sí reporta una comprobación de calidad, medida en el simulador HTP x86 de Qualcomm (no en un teléfono) sobre 3 de las 32 muestras de calibración, con el binario de Hexagon v73 frente al encoder fp32:

| Metrica | Valor |
|---|---|
| Similitud coseno | 1,0000 |
| Error relativo | 0,9 %, 1,1 % y 0,8 % |
| Error absoluto maximo | 0,2-0,35 (sobre latentes con desviación estándar de aproximadamente 5) |
| PSNR tras decodificar (DreamShaper 8 frente a SD 1.5) | 66 dB |

Los binarios de v75, v79 y v81 se compilaron desde el mismo modelo cuantizado y no se ejecutaron en el simulador. Las muestras 0, 9 y 20 eran imágenes de calibración, por lo que la comprobación es optimista y no de validación cruzada.

## Requisitos de hardware

- NPU: obligatoria. Los binarios son context binaries de QNN para Hexagon v73 (Snapdragon 8 Gen 2, SM8550, soc id 43), v75 (8 Gen 3, SM8650, soc id 57), v79 (8 Elite, SM8750, soc id 69) y v81 (8 Elite Gen 5, SM8850, soc id 87).
- Runtime: requiere el runtime QNN de Qualcomm, que tiene su propia licencia y no se distribuye en el repositorio.
- VRAM: no aplica; el consumo es de memoria compartida del SoC y no se publica una cifra concreta.
- GPU de escritorio: no es el destino del artefacto. Solo puede probarse en el simulador HTP x86 de Qualcomm.
- Despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI; se carga desde la app LATAS o desde cualquier programa que use la API de QNN.
- Latencia y throughput: no disponibles. El autor indica explícitamente que ninguno de los binarios se ha ejecutado todavía en un teléfono.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jaygensi/sd-vae-encoder-npu` | Encoder VAE SD 1.x cuantizado w8a16 para NPU Hexagon | Context binary QNN por chip | CreativeML Open RAIL-M | Hugging Face, 0 descargas |
| VAE encoder de `stable-diffusion-v1-5/stable-diffusion-v1-5` | Encoder VAE SD 1.x en fp32 | safetensors / diffusers | CreativeML Open RAIL-M | Hugging Face, ampliamente usado |
| VAE encoder de `stabilityai/stable-diffusion-2-1` | Encoder VAE SD 2.x (idéntico byte a byte al de SD 1.5 según el autor) | safetensors / diffusers | CreativeML Open RAIL-M | Hugging Face |
| VAE encoder de DreamShaper 8 | Encoder VAE afinado (difiere un 0,13 % en el latente) | safetensors / diffusers | CreativeML Open RAIL-M | Hugging Face |

No hay datos de rendimiento comparativos publicados entre estas variantes en NPU; la única medida disponible es la del simulador HTP descrita arriba.

## Limitaciones y advertencias

- Ninguno de los cuatro binarios se ha ejecutado en un teléfono real; la única validación es en el simulador x86 de Qualcomm y sobre muestras que formaban parte de la calibración.
- Resolución fija de 512×512: no admite otras resoluciones sin recompilar el grafo.
- Salida determinista (media latente): no permite muestrear de la distribución latente.
- Solo codifica: hace falta el decoder del modelo correspondiente (`vae.bin`) para completar el pipeline.
- Dependencia de un chip concreto: un context binary no carga en otra generación de NPU; hay que elegir el archivo adecuado.
- Dependencia del runtime QNN de Qualcomm, con licencia propia y no incluida.
- Licencia CreativeML Open RAIL-M: el uso comercial está permitido, pero sujeto a las restricciones de uso del párrafo 5 y del anexo A, que deben transmitirse a cualquier tercero que reciba los archivos.
- La licencia AGPL v3 de LATAS no cubre estos archivos `.bin`; solo aplica al código de la app y a los scripts de conversión, y exige publicar el código si se modifica y se distribuye o se ofrece por red.
- Los derechos sobre las imágenes generadas no los reclaman los licenciantes, pero la responsabilidad de su uso recae en el usuario.
- Riesgo de sesgo heredado del VAE y de los modelos SD 1.x originales; no hay evaluación específica publicada.
- El autor advierte que la información de licencias no constituye asesoramiento legal.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jaygensi/sd-vae-encoder-npu
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Repositorio LATAS (app Android, motor y scripts de conversión): https://github.com/joglezn/LATAS
- Scripts de exportación y compilación: `tools/npu_finetune/export_vae_encoder.py` y `tools/npu_finetune/convert_quantize_compile.sh` (en el repositorio LATAS)
- Guía del proceso: `docs/npu-finetune.md` (en el repositorio LATAS)
- Licencia CreativeML Open RAIL-M: `LICENSE.txt` en el repositorio
- Licencia y aviso de LATAS: `LICENSE-LATAS-AGPL-3.0.txt` y `NOTICE-LATAS.txt` en el repositorio LATAS
- Licencia comercial de LATAS: `COMMERCIAL.md` en el repositorio LATAS
