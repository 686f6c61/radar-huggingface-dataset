# Changlang1/minimax-h3-i8-turbo-fusion8-solvae-radiance

## Resumen
`Changlang1/minimax-h3-i8-turbo-fusion8-solvae-radiance` es una conversión y cuantización del modelo MiniMax-H3 (texto-imagen a vídeo), empaquetada en formato nativo del motor de inferencia Radiance (`.rad`). El repositorio contiene dos contenedores: una variante de "stock" del codificador de texto MiniMax-H3 y una segunda variante con un codificador de texto Qwen3-VL-32B heretic/abliterated para eliminar restricciones de contenido, junto con el tower de visión si está incluido en la versión actual. Ambos contenedores llevan el modelo de vídeo MiniMax-H3 cuantizado en I8, un LoRA "Turbo Fusion" de 8 pasos fusionado con fuerza 1 y un decodificador Sol-H3-VAE de 24 capas.

El Aviso de licencia es crítico: el modelo base MiniMax-H3 se distribuye bajo la "MiniMax H3 Community License Agreement", que restringe el territorio aplicable a nivel mundial **excluyendo la Unión Europea**, el Reino Unido, Corea del Sur y Estados Unidos, e incluye una política de uso aceptable. Esto condiciona radicalmente su uso y redistribución, especialmente en España.

El repositorio tiene 194,1 GB y está orientado a ejecución con Radiance; no emplea safetensors de Diffusers de forma estándar. Los archivos `.rad` suman 65.109.659.648 bytes cada uno (unos 60,63 GiB en pesos). La licencia se declara como "other" y remite a los términos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de generación de vídeo texto-imagen a vídeo (text-to-video / image-to-video) con decodificador VAE Sol-H3-VAE de 24 capas y codificador de texto Qwen3-VL-32B |
| Parametros totales | No disponible (00.000.000.000 bytes de pesos por contenedor; 2.810 pesos en el contenedor stock) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | I8 (cuantización de 8 bits del modelo de vídeo); codificador de texto stock en BF16; codificador heretic en INT8 ConvRot |
| Idiomas soportados | No disponibles |
| Licencia | MiniMax H3 Community License Agreement (licencia "other") |
| Formato de pesos | Contenedores nativos Radiance `.rad` (no son safetensors estándar de Diffusers); el LoRA Turbo Fusion proviene de un `.safetensors` |
| Tamaño del repositorio | 194,1 GB |
| Tipo de pipeline | `image-text-to-video` |
| Librería | Radiance |

## Arquitectura y entrenamiento
El modelo base es MiniMax-H3 de MiniMaxAI, orientado a generación de vídeo a partir de texto e imagen (`image-text-to-video`). Este repositorio no entrena el modelo desde cero, sino que realiza una cuantización en I8 y una conversión al formato `.rad` de Radiance empleando la receta `data/recipes/minimax-h3-i8.recipe` (34 reglas) con 151.669 tokens de vocabulario.

Se integran dos bloques adicionales:
- El LoRA **Turbo Fusion 8-step v1.0** (proveniente de LightX2V), que fusiona la destilación Ref2VA de LightX2V, el adaptador Flex Ref2VA de Pika y el Turbo v4 EMA de Larry. Se fusiona con fuerza 1 en 363 tensores y permite inferencia en 8 pasos.
- El decodificador **Sol-H3-VAE** (`sol_h3_vae.safetensors`, de Efficient-Large-Model), de 24 capas, superpuesto a través de las claves `vae.sol_decoder` y `vae.decoder_num_layers`.

El codificador de texto stock es el Qwen3-VL-32B del pipeline MiniMax-H3, con un tower de visión BF16 de 351 tensores (`model.visual.*`). La variante "abliterated" sustituye el codificador de texto por `qwen3vl_32b_minimax_h3_ultra_uncensored_heretic_int8_convrot.safetensors` y conserva el tower de visión mediante una copia safetensors para renombrar las claves `visual.*` a `model.visual.*`.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF/DPO a MiniMax-H3 en la documentación proporcionada.

## Capacidades
- Generación de vídeo a partir de texto (text-to-video) e imagen (image-to-video).
- Condición por imagen de referencia (`ref2vid`) en el contenedor uncensored, gracias al tower de visión Qwen3-VL.
- Inferencia en 8 pasos gracias al LoRA Turbo Fusion fusionado.
- Decodificación VAE específica para vídeo de 24 capas (Sol-H3-VAE).
- Variante "uncensored/abliterated" del codificador de texto para mitigar restricciones de contenido (sujeta a la licencia del modelo base).
- Procesamiento de imágenes mediante el tower de visión de Qwen3-VL (351 tensores BF16).
- No se indican capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas ni audio en la información disponible.

