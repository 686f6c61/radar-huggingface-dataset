# jaygensi/dreamshaper-8-npu-sm8550

## Resumen

DreamShaper 8 para NPU Snapdragon es una conversión del modelo de difusión DreamShaper 8 (fine-tune de Stable Diffusion 1.5 creado por Lykon) a binarios de contexto QNN para la NPU Hexagon de los chips Snapdragon recientes. Lo desarrolla el autor jaygensi y está pensado para la opción de imagen "NPU DreamShaper" de la aplicación Android LATAS, que carga los binarios con su propio motor. Cualquier runtime QNN capaz de ejecutar la exportación oficial de SD 1.5 de Qualcomm puede cargarlos del mismo modo.

El modelo no es un transformer de lenguaje sino un pipeline text-to-image completo: incluye el codificador de texto CLIP, la UNet y el decodificador VAE, cada uno compilado como un binario de contexto HTP independiente. Al ser binarios de contexto, cada uno solo carga en la generación de NPU para la que fue compilado, de ahí que se distribuya un zip por chip (SM8550, SM8650, SM8750, SM8850 y un SM8845 experimental).

Su relevancia es práctica: permite ejecutar generación de imágenes de 512 × 512 en la NPU de un teléfono Snapdragon sin depender de la GPU ni de la nube, con cuantización 8 bits en pesos y 16 bits en activaciones. El repositorio ocupa 6,6 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet + CLIP ViT-L/14 + VAE), exportada a ONNX y compilada a binarios de contexto QNN HTP |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de texto de 77 tokens CLIP |
| Tipos de cuantizacion | pesos 8 bits por canal de salida (GPTQ en UNet), activaciones 16 bits, embeddings del text encoder a 16 bits, 12 convoluciones del UNet en 16 bits |
| Idiomas soportados | no disponible (el prompt depende del tokenizador CLIP de SD 1.5, predominantemente ingles) |
| Licencia | CreativeML Open RAIL-M (con aviso MIT para el text encoder CLIP) |
| Formato de pesos | binarios de contexto QNN (`.bin`) empaquetados en zip por chip; entradas y salidas en punto fijo de 16 bits |

## Arquitectura y entrenamiento

La base es DreamShaper 8, un fine-tune de Stable Diffusion 1.5, que a su vez es una red de difusión latente con UNet, codificador de texto CLIP ViT-L/14 y decodificador VAE. La conversión parte de los pesos de diffusers y los exporta a ONNX con entradas y salidas en formato NHWC; el wrapper del VAE divide por el factor de escala latente y mapea la salida a [0, 1], y la máscara causal de CLIP se pliega en constantes de -100.

La cuantización se realizó con las herramientas QAIRT 2.51 de Qualcomm: pesos de 8 bits por canal de salida, activaciones de 16 bits y calibración min-max sobre salidas del propio DreamShaper. En la UNet los pesos se redondearon con GPTQ y las 12 convoluciones más sensibles se mantuvieron en 16 bits; en el codificador de texto las tablas de embedding son de 16 bits. Los binarios se compilaron para Hexagon v73, v75, v79 y v81. Según el autor, en el simulador HTP x86 y con prompts no usados en calibración, el error relativo de la UNet frente a fp32 es del 0,9-2,7 % según el timestep, la similitud coseno media del text encoder es 0,991 y las imágenes del VAE quedan en 53-56 dB PSNR respecto al decodificador fp32 (error medio 0,3/255). No hay datos de entrenamiento adicionales: es una conversión, no un reentrenamiento.

## Capacidades

- Generación de imágenes text-to-image a 512 × 512 exclusivamente.
- Clasificador libre de guiado (CFG) ejecutando la UNet dos veces por paso (prompt y prompt negativo).
- Codificación de prompts de hasta 77 tokens CLIP, con relleno mediante el id 49407.
- Entrada y salida en punto fijo de 16 bits con escalas y offsets almacenados en los binarios.
- Ejecución en la NPU Hexagon de Snapdragon 8 Gen 2, 8 Gen 3, 8 Elite, 8 Elite Gen 5 y, de forma experimental, 8 Gen 5.
- Integración con la app Android LATAS mediante su propio motor de inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras modalidades (audio, vídeo).

## Casos de uso

- Generación de imágenes en el dispositivo sin conexión: la app carga los binarios en la NPU y produce imágenes de 512 × 512 sin enviar prompts a la nube, útil para privacidad y para entornos sin red.
- Prototipado de pipelines de difusión en móvil: sirve para validar el rendimiento de la NPU Hexagon frente a la GPU en tareas de difusión latente antes de invertir en un pipeline propio.
- Aplicaciones de creatividad móvil: integración en editores o apps de diseño Android que necesiten generar ilustraciones o variaciones a partir de texto con latencia local.
- Investigación sobre cuantización en NPU: los binarios y los scripts de conversión permiten estudiar el impacto de w8a16 con GPTQ y capas selectivas en 16 bits sobre la calidad de salida.
- Benchmarking de hardware: comparar tiempos de inferencia entre generaciones de Snapdragon (v73, v75, v79, v81) usando el mismo modelo cuantizado.
- Base para fine-tunes o conversiones propias: al derivar de DreamShaper 8 y SD 1.5, el flujo de exportación se puede reutilizar con otros modelos de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (FID, CLIP score, etc.) en la información disponible. El autor solo reporta métricas de fidelidad frente a fp32 medidas en el simulador HTP x86 de Qualcomm:

