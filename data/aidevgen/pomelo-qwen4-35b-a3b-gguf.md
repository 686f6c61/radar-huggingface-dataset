# aidevgen/Pomelo-Qwen4-35B-A3B-GGUF

## Resumen

Pomelo es una cuantizacion GGUF en dos shards del modelo Qwen4-35B-A3B, publicada por aidevgen el 15 de diciembre de 2026. Se trata de una variante de investigacion de una ronda de cuantizacion posterior a la que produjo Yuzu, con una receta mixta que protege mas tensores densos en precision alta (Q6_K y Q8_0) que aquella. El modelo base es un MoE de Qwen con 35B de parametros nominales y 3B activos, orientado a generacion de texto conversacional.

La relevancia de esta ficha no esta en el rendimiento bruto, sino en la transparencia metodologica: aidevgen evaluo Pomelo contra su finalista de CPU ya publicado (Mango) con una regla de decision pre-registrada, y **no fue elegido**. Obtuvo el mejor KLD de la ronda (0,0804 frente a 0,099 de Mango) y paso el criterio de precision, pero fallo el de velocidad (18,55 tok/s frente a 19,97 tok/s, un 7,1% por debajo del umbral del 97%). Se mantiene publico como evidencia de investigacion, no como recomendacion de produccion.

El repo ocupa 34,3 GB en dos ficheros (22,79 GB + 11,52 GB) y acumula 4.138 descargas y 1 like en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (arquitectura GGUF `qwen4exp`); incluye capas DeltaNet, mezcladores hyper-connection, expertos compartidos y MTP |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (el nombre comercial indica 35B) |
| Parametros activos | 3B (indicado en el nombre del modelo, A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF mixta: Q4_K (proyecciones de entrada DeltaNet `dn_in`, mezcladores `hc`, cabeza de salida), Q6_K (atencion), Q8_0 (`ssm_out` y expertos compartidos `shexp`); expertos enrutados sin cambios respecto al release original de Unsloth |
| Idiomas soportados | Ingles (en) |
| Licencia | aidevgen-community-license-1.0 (campo `other` en el Hub) |
| Formato de pesos | GGUF en 2 shards (22,79 GB + 11,52 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es una mezcla de expertos con 35B de parametros nominales y 3B activos por token, cuya arquitectura GGUF se identifica como `qwen4exp`. La receta de cuantizacion de Pomelo es la pieza diferenciadora: asigna Q6_K a las proyecciones de atencion, Q4_K a las proyecciones de entrada DeltaNet, a los mezcladores hyper-connection y a la cabeza de salida, y mantiene en Q8_0 el `ssm_out` y los expertos compartidos. Los expertos enrutados conservan la cuantizacion del release original de Unsloth.

El coste de esta proteccion de precision es directo en ancho de banda: Pomelo lee 2,32 GB por token frente a los 2,10 GB por token de Mango. Ese es el origen mecanico de la diferencia de velocidad medidos en el mismo equipo (Ryzen 9 5900X con ik_llama.cpp y decodificacion especulativa MTP con 1 paso adelantado).

En cuanto a entrenamiento del modelo base, la informacion disponible no detalla volumen de tokens, composicion del dataset ni si hubo RLHF o DPO: no disponible. El autor si describe el proceso de evaluacion de la cuantizacion: KLD sobre datos held-out respecto al fichero original, un test de 300 preguntas y comparacion de velocidad back-to-back contra Mango.

## Capacidades

- Generacion de texto conversacional en ingles (tag `conversational` en el Hub).
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado con un test de 300 preguntas, con 97,7% de acierto frente al 96,0% del fichero original).
- Decodificacion especulativa mediante MTP (multi-token prediction) con 1 paso adelantado usando ik_llama.cpp, lo que acelera la generacion en CPU.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Cuantizacion calibrada con imatrix, lo que orienta la asignacion de bits por tensor.
- Capacidades de vision, audio, tool calling y agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de recetas de cuantizacion: Pomelo sirve como referencia para medir el impacto de subir atencion a Q6_K y mantener expertos compartidos en Q8_0 sobre la perdida de calidad (KLD 0,0804) y el coste en ancho de banda (2,32 GB/token). Adecuado porque proporciona el punto de maxima calidad de su ronda.
- Investigacion sobre degradacion por cuantizacion: util para comparar KLD, coincidencia de token top-1 (89,06%) y acierto en tareas held-out frente a Mango y al original, con la misma arquitectura base.
- Reproductividad de benchmarks en CPU: el autor documenta velocidad back-to-back (18,55 tok/s frente a 19,97 tok/s en un Ryzen 9 5900X), lo que permite verificar modelos de coste por token en otras plataformas.
- Estudio de decodificacion especulativa MTP en modelos MoE cuantizados: Pomelo se ejecuta con ik_llama.cpp y MTP activado, y sirve para medir la ganancia especulativa con distintos niveles de precision por tensor.
- Recuperacion de calidad frente a cuantizaciones agresivas: frente a variantes de 1 bit o ternarias (Kiwi, Ternberry), Pomelo se acerca al fichero original (97,7% frente a 96,0% en el test de 300 preguntas), util cuando se prioriza fidelidad sobre velocidad en un entorno de investigacion.
- Pruebas de integracion de GGUF en pipelines de investigacion: Valida compatibilidad con llama.cpp b12969 o superior y con endpoints compatibles, antes de decidir el fichero definitivo para produccion.

## Benchmarks y rendimiento

| Metrica | Pomelo | Mango | Original | Notas |
|---|---|---|---|---|
| KLD medio (held-out) | 0,0804 | 0,099 | 0 (referencia) | El mas bajo de los candidatos de CPU de su ronda |
| Coincidencia token top-1 | 89,06% | No disponible | No disponible | Respecto al fichero original |
| Test de 300 preguntas | 97,7% | No disponible | 96,0% | +1,67 puntos, IC 95% [+0,00; +3,67], McNemar p = 0,125 (no significativo) |
| Velocidad CPU | 18,55 tok/s | 19,97 tok/s | No disponible | ik_llama.cpp + MTP 1, Ryzen 9 5900X, back-to-back; 7,1% por debajo de Mango |
| Bytes leidos por token | 2,32 GB | 2,10 GB | No disponible | Explica la diferencia de velocidad |

El criterio pre-registrado exigia un limite inferior del IC 95% de precision mayor o igual que -2 **y** una velocidad mayor o igual que el 97% de Mango. La precision paso; con 85-86% de la velocidad relativa de Mango, el criterio de velocidad fallo.

## Requisitos de hardware

- Se ejecuta con llama.cpp b12969 o superior, ik_llama.cpp o el motor aidevgen.
- Descarga y almacenamiento: aproximadamente 34 GB en dos ficheros (22,79 GB + 11,52 GB), que deben estar en la misma carpeta.
- VRAM estimada: no disponible de forma explicita en la model card. La ejecucion documentada es en CPU; con shards de ese tamano se requiere una GPU con mas de 34 GB de memoria para residir el modelo completo sin offloading, o ejercer offloading parcial.
- GPU recomendadas: no disponibles en la informacion proporcionada. La medicaon de velocidad publicada se hizo en CPU (Ryzen 9 5900X), no en GPU.
- Cabe en GPU de consumo: no disponible; el tamano de los shards supera el rango tipico de 24 GB de las GPU de consumo sin offloading.
- Lanzador: el launcher de aidevgen (Windows y Linux) no selecciona Pomelo automaticamente; se ejecuta por comando avanzado. Las ordenes documentadas requieren aidevgen engine v1.2.4 o superior por el perfil `--dld-profile exact_fast`.
- Memoria de chat: desde v1.2.5, con el perfil `exact_fast` en CPU y NVIDIA, la memoria de chat es de 4 bits y puede variar la redaccion de respuestas; `-ctk f16 -ctv f16` en `llama-server` o `--chat-bits 16` restauran 16 bits.
- Rendimiento observado: 18,55 tok/s en CPU con ik_llama.cpp y MTP 1 (Ryzen 9 5900X). Latencia y throughput en GPU: no disponibles.
- Nota: las cifras de la model card se midieron antes de la version v1.2.5 del motor.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion destacada | KLD | Velocidad CPU | Estado |
|---|---|---|---|---|---|
| Pomelo | 35B (3B activos) | Q6_K atencion, Q8_0 expertos compartidos | 0,0804 | 18,55 tok/s | Evaluado, no elegido |
| Mango | 35B (3B activos) | Finalista y valor por defecto en CPU | 0,099 | 19,97 tok/s | Publicado, recomendado en CPU |
| Yuzu | 35B (3B activos) | Menor proteccion de tensores densos | No disponible | No disponible | Ronda anterior |
| Cherry | 35B (3B activos) | Orientado a GPU | No disponible | No disponible | Publicado |
| Durian | 35B (3B activos) | Variante sin censura | No disponible | No disponible | Publicado |
| Kiwi | 35B (3B activos) | 1 bit | No disponible | No disponible | Publicado |
| Ternberry | 35B (3B activos) | Ternario | No disponible | No disponible | Publicado |

Todos comparten el mismo modelo base Qwen/Qwen4-35B-A3B y la licencia aidevgen-community-license-1.0.

## Limitaciones y advertencias

- **No recomendado para produccion**: el propio autor indica que no se eligio frente a Mango y que no es el fichero por defecto del lanzador.
- **Licencia**: aidevgen-community-license-1.0 con campo `other` en el Hub; deben revisarse las restricciones de uso comercial y redistribucion en el fichero LICENSE antes de desplegar.
- **Velocidad**: 18,55 tok/s frente a 19,97 tok/s de Mango, un 7,1% por debajo, que incumple el umbral del 97% pre-registrado.
- **Consumo de ancho de banda**: lee 2,32 GB por token, un 10,5% mas que Mango (2,10 GB/token), lo que penaliza entornos de CPU con memoria lenta.
- **Estadistica de precision**: la mejora de +1,67 puntos en el test de 300 preguntas no es estadisticamente significativa (p = 0,125).
- **Idioma**: solo ingles; no hay evaluacion documentada en castellano ni en otros idiomas.
- **Longitud de contexto**: no disponible; condiciona los casos de uso multi-turno largos.
- **Riesgo de alucinacion**: no se han publicado tasas de alucinacion en la informacion disponible.
- **Sesgos**: no se han publicado analisis de sesgos en la informacion disponible.
- **Variacion de respuestas**: con el perfil `exact_fast` desde v1.2.5 la memoria de chat es de 4 bits, lo que cambia la redaccion; para acercarse a `exact` hay que forzar 16 bits en la cache de contexto.
- **Dependencia de versiones**: las ordenes documentadas requieren aidevgen engine v1.2.4 o superior; el fichero de Pomelo no formo parte de las pruebas de `exact_fast`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidevgen/Pomelo-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Mango (alternativa recomendada en CPU): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Yuzu: https://huggingface.co/aidevgen/Yuzu-Qwen4-35B-A3B-GGUF
- Cherry (GPU): https://huggingface.co/aidevgen/Cherry-Qwen4-35B-A3B-GPU-GGUF
- Durian (sin censura): https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Kiwi (1 bit): https://huggingface.co/aidevgen/Kiwi-Qwen4-35B-A3B-1bit-GGUF
- Ternberry (ternario): https://huggingface.co/aidevgen/Ternberry-Qwen4-35B-A3B-Ternary-GGUF
- Motor aidevgen: https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Sitio de aidevgen: https://aidevgen.org
