# cyjin-yl/ScarletKc-3.0-Flash-FP8

## Resumen

ScarletKc-3.0-Flash-FP8 es una conversión a FP8 del modelo visión-lenguaje ScarletKc-3.0-Flash, un fine-tune multimodal desarrollado por KC a partir de un derivado de Qwen4-35B-A3B de Alibaba Cloud. Lo publica el usuario cyjin-yl en Hugging Face y su propósito es reducir el espacio de almacenamiento de los pesos en un 47,06 % respecto al checkpoint BF16 original, manteniendo el tokenizador, la plantilla de chat y la configuración de generación del modelo de partida. Está pensado para servir el modelo en infraestructuras con memoria limitada, como GPUs V100, sin necesidad de recurrir al checkpoint BF16 completo.

El modelo conserva la arquitectura Qwen4 MoE del original, con 56.823.261.843 parámetros totales almacenados en safetensors, y mantiene la capacidad multimodal image-text-to-text. La conversión cuantiza únicamente los expertos enrutados del MoE y la tabla PLE (per-layer embedding) a E4M3 en bloques de 128 × 128, mientras que las 220 matrices de atención y de expertos compartidos, el codificador visual y la cabeza de salida se copian en su precisión original. El resultado son 33 shards FP8 que suman 60.165.687.058 bytes.

Es relevante ahora porque demuestra un flujo de cuantización blockwise FP8 verificado con auditoría independiente y probado en despliegue real con vLLM en dos V100, un hardware que de otro modo no podría alojar el checkpoint BF16 de 113 GB. La licencia Apache 2.0 facilita su uso comercial, aunque la evaluación de calidad pareada BF16 frente a FP8 aún está pendiente según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), linaje Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (límite configurado en la verificación de serving) |
| Tipos de cuantizacion | FP8 E4M3 blockwise (bloques 128 × 128) en expertos enrutados y tabla PLE; resto de tensores en precisión original; cuantización dinámica de activaciones |
| Idiomas soportados | en, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards FP8, 60.165.687.058 bytes) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal con linaje directo de Qwen4-35B-A3B de Alibaba Cloud. KC produjo el fine-tune ScarletKc-3.0-Flash a partir de un derivado de OpenUncensored, y esta release de cyjin-yl solo cambia la representación de los pesos: mantiene los pesos, tokenizador, plantilla de chat y configuración de generación del checkpoint BF16 de origen (revisión `4ecb61b56eab4eea712ec308c71ba56848714ecd`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el fine-tune original.

La innovación técnica principal es el esquema de cuantización. Cada matriz gate, up y down de los expertos enrutados usa pesos E4M3 en bloques de 128 × 128, con un multiplicador de desquantización FP32 por bloque igual al mayor valor absoluto del bloque dividido por 448; los bloques totalmente a cero usan multiplicador uno. La tabla PLE usa valores E4M3 con un multiplicador BF16 compartido entre shards, redondeado a BF16 antes de codificar. Los 53.498.019.840 elementos convertidos a FP8 presentan un error relativo L2 de 0,02640 y un RMSE de 0,004066 frente a los valores de origen. Una auditoría independiente verificó los 1.256 tensores copiados en precisión original (6.650.484.216 bytes, incluidas las 220 matrices de atención y expertos compartidos en 40 capas principales) y reconstruyó los códigos FP8 a partir de 258.014.976 valores muestreados. El diseño sigue el layout de los modelos FP8 de Qwen y las referencias blockwise de RadixArk.

## Capacidades

- Generación de texto y razonamiento en inglés, chino y japonés.
- Comprensión de imagen y texto (pipeline image-text-to-text), con codificador visual incluido en el checkpoint.
- Conversación multi-turno con ventana de contexto configurable de hasta 262.144 tokens.
- Decodificación especulativa MTP: la verificación de serving usó cuatro tokens especulativos MTP.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio): no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPUs V100: el formato FP8 permite servir el modelo en dos V100 con tensor parallelism 2 y caché KV NVFP4, un escenario validado por el autor y que el checkpoint BF16 de 113 GB no permite.
- Asistencia multimodal en producción: el modelo acepta imagen y texto, por lo que puede integrarse en flujos de atención al cliente que reciban capturas, documentos escaneados o imágenes junto a la consulta.
- Procesamiento de documentos largos en chino y japonés: con 262.144 tokens de contexto configurado, puede resumir o extraer información de contratos, informes o hilos de correo extensos en los tres idiomas soportados.
- Inferencia con memoria restringida: los pesos PLE pueden residir en CPU, lo que libera VRAM de GPU para el resto de la red y permite ajustar el perfil de despliegue a hardware modesto.
- Servicio mediante API compatible con OpenAI: la verificación se realizó con un endpoint OpenAI-compatible de 1Cat-vLLM, lo que facilita sustituir un proveedor externo por este modelo autohospedado.
- Experimentación e investigación en cuantización: el release incluye resumen de cuantización y auditoría de tensores, útil para estudiar el impacto de FP8 blockwise en modelos MoE multimodales.
- Fine-tuning posterior sobre base cuantizada: al mantener licencia Apache 2.0 y pesos safetensors, puede servir como punto de partida para adaptaciones con requisitos de memoria reducidos, aunque la model card no documenta soporte de entrenamiento sobre FP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la evaluación de calidad pareada BF16 frente a FP8 está pendiente. Los únicos datos de rendimiento publicados son métricas de reconstrucción de la cuantización: error relativo L2 de 0,02640 y RMSE de 0,004066 sobre 53.498.019.840 elementos convertidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 60,2 GB en FP8, frente a 113,6 GB del checkpoint BF16 de origen.
- GPU recomendadas: no disponible en la información proporcionada. El autor verificó el despliegue en dos V100 con tensor parallelism 2.
- ¿Cabe en GPU consumer? No disponible. El tamaño de pesos FP8 (unos 60 GB) supera la VRAM de las GPU consumer habituales de 24 GB, aunque no se documenta un perfil de cuantización adicional (GGUF, AWQ) que lo reduzca.
- Opciones de despliegue: 1Cat-vLLM con endpoint compatible con OpenAI (verificado); vLLM estándar y otras herramientas no se mencionan en la información disponible.
- Configuración de serving verificada: tensor parallelism 2, cómputo FP16, límite de contexto de 262.144 tokens, caché KV NVFP4, cuatro tokens especulativos MTP y pesos PLE residentes en CPU.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScarletKc-3.0-Flash-FP8 (este) | 56.823.261.843 | 262.144 (configurado) | safetensors FP8, 60,2 GB | Apache 2.0 | Hugging Face, 0 descargas |
| ScarletKc-3.0-Flash (base BF16) | no disponible | no disponible | safetensors BF16, 113,6 GB | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 | no disponible | no disponible | safetensors FP8 | no disponible | Hugging Face |

