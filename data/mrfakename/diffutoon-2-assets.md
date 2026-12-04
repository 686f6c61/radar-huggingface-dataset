# mrfakename/diffutoon-2-assets

## Resumen

Diffutoon-2 assets es un repositorio de pesos preparados específicamente para alimentar el Space de demostración Diffutoon-2, una aplicación de video-to-video (estilización de vídeo a estilo anime o cartoon) construida sobre el transformer MiniMax H3. Lo publica mrfakename y no es un modelo entrenado desde cero, sino un paquete de artefactos derivados: el transformer FL2VA de MiniMax H3 con un LoRA Turbo de 4 pasos fusionado y cuantizado a int8, dos ControlNets de Diffutoon-2 (línea y color) también en int8, y un fichero de embeddings de prompts para los estilos predefinidos del Space.

El problema que resuelve es práctico: empaquetar en un formato ligero y desplegable los componentes necesarios para ejecutar Diffutoon-2 sobre MiniMax H3 sin arrastrar los pesos originales en bf16. La cuantización weight-only int8 reduce el peso del transformer, que se distribuye en shards de 5 GB, y el LoRA Turbo permite inferencia en 4 pasos, lo que abarata mucho el coste por clip de vídeo.

Es relevante ahora porque MiniMax H3 es un modelo base multimodal reciente y Diffutoon-2 es la cadena de estilización de vídeo de DiffSynth-Studio; este repositorio es la pieza que hace que esa combinación sea ejecutable en un Space público. Conviene subrayar que el repositorio no contiene un modelo autónomo: es un conjunto de assets con una licencia comunitaria heredada (MiniMax H3 Community License) y sin model card técnica propia más allá de la descripción de ficheros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (MiniMax H3, variante FL2VA) con LoRA Turbo fusionado; ControlNets auxiliares |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Weight-only int8 (escala simétrica absmax/127 por canal de salida, fp32), dequantizada a bf16 en uso; algunas capas permanecen en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (license: other) |
| Formato de pesos | safetensors (int8 + escalas; shards de 5 GB) y JSON de metadatos |
| Tamaño del repositorio | 46,8 GB |
| Pipeline | video-to-video |
| Modelos base | MiniMaxAI/MiniMax-H3, lightx2v/Minimax-h3-Turbo, ml-resources/Diffutoon-2 |

## Arquitectura y entrenamiento

El componente principal es el transformer de difusión de MiniMax H3 en su variante FL2VA, al que se le ha fusionado el LoRA `minimax_h3_fl2v_turbo_4step_v1.0_768p_bf16` de lightx2v/Minimax-h3-Turbo. Ese LoRA habilita muestreo en 4 pasos a 768p, lo que sustituye el esquema de decodificación por difusión estándar de muchos pasos por uno mucho más corto. Sobre ese modelo fusionado se aplica una cuantización weight-only int8: cada capa lineal se guarda como `weight_int8` más `weight_scale` (fp32, una escala simétrica por canal de salida) y se dequantiza a bf16 en el momento del uso.

No todas las capas se cuantizan. Permanecen en bf16 las proyecciones de patch y de condición, el time embedder, la capa final y el token refiner; en los ControlNets se mantienen en bf16 `control_patch_proj`, `before_proj` y `after_proj`. El fichero `int8_format.json` documenta la lista de ficheros, las capas conservadas y los argumentos del constructor de los ControlNets. Los dos ControlNets de Diffutoon-2 (línea y color) se han convertido de bf16 a int8 con el mismo esquema. El fichero `prompt_embeds.safetensors` contiene las salidas del text encoder de MiniMax H3 para el conjunto fijo de prompts de estilo del Space, con los prompts en los metadatos del propio fichero.

No hay información sobre el volumen de datos de entrenamiento, la composición del dataset ni si hubo RLHF o DPO: este repositorio no entrena, solo transforma y empaqueta pesos existentes. La herramienta de construcción es DiffSynth-Studio (ModelScope).

## Capacidades

- Estilización de vídeo a vídeo: transforma clips de entrada a un estilo cartoon/anime mediante difusión sobre el transformer MiniMax H3.
- Control estructural por línea: el ControlNet de line-art impone la geometría de los contornos del fotograma original.
- Control de color: el ControlNet de color fija la paleta, permitiendo separar la estilización de formas y de color.
- Inferencia rápida: el LoRA Turbo fusionado permite generar con 4 pasos a 768p, en lugar de un muestreo largo.
- Estilos predefinidos: los embeddings de prompt incluidos cubren un conjunto fijo de estilos usados por el Space, sin necesidad de ejecutar el text encoder en cada petición.
- Ejecución con memoria reducida: la cuantización int8 del transformer y de los ControlNets disminuye la huella de VRAM frente a los pesos bf16 originales.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas, código ni audio.

