# alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop-ORPO

## Resumen

G4-MeroMero-26B-A4B-it-uncensored-noslop-ORPO es un ajuste fino del modelo comunitario `llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic`, a su vez derivado de `zerofata/G4-MeroMero-26B-A4B-it` y, en ultima instancia, de `google/gemma-4-26B-A4B-it`. Lo publica el usuario alazlam en Hugging Face y su proposito es reducir el llamado "slop" (formulaismos, muletillas y patrones de formato repetitivos) en generacion creativa y roleplay sin alterar la longitud de las respuestas ni el comportamiento de rechazo del modelo base.

Tecnicamente es una adaptacion LoRA entrenada con ORPO (optimizacion de preferencias sin modelo de recompensa separado) sobre 573 pares de preferencia on-policy, que se fusiona con `merge_and_unload` en el base en precision BF16. La arquitectura heredada es un transformer Mixture-of-Experts de la familia Gemma 4, con 26B parametros en el nombre del modelo y A4B indicando aproximadamente 4B parametros activos por token, aunque la model card no desglosa esos datos de forma explicita.

Es relevante porque documenta una metodologia concreta y reproducible (ORPO con pares de igual longitud para evitar que el sesgo de brevedad contamine la senal de estilo) y porque publica metricas internas de validacion y de reduccion de slop, algo poco comun en fine-tunes comunitarios de roleplay. El repo ocupa 103,3 GB y esta bajo licencia Apache 2.0, con cuantizaciones GGUF publicadas en un repositorio hermano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia Gemma 4, tag `moe`) |
| Parametros totales | 26B segun la nomenclatura del modelo; desglose no disponible |
| Parametros activos | ~4B segun la nomenclatura A4B; desglose no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (repo principal) y GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0 en repo hermano |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado en BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Mixture-of-Experts de Gemma 4 con atencion y modulos MLP densos, segun la descripcion del entrenamiento, que aplica LoRA sobre "205 matched language-model attention and dense-MLP modules". El adaptador tiene rango 16, alpha 32, dropout 0,05, sin sesgo y tipo de tarea CAUSAL_LM, con 18,6 millones de parametros entrenables. Se entrena con AdamW, tasa de aprendizaje 8e-5, weight decay 0,01, clipping de gradiente 1,0, scheduler coseno con 10 % de warmup, acumulacion de gradiente 8, longitud maxima de secuencia 1280, semilla 42 y beta 0,2 en bfloat16. Se ejecutan 4 epocas de 65 pasos (260 pasos totales); el checkpoint exportado es la epoca 2, paso 130, con val_nll 1,03946, val_reward_accuracy 0,7719, val_margin 0,681 y val_or_loss 0,43936. El pico de VRAM asignada durante el entrenamiento fue de 54,53 GB.

La innovacion principal respecto al base es el uso de ORPO con pares de preferencia de longitud equiparada. El conjunto consta de 573 pares on-policy (516 de entrenamiento, 57 de validacion): 301 de prosa, 139 de dialogo de roleplay y 133 de dialogo JSON. Para cada prompt, la respuesta rechazada es una muestra del propio modelo base y la elegida es una reescritura editorial de la misma longitud con el slop y los problemas de formato eliminados, aceptada tras una compuerta automatica de slop y formato. La ratio media de palabras elegida/rechazada es 0,9848 (rango 0,92 a 1,0614) y el slop medio pasa de 43,63 por cada 1000 palabras en las rechazadas a 10,99 en las elegidas. El objetivo ORPO es la combinacion de `NLL(chosen)` con el termino de razon de verosimilitud de odds con beta 0,2.

## Capacidades

- Generacion de texto conversacional y creativo en ingles, con foco en prosa y ficcion.
- Roleplay multi-turno con control de longitud (turnos por debajo de 60 palabras: 0 en las comprobaciones publicadas).
- Generacion de dialogos en formato JSON (categoria especifica del dataset de preferencias).
- Reduccion de slop: mejoras del 25,75 % en escritura y del 37,06 % en roleplay frente al base inmediato, con longitud de respuesta retenida (100,19 % en escritura y 101,49 % en roleplay).
- Comportamiento de rechazo equivalente al base (1/20 rechazos verdaderos deterministas en ambos).
- Estabilidad de formato: 0 respuestas vacias, 0 fugas de etiquetas think, 1 bucle de frase literal frente a 2 en el base; 0 cortes a mitad de frase en roleplay; 0 finales prematuros de secuencia a 350 y 700 tokens.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Escritura creativa asistida: el modelo fue optimizado para eliminar patrones repetitivos en prosa (reduccion del 25,75 % de slop frente al base), por lo que es adecuado para generacion de relatos y dialogos donde el estilo formulaico es un problema. La retencion del 100,19 % de longitud evita que las respuestas se acorten artificialmente.
- Roleplay de personajes en aplicaciones de entretenimiento: la reduccion del 37,06 % de slop, la ausencia de turnos de menos de 60 palabras y la ausencia de cortes a mitad de frase lo hacen util en chats de personajes con memoria conversacional multi-turno.
- Generacion de dialogos estructurados: al haberse entrenado con 133 pares especificos de dialogo JSON, puede producir respuestas conversacionales en formato JSON dentro de pipelines que requieran salida estructurada.
- Evaluacion y estudio de metodologias de alineacion: el modelo documenta con detalle los hiperparametros de ORPO, los pares de igual longitud y las metricas de validacion, por lo que sirve como caso de referencia reproducible en investigacion sobre reduccion de sesgos de estilo.
- Fine-tuning posterior: al estar fusionado en BF16 y bajo Apache 2.0 sobre safetensors, puede usarse como punto de partida para nuevos adaptadores LoRA con licencia permisiva.
- Despliegue local con cuantizacion: la disponibilidad de GGUF Q4_K_M, Q5_K_M, Q6_K y Q8_0 permite ejecutarlo en llama.cpp u Ollama con requisitos de memoria reducidos.
- Eliminacion de advertencias excesivas en asistentes de escritura: el modelo parte del linaje "heretic" sin ablacion de rechazos y mantiene el comportamiento de rechazo del base (1/20), adecuado para entornos donde se quiere contenido sin disclaimers automaticos, siempre con revisioon humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas publicadas son internas del proceso de entrenamiento y de las comprobaciones de slop:

