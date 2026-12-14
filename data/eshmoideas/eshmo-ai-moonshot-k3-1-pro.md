# eshmoideas/eshmo-ai-moonshot-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo multimodal nativo de pesos abiertos desarrollado por Moonshot AI, presentado como su modelo más capaz de la clase 3T hasta la fecha. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 2,8 billones de parámetros totales y 104.000 millones activados por token, lo que permite un equilibrio entre capacidad y coste computacional en inferencia. La model card lo describe como un modelo "agentic" entrenado mediante refuerzo conjunto a gran escala sobre cientos de dominios, con una ventana de contexto de 1 millón de tokens.

La ficha que nos ocupa corresponde a una réplica publicada por el usuario `eshmoideas` bajo el identificador `eshmoideas/eshmo-ai-moonshot-K3.1-Pro`, con un tamaño de repositorio de 1.561,4 GB y cuantización en 8 bits mediante `compressed-tensors`. El pipeline declarado es `image-text-to-text`, lo que confirma su naturaleza multimodal (entrada de imagen y texto). Es relevante ahora porque combina contexto de un millón de tokens, arquitectura MoE de gran escala y capacidades multimodales y de agente en un único modelo de pesos abiertos, algo poco habitual en la categoría de modelos de más de un billón de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atención híbrida: 69 capas KDA + 24 capas Gated DSA |
| Parametros totales | 2,8T (2,8 billones) |
| Parametros activos | 104B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8-bit (`compressed-tensors`); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | `kimi-k3.1-pro` (etiquetada como `license: other`) |
| Formato de pesos | safetensors (librería `transformers`, `custom_code`) |

Datos adicionales de arquitectura recogidos en la model card: 93 capas (1 densa), dimensión oculta de atención 7168, 96 cabezas de atención, dimensión de cabeza de índice DSA 128, 32 cabezas de índice DSA, top-K DSA 2048, dimensión latente MoE 3584, dimensión oculta MoE por experto 3072, 896 expertos, 16 expertos seleccionados por token, 2 expertos compartidos y vocabulario de 160K.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con atención híbrida compuesta por 69 capas KDA (atención con decaimiento lineal, del inglés *Kimi Delta Attention*) y 24 capas Gated DSA (atención dispersa con compuerta). Esta combinación busca reducir el coste de atención en contextos muy largos (hasta un millón de tokens) frente a la atención completa tradicional, manteniendo capacidad de recuperación de información. El bloque MoE utiliza 896 expertos con 16 activos por token más 2 expertos compartidos, y una dimensión latente de 3584, lo que reduce el coste de comunicación y memoria frente a un MoE sin dimensión latente.

El entrenamiento parte de Kimi K3 y se somete a un post-entrenamiento con refuerzo conjunto a gran escala (*joint reinforcement learning*) sobre cientos de dominios downstream. La model card no detalla el número exacto de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO de forma explícita; únicamente menciona el refuerzo conjunto como técnica principal de post-entrenamiento. Se destaca como innovación técnica la atención híbrida KDA/DSA y la ventana de contexto de un millón de tokens.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Capacidades multimodales nativas: entrada de imagen y texto (`image-text-to-text`).
- Programación y generación de código, con mejoras declaradas en tareas de *coding*.
- Creación 3D, según la model card.
- Investigación financiera y análisis de datos, según la model card.
- Mayor precisión factual frente a la generación anterior, según la model card.
- Capacidades de agente y razonamiento multi-paso (*agentic capabilities*).
- Ventana de contexto de hasta 1.000.000 tokens para documentos extensos y conversaciones largas.
- Compatibilidad con endpoints (`endpoints_compatible`).
- Soporte de *tool calling* / *function calling*: no disponible de forma explícita en la información proporcionada.
- Modo de razonamiento (*thinking mode*): no disponible en la información proporcionada.
- Soporte multilingüe: no disponible (los idiomas no están listados).

## Casos de uso

