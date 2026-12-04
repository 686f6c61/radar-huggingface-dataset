# lyber-ai/Ling-3.1-flash-UNCENSORED-MXFP4

## Resumen

Ling-3.1-flash-UNCENSORED-MXFP4 es una cuantización en formato MXFP4 (4 bits de coma flotante con escala microscópica) del modelo Ling-3.1-flash-UNCENSORED-FP8, publicado por el usuario lyber-ai. Se trata de un derivado del modelo Ling-3.1-flash de inclusionAI, una familia de modelos de lenguaje basados en la arquitectura Bailing MoE (Mixture of Experts) v3, con un total de 298.316.515.648 parámetros según los tensores safetensors del repositorio. La variante "UNCENSORED" indica que se ha eliminado o atenuado el alineamiento de seguridad del modelo original, orientándolo a generación sin restricciones de contenido.

El modelo está pensado para generación de texto conversacional, razonamiento, tool calling y contextos de hasta un millón de tokens, según las etiquetas del repositorio. Emplea el formato de cuantización MXFP4 mediante la librería compressed-tensors, lo que reduce drásticamente el peso del modelo respecto a su base en FP8, aunque el repositorio sigue ocupando 340 GB. La licencia es MIT, lo que facilita su uso comercial, si bien el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.

Su relevancia actual radica en que permite ejecutar un modelo MoE de casi 300.000 millones de parámetros en un formato de 4 bits, algo que interesa a quienes necesitan desplegar modelos de gran escala con menor huella de memoria. No obstante, al ser una cuantización de un derivado "uncensored", su evaluación debe considerar tanto las limitaciones propias de la cuantización como las implicaciones de seguridad del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bailing MoE v3 (bailing_hybrid), transformer con mezcla de expertos |
| Parametros totales | 298.316.515.648 |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (según etiqueta "1m-context") |
| Tipos de cuantizacion | MXFP4 (4 bits, compressed-tensors); base en FP8 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), requiere custom_code |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Bailing MoE v3, una variante de transformer con mezcla de expertos identificada en el repositorio como "bailing_hybrid". La información disponible no detalla el número de expertos, la proporción de parámetros activos por token ni la composición del dataset de entrenamiento. Al tratarse de una cuantización, el entrenamiento original corresponde al modelo Ling-3.1-flash de inclusionAI; el proceso aplicado aquí es de cuantización post-entrenamiento a MXFP4 sobre la versión FP8, no un reentrenamiento.

No se dispone de datos sobre el número de tokens de entrenamiento, el uso de RLHF/DPO ni innovaciones técnicas específicas más allá de las etiquetas que mencionan razonamiento, tool calling y contexto de un millón de tokens. La cuantización MXFP4 emplea escalas microscópicas por bloque, lo que busca preservar la precisión numérica con menor número de bits que FP8.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y modo de pensamiento (etiquetas think), según la etiqueta "reasoning".
- Tool calling y function calling.
- Soporte de agentes y razonamiento multi-paso (etiqueta "tool-calling").
- Contexto largo de hasta 1M tokens para documentos extensos o conversaciones prolongadas.
- Capacidades multilingües limitadas a inglés y chino.
- Variante sin censura: genera contenido sin los filtros de seguridad del modelo original.

## Casos de uso

- Análisis de documentos extensos: con una ventana de 1M tokens, el modelo puede procesar informes, expedientes o bases de código completas en una sola pasada sin fragmentación.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto largo y tool calling para consultar sistemas internos, en inglés o chino.
- Generación de código en pipelines: el soporte de function calling permite integrarlo en flujos de CI/CD para autocompletar, revisar o transformar código.
- Agentes autónomos: su capacidad de razonamiento multi-paso y tool calling lo hace apto para orquestar tareas que requieren varias llamadas a herramientas.
- Investigación sobre alineamiento y seguridad: al ser una variante "uncensored", sirve para estudiar comportamientos del modelo sin filtros en entornos controlados.
- Despliegue con memoria reducida: la cuantización MXFP4 permite servir un MoE de ~298B parámetros con menor huella que FP8, útil en infraestructuras con VRAM limitada.
- Procesamiento de documentación bilingüe inglés-chino: traducción y resumen de material técnico en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 298.316.515.648 parámetros en MXFP4 (4 bits), el peso ronda los 149 GB, más overhead de escalas y activaciones; se recomienda al menos 160-180 GB de VRAM para inferencia cómoda.
- GPU recomendadas: múltiples A100 80GB, H100 80GB o H200; no cabe en una sola GPU de 80 GB.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en configuraciones de consumo típicas; requeriría offloading a RAM/CPU, con latencia muy alta.
- Opciones de despliegue: transformers con custom_code (requerido por la arquitectura bailing_hybrid) y compressed-tensors; vLLM, llama.cpp u Ollama no están confirmados para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.1-flash-UNCENSORED-MXFP4 | ~298B | 1M | MIT | MXFP4 (safetensors) | Gated en HF |
| Ling-3.1-flash-UNCENSORED-FP8 (base) | ~298B | 1M | MIT | FP8 | Gated en HF |
| Ling-3.1-flash (original) | no disponible | 1M (según etiquetas) | no disponible | no disponible | HF |

No se dispone de datos de rendimiento comparado para establecer diferencias cuantitativas entre estas variantes.

## Limitaciones y advertencias

- Modelo "uncensored": carece de los filtros de seguridad del original, por lo que puede generar contenido dañino, ofensivo o ilegal; no apto para producción orientada al público sin moderación externa.
- La cuantización MXFP4 puede degradar la calidad respecto a FP8 o al modelo original, especialmente en tareas de razonamiento fino.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la falta de alineamiento.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Requiere custom_code y compressed-tensors; la compatibilidad con frameworks de inferencia estándar no está confirmada.
- La licencia MIT se aplica al artefacto publicado, pero conviene verificar las condiciones del modelo base de inclusionAI.
- Sin datos de benchmarks ni de parámetros activos, lo que dificulta estimar rendimiento real y coste de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/lyber-ai/Ling-3.1-flash-UNCENSORED-MXFP4
- Modelo base FP8: https://huggingface.co/lyber-ai/Ling-3.1-flash-UNCENSORED-FP8
