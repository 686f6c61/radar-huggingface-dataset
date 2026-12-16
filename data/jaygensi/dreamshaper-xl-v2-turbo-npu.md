# jaygensi/dreamshaper-xl-v2-turbo-npu

## Resumen
DreamShaper XL v2 Turbo NPU es una conversión de DreamShaper XL v2 Turbo (fine-tune de Stable Diffusion XL base 1.0) a binarios de contexto QNN para la NPU Hexagon de los Snapdragon recientes. Lo publica el usuario jaygensi en Hugging Face para la opción de imagen "NPU XL" de la aplicación Android LATAS, que carga los seis binarios con su propio motor (`npu_engine.cpp`, `sd_version = 3`).

El modelo resuelve la inferencia de SDXL en el móvil sin GPU dedicada: el UNet (2,6 B de parámetros) se divide en tres grafos a tamaño de UNet de SD 1.5, con tensores NHWC y encodings cuantizados por grafo. Se distribuye un zip por generación de Hexagon (SM8550, SM8650, SM8750, SM8850), ya que un binario de contexto solo carga en la NPU para la que fue compilado.

Es relevante porque demuestra una ruta práctica de despliegue de difusión de 768 px en NPU móvil con cuantización w8a16 y un contrato de inferencia documentado. Aun así, el propio autor advierte de que los binarios no se han ejecutado todavía en un teléfono: las comprobaciones se hicieron en el simulador HTP x86 de Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion XL (UNet + doble text encoder CLIP ViT-L/14 y OpenCLIP ViT-bigG/14 + VAE), exportada a grafos QNN |
| Parametros totales | UNet: 2,6 B (el resto de componentes no se detalla) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (texto limitado a 77 tokens por encoder) |
| Tipos de cuantizacion | w8a16 (entradas y salidas en punto fijo de 16 bits uint16 con escala y offset; ids de token en int32) |
| Idiomas soportados | no disponible |
| Licencia | openrail++ |
| Formato de pesos | binarios de contexto QNN (`.bin`), un zip por chip (SM8550, SM8650, SM8750, SM8850) |
| Resolucion de salida | 768 x 768 |
| Tamano del repo | 29,8 GB |
| Modelo base | Lykon/dreamshaper-xl-v2-turbo |

## Arquitectura y entrenamiento
La arquitectura es la de SDXL: UNet con bloques de atención y cross-attention al texto, dos encoders de texto (CLIP ViT-L/14 de 768 dimensiones y OpenCLIP ViT-bigG/14 de 1280) y un VAE decodificador. Para NPU, el UNet se corta en tres grafos en fronteras de bloque (`unet_1.bin`, `unet_2.bin`, `unet_3.bin`) con tensores NHWC en los cortes, pasados por nombre entre grafos; como los encodings de los tensores de corte difieren entre grafos, el runtime debe des-cuantizar y re-cuantizar. Los dos text encoders y el VAE son grafos independientes (`text_encoder.bin`, `text_encoder_2.bin`, `vae.bin`).

No hay información sobre el entrenamiento del modelo base en la documentación proporcionada (tokens, dataset, RLHF/DPO). Sí se documenta el proceso de conversión: exportación desde pesos diffusers a ONNX, cuantización w8a16 y compilación HTP por generación de Hexagon. La release del 25 de noviembre de 2026 recalibró las activaciones del UNet en timesteps equiespaciados (hasta t ~ 125 para 4, 6 y 8 pasos). El esquema recomendado es DPM++ 2M SDE sobre la tabla sigma de SD con schedule Align Your Steps (AYS) de NVIDIA (6 pasos: 999, 754, 502, 260, 100, 13), CFG 2 y entre 4 y 8 pasos; se desaconseja Karras por halos neón a pocos pasos.

## Capacidades
- Generación de texto a imagen (text-to-image) a 768 x 768 píxeles.
- Inferencia en NPU Hexagon de Snapdragon mediante binarios QNN, con seis grafos encadenados.
- Cuantización w8a16 con escalas y offsets por tensor, compatible con el motor de la app LATAS.
- Sampling rápido: 4 a 8 pasos con CFG 2 (la app usa 6 pasos).
- Contrato de entrada/salida documentado (tokens, embeddings, time_ids, latentes) para integrarlo en runtimes propios.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la generación de imagen.

