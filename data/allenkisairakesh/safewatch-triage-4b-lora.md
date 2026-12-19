# allenkisairakesh/safewatch-triage-4b-lora

## Resumen

SafeWatch Triage-4B es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por allenkisairakesh en el marco del Adaptive Intelligence Challenge. Su proposito es convertir narrativas no estructuradas de incidentes de seguridad laboral, industrial y de instalaciones en registros JSON de triaje con un esquema restringido, pensados para revision humana por parte de equipos SOC (Security Operations Center) y EHS (Environment, Health and Safety).

El modelo adopta un enfoque "abstention-first": cuando la evidencia es insuficiente, prioriza marcar `human_review_required: true` y enumerar la evidencia faltante antes que emitir una clasificacion cerrada. El adaptador pesa aproximadamente 82,69 MB y se distribuye como archivo LoRA en formato safetensors, con licencia MIT y soporte exclusivamente en ingles.

Su relevancia actual radica en que demuestra un flujo completo de especializacion de un modelo de 4B parametros mediante LoRA y datos sinteticos aumentados por dominio, con evaluacion reproducible sobre un split congelado y comparativas frente a baselines clasicos (TF-IDF) y frente a un modelo base sin ajustar (gemma-4-31b-it).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen/Qwen3.5-4B) con adaptador LoRA (r=16, alpha=32, dropout=0.1) |
| Parametros totales | 4B en el modelo base; tamano del adaptador LoRA no disponible (archivo de 82,69 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador LoRA); archivo exportado `adaption_qwen3_5_4b_dataset_9e90377a.tgz` (tar comprimido con zstd) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un transformer decoder-only de 4.000 millones de parametros. El ajuste se realizo mediante Supervised Fine-Tuning con LoRA de rango 16 (`alpha=32`, `dropout=0.1`), 4 epocas, tasa de aprendizaje 0.00015, tamano de lote 8 y planificador de LR coseno. La tarea de entrenamiento es de instruccion con salida estructurada en JSON restringido.

El conjunto de datos combina `train.jsonl` (77 filas sinteticas agrupadas por escenario, con calidad A segun Adaption Dataset Quality y una mejora de calidad de completado del +6,2%, de 9,09 a 9,65) con 1.000 filas aumentadas por dominio de Adaption, totalizando 1.077 filas efectivas de entrenamiento. Los splits (`train.jsonl`, `val.jsonl`, `test_frozen.jsonl`) estan agrupados por `scenario_group` para evitar fuga de datos por casi-duplicados. La ejecucion de AutoScientist (ID `9e90377a-5f97-4e8b-a5c6-12d8f5115daa`) finalizo con exito en 2 de 2 iteraciones y un `best_win_rate` de 0,3689. No se reporta uso de RLHF, DPO ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles orientada a triaje de incidentes de seguridad.
- Salida estructurada en JSON con esquema restringido: campos `category`, `severity`, `urgency`, `evidence_needed` y `human_review_required`.
- Razonamiento de abstencion: identifica evidencia faltante y activa revision humana cuando la informacion es insuficiente.
- Clasificacion en tres ejes: categoria del incidente, severidad y urgencia.
- Extraccion de evidencia necesaria (por ejemplo, estado de autorizacion, registros de control de acceso, hora de entrada).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Triaje de partes de incidentes en SOC: el modelo recibe narrativas libres de incidentes de seguridad fisica o cibernetica y devuelve un registro JSON con categoria, severidad y urgencia, facilitando la clasificacion inicial antes de la revision humana.
- Revision EHS en plantas industriales: convierte descripciones de accidentes o casi-accidentes en registros estructurados con evidencia faltante, agilizando la investigacion por parte de los responsables de seguridad.
- Deteccion de informacion insuficiente en informes: gracias al enfoque de abstencion, el modelo marca `human_review_required: true` y lista la evidencia necesaria cuando el texto no permite una clasificacion fiable, reduciendo clasificaciones erroneas.
- Preprocesamiento para sistemas de ticketing: integrado como paso previo a un sistema de gestion de incidencias, genera campos estructurados que alimentan colas de trabajo y priorizacion automatica.
- Auditoria y trazabilidad de incidentes: la salida JSON con esquema fijo facilita el almacenamiento, la busqueda y el analisis posterior de incidentes en bases de datos o sistemas de BI.
- Filtrado de alertas en tiempo real: al devolver urgencia y severidad normalizadas, permite enrutar incidentes a distintos niveles de respuesta sin intervencion manual inicial.
- Generacion de checklists de verificacion: el campo `evidence_needed` produce listas de comprobacion para que el operador humano solicite la documentacion o los registros pertinentes.

