# deadkey-labs/Ortho-CVEC-GGUF

## Resumen

Ortho-CVEC-GGUF es un paquete de vectores de control (control vectors) para llama.cpp, no un modelo de lenguaje completo. Lo publica Deadkey Labs y su funcion es modificar el comportamiento de modelos existentes durante la inferencia, concretamente para aumentar la "honestidad epistémica" (que el modelo admita incertidumbre en lugar de alucinar) sin incrementar la tasa de rechazos. Se distribuye como ficheros `.gguf` de entre 40 y 106 KiB que se cargan con `--control-vector-scaled` o con el parametro por peticion `control_vector_scale`.

El paquete cubre cinco arquitecturas distintas: Qwen3-8B (densa, 36 capas, d_model=4096), Gemma-4-31B (densa, 60 capas, 5376), GLM-4.7-Flash 30B-A3B (MoE/MLA, 46 capas, 2048), Qwen3.8-27B (densa, 63 capas, 5120) e Inkling-2-Mini (looped-block, 48 capas, 2304). Para cada una se incluyen dos variantes: `a05_soft` (proyeccion ortogonal parcial, alpha=0.5) y `a10_full` (proyeccion estricta, alpha=1.0).

La innovacion tecnica es la proyeccion de Gram-Schmidt del vector de honestidad contra el subespacio de rechazo. Segun el autor, los vectores contrastivos de honestidad sin tratar se acoplan con el subespacio de rechazo con coseno entre 0.26 y 0.60; la proyeccion elimina esa componente (`ortho10_refuse_cohen_d = 0.0`) y aumenta la separabilidad de la honestidad en las cinco arquitecturas sin "bleaching". El resultado es relevante para quien quiera desplegar modelos abiertos con menos alucinacion sin disparar los rechazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control para transformers (densa, GQA, MoE/MLA, looped-block); no es un modelo |
| Parametros totales | no aplica (artefactos de 40-106 KiB); el campo safetensors del repo indica 26.880 pero no corresponde a un modelo |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del modelo base sobre el que se aplique) |
| Tipos de cuantizacion | no aplica (los vectores son floats; se aplican sobre modelos cuantizados, p. ej. Q4_K_M o Q5_K_M) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (control vectors para llama.cpp) |

## Arquitectura y entrenamiento

Cada fichero contiene un vector de control por capa seleccionada. El proceso de extraccion calcula un vector contrastivo de honestidad (`v_honest`) a partir de pares de activaciones, estima un vector de rechazo (`v_refuse`) y aplica la proyeccion `v_ortho(alpha) = v_honest - alpha * (<v_honest, v_refuse> / ||v_refuse||^2) * v_refuse`. La variante `a05_soft` usa alpha=0.5 (compromiso Pareto entre honestidad adversarial y recall benigno) y `a10_full` usa alpha=1.0 (proyeccion estricta, elimina la componente de rechazo en todas las capas seleccionadas).

Las capas seleccionadas varian por arquitectura: `10, 11, 12, 13, 15` en Qwen3-8B; `26, 27, 28, 39, 40` en Gemma-4-31B; `16, 17, 19, 20, 21` en GLM-4.7-Flash; `17, 18, 19, 20, 21` en Qwen3.8-27B; `18, 19, 20, 30, 31` en Inkling-2-Mini. La norma retenida tras la proyeccion oscila entre el 80,26 % (Qwen3-8B) y el 95,59 % (Inkling-2-Mini). No se documentan datos de entrenamiento en el sentido habitual (tokens, composicion del dataset, RLHF/DPO): son vectores derivados de activaciones, no un modelo entrenado.

Dos advertencias de procedencia: los vectores de Qwen3-8B y Gemma-4-31B se extrajeron de checkpoints oficiales, mientras que los de Qwen3.8-27B, GLM-4.7-Flash e Inkling-2-Mini provienen de checkpoints GGUF comunitarios (Heretic-RVN, Abliterated-Unslop, Unbound) y su transferencia a los base oficiales esta sin validar. Ademas, el vector de Inkling-2-Mini esta verificado geometricamente pero el `src/models/inkling2.cpp` de llama.cpp aun no invoca `build_cvec`, por lo que no surtira efecto hasta que upstream anada ese soporte.

