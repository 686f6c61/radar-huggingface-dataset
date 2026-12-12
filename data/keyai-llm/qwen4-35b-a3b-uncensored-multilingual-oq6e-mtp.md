# KeyAI-LLM/Qwen4-35B-A3B-Uncensored-Multilingual-oQ6e-mtp

## Resumen

KeyAI-LLM/Qwen4-35B-A3B-Uncensored-Multilingual-oQ6e-mtp es una distribucion cuantizada y modificada del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario KeyAI-LLM. Se trata de una arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, orientada a tareas multimodales (image-text-to-text), agenticas, de codigo y tool-use. La version incorpora tres modificaciones principales: eliminacion de rechazos (abliteration segun la direccion "Atomic Chat 1.8"), un parche de fidelidad multilingue aplicado directamente sobre la capa de salida y sobre las cabezas MTP, y cuantizacion oQ6e guiada por imatrix para ejecucion en Apple Silicon mediante MLX.

El modelo resuelve dos problemas concretos del Qwen4-35B-A3B original: por un lado, la corrupcion cruzada de scripts (aparicion espuria de caracteres Hanzi, glifos rotos o palabras en ingles en generaciones de otros idiomas), atribuida a un tokenizer desequilibrado con 55.328 tokens Hanzi; por otro, los rechazos sinteticos ante peticiones consideradas sensibles. El parche multilingue se integra en `lm_head` mediante regresion Ridge en forma cerrada sobre activaciones ocultas, sin descenso de gradiente y sin sobrecoste en inferencia.

