# bot3145/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo de lenguaje multimodal nativo de tipo agente, publicado como pesos abiertos por Moonshot AI. Se presenta como el modelo más capaz de la clase 3T de la compañía y el primero de la serie K3.1, obtenido mediante post-entrenamiento a partir de Kimi K3 con aprendizaje por refuerzo conjunto a gran escala en cientos de dominios.

La arquitectura es un transformer de mezcla de expertos (MoE) con 2,8 billones de parámetros totales y 104.000 millones activados por token, 93 capas (una densa) y una ventana de contexto de un millón de tokens. Su composición de atención combina 69 capas KDA y 24 capas Gated DSA, con 896 expertos, 16 seleccionados por token y 2 expertos compartidos.

Es relevante porque combina contexto de un millón de tokens, multimodalidad nativa (texto e imagen) y capacidades agénticas en un modelo de pesos abiertos, orientado a tareas de programación, creación 3D, investigación financiera y precisión factual. La ficha se basa en la model card del repositorio de Hugging Face `bot3145/Kimi-K3.1-Pro`, que replica la información de Moonshot AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) |
| Parametros totales | 2,8T |
| Parametros activos | 104B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | 8-bit (tag `8-bit` en Hugging Face); `compressed-tensors` |
| Idiomas soportados | no disponible |
| Licencia | `kimi-k3.1-pro` (etiqueta `other` en Hugging Face) |
| Formato de pesos | safetensors |
| Capas | 93 (1 densa) |
| Composicion de atencion | 69 KDA + 24 Gated DSA |
| Dimension oculta de atencion | 7168 |
| Cabezas de atencion | 96 |
| Dimension de cabeza de indice DSA | 128 |
| Cabezas de indice DSA | 32 |
| Top-K de indice DSA | 2048 |
| Dimension latente MoE | 3584 |
| Dimension oculta MoE por experto | 3072 |
| Numero de expertos | 896 |
| Expertos seleccionados por token | 16 |
| Expertos compartidos | 2 |
| Tamano de vocabulario | 160K |
| Tamano del repositorio | 1561,4 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 93 capas, de las cuales solo una es densa. La atención no es uniforme: 69 capas emplean KDA (atención con decaimiento lineal) y 24 capas emplean Gated DSA (atención dispersa con puerta e índice top-K de 2048 sobre 32 cabezas de índice de dimensión 128). La dimensión oculta de atención es 7168 con 96 cabezas. El bloque MoE opera en un espacio latente de dimensión 3584, con 896 expertos de dimensión oculta 3072 cada uno, 16 expertos seleccionados por token y 2 expertos compartidos. El vocabulario es de 160K tokens.

El post-entrenamiento parte de Kimi K3 y aplica aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios downstream. La model card no detalla el número de tokens de preentrenamiento, la composición del dataset ni si se usaron técnicas concretas de RLHF o DPO; esos datos figuran como no disponibles. La innovación técnica destacable es la combinación de capas KDA y Gated DSA, que permite sostener una ventana de contexto de un millón de tokens con atención dispersa indexada, junto con el diseño MoE de espacio latente.

## Capacidades

- Generación de texto y razonamiento multimodal nativo (entrada de texto e imagen, pipeline `image-text-to-text`).
- Programación y tareas de código, con mejoras declaradas en coding respecto a Kimi K3.
- Creación 3D y tareas de investigación financiera, según la model card.
- Precisión factual mejorada mediante el post-entrenamiento con RL conjunto.
- Capacidades agénticas y razonamiento multi-paso, con ventana de contexto de 1M tokens.
- Conversacional (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas soportados no están listados.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Programación en producción: el modelo puede generar y revisar código en repositorios grandes gracias a su contexto de 1M tokens, lo que permite cargar múltiples ficheros y el historial de cambios en una sola ventana; la model card declara mejoras específicas en coding.
- Agentes autónomos multi-paso: con 104B parámetros activos y contexto de 1M tokens, puede planificar y ejecutar cadenas de acciones sobre documentación extensa y mantener el estado de la tarea a lo largo de muchas iteraciones.
- Investigación financiera: la model card cita mejoras en financial research; el modelo puede analizar informes anuales, transcripciones y series de datos extensas dentro de una única ventana de contexto.
- Creación 3D asistida: con entrada de imagen y texto, puede interpretar referencias visuales y generar descripciones o código para escenas y activos 3D, un dominio citado explícitamente como mejorado.
- Análisis de documentos e imágenes combinados: al ser multimodal nativo, permite extraer información de capturas, diagramas y documentos escaneados junto con texto largo, útil en auditoría y extracción de datos.
- Atención al cliente automatizada: puede gestionar conversaciones multi-turno con contexto largo (1M tokens) para mantener el historial completo de un cliente y consultar políticas internas extensas.
- Verificación factual y control de calidad: la mejora declarada en factual accuracy lo hace adecuado para tareas de comprobación de afirmaciones contra fuentes largas cargadas en contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona mejoras cualitativas en coding, creación 3D, investigación financiera, precisión factual y capacidades agénticas, pero no incluye cifras de MMLU, HumanEval, GSM8K ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1561,4 GB y el modelo tiene 2,8T parámetros totales con 104B activos; no se han publicado cifras de VRAM por cuantización.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no disponible; por el tamaño del repositorio y los parámetros totales, no es viable en GPU de consumo sin cuantización agresiva, pero no hay datos confirmados.
- Opciones de despliegue: la librería declarada es `transformers`, con tags `endpoints_compatible` y `compressed-tensors`; no se detallan soportes de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro | 2,8T | 104B | 1M tokens | `kimi-k3.1-pro` (other) | Pesos abiertos en Hugging Face |
| Kimi K3 | no disponible | no disponible | no disponible | no disponible | Modelo base citado en la model card |
| Alternativas de la misma clase | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada en la información disponible es con Kimi K3, del que Kimi K3.1 Pro es post-entrenado; no se aportan parámetros, contexto ni licencia de Kimi K3. No hay datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta una evaluación específica; la model card declara mejoras en precisión factual, pero no aporta métricas.
- Limitaciones de contexto o idioma: el contexto es de 1M tokens, pero los idiomas soportados no están listados, por lo que el rendimiento multilingüe no puede evaluarse con los datos disponibles.
- Restricciones de licencia: la licencia es `kimi-k3.1-pro` con etiqueta `other`; no se detallan los términos de uso comercial en la información proporcionada, por lo que deben consultarse en el fichero LICENSE del repositorio antes de usarlo en producción.
- Caveats para producción: el repositorio tiene 1561,4 GB y el modelo declara 2,8T parámetros totales; el despliegue requiere infraestructura de gran escala y no hay datos publicados de VRAM, latencia ni throughput.
- El recuento de parámetros de Hugging Face figura como no verificado; no deben inferirse tamaño de pesos ni VRAM a partir de él.
- El repositorio `bot3145/Kimi-K3.1-Pro` tiene 0 descargas y 0 likes y fue creado el 2026-12-29; la model card referencia los canales oficiales de Moonshot AI, por lo que conviene verificar la procedencia de los pesos antes de su uso.

## Enlaces

- Hugging Face: https://huggingface.co/bot3145/Kimi-K3.1-Pro
- Organización Moonshot AI en Hugging Face: https://huggingface.co/moonshotai
- Blog técnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Quickstart de API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Chat: https://www.kimi.ai
- Página de Moonshot AI: https://www.moonshot.ai
- X (Twitter): https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
- Licencia: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
