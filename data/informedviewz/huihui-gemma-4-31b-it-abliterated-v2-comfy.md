# informedviewz/Huihui-gemma-4-31B-it-abliterated-v2-Comfy

## Resumen

Huihui-gemma-4-31B-it-abliterated-v2-Comfy es una reconversión del modelo huihui-ai/Huihui-gemma-4-31B-it-abliterated-v2 (a su vez un fine-tune "abliterated" del instruct de Gemma 4 31B de Google) empaquetada específicamente para ComfyUI. El autor, informedviewz, ha fusionado los shards originales en un único archivo safetensors, ha renombrado los tensores a la nomenclatura nativa de Gemma 4 en ComfyUI y ha embebido el tokenizer, de modo que el modelo se pueda cargar con los nodos Load CLIP y Generate Text sin conversiones adicionales.

El modelo base conserva la arquitectura multimodal de Gemma 4 31B (torre de visión incluida), los pesos en bf16 sin modificar y la licencia Apache-2.0. La variante "abliterated" de huihui-ai elimina los mecanismos de rechazo del modelo instruct original, lo que cambia sustancialmente el perfil de comportamiento y de seguridad respecto al Gemma oficial.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de empaquetado de un LLM de 31B para un entorno de generación de imágenes como ComfyUI; por otro, advierte de que se trata de un modelo derivado con modificaciones de alineación, con implicaciones de licencia y de uso responsable que conviene evaluar antes de desplegarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), con torre de visión y proyector multimodal |
| Parámetros totales | 31B (según denominación del modelo base) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16 y int8 + ConvRot |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (single-file, nombres de tensor de ComfyUI, tokenizer embebido) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: es una conversión de formato. El autor parte de los shards safetensors de huihui-ai/Huihui-gemma-4-31B-it-abliterated-v2, los fusiona en un único archivo, renombra los tensores a la nomenclatura que espera ComfyUI para Gemma 4 (`model.layers.*`, `vision_model.*`, `multi_modal_projector.*`) y embebe el `tokenizer.json` del modelo como `tokenizer_json`. Los pesos se mantienen en bf16 sin cambios, incluida la torre de visión, y el autor declara haber comparado tensor a tensor con google/gemma-4-31B-it como referencia.

Se ofrecen dos variantes: una en bf16 de 62,6 GB y otra cuantizada a int8 con la técnica ConvRot (31,4 GB), generada con los valores por defecto de `quant_int8_convrot.py` del repositorio comfy-model-tools de Comfy-Org. No se documentan en la información disponible los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF/DPO) ni la metodología concreta de "abliteration" aplicada por huihui-ai.

## Capacidades

- Generación de texto conversacional e instructiva, heredada del Gemma 4 31B instruct.
- Procesamiento multimodal de imágenes gracias a la torre de visión y al proyector multimodal incluidos en los pesos.
- Uso como text encoder dentro de flujos de ComfyUI (nodos Load CLIP y Generate Text), probado con ComfyUI v0.46.0.
- Comportamiento "abliterated": el modelo base derivado elimina los rechazos del instruct original, lo que amplía el rango de respuestas pero elimina salvaguardas.
- Soporte de tool calling, agentes, modo thinking o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Generación de prompts e instrucciones dentro de ComfyUI: el modelo se carga como text encoder y se conecta al nodo Generate Text para producir descripciones textuales que alimenten pipelines de difusión, aprovechando su integración nativa y el tokenizer embebido.
- Prototipado de asistentes conversacionales sin censura: útil en investigación sobre alineación y comportamiento de modelos abliterated, donde se necesita estudiar respuestas sin rechazos automáticos en un entorno controlado.
- Análisis de imágenes en flujos creativos: la torre de visión permite describir o etiquetar imágenes dentro de un grafo de ComfyUI, por ejemplo para generar metadatos o prompts inversos.
- Experimentación con cuantización int8 en producción: la variante ConvRot de 31,4 GB reduce a la mitad el espacio en disco y la VRAM frente a bf16, lo que facilita desplegar un modelo de 31B en hardware más modesto.
- Evaluación comparativa de formatos: sirve como caso de estudio de conversión de pesos y verificación tensor a tensor frente al Gemma 4 oficial, útil para equipos que empaquetan modelos para herramientas concretas.
- Generación de texto creativo y narrativo en pipelines de imagen: al integrarse en ComfyUI, permite encadenar generación de texto y generación de imagen en un mismo grafo sin servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 62,6 GB para la variante bf16 y en torno a 31,4 GB para la variante int8 (tamaños de archivo; el consumo real en inferencia puede ser superior).
- GPU recomendadas: A100 80 GB o H100 para bf16; A100 40 GB, L40S o RTX 6000 Ada para int8.
- GPU de consumo: la variante int8 no cabe en GPUs de consumo de 24 GB (RTX 4090, 3090) sin offloading; la bf16 queda fuera de su alcance.
- Despliegue: el formato está pensado para ComfyUI (Load CLIP + Generate Text). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para estos archivos concretos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-gemma-4-31B-it-abliterated-v2-Comfy | 31B | no disponible | safetensors ComfyUI (bf16/int8) | apache-2.0 | Empaquetado para ComfyUI, abliterated |
| huihui-ai/Huihui-gemma-4-31B-it-abliterated-v2 | 31B | no disponible | safetensors (shards) | apache-2.0 | Modelo base del que deriva esta conversión |
| google/gemma-4-31B-it | 31B | no disponible | safetensors | Gemma (términos propios) | Modelo oficial de referencia, con alineación intacta |

## Limitaciones y advertencias

- Modelo "abliterated": se han eliminado los mecanismos de rechazo, por lo que puede producir contenido que el Gemma oficial bloquearía; no es apto para aplicaciones orientadas al usuario sin filtros adicionales.
- Riesgo elevado de alucinación y de respuestas dañinas o inexactas, agravado por la falta de benchmarks publicados en esta conversión.
- No se documentan idiomas soportados ni longitud de contexto; no asumir capacidades multilingües o de contexto largo sin verificación empírica.
- Aunque la licencia declarada es Apache-2.0, el modelo deriva de Gemma de Google; conviene revisar los términos del modelo base y del fine-tune de huihui-ai antes de un uso comercial.
- La conversión solo se ha probado con ComfyUI v0.46.0; otras versiones o herramientas pueden no cargar los archivos correctamente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: poca validación comunitaria.
- El tamaño de 93,9 GB del repo incluye ambas variantes; verificar el archivo concreto antes de descargar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/informedviewz/Huihui-gemma-4-31B-it-abliterated-v2-Comfy
- Modelo base: https://huggingface.co/huihui-ai/Huihui-gemma-4-31B-it-abliterated-v2
- Gemma 4 31B it oficial: https://huggingface.co/google/gemma-4-31B-it
- Herramientas de conversión de Comfy-Org: https://github.com/Comfy-Org/comfy-model-tools
