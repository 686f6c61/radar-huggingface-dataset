# m4ck/Muse-Glimmer-1.5-30B-SoloSpec-Polish

## Resumen

Muse-Glimmer-1.5-30B-SoloSpec-Polish es un adaptador de decodificacion especulativa (drafter) publicado por el usuario m4ck sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. No es un modelo completo: es un adaptador LoRA de rango 64 y alpha 128 sobre las proyecciones q/k/v/o que se usa unicamente en las filas de borrador (draft) de un motor que implemente SoloSpec de un solo paso. Su proposito es acelerar la generacion del modelo base, no mejorar su calidad.

Continua el entrenamiento del adaptador SoloSpec de oneiron-dev, afinandolo principalmente con texto en polaco generado por el propio Muse. Segun la model card, el modelo base sigue decidiendo cada token: el adaptador solo propone los siguientes tokens y Muse los verifica con el adaptador desactivado. El repositorio ocupa 0,7 GB e incluye un GGUF F16 con el mismo diseno de tensores que el original y los pesos del adaptador en FP32 para continuar el entrenamiento.

Su relevancia es practica y acotada: permite ganancias de velocidad de entre el 7 % y el 18 % en el motor Basalt con un pack de 3,5 bits del modelo base en una RTX 5070 Ti, con respuestas identicas caracter a caracter. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 64, alpha 128, sobre q/k/v/o) para decodificacion especulativa SoloSpec sobre un transformer |
| Parametros totales | No disponible (adaptador; el modelo base no se incluye en el repositorio) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (adapter_model.safetensors) y F16 (GGUF) |
| Idiomas soportados | pl, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las proyecciones q/k/v/o del modelo base Muse Glimmer 1.5 30B, que se carga en precision completa BF16 durante el entrenamiento. El metodo subyacente es NVIDIA SoloSpec (licencia MIT): un drafter que predice varios tokens en una sola pasada y que el modelo principal verifica. La funcion de perdida sigue la del entrenador de SoloSpec de NVIDIA: longitud esperada aceptada mas entropia cruzada hasta el primer borrador rechazado.

El entrenamiento partio del adaptador original de oneiron-dev y se realizo sobre unos 2.000 respuestas generadas por Muse a temperatura 0, mayoritariamente ensayos y analisis en polaco, con algo de ingles y codigo. Los prompts proceden de la parte polaca del dataset Aya, Wikipedia en polaco, Dolly 15k, MBPP y plantillas propias. Se ejecutaron 865 pasos en cuatro ejecuciones sobre GPUs alquiladas, entrenando sobre los propios borradores del adaptador y con el diseno de ventana que usa el motor. No se indica el numero total de tokens de entrenamiento ni si hubo RLHF o DPO (no aplica a un drafter).

## Capacidades

- Aceleracion de la generacion del modelo base mediante decodificacion especulativa SoloSpec de un solo paso.
- Generacion de borradores de 4 tokens por ventana (configuracion `"solospec": 4` en el motor).
- Mejora del ratio de tokens aceptados por ventana: de 2,29 a 2,71 en codigo, de 1,65 a 1,92 en ensayos en polaco, de 2,67 a 3,04 en analisis en polaco con citas y de 1,72 a 1,84 en articulos en ingles.
- Soporte de texto en polaco e ingles, con enfasis en polaco.
- No anade capacidades nuevas al modelo base: no aporta tool calling, agentes, vision ni modo de razonamiento propios.
- Compatibilidad de reemplazo directo con el GGUF original de oneiron-dev (mismos nombres de tensores y diseno).

## Casos de uso

- Inferencia local acelerada en polaco: desplegar el modelo base con este drafter en un motor compatible con SoloSpec para reducir la latencia en tareas de redaccion de ensayos y analisis en polaco, donde la model card reporta un 15,9 % y un 14,4 % mas de velocidad respectivamente.
- Generacion de codigo asistida en local: usar el GGUF junto al pack de 3,5 bits del modelo base para obtener un 18,0 % mas de tokens por segundo en prompts de codigo, manteniendo respuestas identicas al adaptador original.
- Servicio de articulos en ingles: aplicar el adaptador en pipelines de redaccion en ingles con una ganancia medida del 7,0 % en velocidad, util cuando el coste por token es sensible.
- Investigacion en decodificacion especulativa: servir como punto de partida para experimentar con el entrenamiento de drafters SoloSpec sobre idiomas distintos del ingles, ya que se incluyen los pesos FP32 del adaptador para continuar el entrenamiento.
- Evaluacion de motores de inferencia: emplear el GGUF como sustituto del original para probar implementaciones de SoloSpec de un solo paso, como el port de Basalt o la propuesta para llama.cpp.
- Despliegue con presupuesto de hardware reducido: en una RTX 5070 Ti con un pack de 3,5 bits del modelo base se alcanzan entre 87,3 y 139,4 tokens por segundo segun el tipo de texto, a temperatura 0.

