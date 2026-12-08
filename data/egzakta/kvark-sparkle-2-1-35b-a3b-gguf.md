# Egzakta/Kvark-Sparkle-2.1-35B-A3B-GGUF

## Resumen

Kvark-Sparkle-2.1-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Egzakta, distribuido originalmente en pesos BF16 y FP8 y aqui en formato GGUF para su uso con llama.cpp, Ollama y LM Studio. El modelo parte de una arquitectura etiquetada como qwen4exp (soporte introducido en llama.cpp mediante el PR #33626) y esta orientado a agentes de programacion y razonamiento eficiente. Su propuesta central es alcanzar la paridad de precision con Qwen4-35B-A3B (78,6 % frente a 78,4 %) reduciendo un 42 % los tokens de razonamiento en mediana, lo que se traduce en agentes de codigo un 1,40x mas rapidos y un coste de API de agente un 39 % menor.

El repositorio GGUF incluye todas las cuantizaciones habituales (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 y BF16) generadas con una importance matrix, manteniendo las capas sensibles en BF16 y Q8_0. Ademas incorpora un cabezal de borrador MTP (multi-token prediction) integrado que habilita decodificacion especulativa, y un proyector de vision independiente (mmproj) que anade entrada de imagen al pipeline image-text-to-text. La tabla de embeddings por capa se mantiene mapeada en memoria fuera de la VRAM, lo que permite ejecutar Q4_K_M en hardware de 24 a 32 GB.

La relevancia actual del modelo reside en su enfoque de "razonamiento eficiente": en lugar de maximizar la precision bruta, optimiza la relacion entre calidad y coste computacional por tarea, un factor critico en despliegues de agentes autonomos donde cada token de pensamiento se traduce en latencia y factura. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp) con cabezal MTP para decodificacion especulativa |
| Parametros totales | 56.376.690.560 (~56,4 B) |
| Parametros activos | ~3 B (denominacion A3B) |
| Longitud de contexto | 65.536 tokens (configuracion recomendada) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos con aproximadamente 56,4 mil millones de parametros totales y unos 3 mil millones activos por token, lo que explica la nomenclatura 35B-A3B y su eficiencia computacional en inferencia. La variante GGUF conserva el cabezal de borrador MTP del modelo original, que permite decodificacion especulativa nativa en llama.cpp mediante `--spec-type draft-mtp`. Las cuantizaciones se generaron con una importance matrix (`imatrix.gguf`) y mantienen determinadas capas en BF16 y Q8_0 para preservar la calidad; la tabla de embeddings por capa se mapea en memoria fuera de la VRAM.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo base se publica tambien en FP8, y los benchmarks oficiales se midieron sobre esos pesos FP8. El pipeline declarado es image-text-to-text, con un proyector de vision F16 de 0,9 GB que habilita la entrada de imagenes.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" opcional; las etiquetas think pueden desactivarse con `--reasoning off` para respuestas directas.
- Razonamiento eficiente: reduce un 42 % los tokens de razonamiento en mediana respecto a Qwen4-35B-A3B manteniendo paridad de precision.
- Programacion y agentes de codigo: optimizado para flujos de agente interactivos (Pi, OpenCode) con aceleracion de 1,40x.
- Entrada multimodal de imagen mediante el proyector mmproj (image-text-to-text).
- Decodificacion especulativa integrada via cabezal MTP.
- Soporte de conversacion multi-turno con contexto de hasta 65.536 tokens.
- Compatibilidad con endpoints y tooling de llama.cpp, Ollama y LM Studio.

## Casos de uso

