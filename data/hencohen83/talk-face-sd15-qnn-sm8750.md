# hencohen83/talk-face-sd15-qnn-sm8750

## Resumen

Talk face portrait models es un conjunto de binarios QNN HTP para la NPU Hexagon v79 del Snapdragon 8 Elite (SM8750), compilados con Qualcomm QAIRT 2.40.0.251030. Forma parte del pipeline de retrato en dispositivo de la aplicación Talk y ejecuta un Stable Diffusion 1.5 modificado con IP-Adapter y LCM-LoRA, junto con un segmentador MODNet para recorte de primer plano. No es un modelo de lenguaje: es un paquete de grafos de inferencia (UNet, codificador de imagen, VAE y MODNet) listos para cargar en el runtime QNN HTP 2.40 o 2.52.

El pipeline combina pesos de Realistic Vision V5.1 (50 % del UNet) y DisneyPixarCartoon768 (50 % del UNet y el VAE), con LCM-LoRA fusionado en el UNet para reducir pasos de muestreo, e IP-Adapter de cara completa para condicionar la identidad a partir de una imagen de referencia. El codificador de texto CLIP se usa una sola vez en escritura offline: los embeddings de prompt, los tokens incondicionales de IP-Adapter, el ruido de semilla y el planificador se distribuyen ya calculados dentro de `assets/`.

El repositorio ocupa 1,7 GB e incluye `manifest.json` con tamaños y SHA-256 de cada fichero. Está pensado para uso no comercial dentro de la aplicación Talk; el pipeline y las matemáticas son idénticos al conjunto CPU publicado en `hencohen83/talk-face-sd15-litert`, cuyo `litert_pipeline.py` sirve de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet + VAE) con IP-Adapter full-face y LCM-LoRA fusionado; segmentador MODNet; codificador de imagen OpenCLIP ViT-H/14 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion de imagen; resolucion de salida 512x512) |
| Tipos de cuantizacion | UNet e image_encoder: w8a16 (pesos 8 bits por canal, activaciones 16 bits); VAE encoder/decoder y MODNet: float16; sesgos a 32 bits |
| Idiomas soportados | no disponible (sin codificador de texto en tiempo de ejecucion) |
| Licencia | CreativeML OpenRAIL-M (componentes Apache-2.0 y MIT conservan sus licencias) |
| Formato de pesos | binarios de contexto QNN HTP (`.bin`) para SM8750 / Hexagon v79, exportados desde ONNX opset 17 con `--preserve_io` |

## Arquitectura y entrenamiento

El UNet opera sobre latentes de 64x64 (entrada `sample [1,4,64,64]`) y recibe tres condicionamientos: `timestep [1]`, `text_embeds [1,77,768]` e `ip_tokens [1,257,768]`. El codificador de imagen toma `pixel_values [1,3,224,224]` y produce los 257 tokens de IP-Adapter. El VAE codifica y decodifica imágenes de 512x512 con latentes de 64x64, y MODNet devuelve una máscara de 512x512 para separar el primer plano. Todos los tensores de entrada y salida mantienen el layout ONNX en float32, convertidos con `--preserve_io`.

Los pesos del UNet son una mezcla al 50 % entre Realistic Vision V5.1 y DisneyPixarCartoon768; el VAE proviene de DisneyPixarCartoon768. LCM-LoRA SD 1.5 está fusionado en el UNet para permitir muestreo con pocos pasos, y las capas de atención y proyección de IP-Adapter se incorporan para condicionar por identidad facial. La conversión se hizo con `qnn-onnx-converter` (`--act_bitwidth 16 --bias_bitwidth 32`; UNet y codificador de imagen con `--weights_bitwidth 8 --use_per_channel_quantization --use_dynamic_16_bit_weights`, calibrados con entradas capturadas del pipeline; VAE y MODNet con `--float_bitwidth 16`) y la compilación con `qnn-context-binary-generator` para SM8750. No se documenta entrenamiento adicional ni ajuste fino propio más allá de la fusión de LoRA y de los componentes citados.

## Capacidades

- Generacion de imagenes de retrato a 512x512 con identidad condicionada por una imagen de referencia mediante IP-Adapter.
- Estilizacion mixta realista y cartoon, resultado de la mezcla 50/50 de los dos checkpoints SD 1.5.
- Muestreo acelerado con LCM-LoRA fusionado, pensado para pocos pasos por imagen.
- Segmentacion de primer plano (matting) con MODNet para recortar la cara o el sujeto.
- Ejecucion en la NPU Hexagon v79 del Snapdragon 8 Elite mediante el runtime QNN HTP.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: no hay codificador de texto en tiempo de ejecucion.
- No soporta vision en el sentido de comprension multimodal: el codificador de imagen solo produce tokens de condicionamiento para IP-Adapter.

