# Naveen-1234/AXIOUM-M3

## Resumen

AXIOUM M3 es un checkpoint de investigacion experimental publicado por T. Naveen Raghavan (investigador independiente) que investiga mejoras especificas en tareas de estado estructurado mediante un adaptador LoRA estabilizado por rango (rsLoRA) sobre un modelo congelado cuantizado a 4 bits. Se distribuye como adaptador PEFT (no fusionado) sobre Qwen/Qwen3-1.7B de Alibaba Cloud, con el backbone serializado en NF4 con doble cuantizacion y aritmetica FP16. El checkpoint seleccionado corresponde a la etapa D de entrenamiento por refuerzo (RL).

La relevancia del modelo es metodologica mas que de rendimiento general: el autor documenta un incremento en precision conjunta en una tarea de estado estructurado (de 3/213 con la base NF4 a 137/213 con M3), pero advierte explicitamente que las plantillas se comparten con el entrenamiento y que no constituye un benchmark independiente. En tareas externas (conjunto de seis tareas normalizado) M3 obtiene 591/1.200, identico a la base FP16 y por encima de la base NF4 (562/1.200), sin que ello demuestre equivalencia item a item. El propio autor lo desaconseja para entornos de produccion o de alto riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-1.7B) con adaptador rsLoRA sobre backbone congelado cuantizado en NF4 |
| Parametros totales | Base Qwen3-1.7B (~1.700 millones) + adaptador de 34.865.152 parametros (derivado de configuracion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-1.7B, no especificada) |
| Tipos de cuantizacion | NF4 con doble cuantizacion (bitsandbytes), aritmetica FP16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT y base NF4 almacenados por separado) |

Configuracion del adaptador: rsLoRA con rango 32, alpha 64 y dropout 0.05. Revision upstream fijada: `70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`. Revision de pesos publica fijada: `f293969192b2142cc97a9b3e71b7419f6f91c083`; snapshot original de subida: `0068245b56dafb0462dc76fc5d7ff568aba3a852`.

| Artefacto | SHA-256 |
|---|---|
| base_nf4/model.safetensors | `b96301ae1d6c52683de967a23db1cae2e375cb845cc58266867facd89394ac33` |
| selected_adapter/adapter_model.safetensors | `2a5cb6d53605d10ce89debacc81735cc394cddeb750a5f35475d2e9b664e21ce` |

## Arquitectura y entrenamiento

El modelo es un adaptador rsLoRA de rango 32 y alpha 64 entrenado sobre Qwen3-1.7B congelado y serializado en NF4 con doble cuantizacion y computo FP16 mediante bitsandbytes. No es un modelo fusionado: el backbone cuantizado y el adaptador se almacenan por separado y deben cargarse conjuntamente. El checkpoint publicado corresponde a la etapa D (RL), no a un checkpoint intermedio supervisado.

El autor no documenta el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO. El paper asociado, "Targeted Gains, Limited Transfer: A 2% Adapter on a Frozen 4-bit Language Model" (DOI 10.5281/zenodo.25606092), describe el estudio; la model card indica que el repositorio de investigacion no debe tomarse como evidencia de reproduccion independiente de benchmarks ni de entrenamiento. La seleccion del checkpoint se realizo usando resultados de desarrollo, y no se condujo adaptador de control, ablacion ni evaluacion emparejada del modelo base en las tareas externas.

## Capacidades

- Generacion de texto y razonamiento (etiquetado como `reasoning` en los tags del repositorio).
- Especializacion experimental en tareas de estado estructurado: precision conjunta de 137/213 con plantillas compartidas con el entrenamiento.
- Tareas espaciales: precision conjunta de 26/29 dentro de las longitudes de movimiento de entrenamiento y 13/38 por encima de ellas (comparacion descriptiva).
- Herencia de las capacidades de Qwen3-1.7B (generacion, codigo, matematicas basicas): no evaluadas de forma independiente para este adaptador.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Capacidad especial: el tag `reasoning` sugiere modo de razonamiento, pero la model card no detalla si se usan etiquetas think ni como activarlo.

## Casos de uso

- Investigacion reproducible de adaptadores rsLoRA sobre modelos cuantizados: el repositorio incluye manifiesto de checkpoint, hashes SHA-256 y script de verificacion estadistica solo-CPU (`verify_public.py`) para comprobar la integridad de los artefactos.
- Estudio de la transferencia limitada de adaptadores de baja capacidad: el paper compara ganancias especificas en tareas de estado estructurado frente a transferencia nula o ambigua en seis tareas normalizadas, util para disenar experimentos sobre cuantizacion y adaptacion.
- Evaluacion de pipelines de cuantizacion NF4 con doble cuantizacion: proporciona un caso real de serializacion NF4 + FP16 con hashes verificables, util para validar flujos de bitsandbytes.
- Prototipado academico de tareas de estado estructurado y planificacion espacial de juguete: el adaptador muestra mejora en tareas con plantillas conocidas, adecuado para docencia o demostraciones de laboratorio, no para uso real.
- Analisis de metodologia de evaluacion: la model card documenta explicitamente confusores (plantillas compartidas, truncamiento en GSM8K, ausencia de controles), lo que lo convierte en material de estudio sobre buenas y malas practicas de evaluacion.
- Reproduccion de experimentos de RL sobre adaptadores LoRA: util para quienes investiguen la etapa D de RL con adaptadores de rango bajo sobre modelos congelados de 1.700 millones de parametros.

## Benchmarks y rendimiento

Resultados archivados de una sola ejecucion, no replicados de forma independiente ni validados en leaderboards:

