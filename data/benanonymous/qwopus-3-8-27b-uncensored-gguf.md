# benANONYMOUS/Qwopus-3.8-27B-Uncensored-GGUF

## Resumen

Qwopus-3.8-27B-Uncensored-GGUF es una cuantizacion GGUF del modelo Qwopus3.8-27B, un derivado de Qwen3.8-27B (arquitectura Qwen3.8, 27.320.697.856 parametros) publicado por el usuario benANONYMOUS. El modelo parte de una cadena de derivados comunitarios: Qwen3.8-27B como base, Jackrong/Qwopus3.8-27B-Flash-V2-GGUF y DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF. El resultado es un modelo de razonamiento y uso agentico orientado a generacion de codigo, con las barreras de rechazo (refusals) reducidas aproximadamente un 99% mediante tecnicas de abliteration.

La publicacion se distribuye como un unico archivo GGUF en cuantizacion Q3_K_XL, que combina pesos de 3 bits para la mayoria de las capas con precision Q5 en capas criticas (atencion, embeddings y proyecciones). El autor justifica esta estrategia para conservar la coherencia logica del modelo FP16 original mientras reduce el peso a unos 30,9 GB de repositorio, de modo que quepa en GPUs de 16 GB de VRAM con margen para la cache KV.

Es relevante para desarrolladores que necesitan un modelo de 27B con capacidades de razonamiento y codigo en hardware de consumo, sin las restricciones de alineacion de los modelos base. La licencia declarada es Apache 2.0, los idiomas soportados son ingles, chino y japones, y el modelo esta pensado para ejecutarse en llama.cpp, LM Studio, KoboldCpp, Ollama y Open WebUI. No se han publicado resultados de benchmarks en la informacion disponible, y la model card no detalla la longitud de contexto nativa del modelo base mas alla del ejemplo de uso con `-c 32768`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8, sin detalle adicional en la model card) |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como spec oficial; el ejemplo de la model card usa 32768 tokens |
| Tipos de cuantizacion | Q3_K_XL (3 bits base con capas criticas en Q5); unico archivo publicado |
| Idiomas soportados | en, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`Qwopus3.8-27B-Uncensored-Q3_K_XL.gguf`); safetensors disponibles en el modelo base |
| Tamano del repositorio | 30,9 GB |
| Metodo de cuantizacion | Unsloth, con imatrix |
| Modelo base | Qwen/Qwen3.8-27B; Jackrong/Qwopus3.8-27B-Flash-V2-GGUF; DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF |
| Descargas | 2256 |
| Fecha de creacion | 2026-12-01 |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna del modelo base Qwen3.8-27B; se trata de un transformer de 27,3B parametros segun el conteo de safetensors. El modelo original ha pasado por varias iteraciones comunitarias (Flash-V2 de Jackrong y la variante TURBO-Fable-Cold-Fusion-Heretic de DavidAU) antes de llegar a esta cuantizacion, por lo que la composicion exacta de datos de entrenamiento, el numero de tokens y las fases de RLHF/DPO no estan documentadas en la informacion disponible.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: se parte de los pesos FP16 originales y se aplica el pipeline de cuantizacion dinamica de Unsloth con imatrix, asignando 3 bits a los pesos feed-forward mayoritarios y 5 bits a tensores sensibles (atencion, embeddings y proyecciones de salida). El autor sostiene que esta estrategia hibrida preserva la consistencia logica y el seguimiento de instrucciones complejas del modelo FP16, y que la abliteration elimina aproximadamente el 99% de los mecanismos de rechazo y los avisos moralizantes.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y japones.
- Razonamiento multi-paso (el autor lo etiqueta como modelo de reasoning y agentic).
- Generacion de codigo, con orientacion explicita a su uso como agente de programacion (tag `Coding`, mencion a Xcode).
- Tool calling y formateo estructurado, segun la model card, preservados gracias a la precision Q5 en capas criticas.
- Flujos agenticos sin restricciones de alineacion: respuestas directas en escritura creativa, resolucion de problemas y tareas de agente.
- Salida sin rechazos (abliterated/uncensored): reduccion de aproximadamente el 99% de los refusal vectors.
- Compatibilidad con endpoints y clientes de inferencia estandar (tag `endpoints_compatible`), OpenWebUI y LM Studio.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Agente de codigo en local: el modelo puede integrarse en un flujo tipo Xcode o un pipeline de CI/CD para generar, revisar y refactorizar codigo sin bloqueos por guardrails, ejecutandose en una GPU de 16 GB con llama.cpp.
- Asistente de programacion en el escritorio: mediante LM Studio u Ollama, el desarrollador puede mantener conversaciones multi-turno con contexto de hasta 32768 tokens para trabajar sobre fragmentos grandes de un repositorio.
- Escritura creativa sin filtros: la abliteration permite generar narrativa, dialogos y contenido de ficcion sin rechazos ni avisos moralizantes, adecuado para autores que necesitan respuestas directas.
- Automatizacion de tareas agenticas multi-paso: con tool calling preservado en capas Q5, el modelo puede encadenar llamadas a funciones y APIs en flujos de agente sin interrupciones por falsos positivos de seguridad.
- Despliegue en Open WebUI: el formato GGUF y la compatibilidad con endpoints permiten montar un chatbot interno en una estacion de trabajo con GPU de consumo.
- Prototipado e investigacion sobre alineacion: util para estudiar el comportamiento de modelos abliterated frente a sus versiones alineadas en tareas de razonamiento y codigo.
- Traduccion y asistencia multilingue limitada a ingles, chino y japones en entornos donde no se requiere espanol.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que el archivo Q3_K_XL cabe en GPUs de 16 GB de VRAM con margen para la cache KV; el repositorio completo ocupa 30,9 GB, por lo que la inferencia requiere cargar el GGUF en memoria (unos 11-12 GB para los pesos de 3 bits, segun el tamano tipico de esta cuantizacion para 27B).
- GPU recomendadas: tarjetas de 16 GB o mas (RTX 4080, RTX 4090, RTX 5080, A100, H100). En GPUs de 24 GB se puede ampliar la cache KV para contextos mayores.
- Cabe en GPU de consumo: si, segun el autor, en tarjetas de 16 GB.
- Opciones de despliegue: llama.cpp, LM Studio, KoboldCpp, Ollama y Open WebUI.
- Parametros de muestreo sugeridos por el autor: `--temp 0.6 --top-p 0.95`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwopus-3.8-27B-Uncensored (este) | 27,3B | no disponible (ejemplo a 32768) | Q3_K_XL | apache-2.0 | Abliterated, orientado a codigo y agentes |
| Qwen/Qwen3.8-27B (base) | 27,3B | no disponible | safetensors FP16 | no disponible en la informacion | Modelo original alineado; requiere ~55 GB de VRAM en FP16 segun el autor |
| Jackrong/Qwopus3.8-27B-Flash-V2-GGUF | 27,3B (derivado) | no disponible | GGUF (multiples variantes) | no disponible en la informacion | Version intermedia de la cadena de derivados |
| DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF | 27,3B (derivado) | no disponible | GGUF | no disponible en la informacion | Variante heretic/uncensored con orientacion a coder |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina aproximadamente el 99% de los rechazos: el modelo puede generar contenido danino, ofensivo o inexacto sin advertencia; no es adecuado para aplicaciones de cara al publico sin filtros externos.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar la tasa de alucinacion ni la degradacion introducida por la cuantizacion Q3_K_XL.
- La cuantizacion a 3 bits, aunque preserve capas criticas en Q5, puede degradar el razonamiento multi-paso y el seguimiento de instrucciones complejas frente al modelo FP16; el autor lo afirma pero no aporta mediciones.
- Idiomas limitados a ingles, chino y japones; el rendimiento en espanol no esta documentado y probablemente sea inferior.
- La cadena de modelos base incluye varias modificaciones comunitarias no auditadas; la procedencia exacta de los datos de entrenamiento y los pesos no esta documentada.
- La licencia Apache 2.0 se declara en el repositorio, pero al derivar de modelos base cuya licencia no se detalla en la informacion disponible, conviene verificar los terminos de cada eslabon de la cadena antes de un uso comercial.
- El contexto maximo real no esta especificado oficialmente; el ejemplo de la model card usa 32768 tokens, pero no se garantiza que el modelo base soporte ventanas mayores.
- Un unico archivo de cuantizacion limita la flexibilidad: no hay variantes Q4, Q5 o Q8 para elegir segun el hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/benANONYMOUS/Qwopus-3.8-27B-Uncensored-GGUF
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Derivado intermedio: https://huggingface.co/Jackrong/Qwopus3.8-27B-Flash-V2-GGUF
- Derivado heretic/uncensored: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF
- Canal de YouTube del autor de la model card: https://www.youtube.com/@frozennorthproductions
