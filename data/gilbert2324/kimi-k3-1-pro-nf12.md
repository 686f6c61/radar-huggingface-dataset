# gilbert2324/Kimi-K3.1-Pro-NF12

## Resumen

Kimi-K3.1-Pro-NF12 es una versión cuantizada del modelo Kimi K3.1 Pro desarrollada por Moonshot AI, publicada por el usuario gilbert2324 en Hugging Face. Se trata de un modelo de lenguaje nativamente multimodal y orientado a tareas agénticas, con arquitectura Mixture-of-Experts (MoE) de 2,8 billones de parámetros totales y 104.000 millones de parámetros activos por token. Es el primer modelo de la serie K3.1 y se presenta como el modelo de clase 3T más capaz de Moonshot hasta la fecha, con una ventana de contexto de un millón de tokens.

La particularidad de esta ficha es la cuantización NF12, que actúa únicamente sobre los pesos en BF16 para comprimirlos de forma aproximadamente sin pérdida a unos 12 bits. Según la model card, esto reduce el tamaño del checkpoint en 26,8 GiB sin degradación de precisión y, sobre 8 GPUs B300 en paralelo de tensor, ahorra unos 5,38 GiB por GPU (43,01 GiB en total), lo que se traduce principalmente en más espacio para la caché KV.

El modelo resulta relevante para desarrolladores e investigadores que necesitan desplegar un modelo multimodal de contexto ultralargo en clústeres de GPUs de gama alta (B300), con capacidades de razonamiento, código, creación 3D e investigación financiera. La cuantización NF12 facilita el ajuste en memoria sin sacrificar calidad, aunque su despliegue requiere infraestructura muy específica y el ecosistema de herramientas es todavía incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con 93 capas (1 densa) y atención híbrida: 69 KDA + 24 Gated DSA |
| Parametros totales | 2.818.830.909.627 (2,8T) |
| Parametros activos | 104B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | NF12 (sobre pesos BF16, ~12 bits, sin pérdida declarada); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro (license: other) |
| Formato de pesos | safetensors |
| Dimension oculta de atencion | 7168 |
| Numero de cabezas de atencion | 96 |
| Dimension de cabeza de indice DSA | 128 |
| Numero de cabezas de indice DSA | 32 |
| Top-K de indice DSA | 2048 |
| Tamano del repo | 1533,0 GB |

## Arquitectura y entrenamiento

Kimi K3.1 Pro es un transformer MoE con 93 capas, de las cuales solo una es densa. La composición de capas de atención es híbrida: 69 capas usan KDA (atención de tipo lineal, presumiblemente una variante de atención lineal eficiente) y 24 capas usan Gated DSA (atención dispersa con compuerta e índice, con 32 cabezas de índice de dimensión 128 y Top-K de 2048). La dimensión oculta de atención es 7168 y el modelo tiene 96 cabezas de atención. La dimensión latente del MoE no está completamente disponible en la información proporcionada.

Según la model card, el modelo se ha post-entrenado a partir de Kimi K3 mediante aprendizaje por refuerzo conjunto a gran escala en cientos de dominios downstream. No se especifican el número de tokens de entrenamiento ni la composición del dataset. La innovación destacable es la combinación de atención lineal (KDA) con atención dispersa (DSA) para sostener un contexto de un millón de tokens, junto con la cuantización NF12 que comprime pesos BF16 a ~12 bits sin pérdida de precisión declarada.

## Capacidades

- Generación de texto conversacional y razonamiento de múltiples pasos.
- Capacidades de código y programación, con mejoras sustanciales declaradas en la model card.
- Creación 3D.
- Investigación financiera.
- Precisión factual mejorada respecto a Kimi K3.
- Modelo nativamente multimodal: pipeline image-text-to-text, acepta imágenes y texto.
- Capacidades agénticas: orientado a tareas de agente y razonamiento multi-paso.
- Ventana de contexto de 1M tokens para documentos y conversaciones muy largas.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de documentación extensa: con 1M tokens de contexto, el modelo puede ingerir informes financieros completos, expedientes legales o repositorios de código enteros y responder preguntas sobre ellos sin fragmentación.
- Investigación financiera asistida: la model card destaca mejoras en investigación financiera; se usaría para sintetizar informes, comparar estados contables y extraer métricas de documentos largos.
- Generación y revisión de código en pipelines: adecuado para tareas de programación agéntica donde el modelo lee un repositorio, propone parches y razona sobre dependencias, gracias a su contexto ultralargo y capacidades de código.
- Creación 3D asistida: según la model card, el modelo mejora en creación 3D; se emplearía para generar descripciones, scripts o especificaciones de escenas y assets a partir de instrucciones e imágenes.
- Agentes autónomos multi-paso: su orientación agéntica y su contexto de 1M tokens permiten mantener el estado de tareas largas con muchas herramientas y observaciones intermedias.
- Asistentes multimodales: al ser image-text-to-text, puede atender consultas sobre capturas, diagramas o documentos escaneados combinados con texto largo.
- Despliegue en clústeres B300 con cuantización NF12: equipos con 8 GPUs B300 pueden servir el modelo en paralelo de tensor con más caché KV disponible, útil para inferencia de alto rendimiento con contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 1533,0 GB; con cuantización NF12 el checkpoint se reduce en 26,8 GiB respecto a BF16. El despliegue validado usa 8 GPUs B300 en paralelo de tensor, con un ahorro de 5,38 GiB por GPU (43,01 GiB total).
- GPU recomendadas: 8x B300 (configuración validada en la model card). No se documentan otras configuraciones.
- ¿Cabe en GPU consumer? No; el tamaño del modelo (2,8T parámetros) y del repo (1,5 TB) lo hacen inviable en GPUs consumer.
- Opciones de despliegue: Sonar (versión nightly) con `--tensor-parallel-size 8`, `--dtype bfloat16`, `--quantization-config '{"linear":"nf12"}'` y `--max-model-len 1048576`. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI para esta variante cuantizada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-NF12 | 2,8T | 104B | 1M | kimi-k3.1-pro (other) | Hugging Face (cuantizado por tercero) |
| moonshotai/Kimi-K3.1-Pro (base) | 2,8T | 104B | 1M | kimi-k3.1-pro (other) | Hugging Face (oficial) |
| Kimi K3 (predecesor) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NF12 la publica un tercero (gilbert2324), no Moonshot AI; la garantía de "cero degradación" es una afirmación del autor de la cuantización, no verificada de forma independiente.
- El despliegue requiere hardware muy específico (8x B300) y una herramienta propietaria (Sonar en versión nightly); el ecosistema estándar (vLLM, TGI, llama.cpp) no está confirmado.
- Licencia "other" con nombre kimi-k3.1-pro: es necesario revisar los términos del modelo base para uso comercial; no se detallan restricciones en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card declara mejoras en precisión factual, pero no se aportan métricas.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día; madurez y validación comunitaria mínimas.
- El tamaño del repo (1,5 TB) impone requisitos de almacenamiento y ancho de banda considerables.
- No se confirma soporte de tool calling ni de modo de razonamiento explícito en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gilbert2324/Kimi-K3.1-Pro-NF12
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Repositorio NF12: https://github.com/dphnAI/NF12
- Sonar (motor de inferencia): https://github.com/dphnAI/sonar
- Instalador de Sonar: https://sonar.dphn.ai/install.sh
- Blog técnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Quickstart de API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Chat: https://www.kimi.ai
- Web de Moonshot AI: https://www.moonshot.ai
- Organización en Hugging Face: https://huggingface.co/moonshotai
- X (Twitter): https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
- Licencia: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
