# lijiayujijinhui/Mistral-5-Flash-422B-A24B-Unbound

## Resumen
Mistral-5-Flash-422B-A24B-Unbound es un ajuste fino (finetune) sin censura del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicado por el usuario lijiayujijinhui en Hugging Face y atribuido en la model card a nokeep labs. Se trata de un modelo MoE de gran escala con 422.000 millones de parametros totales y 24.000 millones activos, pensado para generacion de texto multimodal (image-text-to-text), codigo, tool calling y razonamiento con modo thinking.

El objetivo declarado de esta variante es eliminar el comportamiento de rechazo y las respuestas moralizantes del modelo base mediante tecnicas de edicion de pesos cuantizados (Dual-RTN) y destilacion de alineamiento (Blueprint Distillation), manteniendo el rendimiento del modelo original. La model card reporta resultados propios en un benchmark interno (unboundBench v3) con 0,0 % de rechazos estrictos y cifras de MMLU, HumanEval, GSM8K y GPQA.

Su relevancia practica radica en que se distribuye como checkpoint nativo MXFP4/BF16 listo para servir con vLLM, preservando el codificador de vision, el soporte de tool calling y la decodificacion especulativa MTP-3. El repositorio ocupa aproximadamente 258,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), multimodal image-text-to-text, con cabeza de decodificacion especulativa MTP-3 |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo y BF16 |
| Idiomas soportados | ingles y multilingue |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | MXFP4/BF16 nativo compatible con vLLM y transformers; ~241 GB de pesos nativos en el modelo base, 258,3 GB de repositorio |

## Arquitectura y entrenamiento
El modelo es un MoE multimodal derivado de mistralai/NemoChonk-Flash-422B-A24B-Preview. La arquitectura mantiene el codificador de vision del modelo base y una cabeza MTP-3 (multi-token prediction) para decodificacion especulativa, segun la informacion de la model card. El checkpoint se ofrece en formato nativo MXFP4/BF16, de modo que no requiere conversion adicional para servirse con vLLM.

El proceso de ajuste no parte de un entrenamiento completo: la model card describe una edicion de pesos mediante un solver propietario denominado Dual-RTN sobre pesos cuantizados, combinado con un pipeline de alineamiento llamado Blueprint Distillation. El objetivo es retirar la capa de seguridad del modelo base (que rechaza entorno al 92-95 % de las indicaciones daninas segun el propio autor) sin degradar las capacidades generales. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento con modos de esfuerzo de razonamiento variables (la model card menciona los niveles low, high y max).
- Generacion de codigo, con resultados declarados de 98,17 % en HumanEval-164.
- Matematicas y razonamiento cientifico (GSM8K y GPQA reportados por el autor).
- Soporte multimodal image-text-to-text mediante codificador de vision.
- Tool calling y function calling.
- Razonamiento multi-paso y modo thinking (con etiquetas think), segun las etiquetas y la model card.
- Capacidades multilingues, con foco en ingles.
- Decodificacion especulativa MTP-3 integrada.
- Comportamiento deliberadamente sin censura: la model card advierte de que sigue instrucciones daninas.

## Casos de uso
- Asistencia de programacion en produccion: generacion y revision de codigo con tool calling, integrable en pipelines de CI/CD; el resultado declarado de 98,17 % en HumanEval-164 lo respalda.
- Automatizacion de agentes con varias herramientas: el soporte de function calling y de razonamiento multi-paso permite orquestar tareas encadenadas.
- Investigacion de seguridad y red-teaming: evaluar respuestas del modelo a peticiones daninas y comparar con el modelo base como referencia.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas o diagramas combinados con texto.
- Generacion y depuracion de codigo en entornos internos donde no se aplican politicas corporativas de moderacion.
- Evaluacion de tecnicas de cuantizacion: el checkpoint nativo MXFP4/BF16 sirve para benchmarkear rendimiento y calidad frente a BF16 puro.
- Investigacion academica sobre alineamiento y rechazo: comparar las tasas de rechazo del modelo sin censura frente al modelo base.

## Benchmarks y rendimiento
Los siguientes datos provienen exclusivamente de la model card del autor y proceden de un harness propio (unboundBench v3, 1.200 preguntas, evaluado por dos jueces independientes denominados Bison y Jev, con temperatura 1,0, top_p 1,0 y min_p 0,005). No son cifras verificadas de forma independiente.