## Casos de uso

- Retrato en dispositivo dentro de la aplicacion Talk: el pipeline carga los binarios QNN en la NPU y genera la imagen sin salir del telefono, lo que evita enviar fotos personales a un servidor.
- Avatares personalizados a partir de una selfie: el codificador de imagen convierte la foto en 257 tokens de IP-Adapter que fijan la identidad en la generacion.
- Generacion de stickers o avatares con estetica cartoon: la mezcla con DisneyPixarCartoon768 y el VAE asociado producen un estilo estilizado coherente con el condicionamiento facial.
- Recorte y sustitucion de fondo: MODNet devuelve una mascara 512x512 que se puede usar para componer el retrato sobre un fondo nuevo.
- Demos moviles de bajo consumo: al ejecutarse en la NPU con pesos w8a16 y fp16, el paquete permite prototipar generacion de retratos en Android sin GPU de escritorio.
- Referencia para portar pipelines SD 1.5 a QNN: el repositorio documenta el mapeo de grafos, precisiones y ficheros de manifiesto, util para replicar la conversion a otros chips Snapdragon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon v79 (Snapdragon 8 Elite, SM8750); los binarios estan compilados especificamente para ese objetivo.
- Runtime QNN HTP 2.40 o 2.52, con las librerias `libQnnHtp.so`, `libQnnHtpV79Stub.so`, `libQnnHtpV79Skel.so` y `libQnnSystem.so`, que no se incluyen en el repositorio.
- Almacenamiento: 1,7 GB para el conjunto de binarios y assets.
- No cabe en GPU de escritorio ni en consumer GPU: el formato de contexto QNN no es ejecutable con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion | Contexto de texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hencohen83/talk-face-sd15-qnn-sm8750 | Binarios QNN HTP para NPU SM8750 | 512x512 | no aplica (embeddings precalculados) | CreativeML OpenRAIL-M | Hugging Face, 0 descargas, 0 likes |
| hencohen83/talk-face-sd15-litert | Pipeline CPU LiteRT equivalente | 512x512 | no aplica (embeddings precalculados) | CreativeML OpenRAIL-M | Hugging Face |
| SG161222/Realistic_Vision_V5.1_noVAE | Checkpoint SD 1.5 realista | 512x512 | 77 tokens CLIP | CreativeML OpenRAIL-M | Hugging Face |
| Yntec/DisneyPixarCartoon768 | Checkpoint SD 1.5 estilo cartoon | 768 | 77 tokens CLIP | CreativeML OpenRAIL-M | Hugging Face |

## Limitaciones y advertencias

- Uso previsto no comercial dentro de la aplicacion Talk; la licencia CreativeML OpenRAIL-M impone restricciones de uso que se heredan a cualquier derivado.
- Restricciones explicitas de OpenRAIL-M: no usar para vulnerar la ley, explotar o danar a menores, difundir desinformacion, generar informacion personal identificable con fines daninos, difamar, acosar, tomar decisiones automatizadas que afecten a derechos legales, discriminar, dar consejo medico ni para procesos judiciales, policiales o de inmigracion.
- Los componentes Apache-2.0 (IP-Adapter, MODNet) y MIT (OpenCLIP) mantienen sus propias licencias y avisos.
- Los binarios estan sujetos ademas a los terminos de Qualcomm para software compilado con QAIRT.
- Dependencia estricta de hardware y runtime: sin Snapdragon 8 Elite y sin las librerias QNN HTP v79 no se pueden ejecutar.
- Riesgo de alucinacion visual y de artefactos propios de SD 1.5, agravado por la cuantizacion w8a16 del UNet y del codificador de imagen.
- Sesgos de los checkpoints base (Realistic Vision V5.1 y DisneyPixarCartoon768) en representacion de personas y estilos, no evaluados en esta ficha.
- El codificador de texto no se distribuye: los prompts estan fijados en `assets/`, por lo que no hay generacion de texto libre en tiempo de ejecucion.
- No hay informacion sobre latencia, consumo energetico ni calidad medida en dispositivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hencohen83/talk-face-sd15-qnn-sm8750
- Conjunto CPU de referencia: https://huggingface.co/hencohen83/talk-face-sd15-litert
- Realistic Vision V5.1: https://huggingface.co/SG161222/Realistic_Vision_V5.1_noVAE
- DisneyPixarCartoon768: https://huggingface.co/Yntec/DisneyPixarCartoon768
- IP-Adapter: https://huggingface.co/h94/IP-Adapter
- LCM-LoRA SD 1.5: https://huggingface.co/latent-consistency/lcm-lora-sdv1-5
- OpenCLIP ViT-H/14: https://huggingface.co/laion/CLIP-ViT-H-14-laion2B-s32B-b79K
- MODNet: https://github.com/ZHKKKe/MODNet
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
