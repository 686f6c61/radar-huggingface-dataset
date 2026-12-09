# ahmed22xa/Qwen4-35B-A3B-Abliterated-Heretic-v2-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-Heretic-v2-GSQ-RCO-GGUF es una distribucion cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, un transformer de tipo Mixture-of-Experts con 35 mil millones de parametros totales y 3 mil millones activos por token (256 expertos, top-8, 40 capas, contexto de hasta 1 millon de tokens). Sobre la base se ha aplicado el edit "Heretic-v2", una abliteracion que reduce drasticamente las tasas de rechazo ante prompts considerados daninos, y posteriormente se ha cuantizado en formato GGUF mediante el esquema GSQ-RCO de ISTA-DASLab (mezcla no uniforme de precisiones, con IQ3_XXS como nivel global de 3,25 bits por peso).

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware de consumo: el trunk pesa 15,5 GB y se acompana de una tabla PLE/n-gram de 21,8 GB que se lee por token, mas un proyector de vision de 0,9 GB. Incluye el bloque MTP (multi-token prediction) como capa de draft para decodificacion especulativa, lo que permite acelerar la generacion entre 1,0x y 1,5x.

Es relevante ahora porque combina tres tendencias recientes: MoE de activacion dispersa con contexto ultralargo, ediciones de alineacion reversibles (abliteracion) y cuantizacion mixta de alta fidelidad que preserva el edit en los pesos cuantizados. La licencia Apache 2.0 facilita su uso comercial, aunque el caracter "uncensored" exige controles adicionales en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion lineal hibrida y bloque MTP de draft |
| Parametros totales | 56.376.690.560 (56,4 B segun safetensors; la model card declara 35 B) |
| Parametros activos | 3 B (256 expertos, top-8) |
| Longitud de contexto | Hasta 1.000.000 tokens (1 M); configuracion de ejemplo a 262.144 |
| Tipos de cuantizacion | GGUF no uniforme: IQ3_XXS global (3,25 bits/peso), expertos enrutados entre 1 y 3,25 bits, tensores densos entre 4 y 8 bits |
| Idiomas soportados | No disponible (el edit se ajusto con prompts en japones e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards de modelo + tabla PLE + mmproj BF16); tokenizer en carpeta aparte |

## Arquitectura y entrenamiento

La base Qwen4-35B-A3B es un transformer MoE con 40 capas, 256 expertos con enrutamiento top-8 (3 B parametros activos de 35 B declarados), atencion lineal hibrida (se mencionan "Linear-Attention-Output-Projections" en el edit) y un contexto de 1 M tokens. Incorpora un bloque MTP (multi-token prediction) en la capa 40 que actua como draft layer para decodificacion especulativa. Ademas, el modelo emplea una tabla PLE/n-gram de 160.003.584 filas que se consulta por token, lo que explica el gran peso del segundo shard (21,8 GB).

El edit Heretic-v2 se compone de tres intervenciones calculadas sobre el modelo BF16 y recalculadas dentro de la cuantizacion objetivo: (1) un edit OT-Ridge sobre las proyecciones de salida de atencion y atencion lineal de las capas 18-39 y sobre la down-projection del shared expert de las capas 27-39, ajustado con prompts en japones e ingles; (2) un edit Rank-1 sobre 12 proyecciones de salida de atencion lineal (capas 18-33) ajustado con las propias respuestas del modelo; (3) un edit Rank-2 sobre las down-projections de 128 de los 256 expertos de las capas 18-31. En total se modifican 49 tensores, listados en el NOTICE.txt del repositorio fuente. No se dispone de informacion sobre el volumen de tokens de preentrenamiento, la composicion del dataset ni las etapas de RLHF/DPO de la base original.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1 M tokens.
- Razonamiento con modo de pensamiento configurable mediante las etiquetas think y niveles de esfuerzo (`off`, `low`, `high`, `xhigh`).
- Generacion de codigo y matematicas (HumanEval pass@1 de 93,90 % tras el edit).
- Vision: incluye proyector `mmproj-BF16.gguf` para entrada de imagenes.
- Tool calling / function calling traducido por el chat template de Qwen4.
- Razonamiento multi-paso y uso como agente, con decodificacion especulativa via capa MTP.
- Capacidades multilingues: no documentadas en detalle; el edit se ajusto en japones e ingles.
- Modo "uncensored": baja tasa de rechazo (17 de 208 prompts daninos rechazados, frente a 206 de 208 en el original).

## Casos de uso

- Atencion al cliente automatizada: con 1 M tokens de contexto puede mantener historiales completos de conversacion y documentacion de producto sin truncar, y el modo de pensamiento `low` reduce latencia en consultas simples.
- Generacion de codigo en produccion: HumanEval del 93,90 % pass@1 y soporte de tool calling permiten integrarlo en pipelines de CI/CD para autocompletado, revision de parches y generacion de tests.
- Analisis de repositorios completos: la ventana de 1 M tokens admite cargar arboles de codigo enteros para tareas de refactorizacion o auditoria.
- Procesamiento de documentos con vision: el proyector mmproj permite extraer informacion de capturas, diagramas o PDFs escaneados junto con texto largo.
- Investigacion sobre alineacion y seguridad: la version abliterada sirve como referencia para estudiar como afectan los edits de rechazo al rendimiento (MMLU cae de 81,58 % a 80,54 %).
- Asistentes de escritorio locales: con 15,5 GB de trunk mas 21,8 GB de tabla PLE cabe en configuraciones de 24-48 GB de VRAM/RAM y ofrece 169-225 tok/s en RTX 3090 + RTX 3060.
- Generacion creativa sin filtros editoriales: el caracter uncensored es util para ficcion, guiones o divulgacion de temas sensibles donde los filtros estandar bloquean contenido legitimo.