- Agentes de programacion autonomos: el modelo puede integrarse en herramientas como OpenCode o Pi para tareas de edicion de codigo multi-paso; la reduccion del 42 % en tokens de razonamiento y la aceleracion de 1,40x lo hacen adecuado para bucles de agente donde la latencia importa.
- Asistencia de codigo en produccion: con soporte de decodificacion especulativa y contexto de 64K, puede emplearse en pipelines de revision de codigo o generacion de parches sobre repositorios grandes.
- Analisis de capturas y diagramas: gracias al proyector de vision, puede procesar imagenes de interfaces, diagramas de arquitectura o errores en pantalla para diagnosticar problemas de codigo.
- Automatizacion de atencion al cliente tecnica: el contexto de 65.536 tokens permite mantener conversaciones largas con historial de incidencias y documentacion adjunta.
- Razonamiento eficiente en produccion: en despliegues con coste por token (API de agente), el menor consumo de tokens de pensamiento reduce directamente la factura un 39 % segun el autor.
- Despliegue local en estaciones de trabajo: la cuantizacion Q4_K_M (33,4 GB) cabe en equipos de 24 a 32 GB de VRAM o memoria unificada, habilitando agentes de codigo en hardware de consumo alto o Apple Silicon.
- Prototipado multimodal en local: combinando pesos Q4_K_M y el proyector mmproj F16 puede montarse un asistente que describa o razone sobre imagenes sin depender de la nube.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la cabecera comparativa frente a Qwen4-35B-A3B, medidos sobre los pesos FP8 oficiales:

| Metrica | Kvark-Sparkle-2.1-35B-A3B | Qwen4-35B-A3B |
|---|---|---|
| Precision | 78,6 % | 78,4 % |
| Tokens de razonamiento (mediana) | -42 % | referencia |
| Velocidad en agentes de codigo | 1,40x | referencia |
| Coste de API de agente | -39 % | referencia |

No se han publicado en la informacion disponible resultados desglosados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni detalles sobre el conjunto de evaluacion empleado para la cifra de precision.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: IQ4_XS ~24 GB; Q4_K_M ~24-32 GB; Q5_K_M ~32-48 GB; Q6_K ~48 GB+; Q8_0 ~64 GB+; BF16 ~112,8 GB.
- GPU recomendadas: para Q4_K_M, tarjetas de 24-32 GB como RTX 4090, RTX 5090 o A100 40 GB; para Q8_0 y BF16, H100 80 GB o configuraciones multi-GPU.
- Cabe en GPU de consumo: si, Q4_K_M e IQ4_XS en GPUs de 24 GB (RTX 3090/4090) o en memoria unificada de Apple Silicon de 32 GB o superior.
- Opciones de despliegue: llama.cpp (build con soporte qwen4exp, PR #33626 o posterior), Ollama (`ollama run hf.co/Egzakta/...:Q4_K_M`), LM Studio; vLLM y TGI no estan confirmados en la informacion disponible.
- Ajustes recomendados: contexto 65.536, `--jinja`, decodificacion especulativa `--spec-type draft-mtp --spec-draft-n-max 3`, muestreo temp 1.0, top-p 0.95, top-k 20; KV cache en q8_0 (fp8 no soportado por qwen4exp).
- Latencia y throughput: la unica cifra publicada es la aceleracion relativa de 1,40x en agentes de codigo frente a Qwen4-35B-A3B; no se aportan tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Precision (referencia autor) | Licencia |
|---|---|---|---|---|---|
| Kvark-Sparkle-2.1-35B-A3B | ~56,4 B | ~3 B | 65.536 | 78,6 % | Apache 2.0 |
| Qwen4-35B-A3B | 35 B (nominal) | ~3 B | no disponible | 78,4 % | no disponible |

La informacion proporcionada solo permite comparar con Qwen4-35B-A3B, que actua como referencia directa del autor. No se dispone de datos de otros modelos comparables (por ejemplo, alternativas MoE de tamano similar) en la informacion disponible.

## Limitaciones y advertencias

- Idioma: el modelo declara unicamente soporte de ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad o tasa de alucinacion; como todo modelo generativo, requiere verificacion en produccion.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Dependencia de version de llama.cpp: requiere un build con soporte qwen4exp (PR #33626 o posterior); versiones anteriores no cargaran el modelo correctamente.
- La cifra de precision del 78,6 % procede de la comparacion del propio autor y no especifica el conjunto de evaluacion; debe interpretarse con cautela.
- El uso de decodificacion especulativa y vision requiere cargar artefactos adicionales (mmproj), lo que incrementa el consumo de memoria.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- El repositorio tiene 0 descargas en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B
- Pesos FP8 oficiales (benchmarks): https://huggingface.co/Egzakta/Kvark-Sparkle-2.1-35B-A3B-FP8
- llama.cpp PR #33626 (soporte qwen4exp): no disponible como URL directa en la informacion proporcionada
