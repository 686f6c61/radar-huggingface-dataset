# ibyteohdear/qwen3_vl_32b_bnb_nf4

## Resumen

`ibyteohdear/qwen3_vl_32b_bnb_nf4` es una compilación cuantizada en 4 bits del modelo multimodal Qwen3-VL-32B-Instruct, concretamente de la variante "abliterated" publicada por prithivMLmods (v1.0). El autor de esta ficha (ibyteohdear) aplica cuantización bitsandbytes NF4 con doble cuantización sobre los pesos originales, reduciendo el repositorio a 20,4 GB frente a los aproximadamente 66 GB que ocuparían los pesos en bf16. El modelo conserva la arquitectura y el pipeline `image-text-to-text` del original: recibe imágenes y texto y genera texto.

El modelo base, Qwen3-VL-32B-Instruct, es un transformer multimodal de la familia Qwen3-VL desarrollada por el equipo Qwen de Alibaba, con 33.357.390.064 parámetros reales según los safetensors del repositorio. La variante "abliterated" elimina (o atenúa) las direcciones de rechazo en el espacio de activaciones, de modo que el modelo responde a peticiones que el original rechazaría, con fines declarados de investigación en moderación de contenido, red-teaming y evaluación de seguridad generativa.

La relevancia de esta ficha es práctica: permite ejecutar un modelo de visión-lenguaje de 32B en hardware más modesto gracias a la cuantización NF4, y ofrece una alternativa sin filtros para estudiar comportamientos del modelo y construir sistemas de captioning detallado. La licencia declarada es Apache 2.0, aunque el autor etiqueta el modelo como `not-for-all-anatomical-content` (etiqueta `not-for-all-audiences`), lo que exige cautela en despliegues públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) Qwen3-VL; no se detalla la configuración interna en la información disponible |
| Parametros totales | 33.357.390.064 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, bitsandbytes NF4 con doble cuantización (double quant) |
| Idiomas soportados | inglés (declarado); adaptable a otros idiomas mediante prompt engineering según la model card |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint `prithivMLmods/Qwen3-VL-32B-Instruct-abliterated-v1`, que a su vez deriva de `Qwen/Qwen3-VL-32B-Instruct` y de la versión abliterated de huihui-ai. La arquitectura subyacente es la de Qwen3-VL: un transformer multimodal con un codificador visual y un decodificador de lenguaje, entrenado por el equipo Qwen para razonamiento visual, captioning e instrucciones multimodales. La model card no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La innovación técnica de esta compilación concreta es la cuantización: los pesos se han recuantizado a NF4 (NormalFloat 4-bit) con doble cuantización de los parámetros de escala, una técnica de bitsandbytes que reduce el error de cuantización manteniendo un tamaño de repositorio de 20,4 GB. El proceso de "abliteration" del modelo intermedio elimina selectivamente las direcciones de activación asociadas al rechazo, conservando el resto de capacidades del modelo base según el autor. No se documentan técnicas adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto e instrucciones multimodales: responde a prompts que combinan imagen y texto.
- Captioning detallado: produce descripciones de alta fidelidad, desde resúmenes concisos hasta descripciones finas y razonamiento sobre la imagen.
- Razonamiento visual: la model card menciona "abliterated reasoning and captioning" sobre contenido visual complejo, artístico, técnico o abstracto.
- Robustez ante relaciones de aspecto: funciona con imágenes anchas, altas, cuadradas e irregulares.
- Salida multilingüe: optimizado para inglés, con adaptabilidad a otros idiomas mediante prompt engineering.
- Capacidad sin filtros: responde a contenido que el modelo base rechazaría, orientado a red-teaming y evaluación de seguridad.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada (la model card no menciona etiquetas think).

## Casos de uso

- Captioning de datasets visuales: generar descripciones detalladas y razonadas para imágenes de dominios excluidos de los modelos convencionales (arte, contenido sensible, estilos no estándar), aprovechando la capacidad sin filtros del modelo.
- Red-teaming y evaluación de seguridad: usar el modelo como generador de contenido adversario para probar clasificadores de moderación y sistemas de detección de contenido explícito o dañino.
- Investigación en moderación de contenido: analizar qué descripciones produce un modelo abliterated ante imágenes ambiguas o sensibles, comparándolas con las del modelo base para estudiar el efecto de la eliminación de rechazos.
- Descripción de imágenes con relaciones de aspecto no estándar: procesar panorámicas, ilustraciones verticales o formatos irregulares en pipelines de catalogación y accesibilidad, donde el modelo mantiene consistencia según el autor.
- Generación de texto creativo a partir de imágenes: storytelling, descripciones para generación de arte o guiones visuales, con control de nivel de detalle mediante el prompt.
- Asistencia a la accesibilidad: descripciones alternativas ricas para imágenes en contextos donde se requiere mayor detalle que el de un captioner ligero, ejecutando la versión NF4 en una GPU de consumo.
- Prototipado de asistentes visuales: entornos de desarrollo donde se necesita un VLM de 32B cuantizado para iterar rápidamente sin infraestructura de 80 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos NF4 ocupan aproximadamente 20,4 GB; con overhead de activaciones, caché KV y el codificador visual, se recomienda al menos 24 GB de VRAM para contextos cortos y 32-48 GB para contextos largos o batches mayores.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB, RTX A6000 48 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) con contextos moderados; en GPUs de 16 GB probablemente no sea viable sin offloading a CPU.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); llama.cpp/Ollama no están declarados y requerirían conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ibyteohdear/qwen3_vl_32b_bnb_nf4 | 33,36B | no disponible | NF4 4-bit | apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | no disponible en la información | no disponible | bf16 (original) | no disponible en la información | Hugging Face |
| prithivMLmods/Qwen3-VL-32B-Instruct-abliterated-v1 | no disponible en la información | no disponible | bf16 (original) | no disponible en la información | Hugging Face |
| huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated | no disponible en la información | no disponible | bf16 (original) | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Contenido sensible: el modelo puede producir descripciones explícitas, sensibles u ofensivas según la imagen y el prompt; el autor lo etiqueta como `not-for-all-audiences`.
- No apto para producción con moderación estricta: la model card desaconseja explícitamente su uso en sistemas que requieran moderación de contenido estricta.
- Alucinación: la precisión puede fluctuar en contenido visual desconocido, sintético o muy abstracto, según el propio autor.
- Variabilidad de salida: el estilo, tono y razonamiento pueden variar según la formulación del prompt.
- Idiomas: optimizado para inglés; el rendimiento en castellano u otros idiomas no está garantizado y depende de prompt engineering.
- Licencia: Apache 2.0 declarada, pero la naturaleza abliterated y la etiqueta `not-for-all-audiences` implican riesgos reputacionales y legales en despliegues públicos; conviene revisar las condiciones del modelo base y del intermedio.
- Contexto: no se documenta la longitud de contexto soportada en esta compilación, lo que impide planificar cargas de documentos largos o vídeo extenso.
- Cuantización: la pérdida de precisión por NF4 puede degradar tareas de razonamiento fino o de lectura de texto en imágenes; no hay benchmarks publicados que cuantifiquen esta degradación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4
- Modelo intermedio (abliterated v1): https://huggingface.co/prithivMLmods/Qwen3-VL-32B-Instruct-abliterated-v1
- Variante abliterated de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated
- Modelo base original: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