## Casos de uso
- Generación de imágenes en móvil sin GPU: la app LATAS usa el modelo como opción "NPU XL" para crear imágenes de 768 px aprovechando la NPU Hexagon en lugar de la CPU o la GPU integrada.
- Integración en aplicaciones Android con motor propio: cualquier programa que ejecute binarios QNN y respete el contrato (tokens, `text_emb`, `text_embeds`, `time_ids`, latentes) puede cargar los seis `.bin` y generar imágenes.
- Prototipado de difusión en dispositivo: permite probar SDXL en un Snapdragon de gama alta con 4-8 pasos y CFG 2, útil para demos y validación de experiencias móviles.
- Aplicaciones de edición o filtros creativos: al ser un fine-tune de SDXL orientado a estética generalista, sirve para generar ilustraciones y fondos bajo demanda en el dispositivo.
- Evaluación de pipelines QNN: los binarios y su contrato sirven como referencia para comparar el rendimiento de la NPU Hexagon frente a CPU/GPU en tareas de difusión.
- Despliegue offline con privacidad: al ejecutarse localmente en el teléfono, no requiere enviar prompts a servicios en la nube.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta comprobaciones en el simulador HTP x86 de Qualcomm: el error del UNet frente a fp32 es del 1,9 % en t = 13, del 1,0 % en t = 53 y 116 (un latente), y los tres grafos del UNet se encadenaron en los timesteps del schedule de 4 pasos para SM8550. No hay mediciones de latencia ni throughput en teléfono.

## Requisitos de hardware
- NPU Hexagon de Snapdragon 8 Gen 2 (SM8550, v73), 8 Gen 3 (SM8650, v75), 8 Elite (SM8750, v79) o 8 Elite Gen 5 (SM8850, v81); cada zip solo carga en la generación para la que se compiló.
- Tamaño de cada zip: aproximadamente 3,7 GB (los archivos difieren hasta un 9 % entre chips, sobre todo el VAE).
- No cabe en GPU de consumo: está pensado exclusivamente para NPU móvil; no se documenta ejecución en A100, H100 ni RTX.
- Despliegue: motor propio de la app LATAS (`npu_engine.cpp`, `sd_version = 3`) o cualquier runtime que ejecute binarios de contexto QNN y siga el contrato de tensores.
- Latencia y throughput: no disponibles (no se ha ejecutado en un teléfono).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DreamShaper XL v2 Turbo NPU | UNet 2,6 B | 77 tokens de texto | Binarios QNN w8a16 | openrail++ | Hugging Face (jaygensi) |
| DreamShaper XL v2 Turbo | no disponible | 77 tokens de texto | Safetensors (diffusers) | openrail++ | Hugging Face (Lykon) |
| Stable Diffusion XL base 1.0 | UNet 2,6 B | 77 tokens de texto | Safetensors | CreativeML Open RAIL++-M | Hugging Face (stabilityai) |

La diferencia principal frente a los dos modelos de la tabla es el formato: los originales se ejecutan en GPU con pesos en punto flotante, mientras que esta versión está cuantizada a w8a16 y compilada para NPU Hexagon, con la contrapartida de estar atada a una generación concreta de Snapdragon.

## Limitaciones y advertencias
- Ninguno de los binarios se ha ejecutado todavía en un teléfono; las comprobaciones se hicieron en el simulador HTP x86 de Qualcomm.
- Los binarios de SM8650, SM8750 y SM8850 no se simularon en esta release; solo se validó SM8550.
- Un binario de contexto solo carga en la NPU para la que fue compilado: no hay portabilidad entre chips.
- Solo funciona a 768 x 768 píxeles.
- El contrato de tokens es estricto: `text_encoder` rellena con 49407 y `text_encoder_2` con 0; cualquier discrepancia altera la atención del UNet.
- Los tensores de corte entre grafos tienen encodings distintos, por lo que el runtime debe des-cuantizar y re-cuantizar; un runtime que no lo haga producirá resultados incorrectos.
- No se recomienda el schedule Karras a pocos pasos (halos neón); el fallback de timesteps equiespaciados es aceptable.
- Licencia openrail++: impone restricciones de uso comercial y obliga a declarar las modificaciones (el autor indica que los archivos son versiones modificadas del modelo original).
- Riesgo de sesgos y alucinaciones visuales propio de los modelos de difusión: no se documentan análisis específicos.
- Idiomas soportados: no disponibles; los prompts están limitados a 77 tokens por encoder.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jaygensi/dreamshaper-xl-v2-turbo-npu
- Modelo base: https://huggingface.co/Lykon/dreamshaper-xl-v2-turbo
- Stable Diffusion XL base 1.0: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Aplicación LATAS (Android, mencionada en la model card): no disponible como enlace en la información proporcionada
