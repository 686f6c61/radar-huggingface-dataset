# Bharath0209/jeveration-gguf

## Resumen

Jeveration es un modelo de generación de imágenes de 512 x 512 píxeles que funciona tanto en modo texto-a-imagen como imagen-a-imagen (mapas de bordes, mapas de profundidad, colorización y transferencia de estilo). Lo desarrolla el autor linlinlinlinsdada y esta versión GGUF la publica Bharath0209 para su uso con stable-diffusion.cpp. El modelo combina un backbone derivado de Qwen3.5-4B con una torre de visión basada en CLIP ViT-L/14-336 y un tokenizador de imágenes TA-TiTok, lo que da un total de 5.776.328.884 parámetros.

La relevancia de esta publicación es doble. Por un lado, ofrece una cuantización GGUF lista para consumir de un modelo de difusión relativamente reciente, con dos variantes (Q8_0 y Q4_K_M) que caben en GPU de consumo. Por otro, expone una limitación importante del ecosistema: estos ficheros requieren una compilación de stable-diffusion.cpp con soporte para Jeveration que upstream todavía no incluye, por lo que no funcionan con llama.cpp, Ollama ni LM Studio.

El modelo está pensado exclusivamente para inglés, se distribuye bajo licencia Apache 2.0 y su pipeline declarado es text-to-image, aunque la model card insiste en que también realiza edición de imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión con backbone derivado de Qwen3.5-4B, torre de visión CLIP ViT-L/14-336 y tokenizador de imágenes TA-TiTok |
| Parametros totales | 5.776.328.884 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (stable-diffusion.cpp) |

## Arquitectura y entrenamiento

La model card no detalla el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esa información no está disponible. Lo que sí se documenta es la composición del modelo: un backbone procedente de Jeveration y de la cuantización de Meshwa/Jeveration-GGUF, una torre de visión CLIP ViT-L/14-336, el tokenizador de imágenes TA-TiTok (bl128, VQ) y el tokenizer.json de Qwen3.5-4B como tokenizador de texto.

La generación se realiza en un solo paso ("in one pass") para producir la imagen de 512 x 512, lo que sugiere una arquitectura de difusión destilada o de flujo directo en lugar de un proceso iterativo largo. Cada fichero GGUF contiene el modelo completo excepto el tokenizador, que debe tomarse de Qwen3.5-4B. Las dos variantes difieren en la precisión del backbone y de la torre de visión: Q8_0 mantiene el backbone en Q8_0 con visión en F16, mientras que Q4_K_M baja el backbone a Q4_K_M y la visión a Q8_0, con decodificadores y torre de texto CLIP en Q8_0 en ambos casos.

## Capacidades

- Generación de imágenes texto-a-imagen a 512 x 512 píxeles en una sola pasada.
- Edición imagen-a-imagen a partir de mapas de bordes (edge map).
- Edición imagen-a-imagen a partir de mapas de profundidad (depth map).
- Colorización de imágenes en blanco y negro.
- Transferencia de estilo: anime, Ghibli y acuarela (watercolor).
- Comprensión de prompts en inglés exclusivamente.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo generativo visual, no un LLM conversacional.
- No dispone de modo thinking, visión comprensiva, audio ni capacidades de agente.

## Casos de uso

