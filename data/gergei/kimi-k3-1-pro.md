# gergei/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo de lenguaje multimodal nativo con arquitectura de mezcla de expertos (MoE), desarrollado por Moonshot AI. Se presenta como el primer miembro de la serie K3.1 y el modelo de clase 3T mas capaz de la compania hasta la fecha, con 2,8 billones de parametros totales y 104.000 millones de parametros activos por token. Segun la model card, se ha post-entrenado a partir de Kimi K3 mediante aprendizaje por refuerzo conjunto a gran escala sobre cientos de dominios de aplicacion.

El modelo resuelve tareas de razonamiento agentico, generacion de codigo, creacion 3D, investigacion financiera y precision factual, y anade capacidades multimodales nativas (entrada de imagen y texto). Su ventana de contexto alcanza el millon de tokens, lo que lo situa en la categoria de modelos de contexto largo orientados a agentes y flujos de trabajo multi-paso.

El repositorio publicado por el usuario `gergei` en Hugging Face contiene pesos en formato safetensors con cuantizacion de 8 bits (compressed-tensors) y un tamano de repo de 1561,4 GB. La licencia es propietaria (`kimi-k3.1-pro`, etiquetada como `other`), lo que condiciona su uso comercial. La informacion disponible sobre esta publicacion concreta es limitada: no se detallan idiomas soportados ni resultados de benchmarks en los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida: 69 capas KDA + 24 capas Gated DSA |
| Parametros totales | 2,8 billones (2.780.110.363.392 en safetensors) |
| Parametros activos | 104.000 millones |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | 8 bits (compressed-tensors) en el repo publicado |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3.1-pro (etiquetada como `other`) |
| Formato de pesos | safetensors (transformers, compressed-tensors) |
| Numero de capas | 93 (1 capa densa) |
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
| Pipeline | image-text-to-text |
| Tamano del repo | 1561,4 GB |

## Arquitectura y entrenamiento

Kimi K3.1 Pro emplea una arquitectura transformer con mezcla de expertos de gran escala. El modelo combina dos mecanismos de atencion en sus 93 capas: 69 capas con KDA (atencion lineal de tipo delta) y 24 capas con Gated DSA (atencion dispersa dinamica con compuerta). Esta composicion hibrida busca equilibrar eficiencia computacional en contextos largos con la capacidad de recuperacion precisa de informacion, algo critico para una ventana de 1M tokens.

La capa MoE cuenta con 896 expertos, de los cuales se activan 16 por token, mas 2 expertos compartidos. La dimension latente del bloque MoE es de 3584 y la dimension oculta de cada experto es de 3072. El vocabulario es de 160K tokens. Segun la model card, el post-entrenamiento se realizo a partir de Kimi K3 mediante aprendizaje por refuerzo conjunto a gran escala en cientos de dominios downstream, lo que sugiere un enfasis en capacidades agenticas y generalizacion entre tareas. No se especifican en la informacion disponible el numero de tokens de preentrenamiento, la composicion del dataset ni detalles sobre RLHF o DPO mas alla de la mencion al RL conjunto.

## Capacidades

- Generacion de texto y razonamiento multi-paso en contextos de hasta 1M tokens.
- Generacion y comprension de codigo, con mejoras declaradas en tareas de programacion.
- Capacidades multimodales nativas: entrada de imagen y texto (pipeline `image-text-to-text`).
- Creacion 3D, segun la model card.
- Investigacion financiera y analisis de documentos extensos.
- Precision factual mejorada respecto a Kimi K3, segun el autor.
- Capacidades agenticas: razonamiento multi-paso y ejecucion de flujos de trabajo.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (thinking mode): no confirmado en la informacion disponible.

## Casos de uso

- Analisis de documentacion financiera extensa: el modelo puede procesar informes anuales, prospectos y transcripciones de resultados dentro de su ventana de 1M tokens, cruzando datos entre documentos sin necesidad de fragmentacion previa.
- Generacion de codigo en produccion: su capacitacion en tareas de programacion y su contexto largo permiten integrarlo en pipelines de revision de codigo donde el modelo necesita ver el repositorio completo o multiples archivos relacionados.
- Agentes autonomos de investigacion: el razonamiento multi-paso y el post-entrenamiento en dominios downstream lo hacen adecuado para tareas de busqueda, sintesis y verificacion de fuentes en varios pasos.
- Asistentes multimodales: al aceptar entrada de imagen y texto, puede emplearse en flujos de extraccion de informacion de capturas, diagramas o documentos escaneados combinados con instrucciones textuales.
- Creacion 3D asistida: segun la model card, el modelo mejora en tareas de creacion 3D, lo que permite usarlo como asistente en generacion de descripciones, scripts o parametros para herramientas de modelado.
- Analisis de bases de codigo completas: con 1M tokens de contexto puede ingerir repositorios medianos y responder preguntas sobre arquitectura, dependencias o deuda tecnica.
- Atencion al cliente tecnica de nivel avanzado: conversaciones multi-turno con historial largo y documentacion de producto adjunta, manteniendo coherencia gracias al contexto extendido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo publicado en 8 bits ocupa 1561,4 GB, por lo que la inferencia requiere un nodo multi-GPU con al menos ~1,6 TB de memoria agregada solo para los pesos.
- GPU recomendadas: nodos con multiples H100 (80 GB) o H200; se estiman del orden de 20-24 GPU H100 en 8 bits solo para pesos, sin contar cache KV ni overhead.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU profesional.
- Opciones de despliegue: transformers con soporte de compressed-tensors; vLLM, TGI o llama.cpp no estan confirmados para esta arquitectura en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro | 2,8T | 104B | 1M | kimi-k3.1-pro (other) | Pesos abiertos en HF (8 bits) |
| Kimi K3 | no disponible | no disponible | no disponible | no disponible | Referenciado como base del post-entrenamiento |
| Alternativas de clase 3T | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos comparables de la misma categoria para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia propietaria (`kimi-k3.1-pro`, etiquetada como `other`): es imprescindible revisar los terminos antes de cualquier uso comercial; no es una licencia open source estandar.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala; la model card declara mejoras en precision factual, pero no se aportan metricas que lo cuantifiquen.
- Idiomas soportados no documentados en la informacion disponible, lo que impide garantizar calidad en castellano u otras lenguas.
- El enorme tamano (1,6 TB en 8 bits) limita el despliegue a infraestructura de centro de datos; no es viable en entornos de consumo.
- La publicacion corresponde al usuario `gergei`, no a la organizacion oficial `moonshotai`; conviene verificar la procedencia y autenticidad de los pesos antes de usarlos en produccion.
- No se confirman en la informacion disponible el soporte de tool calling, el modo de razonamiento explicito ni los idiomas, lo que dificulta planificar integraciones agenticas.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gergei/Kimi-K3.1-Pro
- Organizacion oficial en Hugging Face: https://huggingface.co/moonshotai
- Blog tecnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Quickstart de API: https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Chat: https://www.kimi.ai
- Web de Moonshot AI: https://www.moonshot.ai
- X (Twitter): https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
- Licencia: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
