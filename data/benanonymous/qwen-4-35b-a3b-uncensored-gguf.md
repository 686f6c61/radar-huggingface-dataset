# benANONYMOUS/Qwen-4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen-4-35B-A3B-Uncensored-GGUF es una cuantización GGUF de un solo archivo del modelo Qwen4-35B-A3B, publicada por el usuario benANONYMOUS. El modelo base es un transformer de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba), con 35.896.231.808 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según indica el sufijo A3B. Esta versión concreta aplica una cuantización dinámica Q3_K_XL mediante el pipeline de Unsloth, manteniendo precisión Q5 en las capas críticas de atención, embeddings y proyecciones.

La particularidad principal de esta ficha es su carácter "abliterated" o "uncensored": según la model card, se han eliminado aproximadamente el 99% de los mecanismos de rechazo y guardarraíles de alineación del modelo original. Esto lo orienta a flujos de trabajo agénticos, escritura creativa sin restricciones y resolución de problemas complejos donde los filtros del modelo base pueden resultar un obstáculo. El autor lo presenta como un único archivo GGUF diseñado para caber en GPUs de 16 GB de VRAM con margen para la caché KV.

El modelo es relevante ahora porque condensa un modelo de razonamiento de clase 35B en un archivo manejable para hardware de consumo, apoyándose en la preservación selectiva de precisión en capas sensibles para no degradar el razonamiento multi-paso. La licencia declarada es Apache 2.0, lo que facilita su uso comercial, aunque conviene verificar las implicaciones de la modificación abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), basada en Qwen4 |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | ~3B (indicado por el sufijo A3B) |
| Longitud de contexto | 32.768 tokens (valor sugerido en el ejemplo de llama.cpp de la model card) |
| Tipos de cuantizacion | Q3_K_XL (base Q3 con capas críticas en Q5); único archivo publicado |
| Idiomas soportados | en, zh, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE), en la que el modelo completo alberga 35,9 mil millones de parámetros pero solo activa aproximadamente 3 mil millones por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representación propia de un modelo de mayor tamaño. La model card menciona que el modelo base está orientado a razonamiento y flujos agénticos, e incluye la etiqueta "MTP" en el nombre del release, aunque no se detalla su significado ni los detalles del entrenamiento (número de tokens, composición del dataset, fases de RLHF/DPO) en la información disponible.

La innovación técnica de esta publicación no reside en el entrenamiento sino en la cuantización: se parte de los pesos FP16 originales y se aplica el pipeline de cuantización dinámica de Unsloth para generar un GGUF Q3_K_XL. Este esquema combina compresión de 3 bits en la mayoría de los pesos feed-forward con precisión de 5 bits en tensores de atención, embeddings y proyecciones sensibles, con el objetivo de preservar la coherencia lógica y el seguimiento de instrucciones complejas del modelo FP16. Además, se ha aplicado un proceso de abliteración que, según el autor, reduce en torno al 99% los vectores de rechazo y bloques de alineación. No se dispone de información sobre el dataset de abliteración ni sobre el método exacto empleado.

## Capacidades

- Generación de texto y razonamiento multi-paso, con énfasis en coherencia lógica gracias a la preservación de precisión en capas críticas.
- Generación de código y uso como agente de programación, según la model card ("designed to be used as a coding agent").
- Soporte de tool calling y formato estructurado, reforzado por la retención de Q5 en las capas implicadas en formateo y llamadas a herramientas.
- Flujos agénticos y razonamiento multi-paso sin los bloqueos habituales del modelo alineado.
- Capacidades multilingües limitadas a inglés, chino y japonés según los metadatos.
- Modo de razonamiento (etiquetas think) heredado del modelo base Qwen4, según las etiquetas "Reasoning" del repositorio.
- Escritura creativa sin restricciones ni avisos moralizantes, gracias a la abliteración.
- Compatibilidad con endpoints y herramientas de inferencia local (llama.cpp, LM Studio, KoboldCpp, Ollama, Open WebUI).

## Casos de uso