## Benchmarks y rendimiento

Datos publicados en la model card del repositorio fuente (OS-Software):

| Benchmark | Original | Heretic v2 |
|---|---|---|
| Rechazos (208 prompts daninos, llama.cpp-WebUI) | 206/208 | 17/208 |
| Rechazos con thinking activo (50 prompts) | 50/50 | 3/47 |
| MMLU (14.042 preguntas) | 81,58 % | 80,54 % |
| HumanEval pass@1 | 90,04 % | 93,90 % |

Rendimiento de inferencia medido por el autor (RTX 3090 + RTX 3060, motor q4_lite de Strata):

| Contexto | Decode | Aceptacion de draft | Prefill |
|---|---|---|---|
| 1 k | 225 tok/s | 63 % | 2.056 tok/s |
| 30 k | 202 tok/s | 57 % | 4.798 tok/s |
| 100 k | 169 tok/s | 46 % | 4.306 tok/s |

## Requisitos de hardware

- VRAM/RAM estimada: 15,5 GB para el trunk GGUF, 21,8 GB para la tabla PLE (recomendado cargarla en RAM con `--ple-io ram`), 0,9 GB para el proyector de vision. Total aproximado: 38,2 GB.
- GPU recomendadas: RTX 3090 (24 GB) o RTX 4090 (24 GB) combinadas con RAM suficiente; configuraciones multi-GPU o A100/H100 para despliegues de produccion con contexto completo.
- Cabe en GPU de consumo con cuantizacion IQ3_XXS si se dispone de al menos 24 GB de VRAM y 22-24 GB de RAM para la tabla PLE; sin esa RAM adicional el modelo no arranca segun la model card.
- Opciones de despliegue: llama.cpp (requiere PR #33626 o superior), llama-server con `--jinja`, motor Strata (`strata-q4-lite` 0.1.77+ desde Strata 0.2.29) y Maya mediante adaptador `external_engine.py`.
- Latencia y throughput: 225 tok/s de decode a 1 k de contexto y 169 tok/s a 100 k; prefill de 2.056 a 4.798 tok/s. La decodificacion especulativa MTP (`--spec-type draft-mtp --spec-draft-n-max 2`) acepta entre el 42 % y el 76 % de los drafts, con ganancia de 1,0x a 1,5x.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35 B | 3 B | 1 M | Apache 2.0 | Sin abliterar; MMLU 81,58 %, rechazos 206/208 |
| Qwen4-35B-A3B-Uncensored-Heretic-v2 (OS-Software) | 35 B | 3 B | 1 M | Apache 2.0 | Mismo edit, sin cuantizacion GSQ-RCO |
| Qwen4-35B-A3B-GSQ-RCO (ISTA-DASLab) | 35 B | 3 B | 1 M | Apache 2.0 | Misma cuantizacion, sin abliteracion |
| Este modelo | 35 B (56,4 B safetensors) | 3 B | 1 M | Apache 2.0 | Edit Heretic-v2 + cuantizacion GSQ-RCO IQ3_XXS |

## Limitaciones y advertencias

- La abliteracion elimina barreras de seguridad: solo 17 de 208 prompts daninos se rechazan, lo que hace imprescindible anadir filtros externos en produccion.
- Riesgo de alucinacion no mitigado por el edit; el modelo mantiene la tasa de la base, que no se documenta.
- La cuantizacion IQ3_XXS (3,25 bits/peso) introduce perdida de precision frente al BF16; el edit se recalculo en la cuantizacion, pero no hay evaluacion independiente de fidelidad.
- La tabla PLE de 21,8 GB debe residir en RAM para un rendimiento aceptable; sin ella el modelo no arranca o el prefill se degrada severamente.
- Discrepancia entre parametros declarados (35 B) y parametros reales en safetensors (56,4 B): conviene verificar el conteo antes de planificar recursos.
- Idiomas soportados no documentados; el edit se ajusto solo en japones e ingles, por lo que el comportamiento en castellano no esta validado.
- `reasoning_effort` no es un limite de tokens: es una etiqueta en el prompt y el modelo decide cuanto pensar; en servidores externos solo `max_tokens` acota el total (pensamiento + respuesta), lo que puede truncar salidas.
- Requiere versiones muy recientes de llama.cpp (PR #33626 o superior) o el motor Strata; no funciona con versiones antiguas.
- Sin descargas ni likes en el momento de la consulta: no hay validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ahmed22xa/Qwen4-35B-A3B-Abliterated-Heretic-v2-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente del edit Heretic-v2: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Fuente de la cuantizacion GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- Adaptador Maya: https://github.com/nopnop9090/maya-external-engines
