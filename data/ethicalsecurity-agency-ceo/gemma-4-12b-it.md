# EthicalSecurity-Agency-ceo/gemma-4-12B-it

## Resumen

Gemma 4 12B Unified es un modelo multimodal de código abierto desarrollado por Google DeepMind, publicado en el Hub de Hugging Face por el usuario EthicalSecurity-Agency-ceo como un fine-tune del modelo base google/gemma-4-12B. Se trata de un transformer decoder-only denso de 11.959.730.224 parámetros (aproximadamente 12B) con una ventana de contexto de 256K tokens y una arquitectura "unificada" sin codificadores externos: las imágenes y el audio se proyectan directamente al espacio de embeddings del LLM mediante capas lineales ligeras.

El modelo forma parte de la familia Gemma 4, que incluye variantes densas (E2B, E4B, 12B, 31B) y una variante Mixture-of-Experts (26B A4B). La versión 12B Unified destaca por su enfoque encoder-free, que reduce la latencia multimodal y permite fine-tuning de todas las modalidades en una sola pasada, además de soportar texto, imagen y audio como entradas y texto como salida. Su tamaño lo sitúa en el rango de GPU de consumo y estaciones de trabajo.

La relevancia actual del modelo radica en su combinación de contexto largo (256K), multimodalidad nativa (texto, imagen y audio) y licencia Apache 2.0, lo que facilita su adopción en entornos de producción y experimentación local sin dependencias de codificadores separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso con atención híbrida (sliding window local + atención global) y arquitectura unificada encoder-free |
| Parametros totales | 11.959.730.224 (aproximadamente 12B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos en safetensors; no se especifican cuantizaciones publicadas) |
| Idiomas soportados | Más de 140 idiomas según la model card de la familia Gemma 4 |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Gemma 4 12B Unified emplea un transformer decoder-only denso de 48 capas con un mecanismo de atención híbrido que intercala atención local de ventana deslizante (sliding window de 1024 tokens) con atención global completa, garantizando que la capa final sea siempre global. Para optimizar la memoria en contextos largos, las capas globales utilizan claves y valores unificados y aplican Proportional RoPE (p-RoPE). El vocabulario es de 262K tokens.

La característica diferencial de la variante "Unified" es su arquitectura encoder-free: a diferencia de otros modelos Gemma 4 que usan codificadores dedicados para visión y audio, el 12B Unified proyecta parches de imagen y formas de onda de audio directamente al espacio de embeddings del LLM mediante capas lineales ligeras. Esto elimina los codificadores separados, reduce la latencia multimodal y permite fine-tuning de todas las modalidades en una sola pasada. La model card indica que el modelo soporta texto, imagen y audio como entradas, con salida de texto. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto, razonamiento y matemáticas con modos de pensamiento configurables (thinking modes).
- Comprensión de imágenes con soporte de relación de aspecto y resolución variables.
- Comprensión de audio de forma nativa (sin codificador externo).
- Generación de código y capacidades agénticas mejoradas, con soporte nativo de function calling.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Capacidades multilingües en más de 140 idiomas.
- Procesamiento de contexto largo de hasta 256K tokens.
- Capacidad de agente autónomo y razonamiento multi-paso.
- Entrada any-to-any (texto, imagen, audio) con salida de texto.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 256K tokens de ventana, manteniendo el hilo de la conversación y el historial del cliente sin truncamientos agresivos.
- Generación de código en producción: soporta function calling nativo y puede integrarse en pipelines de CI/CD para generar, revisar y corregir código, así como invocar herramientas externas mediante tool calling.
- Análisis de documentos con imágenes: al aceptar imagen y texto con resolución variable, puede procesar capturas, diagramas y documentos escaneados junto con instrucciones textuales en un solo flujo.
- Transcripción y análisis de audio: su comprensión de audio nativa permite transcribir, resumir y responder preguntas sobre grabaciones sin depender de un codificador de audio separado.
- Asistentes locales en dispositivos de consumo: con 12B parámetros y arquitectura encoder-free, es desplegable en GPU de consumo y estaciones de trabajo para asistentes privados con multimodalidad.
- Agentes autónomos multi-paso: el soporte de function calling, razonamiento configurable y contexto de 256K lo hace adecuado para agentes que planifican, invocan herramientas y mantienen estado a lo largo de tareas largas.
- Búsqueda y recuperación aumentada (RAG) multimodal: puede indexar y consultar documentos que combinan texto, imágenes y audio dentro de una ventana de 256K tokens.
- Traducción y atención multilingüe: con más de 140 idiomas soportados, puede atender consultas y generar respuestas en múltiples lenguas dentro de un mismo sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia orientativa, un modelo denso de aproximadamente 12B parámetros en precisión FP16 requeriría del orden de 24 GB de VRAM solo para pesos, más memoria para el contexto KV; en cuantizaciones de 8 bits o 4 bits el requisito se reduciría aproximadamente a la mitad o a un cuarto, respectivamente, aunque estos valores no están confirmados en la documentación disponible.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del modelo, cabría esperar despliegue en GPU de estación de trabajo y servidor (por ejemplo, series A100, H100 o RTX 4090), pero no se confirma en la documentación.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño de 12B y la arquitectura encoder-free sugieren viabilidad en GPU de consumo de gama alta, pero no hay datos oficiales en la información disponible.
- Opciones de despliegue: el repositorio usa la librería `transformers` y el pipeline `any-to-any`; no se mencionan en la información disponible otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 12B Unified (este modelo) | 11.95B | 256K | Texto, imagen, audio | Apache 2.0 | Hugging Face (fine-tune publicado) |
| Gemma 4 E4B | 4.5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Familia Gemma 4 |
| Gemma 4 31B Dense | 30.7B | 256K | Texto, imagen | Apache 2.0 | Familia Gemma 4 |
| Gemma 4 26B A4B MoE | No disponible en la información | No disponible en la información | No disponible en la información | Apache 2.0 | Familia Gemma 4 |

La comparativa se limita a variantes de la propia familia Gemma 4, ya que la información proporcionada no incluye datos de modelos externos comparables. El 12B Unified se distingue del E4B por su mayor contexto (256K frente a 128K) y del 31B Dense por incluir audio nativo y una arquitectura encoder-free.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; como modelo entrenado con datos web a gran escala, es previsible que herede sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: no se cuantifica en la información disponible; como todo LLM, puede generar contenido plausible pero incorrecto, especialmente en tareas de razonamiento o con contextos ambiguos.
- Limitaciones de contexto o idioma: aunque soporta más de 140 idiomas, el rendimiento puede variar entre idiomas; el contexto máximo es de 256K tokens y las capas locales usan ventana deslizante de 1024 tokens, lo que puede afectar a la recuperación de información muy distante dentro del contexto.
- Restricciones de licencia: la licencia declarada es Apache 2.0, pero la model card enlaza a la licencia específica de Gemma 4 (https://ai.google.dev/gemma/docs/gemma_4_license); conviene revisar los términos de uso comercial de esa licencia antes de desplegar en producción.
- Caveats para producción: el modelo es un fine-tune publicado por un usuario (EthicalSecurity-Agency-ceo) con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa ni benchmarks publicados para esta variante concreta. La arquitectura encoder-free y el soporte de audio nativo requieren verificar la compatibilidad con el stack de inferencia elegido. No se especifican cuantizaciones publicadas, lo que puede complicar el despliegue en hardware limitado.

## Enlaces

- Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/gemma-4-12B-it
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4 12B: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
