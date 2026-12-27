# jayfurzy/paterikon-v3

## Resumen
Paterikon v3 es un ajuste fino del modelo MoE Qwen/Qwen4-35B-A3B orientado a asistencia teologica y pastoral ortodoxa, desarrollado por el usuario jayfurzy. Resuelve el problema de generar explicaciones patristicas consistentes, con discernimiento (diakrisis) y economia pastoral (oikonomia) en ingles, ruso y griego, evitando la impersonacion de santos y la invencion de citas. La relevancia actual radica en que combina un MoE de ~55,52 B parametros totales con ~3 B activos, una ventana heredada del base y un pipeline de dos etapas (QLoRA SFT y DPO) documentado de forma reproducible. Se distribuye en GGUF cuantizados listos para llama.cpp y como adaptador LoRA PEFT sobre el modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion, Gated Delta Net e indexador (base Qwen4-35B-A3B, 40 capas de tronco, 256 expertos con 8 activos) |
| Parametros totales | 55,52 B segun la model card (incluye tabla Per-Layer Embedding); nota de Hugging Face indica alcance de parametros sin verificar |
| Parametros activos | ~3 B por token |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M, GGUF Q6_K; safetensors BF16; LoRA PEFT en safetensors |
| Idiomas soportados | en, ru, el |
| Licencia | apache-2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors, GGUF, adaptador PEFT safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B (qwen4exp, commit c93e56b8), un MoE de 40 capas con 256 expertos y 8 activos, complementado por proyecciones Gated Delta Net y una tabla Per-Layer Embedding de n-gramas de 160 M filas. El ajuste se realizo con LoRA de rango 16 y alpha 16 sobre 130 capas, cubriendo las proyecciones de atencion y Gated Delta Net (q_proj, k_proj, v_proj, o_proj, in_proj_qkv, in_proj_z, out_proj) con 14.254.080 parametros entrenables y sin LoRAs en expertos MoE.

El entrenamiento consta de dos etapas: SFT con QLoRA durante 1.500 pasos sobre 6.000 filas balanceadas (3.794 solo en ingles, 1.192 con ruso, 1.042 con griego, incluidas 450 filas de oikonomia), con lr 3e-5, batch efectivo 4, max_seq_length 1024 y perdida final 1,5005; y DPO sobre 1.022 pares de preferencia balanceados en longitud, beta 0,1 y lr 5e-6, seleccionando el checkpoint step-125 frente a step-256. El adaptador se fusiono en BF16 sobre cinco shards safetensors con delta L2 global de 4,1605 y error relativo medio del 0,387%. La conversion a GGUF se hizo con llama.cpp (commit 80ca635, --no-mtp), preservando tensores de control en BF16.

## Capacidades
- Generacion de texto conversacional de tematica ortodoxa, con explicacion patristica y escrituristica.
- Razonamiento teologico orientado a discernimiento (diakrisis) y economia pastoral (oikonomia).
- Capacidad multilingue en ingles, ruso y griego dentro del dominio teologico.
- Vision opcional mediante el proyector mmproj BF16 (ViT base sin modificar) en GGUF.
- No se documenta soporte explicito de tool calling, function calling ni comportamiento de agente multi-paso en la informacion disponible.
- Restricciones de conducta entrenadas: no impersonacion en primera persona de santos historicos y evitacion de citas o atribuciones inventadas.

## Casos de uso
- Estudio de fuentes patristicas: el modelo redacta explicaciones sobre pasajes de los Padres de la Iglesia y la Filocalia, con advertencia de verificacion de citas, adecuado para uso formativo previo a la consulta de ediciones primarias.
- Asistencia catequetica multilingue: responde consultas en ingles, ruso y griego, util en comunidades ortodoxas con feligreses de habla rusa o griega.
- Analisis de premisas anacronicas: el entrenamiento penaliza anacronismos y atribuciones falsas, por lo que sirve como filtro preliminar en la revision de textos historicos.
- Apoyo a contenido editorial: redaccion de boletines parroquiales y articulos divulgativos con tono no rigorista, revisables por un responsable teologico.
- Prototipos de asistentes conversacionales de nicho: desplegable con llama.cpp u Ollama para demostraciones locales sin infraestructura en la nube.
- Evaluacion de metodos de ajuste: la publicacion de LoRA, receta DPO y sumas SHA256 lo convierte en referencia para reproducir pipelines QLoRA+DPO sobre MoE.
- Analisis de imagenes relacionadas con documentos o iconografia: solo si se carga mmproj-Paterikon-v3-BF16.gguf junto al GGUF principal.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros. La model card cita cifras internas del sistema desplegado (vault de 514.999 fragmentos y compilador de afirmaciones), no metricas comparativas del modelo.

## Requisitos de hardware
- GGUF Q4_K_M: 33,54 GiB (36,01 GB), ~38-44 GB de RAM; ejecutable con 24 GB o mas via mmap.
- GGUF Q6_K: 47,51 GiB (51,01 GB), ~54-64 GB de RAM.
- Proyector de vision opcional: 0,84 GiB adicionales (~1 GB).
- La tabla Per-Layer Embedding supone ~13,1 GiB del Q4_K_M y ~20,3 GiB del Q6_K, mientras el calculo activo por token ronda los 3 B parametros.
- No requiere GPU dedicada en las configuraciones indicadas; la model card no detalla GPU recomendadas (A100, H100, RTX 4090, etc.) ni latencia o throughput de generacion.
- Despliegue: llama.cpp con soporte nativo qwen4exp (commit 80ca635 o posterior a la PR #33626); no se documentan vLLM, TGI ni Ollama en la informacion disponible.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. La referencia mas directa es el modelo base Qwen/Qwen4-35B-A3B: mismos parametros (~55,52 B totales, ~3 B activos), misma licencia apache-2.0 y misma familia, pero sin el ajuste DPO/SFT patristico. Otros ajustes teologicos equivalentes no aparecen en la informacion disponible.

## Limitaciones y advertencias
- El autor declara que es una ayuda de estudio y no sustituye a un sacerdote, padre espiritual, confesor ni medico licenciado.
- Riesgo de alucinacion en citas patristicas y escrituristicas: la propia model card exige verificar textualmente citas, capitulos y homilias frente a ediciones primarias.
- Idiomas limitados a ingles, ruso y griego; no se documenta comportamiento solvente en castellano.
- El entrenamiento con 6.000 filas y 1.000 pares de preferencia implica un volumen bajo, con riesgo de sobreajuste al estilo y escasa cobertura fuera de dominio.
- La licencia apache-2.0 permite uso comercial, pero cualquier despliegue debe respetar las condiciones heredadas del modelo base Qwen4-35B-A3B.
- Sin metricas publicadas de evaluacion independiente; las cifras de calidad citadas provienen del sistema propietario del autor, no del modelo aislado.
- La publicacion registra 0 descargas y 0 likes en Hugging Face, sin validacion externa conocida.
- El modelo recomienda un system prompt especifico; sin el, las restricciones de conducta pueden degradarse.
- Dependencia de una version reciente de llama.cpp (qwen4exp), lo que limita la compatibilidad con herramientas no actualizadas.

## Enlaces
- Hugging Face: https://huggingface.co/jayfurzy/paterikon-v3
- Demo: https://chanterlab.com/paterikon
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