- Prototipado rápido de ilustraciones: con la variante Q4_K_M (4,4 GB) se pueden generar bocetos de 512 x 512 en una GPU de consumo para validar conceptos artísticos antes de encargar arte final.
- Colorización de archivo fotográfico: se introduce una imagen en escala de grises y el modelo devuelve una versión coloreada, útil para digitalizar fondos históricos o material de prensa.
- Extracción de estilo para storyboards: a partir de un fotograma de referencia se aplica el estilo Ghibli o acuarela para generar paneles de previsualización en producción audiovisual.
- Edición guiada por profundidad: integrado en un pipeline de fotografía computacional, se usa el mapa de profundidad de una captura para recolorear o reestilizar regiones manteniendo la coherencia espacial.
- Generación de assets para videojuegos indie: con Q8_0 (6,5 GB) se producen sprites o fondos de 512 x 512 en inglés, adecuados para prototipos y vertical slices.
- Ilustración editorial automatizada: para medios que publican en inglés, el modelo puede generar imágenes de acompañamiento a partir de titulares, siempre con revisión humana por el riesgo de alucinación visual.
- Pruebas de concepto de investigación en difusión de un solo paso: al ser GGUF y Apache 2.0, sirve para experimentar con decodificación directa en stable-diffusion.cpp sin depender de frameworks propietarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,5 GB para `jeveration-Q8_0.gguf` y 4,4 GB para `jeveration-Q4_K_M.gguf`, más el overhead del runtime de stable-diffusion.cpp.
- GPU recomendadas: A100 o H100 para lotes grandes; RTX 4090, RTX 4080, RTX 3090 y RTX 4070 Ti para inferencia individual.
- Cabe en GPU de consumo: sí, ambas variantes caben en tarjetas con 8 GB o más de VRAM; Q4_K_M es la opción para equipos con 6 GB.
- Opciones de despliegue: exclusivamente stable-diffusion.cpp compilado con soporte para Jeveration. llama.cpp, Ollama y LM Studio no pueden ejecutar estos ficheros.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jeveration GGUF (este) | 5.776 M | No disponible | 512 x 512 | Apache 2.0 | GGUF para stable-diffusion.cpp con parche |
| Jeveration (original) | No disponible | No disponible | 512 x 512 | Apache 2.0 | Pesos originales en Hugging Face |
| Meshwa/Jeveration-GGUF | No disponible | No disponible | 512 x 512 | No disponible | GGUF de referencia para backbones |
| Qwen3.5-4B | 4.000 M aprox. | No disponible | No aplica (LLM) | No disponible | Safetensors, ampliamente soportado |

La comparación con modelos de difusión consolidados (Stable Diffusion, FLUX) no está disponible en la información proporcionada, por lo que no se incluyen cifras de rendimiento comparado.

## Limitaciones y advertencias

- Dependencia de un fork: requiere una compilación de stable-diffusion.cpp con soporte para Jeveration que upstream aún no incorpora; sin ella, los ficheros no se pueden cargar.
- Solo inglés: los prompts en otros idiomas no están soportados oficialmente.
- El estilo anime deja parches con bloques ("blocky patches") en algunas imágenes, tal y como admite la model card, incluso en la versión Q8_0.
- Q4_K_M se aleja más del original en edición de imágenes, especialmente en las transferencias de estilo; para edición se recomienda Q8_0.
- No es un LLM: no razona, no llama herramientas y no mantiene conversaciones; cualquier uso en ese sentido es un error de categoría.
- Riesgo de alucinación visual: como todo modelo generativo, puede producir detalles incoherentes con el prompt o con la imagen de entrada.
- No se documentan sesgos demográficos ni de estilo; al entrenarse presumiblemente con datos web en inglés, es esperable un sesgo hacia estéticas occidentales y hacia los estilos Ghibli/anime sobrerrepresentados.
- Resolución fija de 512 x 512: no se documenta soporte para otras resoluciones ni para upscaling interno.
- Licencia Apache 2.0 permite uso comercial, pero el aviso NOTICE obliga a conservar las atribuciones de los componentes base (Qwen3.5-4B, TA-TiTok, CLIP ViT-L/14-336).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bharath0209/jeveration-gguf
- Modelo base Jeveration: https://huggingface.co/linlinlinlinsdada/Jeveration
- GGUF de referencia (backbones): https://huggingface.co/Meshwa/Jeveration-GGUF
- Tokenizador de texto Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Tokenizador de imágenes TA-TiTok: https://huggingface.co/turkeyju/tokenizer_tatitok_bl128_vq
- Torre de visión CLIP ViT-L/14-336: https://huggingface.co/timm/vit_large_patch14_clip_336.openai
- Paper: https://arxiv.org/abs/2611.24738