La comparativa de rendimiento con alternativas no está disponible: no se han publicado benchmarks del modelo ni de sus comparables en la información proporcionada.

## Limitaciones y advertencias

- La evaluación de calidad pareada BF16 frente a FP8 está pendiente; el impacto de la cuantización en tareas multimodales y de razonamiento no está medido.
- Solo se declaran los idiomas inglés, chino y japonés; el rendimiento en castellano u otros idiomas no está documentado.
- El modelo desciende de un derivado de Qwen4-35B-A3B producido por OpenUncensored; no se detalla la composición del dataset de fine-tune ni posibles sesgos heredados.
- Riesgo de alucinación: no cuantificado en la información disponible, pero aplicable a cualquier modelo generativo de este tamaño.
- La verificación de serving se limitó a una respuesta correcta en un endpoint concreto; no hay datos de estabilidad, throughput ni latencia en producción.
- El repo tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe validación de la comunidad.
- Aunque la licencia es Apache 2.0, la model card remite a los avisos de atribución de los modelos upstream (Qwen y OpenUncensored); conviene revisar el fichero NOTICE antes de un uso comercial.
- La cuantización solo cubre expertos enrutados y tabla PLE; el resto de tensores mantiene la precisión original, de modo que el ahorro de memoria se concentra en esas partes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyjin-yl/ScarletKc-3.0-Flash-FP8
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Checkpoint de origen (revisión BF16): https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash/tree/4ecb61b56eab4eea712ec308c71ba56848714ecd
- Layout de referencia FP8 de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/tree/4d35041fcd017a5608bd83bb65388757919d029c
- Configuración blockwise FP8 de RadixArk: https://huggingface.co/RadixArk/glm47-flash-blockwise-fp8/blob/4b16c299a3a61346e6160be4bc967d11726b6a12/config.json
- Resumen de cuantización: https://huggingface.co/cyjin-yl/ScarletKc-3.0-Flash-FP8/blob/main/quantization-summary.json
- Licencia: https://huggingface.co/cyjin-yl/ScarletKc-3.0-Flash-FP8/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/cyjin-yl/ScarletKc-3.0-Flash-FP8/blob/main/NOTICE