| Metrica | Valor |
|---|---|
| Error relativo de la UNet vs fp32 | 0,9-2,7 % segun timestep |
| Similitud coseno media del text encoder | 0,991 |
| PSNR del VAE vs decodificador fp32 | 53-56 dB (error medio 0,3/255) |

No hay datos de latencia ni throughput en dispositivo; el autor indica que ninguno de los binarios se ha ejecutado todavía en un teléfono.

## Requisitos de hardware

- NPU Hexagon de Snapdragon: v73 (8 Gen 2 / SM8550), v75 (8 Gen 3 / SM8650), v79 (8 Elite / SM8750), v81 (8 Elite Gen 5 / SM8850) y v81 con soc id 97 (8 Gen 5 / SM8845, experimental).
- No se ejecuta en GPU ni CPU genéricas: requiere el runtime QNN de Qualcomm, que tiene su propia licencia y no se incluye en el repositorio.
- El zip correspondiente a cada chip contiene `text_encoder.bin`, `unet.bin`, `vae.bin` y los ficheros de licencia; el repositorio completo ocupa 6,6 GB.
- No cabe en GPU de consumo ni en hardware x86 convencional; la validación se hizo sobre el simulador HTP x86 de Qualcomm.
- Opciones de despliegue: app LATAS (AGPL v3) o cualquier runtime QNN compatible con la exportación oficial de SD 1.5 de Qualcomm.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DreamShaper 8 NPU SM8550 (este) | no disponible | 512 × 512, 77 tokens CLIP | binarios QNN por chip | CreativeML Open RAIL-M | Hugging Face, 0 descargas |
| DreamShaper 8 original (Lykon) | no disponible | 512 × 512, 77 tokens CLIP | safetensors / diffusers | CreativeML Open RAIL-M | Hugging Face, ampliamente usado |
| Stable Diffusion 1.5 | no disponible | 512 × 512, 77 tokens CLIP | safetensors, GGUF, ONNX | CreativeML Open RAIL-M | Hugging Face y multiples runtimes |
| Exportacion SD 1.5 de Qualcomm (QAIRT) | no disponible | 512 × 512 | binarios QNN | licencia de Qualcomm | SDK QAIRT |

La diferencia principal frente a las alternativas es el formato: los binarios QNN solo cargan en la generación de NPU para la que se compilaron, mientras que el modelo original y SD 1.5 se ejecutan en GPU, CPU o NPU mediante runtimes genéricos.

## Limitaciones y advertencias

- Ninguno de los binarios se ha ejecutado en un dispositivo real; la validación se limita al simulador HTP x86 de Qualcomm.
- Un binario de contexto solo carga en la generación de NPU para la que fue compilado; no hay portabilidad entre chips.
- El zip de SM8845 es experimental, compilado para soc 97, nunca ejecutado y con la UNet sin las capas de 16 bits.
- Solo admite resolución 512 × 512 y prompts de hasta 77 tokens CLIP.
- La cuantización w8a16 introduce diferencias frente a fp32 (error relativo de hasta 2,7 % en la UNet), por lo que la calidad de salida no es idéntica al modelo original.
- Riesgo de sesgos y alucinaciones visuales heredado de Stable Diffusion 1.5 y de los datos de entrenamiento de DreamShaper 8; no disponible el detalle de composición del dataset.
- La licencia CreativeML Open RAIL-M permite uso comercial pero impone las restricciones de uso del párrafo 5 y el Anexo A, que deben transmitirse a cualquier tercero que reciba los ficheros.
- El uso de los ficheros en un programa propio solo queda sujeto a Open RAIL-M; la AGPL v3 de LATAS aplica únicamente si se integra su código (motor o scripts de conversión).
- Ejecutar los binarios requiere el runtime QNN de Qualcomm, con licencia propia no incluida en el repositorio.
- El repositorio no registra descargas ni likes, por lo que no hay validación de la comunidad sobre su funcionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaygensi/dreamshaper-8-npu-sm8550
- Modelo base DreamShaper 8: https://huggingface.co/Lykon/dreamshaper-8
- Repositorio LATAS (app, motor y scripts de conversion): https://github.com/joglezn/LATAS
- Guia de conversion NPU en LATAS: `docs/npu-finetune.md` dentro del repositorio LATAS
- Scripts de conversion: `tools/npu_finetune/` dentro del repositorio LATAS
- Licencia comercial de LATAS: `COMMERCIAL.md` dentro del repositorio LATAS
