# AI-KSK/qwen21-controlnet-turbo-fix-316

## Resumen
AI-KSK/qwen21-controlnet-turbo-fix-316 es un repositorio de flujos de trabajo (workflows) para ComfyUI, no un modelo de pesos. Lo publica el usuario AI-KSK como episodio 316 de su serie y reune cuatro exportaciones JSON orientadas a experimentos de generación y edición de imagen con los modelos Qwen-Image 2.1: una parrilla de parámetros Depth (316 nodos), un grafo ControlNet Union con máscara (265 nodos), una comparativa Turbo (291 nodos) y una comparativa de Detail-Fix (39 nodos).

El paquete no entrena ni redistribuye pesos: los grafos referencian por nombre de fichero modelos de terceros (Qwen-Image 2.1, ControlNet Union, Depth Anything V2, LoRAs Turbo y Detail-Fix, codificadores Qwen3-VL 8B, VAE). Su valor es la configuración concreta de nodos, ajustes y resultados registrados, con 911 nodos analizados en total.

Es relevante para desarrolladores que quieran reproducir o adaptar pipelines de ControlNet, upscaling y Turbo en ComfyUI sobre Qwen-Image 2.1 sin partir de cero, aunque la reproducibilidad depende estrictamente de los nombres de fichero y de la versión de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de grafos ComfyUI sobre modelos Qwen-Image 2.1 (no redistribuye pesos) |
| Parametros totales | No disponible (los pesos de terceros referenciados no se especifican en el repositorio) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos referencian ficheros bf16, fp8_scaled e int8_convrot de terceros) |
| Idiomas soportados | en, zh (etiquetas de la model card) |
| Licencia | Apache-2.0 para el contenido del repositorio (grafos y notas); los modelos referenciados tienen sus propios términos |
| Formato de pesos | No aplica: el repo contiene 4 ficheros JSON de workflow y 4 imágenes de portada; tamaño del repo 0.0 GB |

## Arquitectura y entrenamiento
El repositorio no contiene un modelo entrenado. Lo que distribuye son cuatro grafos ComfyUI construidos sobre los modelos de imagen Qwen-Image (Qwen-Image-Edit), de terceros. La composición de nodos de los grafos analizados es: `PreviewImage` ×127, `VAEDecode` ×109, `QwenImage21UnionApply` ×84, `KSampler` ×76, `PrimitiveNode` ×60 y `PrimitiveStringMultiline` ×40, además de 21 nodos de carga de LoRA.

Los ficheros de peso referenciados por nombre exacto dentro de los grafos son `Qwen-Image-2.1-Fun-Controlnet-Union-ComfyUI.safetensors`, `Qwen-Image_2.1.safetensors`, `depth_anything_v2_vitb.pth`, `qwen2.1-detail-fix-opinionated-v1.0.safetensors`, `qwen3vl_8b_fp8_scaled.safetensors`, `qwen3vl_8b_int8_convrot.safetensors`, `qwen_image_2.1_bf16.safetensors`, `qwen_image_2.1_turbo_lora_avg_rank_178_bf16.safetensors` y `qwen_image_2.1_vae_bf16.safetensors`. No hay información sobre entrenamiento, dataset ni técnicas de optimización más allá del uso de LoRAs Turbo y Detail-Fix y de una etapa dedicada de upscale/restore.

## Capacidades
- Generación y edición de imagen a partir de prompts de texto e imágenes de entrada, con salida en PNG.
- Control de profundidad mediante Depth Anything V2 y una parrilla de 75 configuraciones de parámetros.
- ControlNet Union con 8 modalidades de control de imagen combinadas con repintado por máscara (inpainting localizado).
- Aceleración mediante LoRA Turbo con comparativa de 8 pasos frente a 25 pasos del modelo original (11 grupos de comparación).
- Etapa de arreglo de detalle orientada a corregir artefactos de alta frecuencia y "sabor" de imagen generada.
- Carga de LoRA intercambiable sin recablear el grafo (21 nodos loader).
- Etapa de upscale/restore dedicada.
- Etiquetas de idioma en y zh declaradas en la model card.

