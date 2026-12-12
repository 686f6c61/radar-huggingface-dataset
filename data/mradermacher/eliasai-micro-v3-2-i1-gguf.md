# mradermacher/EliasAI-Micro-v3.2-i1-GGUF

## Resumen

EliasAI-Micro-v3.2-i1-GGUF es una cuantización en formato GGUF del modelo ETME-TECH/EliasAI-Micro-v3.2, publicada por el usuario mradermacher. Se trata de un modelo de aproximadamente 1.006 millones de parámetros (1B), orientado a conversación, razonamiento, tool calling y despliegue en entornos de borde (edge), con el alemán como idioma principal declarado en las etiquetas de la model card. La nomenclatura de las etiquetas sugiere una base derivada de la familia Qwen3.5, aunque el dato no se explicita en la información disponible.

La relevancia de esta publicación es práctica: mradermacher genera cuantizaciones con matriz de importancia (imatrix) para una amplia gama de niveles de compresión, desde IQ1_S hasta Q6_K, lo que permite ejecutar un modelo de 1B parámetros en hardware muy limitado, incluyendo CPU y GPUs de consumo. El repositorio ocupa 14,0 GB en total porque incluye todos los ficheros de cuantización, no porque el modelo requiera ese espacio en inferencia.

El modelo base incorpora en sus etiquetas indicios de entrenamiento con DPO, soporte de tool calling y MCP (Model Context Protocol), y capacidades de razonamiento. La licencia Apache 2.0 facilita su uso comercial. No se dispone de información detallada sobre arquitectura interna, datos de entrenamiento ni benchmarks en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle no disponible; etiquetas sugieren base Qwen3.5) |
| Parametros totales | 1.006.672.704 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (con imatrix) |
| Idiomas soportados | aleman (declarado en la model card); otros no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base ETME-TECH/EliasAI-Micro-v3.2. Las etiquetas de la model card incluyen "qwen3.5", lo que sugiere que el modelo deriva de la familia Qwen 3.5, pero este extremo no se confirma en la documentación. El recuento de parámetros (1.006.672.704) es coherente con un transformer denso de aproximadamente 1B parámetros, no con una arquitectura MoE.

En cuanto al entrenamiento, las etiquetas indican el uso de DPO (Direct Preference Optimization) y capacidades de razonamiento y tool calling. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF. La cuantización publicada por mradermacher emplea matrices de importancia (imatrix) para mejorar la calidad de los niveles de compresión bajos, una técnica habitual en sus publicaciones que reduce la perplejidad respecto a cuantizaciones estáticas equivalentes.

## Capacidades

- Generación de texto conversacional en alemán, según la etiqueta "german" y "conversational".
- Razonamiento (etiqueta "reasoning"), presumiblemente con soporte de etiquetas think, aunque no se detalla en la información disponible.
- Tool calling / function calling (etiqueta "tool-calling").
- Soporte de MCP (Model Context Protocol) según la etiqueta "mcp".
- Ajuste mediante DPO (etiqueta "dpo").
- Orientado a despliegue en entornos de borde (etiqueta "edge").
- Capacidades multilingües adicionales: no disponibles.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistentes conversacionales en alemán en dispositivos locales: con 1B parámetros y cuantizaciones de 0,5 a 0,9 GB, el modelo puede ejecutarse en CPU o en GPUs integradas para chatbots de atención al usuario sin conexión a la nube.
- Automatización de agentes con tool calling: la etiqueta "tool-calling" y el soporte de MCP permiten integrar el modelo en flujos donde debe invocar herramientas externas (APIs, bases de datos) en entornos con recursos limitados.
- Procesamiento en el borde (edge computing): su tamaño reducido lo hace adecuado para dispositivos IoT, Raspberry Pi o portátiles modestos donde no cabe un modelo de mayor escala.
- Clasificación y extracción de información en alemán: tareas de procesamiento de lenguaje natural sobre textos germano-parlantes con latencia baja y sin dependencia de servicios externos.
- Prototipado rápido de pipelines de razonamiento: gracias a sus cuantizaciones ligeras, permite experimentar con cadenas de razonamiento y DPO en hardware de desarrollo sin GPU dedicada.
- Filtrado y moderación de contenido en local: al ejecutarse íntegramente en el dispositivo, resulta apto para escenarios con requisitos de privacidad donde los datos no deben salir del sistema.
- Educación e investigación: modelo pequeño para estudiar técnicas de cuantización con imatrix y comparar la degradación de calidad entre niveles IQ y Q.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (IQ1_S) y 0,9 GB (Q6_K) según la cuantización elegida, más overhead de contexto y caché KV.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; también funciona en CPU. Para mayor throughput, una RTX 3060 o superior es más que suficiente.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en GPUs integradas; también en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. La model card menciona compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño (1B parámetros), se espera un throughput alto en hardware moderno, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EliasAI-Micro-v3.2-i1-GGUF | ~1,0B | no disponible | Apache 2.0 | GGUF | Alemán, tool calling, MCP, DPO |
| Qwen3-30B-A3B-abliterated-GGUF (mradermacher) | 30B totales (3B activos, MoE) | no disponible | no disponible | GGUF | Mucho mayor; no comparable en tamaño |
| Modelos ~1B de la familia Qwen/Llama | ~1B | variable | variable | safetensors/GGUF | Alternativas genéricas; datos concretos no disponibles |

No se dispone de información suficiente para establecer una comparativa rigurosa con modelos de la misma categoría. Los resultados de búsqueda solo muestran otras publicaciones del mismo autor (por ejemplo, Qwen3-30B-A3B-abliterated-GGUF), que no son comparables en tamaño.

## Limitaciones y advertencias

- El modelo base es de aproximadamente 1B parámetros, por lo que su capacidad de razonamiento y conocimiento factual es limitada en comparación con modelos de mayor escala.
- Riesgo de alucinación inherente a modelos pequeños, especialmente en tareas de conocimiento abierto.
- El idioma principal declarado es el alemán; el rendimiento en castellano u otros idiomas no está documentado y podría ser deficiente.
- No se especifica la longitud de contexto soportada, lo que impide garantizar conversaciones multi-turno largas o procesamiento de documentos extensos.
- Las cuantizaciones de nivel muy bajo (IQ1_S, IQ1_M, Q2_K_S) degradan notablemente la calidad; la propia model card las describe como "for the desperate" o "very low quality".
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene verificar las condiciones del modelo original ETME-TECH/EliasAI-Micro-v3.2 y de cualquier componente derivado de Qwen3.5.
- No hay información sobre sesgos específicos ni sobre evaluaciones de seguridad.
- El repositorio incluye todos los ficheros de cuantización (14 GB en total); para descargar solo una variante debe seleccionarse el fichero concreto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/EliasAI-Micro-v3.2-i1-GGUF
- Modelo base: https://huggingface.co/ETME-TECH/EliasAI-Micro-v3.2
- Cuantizaciones estáticas del mismo modelo: https://huggingface.co/mradermacher/EliasAI-Micro-v3.2-GGUF
- Página de overview del autor: https://hf.tst.eu/model#EliasAI-Micro-v3.2-i1-GGUF
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Perfil de GitHub del autor: https://github.com/mradermacher
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
