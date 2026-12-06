# mradermacher/Tenet-8B-Qwen3-Unslop-v2-i1-GGUF

## Resumen

Tenet-8B-Qwen3-Unslop-v2-i1-GGUF es la cuantizacion en formato GGUF, generada por mradermacher, del modelo Tenet-8B-Qwen3-Unslop-v2 desarrollado por mr-andrey-isachenko. Se trata de un ajuste fino (fine-tune) sobre una base Qwen3 de 8.190.735.360 parametros, orientado a razonamiento con modo thinking, uso de herramientas (tool-use), codigo y comportamiento agentico. El modelo base incorpora tecnicas de entrenamiento con GRPO y un proceso denominado "unslop", ademas de estar marcado como "abliterated" y "uncensored", lo que implica la eliminacion de mecanismos de rechazo en las respuestas.

El repositorio que nos ocupa no contiene los pesos originales en safetensors, sino un conjunto de cuantizaciones GGUF con imatrix (etiquetadas i1) que abarcan desde IQ1_S (2,2 GB) hasta Q6_K (6,8 GB), pensadas para ejecucion en llama.cpp y entornos de inferencia local. La licencia declarada es Apache 2.0 y los idiomas indicados en la model card son ingles, chino y ruso.

Su relevancia actual radica en que permite desplegar un modelo de 8B con capacidades de razonamiento y agenticas en hardware de consumo, gracias al rango de cuantizaciones disponible, manteniendo la compatibilidad con el ecosistema GGUF. No obstante, la informacion publica sobre arquitectura detallada, datos de entrenamiento y benchmarks es muy limitada en la model card del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3; detalles no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card del cuantizador no detalla la arquitectura interna mas alla de la derivacion de Qwen3. Por los tags y la nomenclatura se deduce un transformer decoder-only de aproximadamente 8.190 millones de parametros, con soporte de modo razonamiento (thinking) y entrenamiento mediante GRPO (Group Relative Policy Optimization), una tecnica de RL usada para mejorar el razonamiento. El modelo base emplea ademas un proceso llamado "unslop" y datasets propios del autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un enfasis en contraste de respuestas, evaluacion tipo arena y tareas de SQL sobre incidentes.

El ajuste incluye la etiqueta "abliterated", que indica la supresion de direcciones de rechazo en el espacio de activaciones, y "uncensored". No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni la existencia de fases de RLHF/DPO mas alla de la mencion a GRPO. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking (etiquetas think) y entrenamiento con GRPO.
- Generacion de codigo y tareas de programacion.
- Tool calling y function calling (tag "tool-use").
- Comportamiento agentico y razonamiento multi-paso (tag "agentic").
- Capacidades multilingues limitadas a ingles, chino y ruso segun la model card.
- Respuestas sin filtros de rechazo (abliterated/uncensored).
- Compatibilidad con vLLM y OpenRouter segun los tags del modelo base.
- Soporte de inferencia en formato GGUF mediante llama.cpp.

## Casos de uso

- Asistente de codigo en local: con cuantizaciones Q4_K_M (5,1 GB) o Q5_K_M (6,0 GB) puede ejecutarse en GPUs de consumo para autocompletado y generacion de funciones, aprovechando su entrenamiento en codigo y tool-use.
- Agentes autonomos con llamadas a herramientas: el tag agentic y el soporte de function calling permiten integrarlo en pipelines que consultan APIs o bases de datos en varios pasos.
- Analisis de incidentes con SQL: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste especifico para generar y depurar consultas SQL en contextos de diagnostico, util en herramientas de observabilidad.
- Razonamiento asistido con modo thinking: para tareas de analisis que requieren cadenas de razonamiento explicitas, activando las etiquetas think en la plantilla de chat.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ1/IQ2 (2,2-3,2 GB) permiten ejecucion en CPU o GPUs con poca VRAM, a costa de calidad.
- Experimentacion en investigacion sobre alineacion: al ser abliterated, sirve para estudiar comportamiento sin rechazo y comparar con variantes alineadas.
- Procesamiento multilingue en ingles, chino y ruso: traduccion o generacion de contenido en esos tres idiomas, sin cobertura documentada del castellano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead. IQ1_S ~2,2 GB; IQ2_M ~3,2 GB; IQ3_M ~4,0 GB; IQ4_XS ~4,7 GB; Q4_K_M ~5,1 GB; Q5_K_M ~6,0 GB; Q6_K ~6,8 GB.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4/Q5; RTX 4090 o A100/H100 para cuantizaciones altas y contextos largos.
- Cabe en GPU de consumo: si, desde GPUs de 4-6 GB con cuantizaciones IQ2/IQ3, y de 8-12 GB con Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros motores compatibles con GGUF. El modelo base en safetensors es compatible con vLLM y transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-8B-Qwen3-Unslop-v2-i1-GGUF | 8,19B | no disponible | Apache 2.0 | GGUF | Fine-tune abliterated con GRPO y tool-use |
| Qwen3-8B (base) | ~8B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo original sobre el que se ajusta |
| Alternativas de 8B abliterated | no disponible | no disponible | variable | GGUF | No se dispone de datos comparativos verificados |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Al estar marcado como abliterated y uncensored, el modelo puede producir contenido sin los filtros habituales de seguridad; no es adecuado para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de 8B, especialmente en cuantizaciones bajas (IQ1/IQ2), donde la calidad se degrada notablemente.
- Cobertura linguistica limitada a ingles, chino y ruso; el castellano no esta documentado.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que dificulta planificar cargas con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el caracter uncensored traslada al desplegador la responsabilidad legal y etica del contenido generado.
- La model card del cuantizador no documenta la plantilla de chat ni los parametros de muestreo recomendados; es necesario consultar el modelo base.
- Las cuantizaciones de muy baja precision (IQ1_S, IQ1_M) se etiquetan como "for the desperate" y no son recomendables para produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Tenet-8B-Qwen3-Unslop-v2-i1-GGUF
- Modelo base: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Tenet-8B-Qwen3-Unslop-v2-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Tenet-8B-Qwen3-Unslop-v2-i1-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