## Casos de uso

- Estilización de vídeo para animación: dado un clip real, aplicar el pipeline Diffutoon-2 con los ControlNets de línea y color para obtener una versión con aspecto de animación, aprovechando el muestreo en 4 pasos para procesar secuencias completas en tiempos razonables.
- Previsualización rápida de estilos: usar los embeddings de prompt precalculados para probar distintos estilos sobre un mismo clip sin coste de text encoder, útil en fases de dirección de arte.
- Rotoscopia asistida: el ControlNet de línea permite conservar el trazo del fotograma original mientras se recolorea, lo que encaja en flujos de rotoscopia semiautomática.
- Despliegue de demos públicas: el formato int8 y los shards de 5 GB facilitan montar un Space o un servicio de demostración con menos VRAM que los pesos bf16, como hace el Space de referencia.
- Prototipado de pipelines video-to-video: al estar construido con DiffSynth-Studio, sirve como base para experimentar con variantes de ControlNet o de LoRA sin reentrenar el transformer.
- Integración en herramientas de posproducción: el modelo puede envolverse en un servicio que reciba clips y devuelva versiones estilizadas, con la ventaja de que la licencia comunitaria debe revisarse antes de un uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 46,8 GB en disco, con el transformer en shards int8 de 5 GB; la VRAM necesaria para inferencia a 768p no se documenta.
- GPU recomendadas: no disponibles. Por el tamaño y el pipeline de vídeo, se intuye necesidad de GPU de datacenter (A100, H100) o GPUs de consumo de gama alta con suficiente VRAM, pero no hay cifras publicadas.
- ¿Cabe en GPU de consumo? No confirmado; la cuantización int8 sugiere que el objetivo es reducir la huella, pero no se indica qué modelo concreto de consumo sería suficiente.
- Opciones de despliegue: DiffSynth-Studio (ModelScope) es la herramienta con la que se construyeron los pesos; el Space de referencia es la vía de ejecución documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un pipeline de difusión de vídeo.
- Latencia y throughput: no disponibles. El LoRA Turbo de 4 pasos a 768p reduce el número de pasos de muestreo, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantización | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Diffutoon-2 assets (este repo) | Assets video-to-video sobre MiniMax H3 | int8 weight-only | no disponible | MiniMax H3 Community License | Hugging Face, 46,8 GB |
| MiniMaxAI/MiniMax-H3 | Modelo base de difusión multimodal | bf16 original | no disponible | MiniMax H3 Community License | Hugging Face |
| lightx2v/Minimax-h3-Turbo | LoRA de aceleración (4 pasos, 768p) | bf16 | no aplica | no disponible | Hugging Face |
| ml-resources/Diffutoon-2 | ControlNets de estilización | bf16 original | no aplica | Apache-2.0 (Diffutoon-2) | Hugging Face |

La comparación relevante no es frente a otros modelos de lenguaje, sino frente a los componentes originales: este repositorio es una versión fusionada y cuantizada de los tres anteriores, pensada para un Space concreto.

## Limitaciones y advertencias

- No es un modelo autónomo: es un paquete de assets para el Space Diffutoon-2; no debe tratarse como un checkpoint listo para uso general.
- Licencia: MiniMax H3 Community License Agreement, con Acceptable Use Policy en el Exhibit A. Es imprescindible revisar `LICENSE` y `NOTICE` antes de cualquier uso, especialmente comercial. Diffutoon-2 es Apache-2.0, pero el transformer base no.
- La cuantización int8 weight-only introduce una pérdida de precisión respecto a bf16; no se documenta su impacto en calidad visual.
- Los estilos están limitados al conjunto fijo de prompts cuyos embeddings se incluyen; cambiar de estilo requiere recalcular embeddings con el text encoder de MiniMax H3.
- No hay información sobre sesgos, alucinaciones (en el sentido de artefactos visuales), idiomas soportados ni límites de duración o resolución de vídeo más allá de la mención a 768p del LoRA Turbo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; es un artefacto muy reciente y sin validación comunitaria documentada.
- No se publican requisitos de hardware ni tiempos de inferencia, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mrfakename/diffutoon-2-assets
- Space de referencia: https://huggingface.co/spaces/mrfakename/diffutoon-2
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- LoRA Turbo: https://huggingface.co/lightx2v/Minimax-h3-Turbo
- ControlNets Diffutoon-2: https://huggingface.co/ml-resources/Diffutoon-2
- DiffSynth-Studio (GitHub): https://github.com/modelscope/DiffSynth-Studio
