# DewTechAI/gemma-4-E4B

## Resumen

Gemma 4 E4B es un modelo multimodal de la familia Gemma 4 desarrollada por Google DeepMind, publicada en el repositorio de Hugging Face bajo el identificador `DewTechAI/gemma-4-E4B`. Se trata de la variante de 4.500 millones de parámetros efectivos (8.000 millones contando las tablas de embeddings) dentro de una familia que cubre desde dispositivos móviles hasta servidores, con arquitecturas densas y Mixture-of-Experts. El modelo procesa texto, imagen y audio, y genera texto, lo que lo convierte en un modelo "any-to-any" orientado a despliegues en el borde y en portátiles.

La relevancia de esta variante radica en su eficiencia: incorpora Per-Layer Embeddings (PLE), una técnica que asigna a cada capa del decoder su propia tabla de embeddings de pequeño tamaño para maximizar la eficiencia paramétrica sin añadir profundidad ni anchura al modelo. Con 128.000 tokens de contexto, ventana deslizante de 512 tokens y soporte para más de 140 idiomas, E4B está diseñado para ejecutarse en dispositivos con recursos limitados manteniendo capacidades de razonamiento, código y multimodalidad.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors y compatible con la librería `transformers`. El repositorio ocupa 16 GB, coherente con los aproximadamente 8.000 millones de parámetros totales almacenados en precisión completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención híbrida (sliding window local + atención global) y Per-Layer Embeddings (PLE) |
| Parametros totales | 8.000 millones (7.996.156.490 según metadatos del Hub); 4.500 millones efectivos |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Gemma 4 E4B emplea un transformer decoder-only con un mecanismo de atención híbrido que intercala capas de atención local con ventana deslizante de 512 tokens y capas de atención global completa, garantizando que la última capa sea siempre global. Las capas globales utilizan claves y valores unificados y aplican Proportional RoPE (p-RoPE) para optimizar el consumo de memoria en contextos largos. El modelo tiene 42 capas y un vocabulario de 262.000 tokens.

La innovación principal de la serie E es el uso de Per-Layer Embeddings (PLE): en lugar de aumentar el número de capas o parámetros, cada capa del decoder dispone de su propia tabla de embeddings por token. Estas tablas son grandes pero solo se consultan mediante búsquedas rápidas, lo que explica la diferencia entre los 4.500 millones de parámetros efectivos y los 8.000 millones totales. El modelo incorpora además un codificador de visión de aproximadamente 150 millones de parámetros y un codificador de audio de aproximadamente 300 millones. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto con modo de razonamiento configurable (thinking modes).
- Procesamiento multimodal de entrada: texto, imagen con soporte de relación de aspecto y resolución variables, y audio.
- Generación de código y capacidades de razonamiento matemático.
- Soporte nativo de function calling y tool calling.
- Capacidades agénticas para flujos autónomos y razonamiento multi-paso.
- Soporte multilingüe en más de 140 idiomas.
- Soporte nativo del rol `system` en el prompt, lo que permite conversaciones más estructuradas y controlables.
- Procesamiento de vídeo como modalidad de entrada (según la documentación de la familia Gemma 4).

## Casos de uso

- Asistente en dispositivo móvil: con 4.500 millones de parámetros efectivos y 128K de contexto, el modelo puede ejecutarse localmente en teléfonos de gama alta y portátiles, ofreciendo asistencia conversacional sin conexión y con privacidad de datos.
- Atención al cliente automatizada: el soporte nativo del rol `system` y la ventana de 128K tokens permiten gestionar conversaciones multi-turno con contexto extenso, manteniendo instrucciones persistentes de marca y políticas.
- Transcripción y comprensión de audio: el codificador de audio de ~300M parámetros permite integrar el modelo en pipelines de análisis de llamadas, reuniones o notas de voz, generando resúmenes y respuestas directamente desde audio.
- Análisis de documentos con imágenes: la entrada de imagen con resolución variable permite procesar capturas de pantalla, formularios o gráficos junto a texto, útil en extracción de información y automatización de flujos documentales.
- Generación de código asistida en el editor: el soporte de tool calling y las mejoras en benchmarks de código permiten integrarlo en entornos de desarrollo para autocompletado, refactorización y generación de tests.
- Agentes autónomos de automatización: el soporte de function calling y razonamiento multi-paso habilita agentes que encadenan llamadas a APIs y herramientas para tareas como reservas, consultas a bases de datos o gestión de correo.
- Traducción y localización multilingüe: con más de 140 idiomas soportados, el modelo puede emplearse en pipelines de traducción automática y localización de contenido en contextos con recursos limitados de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de ~8.000 millones de parámetros en precisión completa (fp16/bf16) requiere del orden de 16 GB de VRAM solo para los pesos, a lo que hay que sumar la memoria del contexto y los codificadores de visión y audio.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: el modelo está diseñado para despliegue en dispositivos de borde, portátiles y móviles de gama alta según la documentación de la familia, pero no se especifican modelos de GPU concretos.
- Opciones de despliegue: compatible con `transformers` (librería declarada en el repositorio). No se mencionan otras opciones como vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia |
|---|---|---|---|---|
| Gemma 4 E4B | 4,5B efectivos (8B totales) | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 E2B | 2,3B efectivos (5,1B totales) | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 12B Unified | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 26B A4B MoE | 25,2B totales / 3,8B activos | 256K | Texto, imagen | Apache 2.0 |

Dentro de la propia familia Gemma 4, E4B ocupa el segundo escalón por tamaño, por encima de E2B y por debajo de 12B Unified. Frente a E2B duplica los parámetros efectivos manteniendo el mismo contexto de 128K y las mismas modalidades. Frente a 12B Unified, E4B sacrifica la mitad de la ventana de contexto (128K frente a 256K) y parámetros a cambio de eficiencia para despliegue en dispositivo. No se dispone de datos de benchmarks que permitan comparar el rendimiento con modelos de otras familias.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, aunque como modelo entrenado con datos web es previsible que herede sesgos de sus fuentes.
- Riesgo de alucinación: no se cuantifica en la información disponible; como todo modelo generativo, puede producir contenido plausible pero incorrecto, especialmente en tareas de razonamiento o datos factuales.
- Limitaciones de contexto: la ventana es de 128K tokens, la mitad que las variantes 12B, 26B A4B y 31B de la misma familia. La ventana deslizante de 512 tokens puede afectar a tareas que requieran atención detallada sobre segmentos muy largos.
- Restricciones de licencia: la licencia declarada es Apache 2.0, aunque el campo `license_link` de la model card apunta a la página de licencia de Gemma 4 de Google; conviene verificar los términos exactos antes de uso comercial.
- Advertencia de procedencia: el repositorio pertenece a la cuenta `DewTechAI`, no a Google DeepMind, y registra 0 descargas y 0 likes en el momento de la consulta. La model card reproduce la documentación oficial de Gemma 4, por lo que la autenticidad y el estado de los pesos no están verificados por el autor original.
- El modelo está orientado a dispositivo y puede tener menor rendimiento que las variantes mayores de la familia en tareas complejas de razonamiento o código.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DewTechAI/gemma-4-E4B
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de Google DeepMind: https://deepmind.google/models/gemma/
