# mradermacher/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF

## Resumen

Esta ficha corresponde a una cuantizacion en formato GGUF realizada por mradermacher del modelo Qwen4-35B-A3B-Coder-Uncensored-Abliterated, un modelo de la familia Qwen4 con arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, segun los tags del repositorio (qwen4-35b-a3b, qwen4_moe). El modelo base, master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated, es una variante orientada a programacion y agentes de codigo (tags coder, agent, cline, roo-code, claude-code) que ha sido sometida a un proceso de abliteration para eliminar rechazos (tags uncensored, abliterated, zero-refusal, dual-mode-uncensored).

El repositorio proporciona cuantizaciones estaticas GGUF (Q2_K hasta Q8_0, mas IQ4_XS y ficheros mmproj para multimodal) listas para su uso con llama.cpp y derivados, con un tamano total de repositorio de 413 GB. La licencia es Apache 2.0 y los idiomas declarados en la model card son ingles y chino. Es relevante ahora porque facilita el despliegue local de un modelo MoE de gran tamano con capacidad de codigo y vision (tags multimodal, vlm) en hardware de consumo mediante cuantizaciones Q4_K_M de unos 36,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), familia Qwen4 (tags: qwen4_moe, moe) |
| Parametros totales | 56.376.690.560 (metadatos Hub); 35B segun nombre del modelo |
| Parametros activos | A3B (~3B activos, segun nomenclatura del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj Q8_0 y f16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts de la familia Qwen4, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token (nomenclatura A3B). Los tags del repositorio indican soporte multimodal (multimodal, vlm) mediante ficheros mmproj, soporte de MTP (multi-token prediction) y una orientacion especifica a tareas de codigo y agentes (coder, agent, cline, roo-code, claude-code). El modelo base ha sido post-entrenado (tag post-trained) y posteriormente modificado mediante abliteration para eliminar comportamientos de rechazo (tags abliterated, zero-refusal, dual-mode-uncensored).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas concretas mas alla de las implicitas en los tags (MTP, multimodalidad, arquitectura MoE). Esta ficha documenta exclusivamente la cuantizacion GGUF publicada por mradermacher; el entrenamiento y las modificaciones de abliteration corresponden al modelo base master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated.

## Capacidades

- Generacion de codigo y asistencia a la programacion (tags coder, code).
- Uso como agente de codigo en entornos como Cline, Roo Code y Claude Code (tags agent, cline, roo-code, claude-code).
- Capacidades multimodales y de vision-lenguaje (tags multimodal, vlm; ficheros mmproj Q8_0 y f16).
- Multi-token prediction (tag mtp).
- Modo conversacional (tag conversational).
- Comportamiento sin rechazos (tags uncensored, abliterated, zero-refusal, dual-mode-uncensored).
- Soporte multilingue limitado a ingles y chino (segun model card).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede integrarse como backend local de extensiones tipo Cline o Roo Code para autocompletado, refactorizacion y generacion de codigo, aprovechando su orientacion especifica a tareas de codigo y su naturaleza MoE que reduce el coste computacional por token al activar solo ~3B parametros.
- Agente autonomo de codigo en pipelines: con la cuantizacion Q4_K_M (36,7 GB) puede desplegarse en un servidor con GPU de 48 GB para ejecutar tareas multi-paso de edicion de repositorios, generacion de tests y correccion de errores en entornos CI/CD.
- Procesamiento de capturas y diagramas tecnicos: los ficheros mmproj permiten alimentar imagenes (capturas de pantalla, diagramas de arquitectura) junto con texto para explicar codigo o documentar interfaces.
- Despliegue local en estacion de trabajo: la cuantizacion Q2_K (25,7 GB) o Q3_K_M (29,6 GB) permite ejecutar el modelo en GPUs de consumo de 24-32 GB con llama.cpp, util para desarrollo sin conexion y con datos sensibles que no deben salir de la maquina.
- Generacion de codigo sin filtros de contenido: la variante abliterated resulta adecuada para tareas de seguridad ofensiva, analisis de malware o generacion de exploits en entornos controlados donde los rechazos del modelo base resultarian obstructivos.
- Chat tecnico bilingue ingles-chino: atencion a desarrolladores que trabajan con documentacion o equipos en ambos idiomas.
- Evaluacion de cuantizaciones: el repositorio ofrece 11 variantes de cuantizacion para comparar calidad y velocidad en funcion del hardware disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de cuantizacion):
  - Q2_K: ~25,7 GB de pesos; ~28-30 GB de VRAM con overhead de contexto.
  - Q3_K_M: ~29,6 GB; ~32-34 GB de VRAM.
  - Q4_K_S / Q4_K_M: ~35,3-36,7 GB; ~38-42 GB de VRAM.
  - Q5_K_M: ~41,6 GB; ~44-48 GB de VRAM.
  - Q6_K: ~51,8 GB; ~54-58 GB de VRAM.
  - Q8_0: ~60,4 GB; ~64-68 GB de VRAM.
  - Ficheros mmproj adicionales: 0,7 GB (Q8_0) o 1,0 GB (f16) si se usa la parte multimodal.
- GPU recomendadas: A100 80 GB o H100 80 GB para Q6_K y Q8_0; A6000 48 GB o L40S 48 GB para Q4_K_M y Q5_K_M; RTX 4090 24 GB no es suficiente para ninguna cuantizacion completa (la menor, Q2_K, requiere ~26 GB), por lo que seria necesario offloading parcial a CPU o configuraciones multi-GPU.
- Cabe en consumer GPU: no de forma completa en RTX 4090 (24 GB); si con offloading parcial o en configuraciones con 2x RTX 3090/4090 (48 GB) para Q4_K_M.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, koboldcpp y otros derivados de llama.cpp; el modelo base en transformers puede servirse con vLLM o TGI, pero las cuantizaciones GGUF de este repositorio estan pensadas para llama.cpp.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~3B parametros activos, el throughput por token deberia ser sustancialmente mayor que el de un modelo denso de 35B, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Coder-Uncensored-Abliterated (GGUF, esta ficha) | 35B totales / ~3B activos (MoE) | no disponible | Apache 2.0 | GGUF | Variante abliterated orientada a codigo y agentes, con vision |
| Qwen4-35B-A3B-Coder (base, sin abliteration) | 35B / ~3B activos | no disponible | Apache 2.0 | transformers | Modelo original sin modificaciones de abliteration; no disponible en la informacion proporcionada |
| Alternativas MoE de codigo de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos alternativos concretos.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo, lo que incrementa el riesgo de generar contenido danino, ilegal o inseguro; no es recomendable su uso en aplicaciones orientadas al publico general sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Longitud de contexto no disponible; no se puede planificar el uso en tareas que requieran ventanas largas sin verificacion previa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base modificado por abliteration puede tener implicaciones legales o de responsabilidad en funcion de la jurisdiccion y el caso de uso.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- El repositorio ocupa 413 GB; la descarga selectiva de una sola cuantizacion es imprescindible.
- No se han publicado benchmarks que permitan verificar el rendimiento real tras la abliteration; la modificacion puede degradar capacidades de razonamiento o seguir instrucciones.
- El modelo base tiene fecha de creacion 2026-12-12 segun metadatos del Hub; verificar la vigencia y procedencia del modelo antes de usarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF
- Modelo base: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Coder-Uncensored-Abliterated
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Coder-Uncensored-Abliterated-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Coder-Uncensored-Abliterated-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