## Casos de uso
- Generación de vídeo a partir de texto con baja latencia en 8 pasos: apta para prototipado de escenas cortas donde la velocidad de inferencia es prioritaria sobre la calidad fina.
- Vídeo a partir de imagen de referencia (`ref2vid`): el contenedor uncensored incorpora el tower de visión Qwen3-VL y permite condicionar la generación por una imagen de entrada.
- Creación de contenido publicitario: generar clips breves a partir de descripciones textuales o una imagen producto, utilizando el decodificador Sol-H3-VAE.
- Integración en pipelines de Radiance: el formato `.rad` está pensado para el motor Radiance, por lo que encaja en flujos que ya usen sus recetas y kernels (`sol_*` en `libavx`, `libgeneric` y `libref`).
- Experimentación en investigación sobre cuantización I8 y fusión de LoRA: comparar el codificador stock frente al abliterated permite estudiar el efecto de la modificación en la generación de vídeo.
- Evaluación de la técnica "Sol-H3-VAE": el contenedor stock es la referencia oficial del Sol-VAE según el PR #1764 de Radiance, útil para investigadores que validen decodificadores destilados.
- Creación de dataset sintético de vídeo para tareas de investigación (con las limitaciones territoriales y de licencia indicadas).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma directa. Cada contenedor pesa ~60,63 GiB en pesos (65.109.659.648 bytes), lo que exige GPU con al menos 65-70 GiB de VRAM para cargar todo en memoria sin cuantización adicional.
- GPU que caben un contenedor completo: A100 80 GB, H100 80 GB, H200 141 GB. Una RTX 4090 (24 GB) no puede cargar el contenedor completo sin offload a CPU o fragmentación adicional.
- El repositorio total ocupa 194,1 GB en disco, por lo que se requiere almacenamiento de al menos 200 GB.
- Opciones de despliegue: solo Radiance (formato `.rad` nativo). No hay soporte indicado para vLLM, llama.cpp, Ollama o TGI, ya que el formato y los kernels `sol_*` son específicos de Radiance. Se requiere una versión del runtime Radiance con la declaración de decodificador `vae.sol_decoder` (24 bloques) y las operaciones `sol_*` en `libavx`, `libgeneric` y `libref`.
- Latencia y throughput estimados: no disponibles, aunque el LoRA Turbo Fusion reduce la inferencia a 8 pasos, lo que usualmente implica un coste mucho menor que un modelo no destilado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniMax-H3 original (`MiniMaxAI/MiniMax-H3`) | No disponible | No disponible | MiniMax H3 Community License Agreement | Hugging Face | Modelo base sin cuantizar ni LoRA |
| Este repositorio (stock) | ~60,63 GiB en pesos | No disponible | MiniMax H3 Community License Agreement | Hugging Face | Cuantizado I8, Turbo Fusion 8-step, Sol-H3-VAE |
| Este repositorio (abliterated) | ~60,63 GiB en pesos | No disponible | MiniMax H3 Community License Agreement | Hugging Face | Codificador Qwen3-VL-32B heretic + tower visión |
| LightX2V `Minimax-H3-Turbo-Fusion` | No disponible | No disponible | MiniMax H3 Community License Agreement | Hugging Face | Solo LoRA, no modelo completo |

## Limitaciones y advertencias
- Restricción territorial: la licencia MiniMax H3 Community License Agreement excluye explícitamente la Unión Europea (España incluida), el Reino Unido, Corea del Sur y Estados Unidos. No se puede usar legalmente en territorio español sin revisión jurídica previa.
- Política de uso aceptable: la licencia incorpora limitaciones sobre el uso permitido y prohíbe usar MiniMax-H3 o sus salidas para mejorar otros modelos de IA.
- Riesgo de difusión de contenido no deseado: la variante "abliterated/uncensored" elimina salvaguardas del codificador de texto; esto puede aumentar la probabilidad de generar contenidos problemáticos y, en cualquier caso, la licencia del modelo base sigue vigente.
- Licencia del codificador uncensored: el checkpoint `qwen3vl_32b_minimax_h3_ultra_uncensored_heretic_int8_convrot.safetensors` proviene de RunningHub y su model card no nombra una licencia concreta; solo indica que los derechos siguen al autor original o al modelo upstream (Qwen3-VL bajo Apache-2.0). Este punto debe verificarse antes de redistribuir.
- Dependencia de un runtime específico: los archivos `.rad` no son safetensors estándar y no funcionan en Diffusers, vLLM, TGI ni llama.cpp. Se necesita Radiance con las `sol_*` ops; otros kernels rechazan el modelo al arrancar.
- Arquitectura especializada: es un modelo de generación de vídeo, no de texto ni de razonamiento; no sirve para tareas de NLP general.
- Alucinaciones visuales y artefactos temporales: como cualquier modelo de vídeo, puede generar artefactos en frames y coherencia temporal limitada (no hay datos cuantitativos disponibles).
- Idiomas: no se especifican idiomas soportados, aunque el codificador Qwen3-VL-32B suele ser multilingüe.
- Estado del repositorio: 54 descargas y 1 like, con una corrección de un primer contenedor que omitió el tower de visión; la versión actual subida en diciembre de 2026 lo incluye, pero conviene confirmar el SHA256 correcto antes de descargar (los SHA están publicados en la model card).

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Changlang1/minimax-h3-i8-turbo-fusion8-solvae-radiance
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- LoRA Turbo Fusion: https://huggingface.co/lightx2v/Minimax-H3-Turbo-Fusion
- Sol-H3-VAE: https://huggingface.co/Efficient-Large-Model/Sol-H3-VAE
- Codificador heretic/abliterated: https://huggingface.co/RunningHubAI/rh-lsfqwen3vl-32b-minimax-h3-ultra-uncensored-heretic-int8-convrot.safetensors-checkpoint
- Proyecto original del codificador herético: https://www.runninghub.cn/model/public/2094817210962370562
- Motor de inferencia Radiance: https://codeberg.org/StillDeadcode/radiance
