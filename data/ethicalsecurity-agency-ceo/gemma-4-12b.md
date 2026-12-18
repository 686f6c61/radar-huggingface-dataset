# EthicalSecurity-Agency-ceo/gemma-4-12B

## Resumen

Gemma 4 12B Unified es un modelo multimodal de código abierto desarrollado por Google DeepMind, integrado en la familia Gemma 4. Se trata de un modelo denso de 11,95 mil millones de parámetros con una arquitectura "encoder-free": en lugar de emplear codificadores dedicados para visión y audio, proyecta directamente parches de imagen y formas de onda de audio al espacio de embeddings del transformer mediante capas lineales ligeras. Esto reduce la latencia multimodal y permite ajustar todo el modelo en una sola pasada.

El modelo maneja entradas de texto, imagen, audio y vídeo, con una ventana de contexto de 256K tokens y soporte para más de 140 idiomas. Incorpora modos de razonamiento configurables (etiquetas think), soporte nativo de llamadas a funciones y un rol `system` nativo para conversaciones estructuradas. Su tamaño está pensado para ejecutarse en GPU de consumo y estaciones de trabajo locales.

Su relevancia actual radica en que combina multimodalidad nativa (sin codificadores externos) con un tamaño manejable en hardware de consumo, bajo licencia Apache 2.0, lo que facilita despliegues locales de agentes y aplicaciones multimodales sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only con atención híbrida (sliding window local + atención global), encoder-free para multimodal |
| Parametros totales | 11,95B (11.959.730.224 según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Más de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Gemma 4 12B Unified emplea un transformer denso decoder-only de 48 capas con un mecanismo de atención híbrido que intercala atención local de ventana deslizante (1024 tokens) con atención global completa, garantizando que la última capa sea siempre global. Las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE) para optimizar el uso de memoria en contextos largos. El vocabulario es de 262K tokens.

La innovación principal es su arquitectura "Unified" o encoder-free: elimina los codificadores de visión y audio presentes en otros modelos de la familia (como E2B, E4B y 31B) y proyecta directamente los parches de imagen y las formas de onda de audio al espacio de embeddings del LLM mediante capas lineales ligeras. Todas las modalidades fluyen a través de un único transformer decoder-only, lo que reduce la latencia multimodal y permite el ajuste fino completo en una sola pasada. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la documentación proporcionada.

## Capacidades

- Generación de texto, razonamiento y matemáticas con modos de pensamiento configurables (etiquetas think).
- Comprensión multimodal nativa: texto, imagen (con soporte de relación de aspecto y resolución variables), audio y vídeo como entrada; salida de texto.
- Generación de código con mejoras notables en benchmarks de programación según la model card.
- Soporte nativo de llamadas a funciones (function calling) y flujos agénticos autónomos.
- Razonamiento multi-paso y capacidades de agente.
- Multilingüe: más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas y controlables.
- Arquitectura encoder-free que reduce la latencia multimodal y permite ajuste fino unificado.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 256K tokens, lo que permite mantener historiales extensos y documentación de referencia sin truncar.
- Generación de código en producción: con soporte de function calling y rol `system` nativo, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o asistencia en refactorizaciones.
- Agentes autónomos locales: su tamaño (11,95B) y arquitectura encoder-free permiten desplegar agentes multi-paso en GPU de consumo, ejecutando tareas de planificación y uso de herramientas sin depender de la nube.
- Análisis de documentos multimodales: al aceptar imagen y texto con resolución variable, puede extraer información de capturas, diagramas o documentos escaneados junto con su contexto textual.
- Transcripción y comprensión de audio local: la entrada de audio nativa sin codificador externo facilita aplicaciones de resumen de reuniones o análisis de grabaciones en dispositivos locales.
- Procesamiento de vídeo para moderación o descripción: la entrada de vídeo combinada con el contexto largo permite analizar secuencias y generar descripciones o alertas.
- Asistencia multilingüe: con más de 140 idiomas, es adecuado para traducción, resumen y atención en entornos multiculturales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación proporcionada. Como referencia orientativa, un modelo denso de 11,95B en precisión completa (FP16/BF16) requeriría aproximadamente 24 GB de VRAM solo para pesos, más memoria para el contexto de 256K tokens.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cabría esperar despliegue en GPU de estación de trabajo o consumo de gama alta, pero no se confirma en la model card.
- Cabe en consumer GPU: no disponible (el tamaño del repo es de 24,0 GB, lo que sugiere que en FP16 no cabe en GPU de consumo de 16 GB sin cuantización).
- Opciones de despliegue: compatible con transformers (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia |
|---|---|---|---|---|
| Gemma 4 12B Unified | 11,95B | 256K | Texto, imagen, audio, vídeo | Apache 2.0 |
| Gemma 4 E4B | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 |
| Gemma 4 31B Dense | 30,7B | 256K | Texto, imagen | Apache 2.0 |
| Gemma 4 26B A4B MoE | 26B totales (4B activos) | 256K | No disponible | Apache 2.0 |

La comparativa se limita a modelos de la propia familia Gemma 4, ya que no se dispone de datos de benchmarks ni de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; como todo modelo entrenado con datos web, es probable que herede sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: no se cuantifica en la documentación; debe considerarse presente en tareas de generación abierta.
- Limitaciones de contexto o idioma: el contexto es de 256K tokens, pero no se detalla el rendimiento efectivo en contextos muy largos; el soporte de 140 idiomas no implica calidad uniforme en todos ellos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card enlaza a la licencia de Gemma 4 (`ai.google.dev/gemma/docs/gemma_4_license`), por lo que conviene revisar los términos específicos de esa licencia enlazada.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y el repositorio pertenece a un autor externo ("EthicalSecurity-Agency-ceo") que replica la model card de Google DeepMind; se recomienda verificar la procedencia y autenticidad de los pesos antes de usarlos en producción.
- La arquitectura encoder-free puede implicar diferencias de rendimiento frente a modelos con codificadores dedicados en tareas multimodales específicas, aunque no se aportan datos al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/gemma-4-12B
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
