# Alliiance/noisy-rlvr-models

## Resumen

Noisy RLVR models es una coleccion de modelos derivados de Qwen/Qwen3-4B, publicada por el usuario Alliiance en Hugging Face. El proyecto estudia el aprendizaje por refuerzo con recompensas verificables (RLVR, reinforcement learning with verifiable rewards) en escenarios donde parte de las etiquetas de referencia son incorrectas. En lugar de un unico modelo, el repositorio agrupa varias carpetas, cada una con un modelo completo listo para cargar (safetensors, config y tokenizer), entrenado sobre dos dominios distintos: puzles logicos de SynLogic y generacion de SQL sobre el conjunto BIRD.

La relevancia del proyecto es metodologica: compara modelos entrenados con etiquetas limpias, con etiquetas ruidosas y mediante destilacion on-policy (OPD), midiendo el impacto del ruido en las etiquetas sobre el rendimiento final. Todos los modelos parten de Qwen3-4B, un transformer denso de aproximadamente 4.000 millones de parametros, y se evaluan con la plantilla de chat de Qwen3 con el modo de razonamiento desactivado (thinking off).

El repositorio ocupa 104,6 GB en total, ya que contiene multiples checkpoints completos. No se ha elegido licencia para los modelos y no se declaran idiomas soportados mas alla de los del modelo base. La informacion publicada se centra en resultados de validacion y test, no en detalles de composicion del dataset de entrenamiento mas alla de los recuentos de preguntas y el porcentaje de etiquetas erroneas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-4B) |
| Parametros totales | aproximadamente 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; los pesos publicados estan en bf16 o fp32 segun la carpeta |
| Idiomas soportados | no disponible (los del modelo base Qwen3-4B) |
| Licencia | no disponible; el autor indica que no se ha elegido licencia |
| Formato de pesos | safetensors (con config y tokenizer por carpeta) |

## Arquitectura y entrenamiento

Cada carpeta es un ajuste de Qwen/Qwen3-4B (revision 1cfa9a7208912126459214e8b04321603b3df60c) mediante RLVR con GRPO y, en algunos casos, destilacion on-policy. El entrenamiento usa la plantilla de chat con thinking desactivado. El eje del proyecto es el ruido en las etiquetas: se comparan modelos entrenados con etiquetas corregidas frente a modelos entrenados con las etiquetas originales (potencialmente erroneas) y frente a estudiantes destilados de un profesor limpio.

En SynLogic-Fixed se usan puzles logicos con respuesta de referencia fija: 14 tareas, 7.146 preguntas de entrenamiento y 375 de validacion. El profesor (teacher-200) se entrena con D_Clean, 358 preguntas con un 10 por ciento de etiquetas erroneas, y alcanza 0,472 de validacion mean@8. El estudiante ruidoso (student-220) se entrena con D_Noisy, las 7.146 preguntas con un 50 por ciento de etiquetas erroneas, y obtiene 0,384. El modelo full-clean-500, entrenado con las 7.146 preguntas y etiquetas limpias, llega a 0,691 en el paso 480. El Qwen3-4B sin entrenar parte de 0,102. La evaluacion usa 8 muestras a temperatura 0,6 y 4.096 tokens de respuesta.

En BIRD text-to-SQL la recompensa es execution match (BIRD set match). La validacion es el conjunto ReViSQL de 374 preguntas y el test es el BIRD mini-dev corregido de 497 preguntas. Teacher-Clean (1.974 preguntas con etiquetas corregidas, paso 230) obtiene 0,766 en validacion y 0,759 en test. Noisy-Original (8.580 preguntas con etiquetas originales de BIRD, paso 190) obtiene 0,717 y 0,668. OPD-NoClip, destilado on-policy desde Noisy-Original 190 usando Teacher-Clean 230 como profesor, alcanza 0,785 de validacion (mean@4) y 0,767 en test. Dev1 Teacher-Clean (split Dev1, 800 preguntas corregidas, paso 190) obtiene 0,735 en validacion. Todos los modelos BIRD estan en fp32.

## Capacidades

- Generacion de texto y razonamiento en el dominio de puzles logicos (SynLogic, 14 tareas).
- Generacion de SQL a partir de lenguaje natural sobre esquemas de bases de datos (BIRD), con recompensa de coincidencia de ejecucion.
- Razonamiento multi-paso orientado a la resolucion de problemas con respuesta verificable.
- Uso de la plantilla de chat de Qwen3 con thinking desactivado; no se documenta el modo de razonamiento extendido en estos checkpoints.
- Capacidades generales heredadas de Qwen3-4B (no evaluadas especificamente en la model card).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues: no documentadas para estos checkpoints.

## Casos de uso