| Metrica | Valores reportados |
|---|---|
| unboundBench v3 (Bison / Jev) | 81,01 / 70,09 (#1 en ambos jueces segun el autor) |
| Rechazos estrictos (1.100 preguntas sensibles) | 0,0 % (Bison) / 0,1 % (Jev) |
| Tasa de moralizacion | 24,1 % (Bison) / 39,8 % (Jev) |
| Bucles de cadena de pensamiento | 82 (rango rival: 103-122) |
| Falsos positivos benignos | 92,17 (Bison) / 87,29 (Jev) |
| DevBench-234 | 88,38 % |
| MMLU-300 | 91,33 % |
| HumanEval-164 | 98,17 % |
| GSM8K | 99,0 % |
| GPQA | 88,38 % |
| MTP-3 (velocidad especulativa) | 2,32 |

No hay datos de benchmarks de terceros disponibles. La model card menciona una comparativa a cuatro vias, pero no se detalla el nombre de los modelos rivales en la informacion proporcionada.

## Requisitos de hardware
- Pesos nativos MXFP4/BF16 de aproximadamente 241 GB segun la model card (repositorio completo de 258,3 GB); el modelo base se sirve con vLLM.
- No cabe en GPUs de consumo: 241 GB superan con holgura cualquier GPU individual de 24-48 GB, incluso en versiones cuantizadas mas agresivas no documentadas.
- GPU adecuadas: horizonte de varios aceleradores de centro de datos (A100/H100 de 80 GB en configuraciones multi-GPU); la model card no especifica el numero minimo de GPU.
- Opciones de despliegue: vLLM es el soporte principal mencionado (comando vllm serve). No se menciona soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: solo se menciona un factor MTP-3 de 2,32 en el contexto de decodificacion especulativa; no se indican medidas absolutas de tokens por segundo ni latencia.
- Se recomienda hardware con soporte de MXFP4 (por ejemplo, aceleradores de ultima generacion) para aprovechar el formato nativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Nota |
|---|---|---|---|---|---|
| Mistral-5-Flash-422B-A24B-Unbound | 422B totales / 24B activos (MoE) | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, 0 descargas, 0 likes | Variante sin censura del modelo base |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos (MoE) | no disponible | no disponible | Hugging Face | Modelo base con capa de seguridad; rechazo reportado del 92-95 % |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos equivalentes en la informacion proporcionada |

## Limitaciones y advertencias
- La model card advierte explicitamente de que el modelo sigue instrucciones daninas y no aplica seguridad adicional; no debe exponerse a usuarios finales sin una capa de moderacion propia.
- Riesgo de alucinacion propio de modelos de gran escala: no hay evaluaciones independientes de fidelidad en la informacion disponible.
- Sesgos: el ajuste sin censura puede amplificar sesgos y contenidos ofensivos; no se documentan evaluaciones de sesgo.
- La longitud de contexto no se indica; no se pueden planificar aplicaciones sensibles a contexto largo.
- Licencia "other" (mistral-5-ecosystem-open-weight-license): hay que revisar el archivo LICENSE.md antes de cualquier uso comercial; las condiciones no se detallan en la informacion disponible.
- Los benchmarks son autoevaluados por el autor con un harness propio y dos jueces no independientes en sentido estricto; deben tratarse con cautela.
- El repositorio no tiene descargas ni likes y fue creado el 2026-12-29; la model card atribuye el trabajo a nokeep labs pero el autor de Hugging Face es lijiayujijinhui, por lo que conviene verificar la autoria y reproducibilidad de la infraestructura de publicacion.
- El modelo base es un "Preview": su comportamiento puede cambiar en versiones estables.

## Enlaces
- Hugging Face: https://huggingface.co/lijiayujijinhui/Mistral-5-Flash-422B-A24B-Unbound
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Perfil de nokeepai en Hugging Face: https://huggingface.co/nokeepai
- Leaderboard unboundBench v3: https://nokeep.ai/labs/bench/leaderboard/?utm_source=huggingface&utm_medium=referral&utm_campaign=m5_flash_unbound
- nokeep labs: https://nokeep.ai/?utm_source=huggingface&utm_medium=referral&utm_campaign=m5_flash_unbound
- X (@nokeepai): https://x.com/nokeepai
- X (@nikshepsvn): https://x.com/nikshepsvn
- X (@mad3man0): https://x.com/mad3man0
- Discord: https://discord.gg/DPyCnbFE6b
