# ameno-tech/SenseNova-Realita

## Resumen

SenseNova-Realita es un modelo de generación de imagen/vídeo por difusión publicado por ameno-tech como empaquetado en archivo único para ComfyUI. Está construido sobre MiniMax-H3 (desarrollado por MiniMax) y la variante SenseNova-Realita-V1.0 de SenseTime, y se distribuye como safetensors cuantizado en int8 con capas convolucionales mediante el método convrot. El repositorio ocupa 21,0 GB y contiene un único archivo de pesos: `sensenova_realita_v1_pruned_int8_convrot.safetensors`.

El modelo resuelve el problema de desplegar un pipeline de difusión de gran tamaño en ComfyUI sin tener que gestionar el checkpoint fragmentado o el formato original del autor. Al ser un repackaging, hereda íntegramente las capacidades de MiniMax-H3 y de SenseNova-Realita-V1.0, y su relevancia práctica es la reducción de huella de memoria (pruning + cuantización int8 con rotación de canales) para ejecución en GPU de consumo.

La información pública sobre arquitectura interna, número de parámetros, resolución y longitud de contexto/muestreo no está detallada en el repositorio de este empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (familia MiniMax-H3); detalles internos no disponibles |
| Parametros totales | no disponible (repo de 21,0 GB en safetensors int8 pruned) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (modelo de difusión, no de texto; resolución y frames máximos no disponibles) |
| Tipos de cuantizacion | int8 con rotación de canales (convrot); variante pruned |
| Idiomas soportados | no disponible (prompts en inglés presumiblemente; la model card no lo declara) |
| Licencia | minimax-h3-community-license-agreement (licencia "other") |
| Formato de pesos | Single-file safetensors (diffusion-single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia MiniMax-H3, un modelo de difusión para generación visual, y en este repositorio se ofrece como repackaging en un único archivo para ComfyUI. Según la model card, "resto de los modelos iguales a MiniMax-H3", lo que implica que la arquitectura es idéntica a la de MiniMax-H3 y que la variante SenseNova-Realita-V1.0 de SenseTime actúa como base o fine-tune. El archivo incluido es `sensenova_realita_v1_pruned_int8_convrot.safetensors`, lo que indica que el modelo original ha pasado por un proceso de pruning (eliminación de pesos) y cuantización a int8 con rotación de canales (convrot) para reducir el tamaño en memoria.

No se dispone en la información disponible de detalles sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO u otras técnicas de alineación, ni de innovaciones arquitectónicas específicas más allá del empaquetado. Tampoco se documenta si el modelo soporta texto-a-imagen, texto-a-video o imagen-a-video.

## Capacidades

- Generación visual mediante difusión: hereda las capacidades de MiniMax-H3 y SenseNova-Realita-V1.0 (tipo exacto de tarea y resolución no documentados en la ficha del repo).
- Ejecución en ComfyUI: se carga como diffusion model en `ComfyUI/models/diffusion_models/`.
- Cuantización int8 con pruning: reduce el tamaño en disco y en VRAM respecto al checkpoint original.
- No hay información disponible sobre soporte de tool calling, function calling, modo thinking, visión, audio, razonamiento multilingüe ni otras capacidades que no correspondan a un modelo de difusión.

## Casos de uso

- Generación de imágenes en ComfyUI: el archivo se coloca en `ComfyUI/models/diffusion_models/` y se selecciona como modelo de difusión en un pipeline de workflow de nodos, lo que permite usar la generación de imagen/vídeo desde la interfaz y automatizar la producción visual sin código.
- Pipelines de generación de arte conceptual: integración del nodo ComfyUI en un flujo controlado por API (por ejemplo, ComfyUI API server) para generar variantes de diseños, personajes o escenarios con los prompts del proyecto y la reducción de VRAM que ofrece el int8.
- Iteración rápida en entornos de 16–24 GB de VRAM: al estar cuantizado a int8 y pruned, permite probar prompts y estilos en GPU de consumo (RTX 4080/4090), acelerando el ajuste de prompts y samplers.
- Prototipado de producto con workflows encadenados: usar el checkpoint dentro de una cadena de nodos que incluya upscaling, control de profundidad o Condicionamiento de entrada, sustituyendo el modelo base de MiniMax-H3 por esta versión int8.
- Fine-tunes derivados en investigación: al ser single-file safetensors, es una base sencilla para experimentos de LoRA o adaptación sobre la arquitectura MiniMax-H3, con menor requisito de memoria para el modelo congelado.
- Procesos batch en servidores: desplegar el checkpoint en un ComfyUI server y consumirlo desde scripts para renderizar lotes de assets, eligiendo el modelo por la rebaja de memoria frente al int16/fp16 o al archivo original.
- Evaluación comparativa de calidad tras cuantización: ejecutar el mismo set de prompts con el modelo original MiniMax-H3 y con esta versión int8/convrot para medir pérdida de calidad frente a la reducción de footprint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Un repo de 21,0 GB en safetensors int8 pruned sugiere un modelo que en memoria requiere al menos ~21–24 GB de VRAM si se carga completo en GPU, y probablemente menos con técnicas de offload; no hay cifras oficiales.
- GPU recomendadas: dado el tamaño de archivo, plausiblemente entre H100/A100 40–80 GB para carga completa sin offload, y GPUs de consumo RTX 4090 (24 GB) con offload parcial. No hay recomendaciones oficiales publicadas.
- Cabe en consumo: es plausible en RTX 4090 (24 GB) y rango 16–24 GB con offload, pero no está garantizado en la información disponible.
- Opciones de despliegue: ComfyUI (soporte oficial del repo). No se declara soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de este tipo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Realita (ameno-tech, este repo) | no disponible | no disponible | no disponible (sin benchmarks) | minimax-h3-community-license-agreement | safetensors single-file en HF |
| MiniMax-H3 (MiniMax) | no disponible | no disponible | no disponible | minimax-h3-community-license-agreement | repo original en HF |
| SenseNova-Realita-V1.0 (SenseTime) | no disponible | no disponible | no disponible | no disponible | repo original en HF |

Las alternativas son los propios modelos base citados (MiniMax-H3 y SenseNova-Realita-V1.0); no se dispone de datos comparativos con otros modelos de difusión de terceros.

## Limitaciones y advertencias

- Al ser un repackaging, cualquier limitación de MiniMax-H3 y SenseNova-Realita-V1.0 se hereda: calidad, sesgos, sesgos de estética y contenido no documentados en esta ficha.
- La cuantización int8 con convrot y el pruning pueden degradar la fidelidad de la generación respecto al checkpoint original; no hay eval publicado que cuantifique la pérdida.
- La licencia es `minimax-h3-community-license-agreement`, no open source estándar; revisar en el enlace de licencia las restricciones de uso comercial, redistribución y atribución antes de producción.
- La model card es muy escueta: no documenta prompts recomendados, resolución nativa, sampler recomendado ni parámetros (steps, CFG), lo que puede afectar la reproducibilidad.
- Riesgo de alucinación visual y de artefactos propio de modelos de difusión; la ausencia de benchmarks impide conocer la tasa de fallos.
- No consta soporte de otros idiomas en prompts ni de tareas más allá de las heredadas de MiniMax-H3.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el 24 de diciembre de 2026: disponibilidad comunitaria y mantenimiento no verificables.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ameno-tech/SenseNova-Realita
- Modelo base SenseNova-Realita-V1.0: https://huggingface.co/sensenova/SenseNova-Realita-V1.0
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia comunitaria MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
