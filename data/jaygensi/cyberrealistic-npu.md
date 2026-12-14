# jaygensi/cyberrealistic-npu

## Resumen

CyberRealistic NPU es una conversión del modelo de difusión CyberRealistic v9 (un fine-tune fotorrealista de Stable Diffusion 1.5) a binarios de contexto QNN para la NPU Hexagon de los chips Snapdragon recientes. Lo publica el usuario jaygensi en Hugging Face y está pensado para ejecutarse en el dispositivo, sin GPU dedicada, dentro de la app Android LATAS, aunque cualquier runtime QNN capaz de ejecutar la exportación oficial de SD 1.5 de Qualcomm puede cargar los mismos ficheros.

El modelo resuelve un problema de despliegue concreto: llevar generación de imagen texto-a-imagen de calidad fotorrealista a móviles con NPU, cuantizando pesos a 8 bits y activaciones a 16 bits mediante las herramientas QAIRT 2.51 de Qualcomm. Se distribuye un zip por generación de chip (SM8550, SM8650, SM8750, SM8850 y, de forma experimental, SM8845), ya que un binario de contexto solo carga en la generación de NPU para la que fue compilado. El repositorio ocupa 4,6 GB y la licencia es CreativeML Open RAIL-M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (UNet + CLIP text encoder + VAE decoder), exportada a ONNX y compilada a QNN HTP context binaries |
| Parametros totales | no disponible (modelo base SD 1.5; el repositorio no declara el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de CLIP (75 de texto util); resolución de imagen fija 512 x 512 |
| Tipos de cuantizacion | w8a16: pesos 8 bits por canal de salida, activaciones 16 bits en punto fijo; GPTQ en el UNet y 12 convoluciones sensibles mantenidas a 16 bits; embedding del text encoder en 16 bits |
| Idiomas soportados | no disponible (los prompts se procesan con CLIP, entrenado principalmente en inglés; la model card recomienda listas cortas de etiquetas) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | binarios QNN context (.bin): `text_encoder.bin`, `unet.bin`, `vae.bin`, empaquetados en zips por chip |

## Arquitectura y entrenamiento

El modelo es una conversión, no un entrenamiento nuevo. Parte de `CyberRealistic_V9_FP16.safetensors` de Cyberdelia (SHA-256 `22c789604729ed346f745497b99eb62df116e7b50f671e4edf4058d382b0a235`), un fine-tune fotorrealista de SD 1.5, y lo exporta a ONNX con entradas y salidas NHWC. El wrapper del VAE divide por el factor de escalado latente (0,18215) y mapea la salida a [0, 1]; la máscara causal de CLIP se pliega en constantes de -100.

La cuantización se realizó con QAIRT 2.51: calibración min-max sobre salidas del propio CyberRealistic (96 muestras de UNet, 64 con prompts de personas y el prompt negativo de la app), redondeo GPTQ de los pesos del UNet y conservación a 16 bits de las 12 convoluciones más sensibles. El text encoder es el propio del checkpoint (difiere del de SD 1.5 base, con similitud coseno por token de 0,95) y emite la última capa (clip skip 1). El VAE encoder del checkpoint es bit-idéntico al de SD 1.5, por lo que image-to-image puede usar el encoder compartido de SD 1.5. Los scripts de conversión están en el repositorio LATAS (`tools/npu_finetune/`).

## Capacidades

- Generación de imagen texto-a-imagen fotorrealista a 512 x 512 píxeles.
- Inferencia en NPU Hexagon de Snapdragon (sin GPU dedicada), con todos los tensores de entrada y salida en punto fijo de 16 bits.
- Classifier-free guidance mediante doble ejecución del UNet por paso (prompt y prompt negativo).
- Compatible con el sampler DPM++ 2M Karras sobre predicción epsilon, alrededor de 28 pasos y CFG 6,5.
- Prompts en formato de lista corta de etiquetas; CLIP solo lee los primeros 77 tokens del prompt y del prompt negativo.
- No soporta tool calling, agentes, visión de entrada, audio ni modos de razonamiento: es un pipeline de difusión puro.

## Casos de uso

- Generación de retratos y fotografía realista en móvil: la app LATAS usa los binarios en su opción "NPU CyberRealistic" para producir imágenes 512 x 512 sin conexión y sin GPU, aprovechando la NPU Hexagon del chip.
- Prototipado de apps Android de texto-a-imagen: cualquier desarrollador con un runtime QNN que ejecute la exportación oficial de SD 1.5 de Qualcomm puede cargar los tres binarios y obtener el mismo pipeline.
- Creación de avatares y contenido para redes desde el dispositivo: al ejecutarse localmente, las imágenes no salen del teléfono, lo que resulta adecuado para datos personales.
- Generación de fondos e ilustraciones bajo demanda en apps de edición: el modelo produce imágenes fotorrealistas con prompts de etiquetas cortas, integrables en flujos de edición con image-to-image usando el VAE encoder de SD 1.5.
- Evaluación de cuantización w8a16 en NPU: los binarios y las métricas publicadas (error relativo del UNet de 0,99 % a 2,73 % frente a fp32) sirven como referencia para medir el impacto de la cuantización en modelos de difusión.
- Investigación sobre despliegue en dispositivo: el repositorio LATAS incluye los scripts de exportación, calibración y compilación, útiles para replicar el pipeline con otros checkpoints de SD 1.5.
- Demostraciones offline en ferias o entornos sin red: al no requerir servidor, el modelo permite generar imágenes en un teléfono compatible sin conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (FID, CLIP score) en la información disponible. La model card sí aporta métricas de fidelidad frente al modelo fp32, medidas en el simulador HTP x86 de Qualcomm con los binarios v73 (SM8550); ninguno de los ficheros se ha ejecutado en un teléfono.

| Componente | Metrica | Valor |
|---|---|---|
| UNet | Error relativo vs fp32 (timesteps 299 / 37 / 3) | 0,99 % / 1,59 % / 2,73 % |
| UNet | Similitud coseno vs fp32 (timesteps 299 / 37 / 3) | 1,0000 / 0,9999 / 0,9996 |
| Text encoder | Similitud coseno media (peor caso) en 10 prompts | 0,994 (0,988) |
| VAE decoder | PSNR vs decoder fp32 en dos imágenes reservadas | 52,7 y 59,4 dB |
| Text encoder en SM8650, SM8750 y SM8850 | Similitud con v73 en 4 prompts | idéntica |

## Requisitos de hardware

- NPU Hexagon v73 (Snapdragon 8 Gen 2, SM8550), v75 (8 Gen 3, SM8650), v79 (8 Elite, SM8750) o v81 (8 Elite Gen 5, SM8850). El zip para SM8845 (soc 97) es experimental y nunca se ha ejecutado en dispositivo.
- Un binario de contexto solo carga en la generación de NPU para la que se compiló; no hay compatibilidad cruzada.
- No cabe en GPU de consumo ni en CPU convencional: requiere runtime QNN con soporte HTP.
- Despliegue mediante runtime QNN; la app LATAS incorpora su propio motor. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no aplicables a este pipeline).
- VRAM y memoria: no disponible. El repositorio completo ocupa 4,6 GB, pero el tamaño en memoria de cada zip no se detalla.
- Latencia y throughput: no disponibles; no se han hecho pruebas en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CyberRealistic NPU (este) | no disponible (base SD 1.5) | 77 tokens CLIP; 512 x 512 | QNN context binaries w8a16 | CreativeML Open RAIL-M | Hugging Face, 0 descargas |
| CyberRealistic v9 (original) | no disponible (base SD 1.5) | 77 tokens CLIP; 512 x 512 | safetensors fp16 | CreativeML Open RAIL-M / RAIL++-M segun el autor | Hugging Face (cyberdelia/CyberRealistic) |
| Exportacion oficial SD 1.5 de Qualcomm | no disponible | 77 tokens CLIP; 512 x 512 | QNN context binaries | CreativeML Open RAIL-M | Qualcomm AI Hub / QAIRT |

