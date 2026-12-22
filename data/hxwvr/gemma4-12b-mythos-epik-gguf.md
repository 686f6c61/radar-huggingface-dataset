# Hxwvr/Gemma4-12B-Mythos-Epik-GGUF

## Resumen

Gemma4-12B-Mythos-Epik es un fine-tune de tipo LoRA sobre el modelo base google/gemma-4-12B-it, especializado en auditoria de seguridad defensiva y programacion de sistemas. Lo desarrolla el usuario Hxwvr (tambien conocido como Hexeweavr) y se publica en formato GGUF junto con el adaptador LoRA en F16, listo para su uso con llama.cpp.

El modelo deriva de una cadena de fine-tunes previos (yuxinlu1/gemma-4-12B-agentic-fable5-composer2.5-v2-3.5x-tau2) sobre la arquitectura gemma4_unified de 12B parametros. El ajuste es "attention-only" (solo se entrenan las proyecciones q/k/v/o, con los modulos MLP congelados) y emplea una receta QLoRA con r=16 y alpha=32, lo que supone 21.331.968 parametros entrenables (0,178 % del total).

Su relevancia radica en la preservacion del canal de razonamiento nativo: el entrenamiento enmascara las cabeceras de pensamiento vacias para mantener activo el modo de razonamiento del modelo base, algo poco habitual en fine-tunes de seguridad. Se distribuye bajo licencia Apache 2.0 y esta pensado para despliegues locales en GPU de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma4_unified), fine-tune LoRA attention-only |
| Parametros totales | 12B (modelo base); 21.331.968 parametros entrenables en el LoRA (0,1780 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens en la configuracion recomendada (16K) |
| Tipos de cuantizacion | GGUF Q5_K_M (recomendada), Q4_K_M, F16 (LoRA) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + LoRA GGUF F16 (alpha=24.0) |

## Arquitectura y entrenamiento

El modelo parte de gemma4_unified, una arquitectura transformer de 12B parametros, y aplica un QLoRA attention-only sobre las proyecciones q/k/v/o con r=16 y lora_alpha=32, manteniendo congelados los modulos MLP (`finetune_mlp_modules=False`). El dataset de entrenamiento, cyberforge_mythos_v3.jsonl, contiene 532 filas: 480 filas tecnicas/de sistemas segmentadas en Go y 52 filas originales con razonamiento habilitado, que cubren JSON en bruto, triaje de auditoria de codigo defensivo, rechazo epistemico honesto, YAML Sigma valido y guardas de herramientas de solo lectura. Con un sobremuestreo 2x de las filas con pensamiento se alcanzan 584 filas efectivas.

El entrenamiento se ejecuto en 85 pasos con lr=8e-5, programacion coseno, warmup de 10 pasos y batch efectivo de 4, con una perdida final de 0,8019 y un pico de VRAM de 12.973 MiB sobre una RX 9060 XT de 16 GB (ROCm 7.2, Unsloth 2026.12.8). Las cabeceras de pensamiento vacias se enmascaran a -100 en las filas sin razonamiento para preservar el comportamiento nativo del modelo base (16/16 tareas mantienen el pensamiento activo). Antes de la conversion a GGUF F16 y la cuantizacion se realizo una fusion completa en BF16 escalada a 0,75, con una ortogonalizacion manual reproductible que preserva la norma y protege los tokens especiales y de pensamiento.

## Capacidades

- Generacion de texto con canal de razonamiento nativo (etiquetas think) preservado mediante enmascarado de cabeceras.
- Programacion y codigo de sistemas, con enfasis en Go, JSON y YAML (incluido YAML Sigma para deteccion).
- Auditoria de seguridad defensiva: triaje de codigo, revision de configuraciones y analisis de artefactos.
- Rechazo epistemico honesto: el modelo esta entrenado para declinar responder cuando no tiene base suficiente.
- Guardas de herramientas de solo lectura (read-only tool guards) para flujos agenticos.
- Soporte de decodificacion especulativa mediante MTP (multi-token prediction) con un draft de 444M parametros.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Auditoria de codigo defensiva en pipelines de CI: el modelo puede revisar diffs y ficheros de configuracion en busca de patrones inseguros, apoyandose en su entrenamiento especifico en triaje de auditoria y en la preservacion del razonamiento para justificar cada hallazgo.
- Generacion de reglas Sigma para SIEM: entrenado explicitamente con YAML Sigma valido, puede producir reglas de deteccion listas para desplegar en plataformas como Splunk o Elastic, reduciendo el trabajo manual de redaccion.
- Asistente de programacion en Go para servicios de backend: su dataset de 480 filas tecnicas segmentadas en Go lo hace adecuado para completar y revisar codigo de sistemas, con contexto de 16K tokens para ficheros completos.
- Analisis de incidentes con flujos agenticos: las guardas de solo lectura permiten integrarlo en agentes que consultan logs o repositorios sin riesgo de escritura, con razonamiento multi-paso activado por defecto.
- Despliegue local en estaciones de trabajo de seguridad: con cuantizacion Q5_K_M ocupa unos 8 GiB de pesos y cabe en GPU consumer de 16 GB, lo que permite auditoria de codigo sensible sin enviar datos a la nube.
- Evaluacion de robustez y refusal: su comportamiento de rechazo epistemico lo hace util como componente en sistemas que deben abstenerse ante consultas fuera de dominio, por ejemplo en triaje automatizado de tickets tecnicos.
- Aceleracion de inferencia con MTP: el par con draft MTP Q8_0 permite decodificacion especulativa con tasas de aceptacion del 63-69 %, util para servir el modelo en entornos con latencia ajustada.

## Benchmarks y rendimiento

Resultados verificados por el autor sobre AMD RX 9060 XT 16 GB, Vulkan b12973, contexto de 16K, KV cache q8_0, draft MTP de 444M y `--reasoning-budget 768`:

| Variante | Total | Code | Cyber | Ground | Real Canaries | Avg tok/s | MTP Accept | Peak VRAM |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base 12B Q4_K_M | 11/16 | 4/7 | 4/6 | 3/3 | n/a | 70,5 | 52,1 % | 8726 MiB |
| Base + LoRA @ 0,75 | 13/16 | 6/7 | 4/6 | 3/3 | 2/2 | 74,7 | 69,1 % | 8793 MiB |
| Base + LoRA (alpha=24,0) | 12/16 | 5/7 | 5/6 | 2/3 | 2/2 | 76,6 | 63,5 % | 8776 MiB |
| Baked Q4_K_M (sin --lora) | 9/16 | 4/7 | 4/6 | 1/3 | 2/2 | 77,5 | 66,5 % | 8727 MiB |
| Baked Q5_K_M (recomendada) | 14/16 | 6/7 | 5/6 | 3/3 | 2/2 | 75,6 | 65,2 % | 9838 MiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores corresponden a una evaluacion interna del autor con 16 tareas propias.

## Requisitos de hardware

- VRAM estimada: 8,7-9,8 GiB en inferencia con contexto de 16K y KV cache q8_0, segun la cuantizacion (Q4_K_M ~8,7 GiB, Q5_K_M ~9,8 GiB).
- GPU recomendadas: AMD RX 9060 XT 16 GB (configuracion verificada por el autor); cualquier GPU con 12 GB o mas de VRAM es suficiente en teoria, aunque no hay datos verificados en otras tarjetas.
- Cabe en GPU consumer: si, en tarjetas de 12-16 GB (por ejemplo RTX 4070 Ti, RTX 4080, RTX 4090 o RX 7800 XT/9060 XT) con la cuantizacion Q5_K_M y contexto de 16K.
- Opciones de despliegue: llama.cpp / llama-server (comando de lanzamiento documentado), con soporte de decodificacion especulativa MTP mediante `--spec-type draft-mtp` y draft `gemma_4_appaloosa_mtp_Q8_0.gguf`.
- Throughput estimado: 75,6 tok/s de media con Q5_K_M y MTP activo en RX 9060 XT 16 GB; tasa de aceptacion MTP del 65,2 %.
- Entrenamiento: pico de 12.973 MiB de VRAM con QLoRA en RX 9060 XT 16 GB (ROCm 7.2, Unsloth 2026.12.8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-12B-Mythos-Epik (este) | 12B + LoRA 21,3M | 16K | Auditoria defensiva y codigo, razonamiento preservado | Apache 2.0 | GGUF + LoRA F16 |
| google/gemma-4-12B-it (base) | 12B | no disponible | Generico instruct | Apache 2.0 (segun este repo) | Pesos originales |
| Hxwvr/Gemma4-E4B-Coder-Epik-GGUF | ~4B (E4B) | no disponible | Executor ligero de codigo, 8 GB | no disponible | GGUF |
| yuxinlu1/gemma-4-12B-agentic-fable5-composer2.5-v2-3.5x-tau2 | 12B | no disponible | Agentico (base de la cadena de fine-tunes) | no disponible | Pesos originales |

La comparativa con modelos de la misma categoria (fine-tunes de seguridad de 12B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el dataset es pequeno (532 filas) y muy sesgado a Go, JSON, YAML Sigma y seguridad defensiva, por lo que el rendimiento fuera de esos dominios puede degradarse.
- Riesgo de alucinacion: presente como en cualquier LLM de 12B; el entrenamiento incluye rechazo epistemico, pero no hay evaluacion independiente de su tasa de alucinacion.
- Limitaciones de contexto o idioma: contexto verificado de 16K tokens; no hay datos sobre idiomas soportados, y el dataset de entrenamiento parece estar en ingles.
- Restricciones de licencia: Apache 2.0 en este repositorio, pero el modelo base google/gemma-4-12B-it puede tener condiciones propias que conviene verificar antes de uso comercial.
- Caveat critico de produccion: no pasar `--reasoning off` en Gemma 4 12B, ya que provoca corrupcion del token `<unused49>`; usar `--reasoning-budget` con `max_tokens >= 2048`.
- La variante fusionada Q4_K_M obtuvo solo 9/16 en la evaluacion del autor y fue retirada intencionadamente; se recomienda Q5_K_M o el LoRA F16 independiente.
- El recuento de parametros de la ficha de Hugging Face no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- El modelo tiene 359 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Hxwvr/Gemma4-12B-Mythos-Epik-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Base de la cadena de fine-tunes: https://huggingface.co/yuxinlu1/gemma-4-12B-agentic-fable5-composer2.5-v2-3.5x-tau2
- Hermano executor 8 GB: https://huggingface.co/Hxwvr/Gemma4-E4B-Coder-Epik-GGUF
- Portfolio y notas del autor: https://lynx0s.com