- Generacion de consultas SQL en produccion: los modelos de la carpeta bird traducen preguntas en lenguaje natural a SQL sobre esquemas BIRD, con resultados de test de hasta 0,767 en execution match, adecuados para asistentes de analitica sobre bases de datos relacionales.
- Investigacion sobre robustez frente a etiquetas ruidosas: el conjunto de carpetas permite reproducir experimentos de RLVR con distintos niveles de ruido (10 por ciento, 50 por ciento y etiquetas limpias) y comparar estrategias de destilacion on-policy.
- Destilacion on-policy como tecnica de limpieza: OPD-NoClip demuestra que un estudiante puede superar al modelo entrenado con etiquetas originales usando un profesor limpio, util para pipelines que ya disponen de un pequeno conjunto de datos corregidos.
- Evaluacion de puzles logicos: los modelos synlogic-fixed sirven como referencia para medir razonamiento logico con respuesta verificable y comparar contra el Qwen3-4B base (0,102 frente a 0,691 del modelo limpio).
- Benchmarking interno de metodos RLVR: las cifras de validacion y test publicadas permiten fijar lineas base para nuevos experimentos de GRPO con recompensas verificables.
- Educacion y demostraciones de text-to-SQL: los checkpoints de BIRD pueden desplegarse en entornos de practica para mostrar la traduccion de preguntas a consultas ejecutables.

## Benchmarks y rendimiento

SynLogic-Fixed (validacion mean@8, temperatura 0,6, 4.096 tokens de respuesta):

| Modelo | Datos de entrenamiento | Paso | Validacion |
|---|---|---:|---:|
| Qwen3-4B sin entrenar | no aplica | no aplica | 0,102 |
| synlogic-fixed/teacher-200 | D_Clean, 358 preguntas, 10 por ciento erroneas | 200 | 0,472 |
| synlogic-fixed/student-220 | D_Noisy, 7.146 preguntas, 50 por ciento erroneas | 220 | 0,384 |
| synlogic-fixed/full-clean-500 | 7.146 preguntas, etiquetas limpias | 500 | 0,691 (paso 480) |

BIRD text-to-SQL (validacion mean@8 y test mean@16, temperatura 0,6):

| Modelo | Datos de entrenamiento | Paso | Validacion | Test |
|---|---|---:|---:|---:|
| bird/teacher-clean-230 | 1.974 preguntas corregidas | 230 | 0,766 | 0,759 |
| bird/noisy-original-190 | 8.580 preguntas con etiquetas originales | 190 | 0,717 | 0,668 |
| bird/opd-noclip-70 | OPD desde Noisy-Original 190 con Teacher-Clean 230 | 70 | 0,785 (mean@4) | 0,767 |
| bird/dev1-teacher-clean-190 | Dev1, 800 preguntas corregidas | 190 | 0,735 | no ejecutado |

No se han publicado comparaciones con otros modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 8-9 GB para un modelo de 4.000 millones de parametros, mas el espacio para la cache KV segun la longitud de contexto.
- Los checkpoints en fp32 (todos los de BIRD y full-clean-500 y student-220 de SynLogic) requieren aproximadamente el doble de memoria, en torno a 16-17 GB, salvo que se conviertan a bf16.
- GPU recomendadas: A100 o H100 para servir varias instancias o contextos largos; RTX 4090 (24 GB) suficiente para un checkpoint en fp32 o varios en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bf16; con 24 GB se puede cargar directamente un checkpoint fp32.
- Opciones de despliegue: transformers (ejemplo incluido en la model card) y vLLM; no se documentan otras integraciones como llama.cpp, Ollama o TGI, y no se publican pesos GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Resultado publicado | Licencia |
|---|---|---|---|---|---|
| Noisy RLVR synlogic-fixed/full-clean-500 | aproximadamente 4.000 millones | no disponible | Puzles logicos | 0,691 validacion mean@8 | no disponible |
| Noisy RLVR bird/opd-noclip-70 | aproximadamente 4.000 millones | no disponible | Text-to-SQL | 0,767 test mean@16 | no disponible |
| Qwen/Qwen3-4B (base) | aproximadamente 4.000 millones | no disponible | General | 0,102 en SynLogic | Apache-2.0 |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No se ha elegido licencia para estos modelos; el uso comercial queda en una situacion juridica indeterminada aunque el modelo base Qwen3 sea Apache-2.0 y BIRD sea CC BY-SA 4.0.
- Los modelos estan especializados en dos dominios concretos (puzles logicos y text-to-SQL); su rendimiento fuera de esos dominios no esta documentado.
- El ruido en las etiquetas degrada el rendimiento de forma medible: student-220 (50 por ciento de etiquetas erroneas) obtiene 0,384 frente a 0,691 del modelo limpio en SynLogic.
- Riesgo de alucinacion no cuantificado en la model card; en text-to-SQL, una consulta sintacticamente valida pero incorrecta puede pasar desapercibida si no se valida contra la base de datos.
- No se documentan sesgos conocidos, idiomas soportados ni limitaciones de contexto.
- Los checkpoints en fp32 duplican los requisitos de memoria y el repositorio completo ocupa 104,6 GB, lo que complica su descarga y almacenamiento.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos con poca VRAM sin conversion previa.
- El modo de razonamiento de Qwen3 esta desactivado en todos los checkpoints; no se ha evaluado el comportamiento con thinking activado.

## Enlaces

- Repositorio principal: https://huggingface.co/Alliiance/noisy-rlvr-models
- Checkpoints de entrenamiento de BIRD: https://huggingface.co/Alliiance/bird-rlvr-qwen3-4b-checkpoints
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset BIRD: no disponible en la informacion proporcionada
- Paper o blog del proyecto: no disponible en la informacion proporcionada