La diferencia clave frente al original es el formato y el destino: el checkpoint fp16 se ejecuta en GPU o CPU, mientras que esta versión solo corre en NPU Hexagon y con cuantización w8a16 que introduce pequeñas diferencias numéricas.

## Limitaciones y advertencias

- Ninguno de los binarios se ha ejecutado en un teléfono; todas las métricas provienen del simulador HTP x86 de Qualcomm. El zip SM8845 es explícitamente experimental y podría ser rechazado por el dispositivo (un binario SM8850 ya se ha visto rechazado en SM8845).
- Resolución fija de 512 x 512 y ventana de 77 tokens de CLIP: los prompts y prompts negativos largos se truncan a los 75 tokens de texto; hay que colocar lo importante al principio.
- La cuantización provoca diferencias de salida respecto al modelo fp32 (error relativo del UNet de hasta 2,73 % en el timestep 3).
- Riesgo de sesgos y de contenido inapropiado propio de los modelos de difusión entrenados con datos web; la licencia Open RAIL-M impone restricciones de uso.
- La procedencia de las partes fusionadas en el checkpoint original no se puede verificar desde fuera, según la propia model card.
- La model card de CyberRealistic declara `creativeml-openrail-m` en los metadatos pero menciona "CreativeML Open RAIL++-M" en el texto; el autor aplica el texto OpenRAIL-M. Ambas permiten uso comercial con restricciones.
- El modelo no está pensado para tareas de texto, código ni razonamiento: es exclusivamente texto-a-imagen.
- Repositorio con 0 descargas y 0 likes: sin validación de la comunidad ni soporte documentado más allá de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/jaygensi/cyberrealistic-npu
- Modelo base CyberRealistic: https://huggingface.co/cyberdelia/CyberRealistic
- Repositorio LATAS (scripts en `tools/npu_finetune/`, guía en `docs/npu-finetune.md`): no disponible como URL en la información proporcionada
