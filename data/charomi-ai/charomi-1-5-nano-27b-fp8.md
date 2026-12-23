# Charomi-AI/Charomi-1.5-Nano-27B-FP8

## Resumen

Charomi 1.5 Nano 27B FP8 es un modelo multimodal de tipo image-text-to-text derivado de RedHatAI/gemma-4-26B-A4B-it-FP8-dynamic, publicado por Charomi-AI. Se trata de un ajuste o variante de la familia Gemma 4 con arquitectura MoE (Mezcla de Expertos) de 27B parametros totales y aproximadamente 3B activos por token, cuantizado en FP8 dinamico para reducir el peso en memoria y acelerar la inferencia. El repositorio ocupa 28,7 GB y los metadatos del Hub reportan 26.544.133.710 parametros en los pesos completos.

El modelo esta etiquetado para tareas de conversacion multimodal (entrada de imagen y texto, salida de texto) y se distribuye en formato safetensors con compresion `compressed-tensors`, pensado para despliegue en vLLM. La model card lo describe como una version orientada a tareas ligeras e instantaneas, y advierte explicitamente de que no es la version final y de que los benchmarks y detalles tecnicos se publicaran mas adelante. La licencia declarada es Apache 2.0.

Su relevancia actual radica en que combina un modelo base Gemma 4 MoE ya cuantizado en FP8 con un pipeline multimodal, lo que permite desplegar un modelo de ~27B con solo ~3B parametros activos en GPUs de gama alta con requisitos de memoria reducidos respecto a la version en precision completa. No obstante, la informacion publicada por el autor es minima y no incluye datos de entrenamiento, benchmarks ni especificaciones detalladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos) basada en Gemma 4; transformer multimodal image-text-to-text |
| Parametros totales | 26.544.133.710 (~27B) |
| Parametros activos | ~3B (segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinamico (formato compressed-tensors); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, FP8) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 en su variante MoE de 26B con ~4B activos (segun el identificador del modelo base `gemma-4-26B-A4B-it-FP8-dynamic`), aunque la model card de Charomi indica 27B totales y 3B activos. Al ser una variante cuantizada y ajustada del base, la arquitectura subyacente es un transformer con mezcla de expertos y capacidad multimodal de entrada de imagen y texto. El pipeline declarado es `image-text-to-text`, lo que confirma soporte de vision.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). La model card solo indica que el modelo esta en formato FP8-dynamic, que no es la version final y que los benchmarks, pruebas y detalles se publicaran mas adelante. El modelo base es una cuantizacion FP8 dinamica de RedHatAI sobre Gemma 4 26B A4B instruct.

## Capacidades

- Generacion de texto conversacional en formato instruct (sufijo `-it` en el modelo base).
- Procesamiento multimodal de entrada: imagenes y texto combinados (pipeline image-text-to-text).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Gemma 4, aunque no documentadas explicitamente en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no estan declarados en los metadatos).
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Asistente multimodal de atencion al cliente: el modelo puede recibir imagenes (capturas, fotos de producto, documentos) junto con texto y generar respuestas conversacionales, aprovechando su naturaleza image-text-to-text y su formato instruct.
- Analisis de imagenes en flujos de soporte tecnico: un usuario envia una captura de error y el modelo la interpreta y sugiere pasos de resolucion, con la ventaja de un modelo MoE que solo activa ~3B parametros por token.
- Generacion de descripciones y alt-text para catalogos de producto: el modelo puede procesar lotes de imagenes y producir texto descriptivo en un pipeline automatizado desplegado con vLLM.
- Prototipado rapido de aplicaciones de vision-lenguaje: al estar cuantizado en FP8 y soportar vLLM, es adecuado para entornos de desarrollo con GPUs de gama alta donde se busca baja latencia en tareas ligeras e instantaneas, tal como indica la model card.
- Clasificacion y extraccion de informacion de documentos con imagenes: el modelo puede leer documentos escaneados o capturas y extraer texto estructurado en formato conversacional.
- Chatbot interno con contexto visual: integracion en aplicaciones de mensajeria donde el usuario adjunta imagenes y el modelo responde en conversacion multi-turno (la longitud de contexto no esta documentada, por lo que habria que validarla en produccion).
- Evaluacion y experimentacion en investigacion: al ser un modelo derivado de Gemma 4 MoE en FP8, sirve como banco de pruebas para comparar el rendimiento de variantes cuantizadas en tareas multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los benchmarks, pruebas y detalles se publicaran mas adelante.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 28,7 GB en FP8, por lo que se necesitan al menos ~30 GB de VRAM para cargar los pesos completos, mas memoria adicional para la cache KV y las entradas de imagen.
- GPU recomendadas: A100 40GB/80GB, H100 80GB, L40S 48GB o GPUs con al menos 32-48 GB de VRAM. El despliegue esta orientado a vLLM, segun las etiquetas del repositorio.
- GPUs de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) en FP8 sin tecnicas adicionales de offloading o cuantizacion mas agresiva; no se documentan variantes GGUF ni INT4.
- Opciones de despliegue: vLLM (soportado explicitamente por el formato compressed-tensors FP8); llama.cpp, Ollama y TGI no estan documentados para este modelo.
- Latencia y throughput estimados: no disponible. La model card lo describe como "ultra-fast" y orientado a tareas ligeras e instantaneas, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Charomi 1.5 Nano 27B FP8 | ~27B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | Hugging Face (24 descargas) |
| RedHatAI/gemma-4-26B-A4B-it-FP8-dynamic (modelo base) | ~26B totales / ~4B activos (MoE) | no disponible | Apache 2.0 | Hugging Face |
| Gemma 4 26B A4B (familia original) | ~26B totales / ~4B activos (MoE) | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a la familia Gemma 4, ya que no se dispone de datos de rendimiento de Charomi 1.5 Nano ni de otros modelos comparables en la informacion proporcionada. Charomi 1.5 Nano se diferencia del base por un ajuste adicional (etiquetas `charomi`, `charomi-1.5`, `hakos`) y por declarar ~3B parametros activos frente a los ~4B del identificador del base.

## Limitaciones y advertencias

- El autor advierte de que este no es el modelo final y que se actualizara; no debe considerarse una version estable para produccion.
- No hay benchmarks publicados, por lo que el rendimiento real en tareas de razonamiento, codigo, matematicas o vision no esta verificado.
- No se documentan los idiomas soportados; el modelo base es Gemma 4, pero no se confirma la cobertura multilingue de esta variante.
- No se documenta la longitud de contexto, lo que impide planificar aplicaciones que requieran ventanas largas.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin datos de evaluacion no se puede cuantificar.
- Sesgos conocidos: no disponible; al heredar el modelo base, podria presentar los sesgos de Gemma 4, pero no hay informacion especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Gemma 4 y de la cuantizacion de RedHatAI.
- El repositorio tiene muy pocas descargas (24) y likes (1), lo que sugiere una adopcion minima y poca validacion por parte de la comunidad.
- El despliegue en FP8 requiere hardware compatible (A100, H100, L40S, etc.) y vLLM; no hay soporte documentado para GPUs de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/Charomi-AI/Charomi-1.5-Nano-27B-FP8
- Modelo base: https://huggingface.co/RedHatAI/gemma-4-26B-A4B-it-FP8-dynamic
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