## Casos de uso
- Reproducción de experimentos de ControlNet Union: abrir el grafo de 265 nodos y ejecutar las 8 variantes de control con máscara para evaluar la fidelidad estructural frente a la imagen de referencia.
- Repintado localizado en edición de imagen: usar el grafo ControlNet Union + Mask para modificar regiones concretas sin afectar al resto del encuadre, útil en retoque y composición.
- Barrido de parámetros de profundidad: el grafo de 316 nodos permite comparar 75 combinaciones de Depth para encontrar la configuración de control más estable en un caso dado.
- Evaluación de velocidad y calidad: el grafo Turbo (291 nodos) compara generación en 8 pasos con LoRA Turbo frente a 25 pasos del modelo original, adecuado para decidir el compromiso latencia/calidad en producción.
- Pipeline de restauración y mejora de detalle: el grafo Detail-Fix (39 nodos) se puede encadenar tras una generación para corregir artefactos de alta frecuencia antes de entregar la imagen.
- Base para desarrollo de flujos propios: los 21 nodos de carga de LoRA y la estructura modular permiten reutilizar los grafos como plantilla en ComfyUI y adaptarlos a otros estilos o modelos de imagen.
- Documentación de ingeniería: el repositorio conserva los grafos tal como se ejecutaron, con los ajustes que fallaron, lo que sirve como referencia de depuración para equipos que montan pipelines similares.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio indica explícitamente que no publica mediciones de tiempo de reloj (wall-clock) y que el rendimiento depende de GPU, resolución, número de pasos y ajustes de offload.

## Requisitos de hardware
- VRAM estimada: no disponible en el repositorio. Depende de los pesos Qwen-Image 2.1 referenciados (variantes bf16, fp8_scaled e int8_convrot), de la resolución y del número de pasos.
- GPU recomendadas: no disponible. El repositorio no especifica hardware de referencia.
- Cabida en GPU de consumo: no disponible; los grafos incluyen ajustes de offload, lo que sugiere ejecución en equipos con VRAM limitada, pero no se confirma.
- Opciones de despliegue: ComfyUI (build reciente) con las extensiones ComfyUI-Easy-Use y rgthree-comfy, más las versiones ejecutables alojadas en RunningHub enlazadas en la ficha original.
- Latencia y throughput: no disponible; el repositorio no publica cifras.

## Comparativa con modelos similares
No disponible: el repositorio es un paquete de grafos ComfyUI, no un modelo con alternativas directas comparables en parámetros o contexto. Como referencia, los propios grafos comparan internamente Qwen-Image 2.1 en modo Turbo (8 pasos) frente al modo original (25 pasos) y distintas configuraciones de ControlNet Union, sin cifras publicadas.

## Limitaciones y advertencias
- Los grafos resuelven los pesos por nombre exacto de fichero; si los ficheros se renombran o se mueven de subcarpeta, los loaders fallan (de forma silenciosa o ruidosa según el nodo).
- La mancomunación de varios LoRA multiplica su efecto en lugar de mezclarlo; conviene cargar un solo movimiento o estilo cada vez.
- Los resultados dependen del hardware y de la versión: un grafo puede funcionar en un build de ComfyUI y fallar en otro sin cambios en el JSON.
- No se redistribuyen los pesos de terceros; los términos de uso de los modelos Qwen-Image 2.1, ControlNet Union, Depth Anything V2 y los LoRAs son los de sus respectivos autores y deben revisarse antes de uso comercial.
- La licencia Apache-2.0 declarada cubre únicamente el contenido del repositorio (grafos y notas).
- El repositorio no aporta métricas objetivas de calidad ni de velocidad; las portadas son fotogramas de la ejecución registrada, no resultados verificables de forma independiente.
- No se especifican contextos, arquitectura ni cuantizaciones propias porque el paquete no contiene modelo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/AI-KSK/qwen21-controlnet-turbo-fix-316
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/qwen21-controlnet-turbo-fix-316
- Recorrido en Bilibili (chino): https://www.bilibili.com/video/BV14zp96REo9/
- Recorrido en YouTube: https://www.youtube.com/watch?v=4YEU8Ui6u1w
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2109245912181723138?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2109546981524860930?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2109547621848211457?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2109547716111060993?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2109547723891503105?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2109549130926755842?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/44e9d42726f2
- Paquete en Quark drive: https://pan.quark.cn/s/9ec095b95838
