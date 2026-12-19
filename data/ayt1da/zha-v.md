# Ayt1da/ZHA-V

## Resumen

ZHA-V es un conjunto de artefactos de investigacion publicado por Ayt1da (Aditya Narayana) que acompaña al proyecto del mismo nombre, alojado en GitHub. No se trata de un modelo completo con pesos, sino de routers entrenados (del orden de decenas de miles de parametros) y registros de entrenamiento y evaluacion para un esquema de atencion dispersa jerarquica aplicado sobre el modelo base congelado Qwen/Qwen3.6-35B-A3B-FP8.

El objetivo del proyecto es reducir el coste computacional en contextos largos mediante atencion dispersa aprendida: los routers seleccionan que consultas de referencia y que cabezas de atencion participan en cada nivel jerarquico, con calibracion top-p por cabeza. El repositorio incluye curvas de perplejidad, barridos de latencia, evaluaciones RULER-13 a 16K y 128K, y comparativas de control frente a la variante "plain-ZHA".

Es relevante para investigadores interesados en eficiencia de atencion en modelos MoE grandes y en la reproducibilidad de experimentos de atencion dispersa, ya que publica los logs por prompt, las semillas SHA-256 y los checkpoints de router necesarios para replicar los resultados del articulo. El repo ocupa 25,8 MB y contiene 157 archivos listados en MANIFEST.json.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Atencion dispersa jerarquica (ZHA-V) sobre modelo base Qwen/Qwen3.6-35B-A3B-FP8; transformers MoE |
| Parametros totales | 35B (modelo base); routers de decenas de miles de parametros |
| Parametros activos | 3B (modelo base, sufijo A3B) |
| Longitud de contexto | Evaluado hasta 128K en los logs del repo; contexto maximo del base no disponible |
| Tipos de cuantizacion | FP8 en el modelo base; cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Routers en `router.pt`, calibracion en `head_p.pt`; pesos del modelo base no incluidos en este repo |

## Arquitectura y entrenamiento

El componente central es un mecanismo de atencion dispersa jerarquica (ZHA-V) que se superpone a un modelo base congelado Qwen/Qwen3.6-35B-A3B-FP8. Los routers aprendidos generan consultas de referencia y aplican calibracion top-p por cabeza (solo en la configuracion C4), de modo que cada cabeza de atencion selecciona un subconjunto de tokens o niveles jerarquicos en lugar de atender de forma densa. Las configuraciones registradas son `ckpt_35b_c4l6r16` y `ckpt_35b_c8l3r4`, que corresponden a distintos numeros de niveles y rangos de seleccion.

El entrenamiento se documenta con logs de validacion por nivel (KL por nivel), curvas de perplejidad (`runs/ppl*`), barridos de latencia (`runs/latency*`) y ejecuciones de control "Gate 0" sobre un modelo de 4B. Existe ademas un router C8 de 250M tokens (`ckpt_35b_c8l3r4_250m`) con evaluacion RULER-13 a 16K (n=325) y comparativas a 128K entre ZHA plano y ZHA-V. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.6-35B-A3B-FP8.
- Atencion dispersa jerarquica para contextos largos (hasta 128K en los experimentos publicados).
- Seleccion aprendida de consultas de referencia mediante routers entrenados.
- Calibracion top-p por cabeza de atencion (configuracion C4).
- Evaluacion reproducible con registros por prompt (prediccion, respuesta esperada, puntuacion, SHA-256 del prompt).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada (depende del modelo base).

## Casos de uso

- Investigacion en eficiencia de atencion: usar los routers publicados para reproducir los experimentos de ZHA-V sobre el modelo base congelado y comparar perplejidad y latencia frente a atencion densa.
- Evaluacion de contexto largo: emplear los logs RULER-13 a 16K y 128K para analizar el impacto de la dispersion jerarquica en tareas de recuperacion dentro de contexto.
- Analisis de latencia y throughput: los barridos en `runs/latency*` permiten caracterizar el coste de inferencia de ZHA-V frente a variantes de control.
- Calibracion de cabezas de atencion: reutilizar `head_p.pt` para estudiar estrategias de top-p por cabeza en modelos MoE de 35B.
- Reproducibilidad de articulos: el MANIFEST.json con 157 archivos y sus SHA-256 facilita auditar resultados y comparar con nuevas variantes de router.
- Desarrollo de routers ligeros: partir de los checkpoints de router (decenas de miles de parametros) para entrenar variantes con distintos presupuestos de seleccion (C4, C8) sobre el mismo base congelado.
- Control de calidad de evaluaciones: los registros por prompt con SHA-256 permiten construir intervalos de confianza emparejados y detectar duplicados o fugas en los conjuntos de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye curvas de perplejidad, evaluaciones RULER-13 a 16K (n=325) y comparativas a 128K, pero los valores numericos no aparecen en la model card ni en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Qwen3.6-35B-A3B-FP8; con 35B totales y 3B activos en FP8, se estima del orden de 35-40 GB para pesos en FP8, mas overhead de contexto KV. No disponible un valor oficial en la informacion proporcionada.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para el modelo base completo en FP8; GPUs consumer de 24 GB no son suficientes para el base en FP8 sin cuantizacion adicional.
- Cabe en consumer GPU: no para el modelo base completo; los routers (decenas de miles de parametros) si caben en cualquier GPU.
- Opciones de despliegue: el codigo `zhav` del repositorio de GitHub sobre el modelo base congelado; vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible.
- Latencia y throughput: se publican barridos en `runs/latency*`, pero los valores concretos no estan disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZHA-V (sobre Qwen3.6-35B-A3B-FP8) | 35B totales / 3B activos + routers | Hasta 128K evaluado | Atencion dispersa jerarquica aprendida | MIT | Routers y logs en HF; codigo en GitHub |
| Qwen3.6-35B-A3B-FP8 | 35B totales / 3B activos | No disponible | MoE transformer denso en FP8 | No disponible | Modelo base en HF |
| ZHA plano (control) | 35B totales / 3B activos | 128K en control | Atencion dispersa sin jerarquia | MIT (artefactos) | Logs en el mismo repo |

No se dispone de datos de rendimiento comparativo numerico en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo base, solo routers y logs; su uso requiere descargar Qwen/Qwen3.6-35B-A3B-FP8 por separado.
- Los routers solo funcionan con el codigo `zhav` del repositorio de GitHub sobre el modelo base congelado; no son plug-and-play en frameworks estandar.
- No hay informacion sobre sesgos, alucinacion ni cobertura idiomatica especifica de ZHA-V; estos dependen del modelo base.
- La licencia MIT cubre los artefactos del repositorio, pero el uso del modelo base esta sujeto a la licencia de Qwen, no disponible en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion externa ni de uso en produccion.
- Los resultados de evaluacion publicados (RULER-13, perplejidad, latencia) no incluyen valores numericos en la model card; es necesario consultar los logs del repo para interpretarlos.
- El contexto maximo real del modelo base no esta confirmado en la informacion disponible; 128K es el maximo evaluado en los experimentos, no necesariamente el limite del base.

## Enlaces

- Hugging Face: https://huggingface.co/Ayt1da/ZHA-V
- Repositorio GitHub: https://github.com/Ad1tyaNarayana/ZHA-V
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B-FP8