## Benchmarks y rendimiento

Resultados publicados sobre el split de test congelado sintetico (n=38):

| Modelo | Category Macro-F1 | Severity Macro-F1 | Urgency Macro-F1 | Abstention F1 | Schema Validity | Latencia media |
|---|---|---|---|---|---|---|
| `local_tfidf` (baseline) | 0,2851 | 0,2626 | 0,2327 | 0,0000 | 1,0000 | No disponible |
| `gemma-4-31b-it` (base sin ajustar) | No disponible | No disponible | No disponible | No disponible | 0,0000 | 3283,84 ms |
| `Qwen/Qwen3.5-4B` + LoRA (este modelo) | Pendiente de evaluacion | Pendiente de evaluacion | Pendiente de evaluacion | Pendiente de evaluacion | Pendiente de evaluacion | No disponible |

La model card indica que los resultados post-SFT del adaptador LoRA deben obtenerse ejecutando `evaluate.py` contra un endpoint local o de Hugging Face con PEFT cargado con el adaptador descargado; no se han publicado cifras finales del adaptador en la informacion disponible. El baseline `gemma-4-31b-it` sin ajustar obtuvo una validez de esquema de 0,0000 porque genera claves fuera del esquema y bloques de codigo Markdown.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo base de 4B en precision completa se requieren aproximadamente 8-10 GB, y en cuantizacion de 4 bits alrededor de 3-4 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no especificadas en la informacion disponible; por tamano del modelo base, cabria en GPUs consumer como RTX 3090, RTX 4090 o RTX 4080 en cuantizacion, y en GPUs de datacenter como A100 o H100 sin cuantizar.
- Cabe en GPU consumer: previsiblemente si en cuantizacion de 4 u 8 bits, aunque no se confirma en la documentacion.
- Opciones de despliegue: el adaptador LoRA requiere cargarse con PEFT sobre el modelo base; la model card menciona un endpoint local o de Hugging Face cargado con el adaptador descargado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible para este adaptador; la unica latencia reportada es la del baseline `gemma-4-31b-it` (3283,84 ms de media).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SafeWatch Triage-4B (este modelo) | 4B base + LoRA | No disponible | Triaje de incidentes con salida JSON restringida y abstencion | MIT | Hugging Face (0 descargas, 0 likes) |
| `local_tfidf` (baseline) | No aplica (modelo clasico) | No aplica | Clasificacion TF-IDF | No disponible | Baseline interno del proyecto |
| `gemma-4-31b-it` (base sin ajustar) | 31B | No disponible | Modelo generalista sin ajuste para la tarea | No disponible | No disponible en la informacion |

No se dispone de comparativas con otros adaptadores LoRA de triaje de incidentes ni con modelos de seguridad de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento y evaluacion exclusivamente con datos sinteticos: los splits `train.jsonl`, `val.jsonl` y `test_frozen.jsonl` son sinteticos, por lo que el rendimiento en datos reales de produccion no esta validado.
- Sesgos conocidos: no disponibles de forma explicita; al ser datos sinteticos, pueden no reflejar la distribucion real de incidentes.
- Riesgo de alucinacion: no cuantificado; el enfoque de abstencion mitiga parcialmente la clasificacion erronea, pero no elimina el riesgo de categorias o evidencias inventadas.
- Limitaciones de idioma: solo soporta ingles; no se garantiza el comportamiento en castellano u otros idiomas.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion; no obstante, la model card prohibe explicitamente el uso para despacho autonomo, sustitucion de servicios de emergencia, determinaciones legales o de cumplimiento, e inferencia de intencion criminal, identidad o rasgos protegidos.
- Caveat para produccion: el adaptador debe cargarse con PEFT sobre Qwen/Qwen3.5-4B; no se han publicado resultados finales de F1 del adaptador en el split congelado, por lo que la evaluacion queda pendiente de ejecucion por el usuario.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026, lo que indica un modelo muy reciente y sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/allenkisairakesh/safewatch-triage-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