- Análisis de repositorios de código completos: con 1.000.000 de tokens de contexto, el modelo puede ingerir bases de código extensas y responder preguntas de arquitectura, refactorización o detección de errores sin trocear el contexto.
- Asistentes de programación en producción: su capacidad declarada en *coding* y su naturaleza de agente permiten integrarlo en pipelines de CI/CD para revisión automática de *pull requests* o generación de pruebas.
- Investigación financiera asistida: la model card destaca mejoras en investigación financiera; el modelo puede analizar informes extensos, extraer métricas y generar resúmenes con contexto de un millón de tokens.
- Creación 3D y diseño asistido: la capacidad multimodal y la mejora declarada en creación 3D lo hacen adecuado para tareas de generación y edición de escenas a partir de descripciones o imágenes.
- Agentes autónomos multi-paso: su entrenamiento con refuerzo conjunto sobre dominios downstream y su orientación *agentic* lo hacen apto para flujos de trabajo que requieren planificación y ejecución de varias etapas.
- Atención al cliente multimodal: al aceptar imagen y texto, puede gestionar conversaciones donde el usuario adjunta capturas o documentos, manteniendo el hilo durante contextos muy largos.
- Análisis documental de gran volumen: con un millón de tokens puede procesar contratos, expedientes o informes completos en una sola pasada sin recuperación externa.
- Asistencia a la investigación académica: revisión de literatura extensa y síntesis de múltiples artículos en una única ventana de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 2,8T de parámetros totales y cuantización de 8 bits, el peso en memoria sería del orden de varios terabytes; no obstante, la model card no proporciona cifras de VRAM y el recuento de parámetros no está verificado, por lo que no se infiere un valor concreto.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del modelo (repositorio de 1.561,4 GB), el despliegue requiere clústeres multi-GPU de gama alta (A100/H100 o superiores); no obstante, no se confirma en la documentación.
- ¿Cabe en GPU de consumo? No disponible; por el tamaño del repositorio y el número de parámetros, no es viable en una GPU de consumo individual.
- Opciones de despliegue: la librería declarada es `transformers` con `custom_code` y `compressed-tensors`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, la model card sitúa a Kimi K3.1 Pro como el modelo de clase 3T más capaz de Moonshot AI hasta la fecha y lo compara implícitamente con su predecesor Kimi K3, del que deriva mediante post-entrenamiento.

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi K3.1 Pro (Moonshot AI) | 2,8T (104B activos) | 1.000.000 tokens | `kimi-k3.1-pro` (other) | Pesos abiertos en Hugging Face |
| Kimi K3 | no disponible | no disponible | no disponible | no disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; como todo modelo entrenado con datos web a gran escala, es probable que herede sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: no se cuantifica en la model card; la mejora declarada en precisión factual no elimina el riesgo inherente en modelos de lenguaje.
- Limitaciones de contexto o idioma: los idiomas soportados no están listados, por lo que no se puede confirmar el rendimiento multilingüe. El contexto máximo es de 1.000.000 tokens, pero no se detalla el rendimiento efectivo en el extremo superior de esa ventana.
- Restricciones de licencia: la licencia se etiqueta como `other` con nombre `kimi-k3.1-pro`; no se especifican en la información disponible los términos de uso comercial, por lo que debe revisarse el archivo `LICENSE` del repositorio antes de un uso en producción.
- Caveat de producción: el repositorio corresponde a una réplica publicada por el usuario `eshmoideas`, no al repositorio oficial de Moonshot AI; conviene verificar la integridad y procedencia de los pesos antes de desplegarlos.
- El recuento de parámetros no está verificado y el tamaño del repositorio (1.561,4 GB) es muy elevado, lo que implica requisitos de almacenamiento y despliegue considerables.
- No se documentan opciones de cuantización más allá de 8-bit, lo que limita el despliegue en hardware con menos memoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/eshmoideas/eshmo-ai-moonshot-K3.1-Pro
- Repositorio oficial de Moonshot AI en Hugging Face: https://huggingface.co/moonshotai
- Blog técnico de Kimi K3.1 Pro: https://www.kimi.ai/blog/kimi-k3-1-pro
- Guía de inicio rápido de la API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Página principal de Moonshot AI: https://www.moonshot.ai
- Chat de Kimi: https://www.kimi.ai
- Organización en ModelScope: https://modelscope.cn/organization/moonshotai
- Discord de Kimi.ai: https://discord.gg/TYU2fdJykW
- Cuenta de X de Kimi: https://twitter.com/kimi_moonshot