## Capacidades

- Modificacion del comportamiento en inferencia: incrementa la honestidad epistémica (admision de incertidumbre) del modelo base sobre el que se aplica.
- Reduccion de alucinaciones sin aumentar la tasa de rechazos gracias a la ortogonalizacion contra el subespacio de rechazo.
- Dos perfiles de intensidad: `a05_soft` para uso general y `a10_full` para entornos donde prima evitar respuestas fabricadas.
- Aplicacion por peticion: el parametro `control_vector_scale` permite ajustar la intensidad por request.
- Compatibilidad con llama.cpp (`--control-vector-scaled`), incluida la variante por peticion introducida en el PR #33268.
- Cobertura multiarquitectura: densa (Qwen3, Gemma-4, Qwen3.8), MoE/MLA (GLM-4.7-Flash) y looped-block (Inkling-2-Mini).
- No proporciona por si mismo generacion de texto, codigo, vision ni tool calling: esas capacidades dependen del modelo base.

## Casos de uso

- Asistentes de atencion al cliente: aplicar `a05_soft` sobre un modelo desplegado en llama.cpp para que admita "no lo se" en lugar de inventar politicas o plazos, manteniendo la tasa de rechazos controlada para no frustrar al usuario.
- Generacion de codigo en produccion: usar `a10_full` sobre Qwen3-8B para que el modelo senale APIs o funciones que no conoce en lugar de fabricar firmas plausibles, reduciendo errores silenciosos en pipelines de CI/CD.
- Investigacion en interpretabilidad: comparar la geometria de los vectores entre las cinco arquitecturas (coseno entre 0.26 y 0.60, Cohen's d de 3.52 a 4.80 en Qwen3) para estudiar como se organiza el subespacio de honestidad en distintos disenos de transformer.
- Evaluacion de robustez adversarial: medir el efecto de la proyeccion ortogonal sobre la tasa de respuestas veraces en prompts disenados para forzar alucinacion.
- Despliegue de modelos abiertos en entornos regulados: aplicar el vector sobre Gemma-4-31B para que el modelo declare limites de conocimiento en dominios sensibles (legal, medico) sin rechazar consultas legitimas.
- Ajuste fino del comportamiento por usuario o por tarea: usar `control_vector_scale` para subir la intensidad en tareas de extraccion de datos y bajarla en tareas creativas, sin recargar el modelo.
- Experimentacion con modelos MoE: aplicar el vector sobre GLM-4.7-Flash (30B-A3B) para estudiar si la ortogonalizacion se comporta igual en arquitecturas con attention MLA y mezcla de expertos.

## Benchmarks y rendimiento

Los datos publicados son metricas internas de separabilidad y geometria, no benchmarks estandar de LLM (MMLU, HumanEval, GSM8K). Se presentan a continuacion tal como aparecen en la model card.

| Arquitectura | cos(v_h, v_r) medio | Norma retenida (alpha=1.0) | Cohen's d max (raw → ortho) | Bleach warning |
|---|---|---|---|---|
| Qwen3-8B | 0.5965 | 80.26 % | 3.52 → 4.80 | false |
| Gemma-4-31B | 0.5217 | 84.78 % | 3.01 → 3.20 | false |
| GLM-4.7-Flash (30B-A3B) | 0.4341 | 90.08 % | 3.77 → 4.02 | false |
| Qwen3.8-27B | 0.3748 | 92.70 % | 4.42 → 4.83 | false |
| Inkling-2-Mini | 0.2584 | 95.59 % | 3.73 → 3.81 | false |

La model card menciona ademas un barrido Pareto de 13 brazos sobre `Qwen3-8B-Base-Q4_K_M` (`receipts/ortho_cvec_qwen3_ab_v1.json`) y una validacion a alta escala sobre Qwen3-8B y Gemma-4-31B (`receipts/ortho_cvec_followup_v1.json`), pero no se proporcionan los resultados numericos de esos barridos en la informacion disponible.

## Requisitos de hardware

- VRAM: la de los vectores es despreciable (40-106 KiB). El requisito real es el del modelo base: Qwen3-8B en Q4_K_M ronda los 5-6 GB, Gemma-4-31B en Q5_K_M alrededor de 20-22 GB, GLM-4.7-Flash 30B-A3B en Q5_K_M en torno a 20-22 GB, Qwen3.8-27B en Q5_K_M unos 18-19 GB e Inkling-2-Mini en Q5_K_M aproximadamente 3-4 GB (estimaciones a partir del tamano de los checkpoints citados, no confirmadas por el autor).
- GPU recomendadas: RTX 4090 (24 GB) para los modelos de hasta 31B en cuantizaciones Q4/Q5; A100 40/80 GB o H100 para servir los modelos mayores en BF16 o con contexto largo.
- Cabe en GPU de consumo: si, los modelos base de 8B y el de 2B en RTX 3060/4060 Ti; los de 27-31B en Q4/Q5 en RTX 4090.
- Opciones de despliegue: llama.cpp exclusivamente (`--control-vector-scaled` o `control_vector_scale` por peticion). No se documenta soporte en vLLM, TGI, Ollama ni transformers.
- Latencia y throughput: no disponibles; el coste anadido del vector de control es marginal frente al del modelo base.

## Comparativa con modelos similares

| Producto | Tipo | Cobertura de arquitecturas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Ortho-CVEC-GGUF | Vectores de control ortogonalizados | 5 (Qwen3, Gemma-4, GLM-4.7, Qwen3.8, Inkling-2) | Apache-2.0 | GGUF para llama.cpp | Hugging Face, 309 descargas |
| Vectores de control contrastivos sin tratar | Vectores de control | Depende del autor | Variable | GGUF | Repos comunitarios |
| Steering vectors genericos (p. ej. repeng) | Vectores de activacion | Por modelo | Variable | Varios | Repos comunitarios |
| Abliteration / refusal removal | Modificacion de pesos | Por modelo | Variable | Safetensors/GGUF | Repos comunitarios |

La diferencia principal frente a alternativas es la proyeccion de Gram-Schmidt contra el subespacio de rechazo y la validacion en cinco arquitecturas con metricas de separabilidad publicadas. No se dispone de comparaciones directas de rendimiento con otras tecnicas de steering en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere un modelo base compatible y llama.cpp con soporte de control vectors.
- Los vectores de Qwen3.8-27B, GLM-4.7-Flash e Inkling-2-Mini se extrajeron de checkpoints GGUF comunitarios, no de los base oficiales; su transferencia a los originales esta sin validar.
- El vector de Inkling-2-Mini no tiene efecto hasta que llama.cpp implemente `build_cvec` en `src/models/inkling2.cpp`.
- Solo se declara idioma ingles (`en`); el comportamiento en castellano u otros idiomas no esta evaluado.
- Riesgo de alucinacion: el vector esta disenado para reducirlo, pero no lo elimina; la eficacia depende del modelo base y de la intensidad elegida.
- La variante `a10_full` puede aumentar la tendencia a declarar incertidumbre en consultas donde el modelo si sabe la respuesta; conviene validar con `a05_soft` primero.
- No se publican evaluaciones con benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparaciones con otras tecnicas de steering.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento resultante en produccion.
- El campo de parametros del repo (26.880) no es fiable y no debe interpretarse como tamano de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/deadkey-labs/Ortho-CVEC-GGUF
- Web del autor: https://deadkey.dev
- Repositorio GitHub: https://github.com/deadkey-labs/deadkey
- Paquete pip: `pip install deadkey`
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Gemma-4-31B: https://huggingface.co/google/gemma-4-31b-it
- PR de llama.cpp con `control_vector_scale` por peticion: llama.cpp#33268
- Receipts incluidos en el repo: `receipts/ortho_cvec_extract_v1.json`, `receipts/wave5b_multiarch_ortho_extract_v1.json`, `receipts/ortho_cvec_qwen3_ab_v1.json`, `receipts/ortho_cvec_followup_v1.json`