| Evaluacion | Base NF4 | Base FP16 | AXIOUM M3 | Nota |
|---|---|---|---|---|
| Tarea de estado estructurado (precision conjunta) | 3/213 | No disponible | 137/213 | Plantillas compartidas con entrenamiento; no es benchmark independiente |
| Tarea espacial (precision conjunta) | No disponible | No disponible | 26/29 (dentro de longitudes de entrenamiento); 13/38 (fuera) | Comparacion descriptiva |
| Conjunto de seis tareas (precision normalizada) | 562/1.200 | 591/1.200 | 591/1.200 | Totales iguales no implican equivalencia item a item |
| GSM8K | No disponible | No disponible | No disponible | Comparacion confundida por truncamiento; no se establece ganancia ni regresion |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible. Tampoco se realizo adaptador de control, ablacion ni evaluacion emparejada del modelo base en las tareas externas; el grounding documental no es un resultado de evaluacion establecido.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,5 GB. El backbone Qwen3-1.7B en NF4 con doble cuantizacion ocupa aproximadamente 1 GB de pesos, mas el adaptador de 34,9 millones de parametros (unos 70 MB en FP16). Con overhead de activaciones y cache KV, la inferencia cabe en tarjetas consumer de 8 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en NF4; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor margen y throughput. Al ser un adaptador sobre base congelada en NF4, el cuello de botella es la carga del backbone, no el adaptador.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores con cuantizacion NF4 y computo FP16.
- Opciones de despliegue: la model card solo referencia scripts propios de carga e inferencia (`load_model.py`, `inference.py`) con PEFT + bitsandbytes. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador PEFT no fusionado sobre NF4, la integracion con esos motores requeriria fusionar o reempaquetar los pesos, algo no documentado.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AXIOUM M3 | 1,7B base + 34,9M adaptador | No disponible | 137/213 en tarea de estado estructurado (plantillas compartidas); 591/1.200 en seis tareas | Apache 2.0 | Hugging Face (0 descargas, 1 like en la fecha de consulta) |
| Qwen/Qwen3-1.7B (base FP16) | 1,7B | No disponible en esta ficha | 591/1.200 en el conjunto de seis tareas segun evaluacion del propio autor | Apache 2.0 | Hugging Face, ampliamente distribuido |
| Qwen/Qwen3-1.7B serializado en NF4 | 1,7B | No disponible en esta ficha | 3/213 en tarea de estado estructurado; 562/1.200 en seis tareas | Apache 2.0 | Derivado incluido en este repositorio |

No se dispone de comparativas con otros adaptadores rsLoRA de la misma categoria en la informacion proporcionada. Las cifras de base NF4 y base FP16 provienen de la evaluacion del propio autor, no de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al heredar el backbone de Qwen3-1.7B, arrastra los sesgos de su corpus de entrenamiento, no auditados aqui.
- Riesgo de alucinacion: alto en uso general, segun la propia model card, que lo desaconseja para aplicaciones de alto riesgo o produccion y recomienda validar las salidas de forma independiente.
- Limitaciones de contexto e idioma: no se especifican ventana de contexto ni idiomas soportados; no hay evaluacion multilingue.
- Restricciones de licencia: Apache 2.0 para el adaptador en la medida de los derechos del autor y para el base Qwen3-1.7B (copyright 2024 Alibaba Cloud). El autor aclara que la licencia del adaptador no otorga derechos sobre material de entrenamiento de terceros ni sustituye los terminos del upstream. El checkpoint cuantizado no es una distribucion original de Alibaba Cloud.
- Caveat de evaluacion: las ganancias reportadas (3/213 a 137/213) usan plantillas compartidas con el entrenamiento, por lo que no constituyen un benchmark independiente. En el conjunto de seis tareas externas, M3 iguala a la base FP16 (591/1.200) sin mostrar transferencia clara. GSM8K esta confundido por truncamiento.
- Ausencia de controles: no hay adaptador de control, ablacion ni evaluacion emparejada del base en tareas externas; la seleccion de checkpoint uso resultados de desarrollo. No se establece reproduccion completa del entrenamiento ni de los benchmarks.
- Estado del proyecto: 0 descargas y 1 like en la fecha de consulta; es un artefacto de investigacion reciente (creado el 2026-12-24), sin soporte de comunidad ni mantenimiento garantizado.
- Requisito de carga: debe usarse el base NF4 serializado junto con el adaptador seleccionado; cargarlo sobre otra revision del base puede invalidar los resultados y los hashes documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Naveen-1234/AXIOUM-M3
- Paper (Zenodo, DOI): https://doi.org/10.5281/zenodo.25606092
- Registro Zenodo: https://zenodo.org/records/25606092 (Concept DOI: 10.5281/zenodo.25606091)
- Repositorio de investigacion (GitHub): https://github.com/naveen1234558383838/axioum_m3
- Release v1.0.0: https://github.com/naveen1234558383838/axioum_m3/releases/tag/v1.0.0
- Manifiesto de checkpoint: https://github.com/naveen1234558383838/axioum_m3/blob/main/configs/model_manifest.json
- Verificacion estadistica solo-CPU: https://github.com/naveen1234558383838/axioum_m3/blob/main/scripts/verify_public.py
- Script de carga: https://github.com/naveen1234558383838/axioum_m3/blob/main/scripts/load_model.py
- Ejemplo de inferencia: https://github.com/naveen1234558383838/axioum_m3/blob/main/scripts/inference.py
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia upstream: https://huggingface.co/Qwen/Qwen3-1.7B/blob/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e/LICENSE