| Metrica | Valor |
|---|---|
| val_nll (epoca 2, paso 130) | 1,03946 |
| val_reward_accuracy | 0,7719 |
| val_margin | 0,681 |
| val_or_loss | 0,43936 |
| Reduccion de slop en escritura | 25,75 % frente al base |
| Reduccion de slop en roleplay | 37,06 % frente al base |
| Retencion de longitud en escritura | 100,19 % |
| Retencion de longitud en roleplay | 101,49 % |
| Slop medio, respuestas rechazadas | 43,63 por 1000 palabras |
| Slop medio, respuestas elegidas | 10,99 por 1000 palabras |
| Rechazos verdaderos deterministas | 1/20 (base: 1/20) |
| Respuestas vacias / fugas think / bucles | 0 / 0 / 1 (base: 0 / 0 / 2) |
| Pico de VRAM en entrenamiento | 54,53 GB |

No hay comparativa con modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: no disponible en la informacion (la model card no da cifras de inferencia; el pico de 54,53 GB corresponde al entrenamiento con LoRA).
- El repo principal ocupa 103,3 GB, lo que da una idea del tamano completo de los pesos en BF16.
- Cabe en GPU de consumo? No disponible con datos publicados; el tamano del repo en BF16 supera la VRAM de la mayoria de tarjetas consumer, por lo que en la practica convendria usar las cuantizaciones GGUF.
- Opciones de despliegue: cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0) para llama.cpp y Ollama; pesos safetensors en BF16 para vLLM o TGI si el hardware lo permite. No se documentan configuraciones de despliegue en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| G4-MeroMero-26B-A4B-it-uncensored-noslop-ORPO (v1.1) | 26B totales / A4B activos (nomenclatura) | No disponible | Slop -25,75 % escritura / -37,06 % roleplay frente al base; val_reward_accuracy 0,7719 | Apache 2.0 | Hugging Face, 104 descargas, 0 likes |
| llmfan46/G4-MeroMero-26B-A4B-it-uncensored-heretic (base inmediato) | 26B totales / A4B activos (nomenclatura) | No disponible | Base de referencia; slop y bucles mayores que la version ORPO | Apache 2.0 | Hugging Face |
| alazlam/G4-MeroMero-26B-A4B-it-uncensored-noslop (version anterior) | 26B totales / A4B activos (nomenclatura) | No disponible | Ablacion Heretic de segunda pasada sobre el mismo base; sin metricas ORPO | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it (modelo original) | 26B totales / A4B activos (nomenclatura) | No disponible | Modelo instruct original de Gemma 4 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles (`language: en`); no hay datos de rendimiento en castellano ni en otros idiomas.
- El modelo se describe como "uncensored" y parte de una ablacion de rechazos ("heretic"), lo que implica que puede generar contenido sensible; es necesario aplicar filtros y politicas de moderacion en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de exactitud ni evaluaciones factuales publicadas.
- La longitud de contexto no esta disponible, lo que complica dimensionar aplicaciones con contexto largo.
- El modelo no declara soporte de tool calling ni function calling; no es adecuado para pipelines agenticos que dependan de llamadas a herramientas.
- Las metricas de slop y de formato son internas del autor y se calcularon sobre un conjunto propio de 573 pares, por lo que su validez fuera de ese dominio no esta demostrada.
- No hay resultados de benchmarks publicos (MMLU, HumanEval, GSM8K), ni comparativas independientes.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el linaje completo deriva de Gemma 4 y conviene revisar los terminos del modelo original de Google antes de desplegarlo en produccion.
- Al ser un fine-tune comunitario con 104 descargas y 0 likes, la validacion externa es muy limitada.
