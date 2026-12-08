# Morse-AI/Qwen4-35B-A3B-Uncensored-FP8

## Resumen

Morse-AI/Qwen4-35B-A3B-Uncensored-FP8 es un derivado del modelo Qwen4-35B-A3B-FP8 de Alibaba Qwen, publicado por Morse-AI bajo licencia Apache 2.0. Se trata de una variante "uncensored" (tambien etiquetada como "abliterated") en la que se ha eliminado o atenuado el alineamiento de seguridad del modelo original, orientada a casos de uso de red-teaming, investigacion de seguridad y despliegue local sin filtros editoriales. El modelo conserva la arquitectura MoE de la familia Qwen4 y el pipeline image-text-to-text, por lo que mantiene capacidades multimodales de entrada.

El identificador comercial indica 35B de parametros totales con 3B activos (denominacion A3B), aunque el recuento real de tensores en safetensors asciende a 56.823.261.843 parametros, discrepancia habitual entre el nombre de marketing y el conteo efectivo de pesos (incluyendo embeddings y capas no activas por token). Los pesos se distribuyen en formato FP8 con un tamano de repositorio de 60,2 GB.

El modelo se publica como acceso restringido (gated) en Hugging Face, requiere aceptar condiciones y esta pensado para despliegue con vLLM y transformers. Su relevancia actual radica en la combinacion de cuantizacion FP8 nativa, soporte declarado de tool calling, razonamiento y uso agentico, y la ausencia de filtros de seguridad, lo que lo hace atractivo para evaluacion de robustez y para entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (segun safetensors); nombre comercial 35B |
| Parametros activos | 3B (denominacion A3B del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos publicados en FP8); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de la familia Qwen4, con aproximadamente 3B de parametros activos por token sobre un total nominal de 35B (56,8B segun el recuento real de tensores). Incorpora un codificador visual para entrada image-text-to-text, coherente con el pipeline declarado. Los pesos se publican directamente en FP8, lo que reduce el footprint a 60,2 GB de repositorio y facilita el despliegue en GPUs con soporte nativo de FP8 (H100, H200, B200 y, con conversion, A100 mediante kernels compatibles).

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre las etapas de RLHF/DPO aplicadas en el modelo base Qwen4-35B-A3B-FP8. El proceso de "uncensoring"/abliteration consiste tipicamente en la modificacion de direcciones de activacion asociadas al rechazo, pero Morse-AI no documenta la metodologia concreta empleada en esta publicacion. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion alternativa.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento (tag `reasoning`), presumiblemente con modo de pensamiento extendido, aunque la model card no detalla el formato.
- Tool calling y function calling declarados en los tags.
- Uso agentico y razonamiento multi-paso (tag `agentic`).
- Entrada multimodal image-text-to-text (procesamiento de imagenes junto a texto).
- Capacidades multilingues: no documentadas explicitamente; el modelo base Qwen suele cubrir multiples idiomas, pero no se confirma para este derivado.
- Ausencia de filtros de rechazo (uncensored/abliterated), orientado a red-teaming.
- Compatibilidad declarada con endpoints (`endpoints_compatible`) y despliegue en vLLM.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite generar respuestas sin filtros para probar la robustez de sistemas de moderacion, clasificadores de contenido y guardrails propios antes de desplegarlos en produccion.
- Investigacion sobre alineamiento: comparar las respuestas de este derivado con las del Qwen4-35B-A3B-FP8 original para estudiar el efecto del abliteration en dominios como refusal, sesgo y toxicidad.
- Despliegue local en entornos controlados: con pesos FP8 y 60,2 GB, puede servirse en una unica GPU de 80 GB (H100, A100 80GB) mediante vLLM, adecuado para laboratorios que necesitan inferencia privada sin dependencia de APIs externas.
- Pipelines agenticos con tool calling: integracion en flujos de automatizacion donde el modelo decide que herramienta invocar (APIs internas, busquedas, ejecucion de codigo) en entornos de desarrollo cerrados.
- Procesamiento de documentos con imagenes: al aceptar image-text-to-text, puede extraer y razonar sobre informacion de capturas, diagramas o formularios escaneados en flujos internos de analisis.
- Generacion de contenido creativo sin restricciones editoriales: escritura de ficcion, guiones o material de simulacion donde los filtros del modelo base resultan limitantes, siempre en contextos con revision humana.
- Evaluacion comparativa de cuantizacion FP8: servir como referencia para medir la perdida de calidad frente al modelo base en tareas de razonamiento y codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos FP8 ocupan aproximadamente 56,8 GB, por lo que se necesita al menos una GPU de 80 GB para inferencia sin cuantizacion adicional (H100 80GB, A100 80GB, H200).
- En GPUs consumer (RTX 4090 24GB, RTX 5090 32GB) no cabe en FP8 sin offloading a CPU o cuantizacion adicional a 4 bits, no documentada por el autor.
- Despliegue recomendado: vLLM (soporte nativo de FP8 y MoE), con transformers como alternativa. No se confirma soporte de llama.cpp u Ollama para este formato.
- Latencia y throughput: no disponibles; al ser MoE con 3B activos, el throughput por token deberia ser favorable respecto a un denso de 35B, pero no hay mediciones publicadas.
- Almacenamiento: 60,2 GB de repositorio, mas espacio temporal para descarga y conversion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Morse-AI/Qwen4-35B-A3B-Uncensored-FP8 | 56,8B totales / 3B activos | no disponible | Apache 2.0 | Derivado abliterated, FP8, gated |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 56,8B totales / 3B activos | no disponible | Apache 2.0 | Modelo original con alineamiento de seguridad |
| Otros derivados uncensored de la familia Qwen | no disponible | no disponible | variable | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo sin alineamiento de seguridad: puede generar contenido toxico, ilegal o peligroso; no debe exponerse a usuarios finales sin moderacion externa.
- Riesgo elevado de alucinacion, comun en derivados abliterated donde la modificacion de activaciones puede degradar la coherencia.
- No hay datos publicados sobre idiomas soportados ni sobre el impacto del abliteration en tareas multilingues.
- Longitud de contexto no documentada; no asumir la del modelo base sin verificacion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion al despliegue automatizado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y la responsabilidad legal del contenido generado recae en el desplegador.
- Discrepancia entre el nombre (35B) y el recuento real (56,8B): planificar el hardware segun el conteo efectivo, no segun la denominacion comercial.
- No se documenta la metodologia de uncensoring, lo que dificulta reproducir o auditar el proceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Morse-AI/Qwen4-35B-A3B-Uncensored-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