- Agente de programación local: el modelo puede integrarse en un flujo de trabajo con llama.cpp u Ollama para autocompletar, refactorizar y generar pruebas en un equipo con GPU de 16 GB, aprovechando el soporte de tool calling y el formato GGUF de un solo archivo.
- Asistente de razonamiento en estación de trabajo: con 35,9B de parámetros totales y ~3B activos, ofrece razonamiento de clase 35B con latencia contenida, adecuado para análisis de documentos técnicos y resolución de problemas paso a paso en local.
- Escritura creativa sin filtros: para guionistas y autores que necesitan generar narrativa adulta o temas sensibles sin los rechazos del modelo alineado, el proceso de abliteración elimina los bloqueos en prompts borderline.
- Atención al cliente interna con contexto largo: la ventana de 32.768 tokens permite gestionar conversaciones multi-turno y documentación extensa, aunque el soporte multilingüe se limita a en, zh y ja.
- Automatización de tareas agénticas en CI/CD: el modelo puede encadenar llamadas a herramientas y generar parches o informes estructurados dentro de pipelines, beneficiándose de la precisión Q5 en capas de formateo.
- Investigación sobre alineación y abliteración: sirve como caso de estudio para comparar el comportamiento de un modelo abliterated frente a su versión alineada en tareas de razonamiento y seguridad.
- Despliegue en entornos con recursos limitados: al caber en 16 GB de VRAM, permite ejecutar un modelo de razonamiento de 35B en GPUs de consumo como la RTX 4080 o 4090, algo inviable con los pesos FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que el archivo Q3_K_XL está diseñado para caber en GPUs de 16 GB con margen para la caché KV; el repositorio completo ocupa 54,5 GB, pero el único archivo GGUF publicado es el Q3_K_XL.
- GPU recomendadas: RTX 4080, RTX 4090, RTX 5080 y superiores con 16 GB o más de VRAM para el archivo Q3_K_XL; A100 o H100 si se dispone de los pesos FP16 originales.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB según el autor; con menos VRAM sería necesario descargar capas a CPU.
- Opciones de despliegue: llama.cpp (ejemplo oficial con `llama-cli`), LM Studio, KoboldCpp, Ollama y Open WebUI.
- Latencia y throughput: no disponibles. El modelo activa ~3B parámetros por token, lo que en teoría reduce el coste de inferencia frente a un denso de 35B, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen-4-35B-A3B-Uncensored (este) | 35,9B | ~3B | 32.768 | Apache 2.0 | GGUF Q3_K_XL | Abliterated, un solo archivo, orientado a 16 GB |
| Qwen/Qwen4-35B-A3B (base) | 35,9B | ~3B | no disponible | Apache 2.0 | safetensors | Modelo original alineado, sin cuantizar |
| unsloth/Qwen4-35B-A3B-GGUF | 35,9B | ~3B | no disponible | Apache 2.0 | GGUF (múltiples cuants) | Cuantizaciones estándar de Unsloth, sin abliterar |
| orcarouter/Qwen4-35B-A3B-abliterated-GGUF | 35,9B | ~3B | no disponible | Apache 2.0 | GGUF | Variante abliterated de referencia para comparar el grado de filtrado |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino, ofensivo o ilegal; no es adecuado para aplicaciones de cara al público sin moderación externa.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización a 3 bits en la mayoría de capas puede agravarlo en tareas de precisión factual, aunque se mitiga parcialmente con Q5 en capas críticas.
- Soporte multilingüe limitado a inglés, chino y japonés; no se garantiza un rendimiento correcto en castellano.
- La ventana de contexto sugerida es de 32.768 tokens; superarla puede degradar la coherencia.
- Aunque la licencia declarada es Apache 2.0, la modificación abliterated puede plantear dudas legales o de cumplimiento en determinados sectores; conviene revisar las condiciones del modelo base.
- El modelo es una cuantización de un solo archivo sin variantes alternativas; no hay opciones de mayor precisión (Q4, Q5, Q8) en este repositorio.
- La model card incluye enlaces externos y promociones (canal de YouTube) que no forman parte del modelo; no deben interpretarse como documentación técnica.
- No se han publicado benchmarks que validen la retención de rendimiento tras la cuantización y la abliteración.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benANONYMOUS/Qwen-4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones Unsloth del modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variante abliterated de referencia: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
- Canal de YouTube del autor (promocionado en la model card): https://www.youtube.com/@frozennorthproductions
