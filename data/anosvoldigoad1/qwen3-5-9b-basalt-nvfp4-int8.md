# AnosVoldigoad1/Qwen3.5-9B-Basalt-NVFP4-INT8

## Resumen

Qwen3.5-9B-Basalt-NVFP4-INT8 es un paquete de cuantizaciones del modelo multimodal Qwen/Qwen3.5-9B publicado por el usuario AnosVoldigoad1 (curado por P.AI Studio) para el motor de inferencia PAI-Basalt. Incluye pesos en formato NVFP4 (nativo de las GPU Blackwell con arquitectura sm_120) en dos variantes de empaquetado (Compact y Standard) y pesos INT8 con cuantización por rotación en safetensors, tanto de la versión oficial como de una variante "Heretic" sin censura derivada de coder3101/Qwen3.5-9B-heretic.

El modelo base es un modelo de 9.000 millones de parámetros con capacidades de visión (pipeline image-text-to-text) y soporte multilingüe en once idiomas, entre ellos español, inglés, árabe, chino, japonés, coreano, ruso, turco, alemán, francés y persa. La relevancia de esta publicación radica en que permite ejecutar el modelo completo con visión en GPU Blackwell de gama doméstica con 8 GB de VRAM gracias a la variante Compact de 7,13 GB.

El repo ocupa 53,6 GB en total porque agrupa seis ficheros de pesos distintos, y la licencia heredada del modelo base es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mecanismo GDN de 4096 de ancho (según notas de la model card) y soporte MTP |
| Parámetros totales | 9.000 millones (según nombre del modelo base Qwen3.5-9B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (Compact y Standard), INT8 con rotación (INT8-ConvRot) |
| Idiomas soportados | en, fa, ar, zh, de, fr, es, ja, ko, ru, tr, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (.basalt) y safetensors (.safetensors) |

Variantes disponibles en el repositorio:

| Fichero | Variante | Tamaño | Notas |
|---|---|---|---|
| `basalt/qwen35_9b_nvfp4_compact.basalt` | Oficial, Basalt Compact | 7,13 GB | Recomendado para GPU Blackwell de 8-12 GB (GDN de 4096 + visión + MTP) |
| `basalt/qwen35_9b_nvfp4.basalt` | Oficial, Basalt Standard | 7,94 GB | Embeddings/visión en BF16 completos + backbone NVFP4 (12-16 GB+ VRAM) |
| `heretic-basalt/qwen35_9b_heretic_nvfp4_compact.basalt` | Heretic, Compact | 7,13 GB | Versión sin censura |
| `heretic-basalt/qwen35_9b_heretic_nvfp4.basalt` | Heretic, Standard | 7,94 GB | Versión sin censura |
| `int8-convrot/qwen35_9b_int8_convrot.safetensors` | Oficial, INT8-ConvRot | 12,00 GB | Pesos INT8 con rotación |
| `heretic-int8-convrot/qwen35_9b_heretic_int8_convrot.safetensors` | Heretic, INT8-ConvRot | 11,51 GB | Pesos INT8 sin censura |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B presenta una arquitectura transformer multimodal con un mecanismo denominado GDN de 4096 de ancho (según la descripción de la variante Compact) y soporte de decodificación multi-token (MTP). El pipeline declarado es image-text-to-text, lo que confirma la capacidad de procesar imágenes junto con texto. La cuantización aplicada por el autor conserva el embedding y las tablas auxiliares de visión en BF16 en la variante Standard, mientras que la variante Compact las reduce para caber en 8 GB de VRAM.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineación. La variante Heretic deriva del modelo coder3101/Qwen3.5-9B-heretic, cuya metodología de eliminación de censura no se detalla en el material consultado.

## Capacidades

- Generación de texto multimodal: entrada de imagen más texto y generación de respuesta textual (pipeline image-text-to-text).
- Comprensión de visión: análisis de imágenes integrado en el modelo base.
- Soporte multilingüe en once idiomas: inglés, persa, árabe, chino, alemán, francés, español, japonés, coreano, ruso y turco.
- Decodificación multi-token (MTP) según la documentación de la variante Compact.
- Variante Heretic sin censura orientada a entradas que el modelo oficial rechaza.
- Servidor local compatible con OpenAI y Anthropic mediante el motor PAI-Basalt (`basalt.exe serve`).
- No se ha documentado en la información disponible si el modelo soporta tool calling, agentes o razonamiento multi-paso de forma específica.

## Casos de uso

- Atención al cliente multimodal: el modelo puede recibir capturas de pantalla o fotografías de productos y responder en español u otros diez idiomas soportados, lo que permite gestionar incidencias con evidencia visual en una misma conversación.
- Análisis de documentos escaneados en local: la variante Compact de 7,13 GB cabe en GPU Blackwell de 8 GB, lo que facilita desplegar extracción y resumen de información de imágenes y textos sin depender de servicios en la nube.
- Desarrollo con servidor compatible OpenAI: `basalt.exe serve` expone una API compatible con OpenAI y Anthropic, lo que permite conectar el modelo a herramientas existentes que ya consumen esas interfaces sin escribir un cliente nuevo.
- Prototipado de aplicaciones multilingües: el soporte de once idiomas cubre mercados de Oriente Medio, Asia Oriental y Europa, útil para aplicaciones que atienden a usuarios en árabe, persa, chino, japonés o coreano desde un único modelo.
- Investigación sobre modelos sin censura: la variante Heretic sirve para estudiar el comportamiento de modelos filtrados frente a no filtrados en tareas de generación abierta, evaluación de sesgos y análisis de rechazos.
- Evaluación de cuantización NVFP4 sobre Blackwell: el repositorio permite comparar la fidelidad de la variante Compact frente a la Standard (con embeddings en BF16) y frente a INT8-ConvRot en la misma GPU, adecuado para estudios de degradación por cuantización.
- Despliegue local en Windows con RTX 50: la cadena de comandos documentada (`hf download` y `basalt.exe serve --kv nvfp4`) permite poner en marcha un servidor multimodal en un equipo de escritorio con GPU RTX 5050, 5060 o 5070.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,13 GB para la variante Compact, 7,94 GB para la Standard y 12,00 GB (11,51 GB en la Heretic) para INT8-ConvRot, según los tamaños de fichero publicados.
- GPU recomendadas: NVIDIA Blackwell (RTX 5050, RTX 5060, RTX 5070, hasta RTX 5090) con arquitectura sm_120; la variante Standard está indicada para 12-16 GB+ y el motor contempla perfiles de margen de memoria de 8 GB.
- Cabe en GPU de consumo: sí, en RTX 5050/5060/5070 con la variante Compact y en tarjetas de 12 GB o más con la Standard.
- Opciones de despliegue: PAI-Basalt v0.12.0 o superior para Windows x64 sm_120 (`basalt.exe serve --kv nvfp4`, servidor compatible con OpenAI y Anthropic); el repositorio advierte de que la versión stock `jesdga95/basalt` no habilita todo el ancho de capas y características de este modelo. Para los ficheros `.safetensors` no se documenta un motor alternativo en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Basalt-NVFP4-INT8 | 9B | no disponible | Sí (imagen-texto) | Apache 2.0 | Repo Hugging Face, requiere PAI-Basalt v0.12.0+ |
| Qwen/Qwen3.5-9B (base sin cuantizar) | 9B | no disponible | Sí | Apache 2.0 | Repo oficial en Hugging Face |
| coder3101/Qwen3.5-9B-heretic | 9B | no disponible | no disponible | no disponible | Repo Hugging Face (base de la variante sin censura) |

La presente publicación se diferencia del modelo base en los formatos de cuantización (NVFP4 y INT8-ConvRot) y en añadir variantes sin censura. No hay en la información disponible resultados de rendimiento que permitan cuantificar la degradación frente al modelo base.

## Limitaciones y advertencias

- Las cuantizaciones NVFP4 e INT8-ConvRot introducen pérdida de precisión frente al modelo base en BF16; la variante Compact reduce embeddings y tablas auxiliares de visión, lo que puede afectar especialmente a tareas visuales.
- Los ficheros `.basalt` requieren PAI-Basalt v0.12.0 o superior en Windows x64 con GPU Blackwell sm_120; la versión stock `jesdga95/basalt` no habilita todas las capacidades del modelo.
- La variante Heretic elimina mecanismos de rechazo, lo que implica riesgo de generar contenido inapropiado y responsabilidad legal para quien la despliegue.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados.
- No se detalla la metodología de cuantización ni de eliminación de censura, lo que dificulta auditar el proceso.
- La model card no especifica la longitud de contexto soportada; no debe asumirse un valor concreto en producción.
- Aunque la licencia declarada es Apache 2.0, la variante Heretic procede de un modelo quirúrgicamente modificado cuya condición legal de redistribución no se ha detallado en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es un artefacto reciente (creado el 31 de diciembre de 2026) sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/AnosVoldigoad1/Qwen3.5-9B-Basalt-NVFP4-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Base de la variante sin censura: https://huggingface.co/coder3101/Qwen3.5-9B-heretic
- Motor PAI-Basalt (releases): https://github.com/P-AI-Studio/PAI-Basalt/releases
- Repositorio PAI-Basalt: https://github.com/P-AI-Studio/PAI-Basalt
- Perfil de P.AI Studio en Hugging Face: https://huggingface.co/P-AI-Studio