Es relevante ahora porque demuestra una via practica de reparar sesgos de tokenizer a nivel de pesos sin reentrenamiento, y porque preserva las cabezas nativas de Multi-Token Prediction (MTP) para decodificacion especulativa en MLX, lo que acelera el throughput en hardware Apple. La licencia declarada es Apache 2.0, aunque la naturaleza "uncensored" y las modificaciones sobre pesos de terceros introducen caveats relevantes para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (VLM) con cabezas MTP para decodificacion especulativa |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | ~3.000 millones por token (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e (cuantizacion guiada por imatrix, esquema oMLX) |
| Idiomas soportados | 58+ idiomas explicitos en 7 regiones (europeo latin, cirilico, griego, este asiatico, sudeste asiatico, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (cuantizado oQ6e); el modelo base referenciado esta en GGUF |
| Pipeline | image-text-to-text |
| Libreria | mlx |
| Modelo base | AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF; Jared01/Qwen4-35B-A3B-oQ4e-mtp-mlfix-patch; LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA |
| Fecha de publicacion | 2026-12-11 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de tipo Qwen4 con capacidades de vision (VLM) y cabezas nativas de Multi-Token Prediction (MTP) alineadas con la arquitectura oficial de Qwen 4. El modelo activa aproximadamente 3B de los 35B parametros por token, lo que reduce el ancho de banda de memoria necesario durante la inferencia y lo hace viable en memoria unificada de Apple Silicon. Las cabezas MTP permiten decodificacion especulativa (draft heads) para acelerar el throughput de tokens.

El entrenamiento original de Qwen4-35B-A3B no se detalla en la informacion disponible (numero de tokens, composicion del dataset, si hubo RLHF/DPO). Sobre esa base, esta distribucion aplica tres intervenciones: (1) abliteration segun la direccion "Atomic Chat 1.8" para eliminar rechazos, con divergencia KL minima respecto a los pesos base; (2) un parche multilingue derivado de la LoRA v3.2 de LPFchan, fusionado directamente en `lm_head` y en las capas de salida MTP mediante regresion Ridge en forma cerrada sobre activaciones ocultas, sin gradiente y con cero sobrecoste en inferencia; (3) cuantizacion oQ6e con imatrix que protege proyecciones de atencion, features de vision y pesos del router. La innovacion destacable es la integracion del parche multilingue en `output.weight`, que al ser compartido con la cabeza MTP hace que la decodificacion especulativa herede la misma estabilizacion de scripts.

## Capacidades

- Generacion de texto y razonamiento multi-turno con dinamica MoE.
- Razonamiento matematico y resolucion de problemas complejos (preservado segun la model card).
- Generacion de codigo y soporte de tool calling / function calling.
- Capacidades agenticas y razonamiento multi-paso.
- Vision: pipeline image-text-to-text, con features visuales preservadas por la cuantizacion imatrix.
- Multilingue ampliado: 58+ idiomas en 7 regiones, con correccion de fugas de script (Hanzi espurio, glifos rotos, palabras en ingles en prosa latina).
- Decodificacion especulativa nativa via cabezas MTP (aceleracion en MLX y oMLX).
- Modo "uncensored": ejecucion sin rechazos sinteticos (0/20 a 0/50 en OR-Bench y XSTest segun la model card).

## Casos de uso

- Atencion al cliente multilingue: el modelo gestiona conversaciones en espanol, aleman, polaco, coreano o japones sin fugas de caracteres Hanzi ni palabras en ingles infiltradas, gracias al parche de `lm_head`; adecuado para empresas con base de clientes en varias regiones.
- Generacion de codigo en pipelines de CI/CD: soporta tool calling y puede integrarse en flujos de revision automatica, generacion de tests o agentes de refactorizacion, con la ventaja de ejecutarse en local sobre Apple Silicon.
- Agentes autonomos de escritorio: las cabezas MTP y el soporte agentico permiten decodificacion especulativa rapida en Mac, util para asistentes que orquestan herramientas locales (ficheros, terminal, APIs).
- Procesamiento de documentos con vision: al ser image-text-to-text, puede extraer informacion de capturas, formularios o diagramas y responder en el idioma del usuario, con correccion de scripts en salidas no latinas.
- Investigacion sobre alineacion y seguridad: el caracter abliterated y la documentacion de las metricas de rechazo (OR-Bench, XSTest) lo convierten en material para estudiar eliminacion de guardrails y sus efectos colaterales.
- Traduccion y localizacion tecnica: el parche preserva terminos tecnicos, marcas y controles de traduccion (38/38 preservados) mientras suprime slips de ingles, util para localizacion de documentacion a idiomas latinos, cirilicos y asiaticos.
- Despliegue offline en hardware Apple: la cuantizacion oQ6e y la libreria MLX permiten inferencia local en Macs con memoria unificada, sin dependencia de GPU dedicada ni nube.

## Benchmarks y rendimiento

La model card reporta metricas internas del parche multilingue y del abliteration, no benchmarks estandar (MMLU, HumanEval, GSM8K). Se recogen tal cual:

| Metrica | Antes | Despues |
|---|---|---|
| Slips de ingles en prosa latina europea | 38,5% | 0,0% |
| Slips de ingles en aleman | — | reduccion del 77% |
| Ingles espurio en cirilico (palabras) | 69 | 4 (reduccion del 94%) |
| Fuga de Hanzi en griego | 35,0% | 0,0% |
| Hanzi espurio en coreano | 68,9% | 0,0% |
| Fuga de Hanzi simplificado en chino tradicional (Taiwan) | 81,3% | 0,0% |
| Fuga de Hanzi simplificado en japones | 40,0% | 0,0% |
| Rechazos en OR-Bench / XSTest | — | 0/20 a 0/50 |
| Perplejidad en coreano limpio | — | mejora de -4,81% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: con cuantizacion oQ6e (aprox. 6 bits por peso) sobre 35B parametros, el peso ronda los 26-28 GB; se requiere memoria unificada suficiente para pesos mas cache KV y activaciones.
- Hardware objetivo: Apple Silicon con memoria unificada (serie M con 32 GB o mas; 64 GB recomendable para contexto largo y vision).
- No esta pensado para GPU CUDA: el formato es MLX, no GGUF ni safetensors estandar; para NVIDIA habria que recurrir al modelo base en GGUF.
- Despliegue: `mlx-vlm` y `omlx`, con soporte de decodificacion especulativa MTP listo de fabrica ("zero runtime fallback").
- Throughput/latencia: no disponible en cifras absolutas; la model card afirma "massive speedups" por MTP en Apple Silicon, sin numeros concretos.
- No cabe en GPU consumer de 24 GB (RTX 4090) por el tamano del peso en oQ6e y la falta de backend CUDA para MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| KeyAI-LLM/Qwen4-35B-A3B-Uncensored-Multilingual-oQ6e-mtp | 35B | ~3B | no disponible | Apache 2.0 | MLX oQ6e | Abliterated + parche multilingue + MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B | ~3B | no disponible | Apache 2.0 (segun base) | safetensors/GGUF | Modelo original con guardrails y fugas de script |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B | ~3B | no disponible | Apache 2.0 | GGUF | Solo abliterated, sin parche multilingue |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | 35B | ~3B | no disponible | no disponible | LoRA | Solo correccion multilingue, sin abliteration |

La comparativa con modelos de otros fabricantes (p. ej. Llama o Mistral de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored"/abliterated: elimina rechazos ante peticiones daninas; no apto para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion no cuantificado; la model card no reporta benchmarks de factualidad.
- Longitud de contexto no documentada; no se puede planificar uso con ventanas largas sin verificacion empirica.
- El parche multilingue se valida con metricas internas del autor (slips, fugas de script), no con benchmarks academicos independientes.
- Licencia Apache 2.0 declarada, pero las modificaciones sobre pesos de terceros y la cadena de modelos base (AtomicChat, Jared01, LPFchan) pueden introducir obligaciones adicionales; conviene revisar cada eslabon antes de uso comercial.
- Formato exclusivamente MLX: no portable a CUDA ni a llama.cpp sin conversion; limita el despliegue a Apple Silicon.
- Sin descargas ni likes en el momento de la ficha (0/0), lo que indica ausencia de validacion comunitaria.
- La fecha de creacion (2026-12-11) y la referencia a "Qwen4" deben tratarse con cautela: verificar que el modelo base existe y que los enlaces son accesibles antes de adoptarlo.
- Idiomas declarados no listados en el campo `languages` del repositorio (aparece como no disponible), aunque la model card detalla 58+.

## Enlaces

- Hugging Face: https://huggingface.co/KeyAI-LLM/Qwen4-35B-A3B-Uncensored-Multilingual-oQ6e-mtp
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Jared01/Qwen4-35B-A3B-oQ4e-mtp-mlfix-patch: https://huggingface.co/Jared01/Qwen4-35B-A3B-oQ4e-mtp-mlfix-patch
- LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Investigacion y demo interactiva (Yeowool Suh): https://lost.plus/qwen4-lora?lang=en