## Benchmarks y rendimiento

Datos de velocidad reportados en la model card (motor Basalt con port propio de SoloSpec, pack de 3,5 bits de Muse, una RTX 5070 Ti, temperatura 0, hasta 1.300 tokens por respuesta, borradores de 4 tokens; "Before" es el adaptador original de oneiron-dev):

| Texto | Antes | Despues | Cambio | Tokens por ventana |
|---|---:|---:|---:|---:|
| Codigo (8) | 107,1 tok/s | 126,4 tok/s | +18,0 % | 2,29 -> 2,71 |
| Ensayos en polaco (8) | 78,5 tok/s | 91,0 tok/s | +15,9 % | 1,65 -> 1,92 |
| Analisis en polaco con citas (10) | 121,8 tok/s | 139,4 tok/s | +14,4 % | 2,67 -> 3,04 |
| Articulos en ingles (8) | 81,6 tok/s | 87,3 tok/s | +7,0 % | 1,72 -> 1,84 |

Todas las respuestas fueron identicas caracter a caracter con ambos adaptadores. Los conjuntos son pequenos y de una sola ejecucion, por lo que diferencias de uno o dos puntos porcentuales deben leerse como ruido. No se midio muestreo a temperaturas mas altas. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM para el adaptador: el repositorio ocupa 0,7 GB; el GGUF F16 del adaptador anade una fraccion pequena sobre el modelo base.
- VRAM total: depende del modelo base Muse Glimmer 1.5 30B, que no se incluye; la model card solo documenta un pack de 3,5 bits del base.
- GPU recomendadas: la unica configuracion medida es una RTX 5070 Ti con el pack de 3,5 bits del base; no hay datos para A100, H100 u otras GPU.
- Cabe en GPU de consumo: si, segun la medicion con la RTX 5070 Ti y el pack de 3,5 bits.
- Opciones de despliegue: motores que soporten SoloSpec de un solo paso para Muse Glimmer. Solo se ha probado el port de Basalt (commit d63f39236a, rama `patched`), colocando el GGUF junto al pack del modelo y con `"solospec": 4` en `engine`. Existe una propuesta de soporte para llama.cpp (PR ggml-org/llama.cpp#35316) que no se ha probado con este archivo.
- Latencia y throughput: entre 87,3 y 139,4 tokens por segundo en la configuracion medida, segun el tipo de texto.
- Restriccion de carga: no se debe fusionar el adaptador en el modelo ni cargarlo con `--lora` convencional; debe operar solo sobre las filas de borrador.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-SoloSpec-Polish (este) | Adaptador drafter SoloSpec | No disponible (LoRA r64/alpha 128) | No disponible | +18,0 % en codigo, +15,9 % en polaco, +7,0 % en ingles frente al adaptador original | Apache 2.0 | Hugging Face (m4ck) |
| Muse-Glimmer-1.5-30B-SoloSpec de oneiron-dev | Adaptador drafter SoloSpec | No disponible (LoRA r64/alpha 128) | No disponible | Referencia base de la comparacion | Apache 2.0 | Hugging Face (oneiron-dev) |
| Muse-Glimmer-1.5-30B | Modelo base | 30B (segun nombre) | No disponible | No disponible | Apache 2.0 | Hugging Face (meta-models) |

No se dispone de datos de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No mejora la calidad del modelo base: solo modifica la velocidad. El modelo base sigue decidiendo cada token.
- No se debe fusionar el adaptador en el modelo ni cargarlo con `--lora` estandar; debe aplicarse solo a las filas de borrador en un motor con soporte SoloSpec de un solo paso.
- Compatibilidad limitada: solo se ha probado en el port de Basalt; el soporte en llama.cpp esta propuesto pero no verificado con este archivo.
- Los metadatos del GGUF se copiaron del original y siguen nombrando el checkpoint INT4 como base, lo que puede confundir en la carga.
- Las mediciones son de conjuntos pequenos y ejecuciones unicas; no se midio a temperaturas de muestreo superiores a 0.
- El enfasis en polaco puede reducir la ganancia en otros idiomas (7,0 % en ingles frente a 14-18 % en polaco y codigo).
- Es una derivacion no oficial y no cuenta con el respaldo de oneiron-dev, NVIDIA ni Meta.
- Riesgo de alucinacion: no disponible en la informacion proporcionada (depende del modelo base).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el adaptador original tienen sus propios avisos (ver NOTICE en el repositorio).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m4ck/Muse-Glimmer-1.5-30B-SoloSpec-Polish
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Adaptador original de oneiron-dev: https://huggingface.co/oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-GGUF
- Metodo NVIDIA SoloSpec: https://github.com/NVlabs/SoloSpec
- Port de SoloSpec en Basalt (commit probado): https://github.com/dmilewski/basalt/commit/d63f39236a
- Propuesta de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35316
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
