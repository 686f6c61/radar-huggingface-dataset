# algr-net/Inkling-2-Mini-dspark-long-algr

## Resumen

Inkling-2-Mini-dspark-long-algr es un checkpoint de drafter para decodificacion especulativa (speculative decoding) del modelo objetivo thinkingmachines/Inkling-2-Mini, afinado por el usuario algr-net a partir del drafter original de Intuit (intuit/Inkling-2-Mini-dspark). Se distribuye como un unico fichero `long_trunk.safetensors` de 0,64 GB en bf16 con 54 tensores, y su proposito es acelerar la generacion de tokens en prompts largos y en ediciones de codigo, sustituyendo al drafter de Intuit en el ecosistema inkling-kernels sobre oMLX.

El modelo no genera texto por si solo: predice tokens candidatos que el modelo objetivo verifica, reduciendo el numero de pasos de decodificacion. Segun la model card, en prompts de 1.024 tokens o mas ofrece ganancias de aproximadamente +3,0% en tok/s frente al drafter de Intuit, mientras que en prompts cortos queda practicamente a la par. Esta afinado con datos generados por el propio Inkling-2-Mini en oMLX 0.8.4, incluyendo 340 secuencias de contexto largo y 1.200 prompts de edicion de codigo en Python y C/C++.

Su relevancia actual es acotada pero concreta: es un ejemplo de drafter especializado en contexto largo con entrenamiento consciente de cuantizacion (QAT) a 4 bits, orientado a despliegues en Apple Silicon con MLX, y con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MTP (multi-token prediction) con 3 capas de draft, mask embedding, fuse weights, Markov head y norm; 54 tensores en total |
| Parametros totales | no disponible (el repo pesa 0,64 GB en bf16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como valor propio; optimizado para prompts de 1.024 tokens o mas y probado con ediciones de 4.096 tokens |
| Tipos de cuantizacion | Entrenado con QAT a traves de la cuantizacion 4-bit que usa produccion; pesos publicados en bf16 |
| Idiomas soportados | Ingles (los datos de entrenamiento son prosa de contexto largo y ediciones de codigo en ingles); otros idiomas no medidos |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`long_trunk.safetensors`, bf16, 54 tensores, sha256 `5eeaf7731721129fe7f16cee17f2b66bc4785fedd73e887b8c85a86f3c542fb3`) |

## Arquitectura y entrenamiento

El checkpoint mantiene el layout exacto del `mtp.safetensors` de Intuit: pesos de fusion (fuse weight), mask embedding, tres capas de draft, Markov head y normalizacion final. De los 54 tensores, 47 difieren del drafter original: se entrenaron las capas de draft, la norm final, el mask embedding y los fuse weights, mientras que la Markov head permanece sin cambios respecto a Intuit. El entrenamiento se realizo con QAT a traves de la cuantizacion de 4 bits empleada en produccion, de modo que el drafter se comporta en inferencia como lo hizo durante el ajuste.

Los datos consisten en secuencias generadas por el propio Inkling-2-Mini en oMLX 0.8.4, almacenando las top-64 log-probabilidades del siguiente token del modelo objetivo por cada token: 340 secuencias de contexto largo procedentes de los corpus incluidos en oMLX, y 1.200 prompts de edicion de codigo en ingles sobre ficheros de paquetes open source de Python y C/C++ (mediana de 4,3k tokens de prompt). La funcion de perdida combina 0,85 de total variation frente al top-32 del objetivo, 0,10 de KL y 0,15 de calibracion (para evitar que la entropia del drafter caiga por debajo de la del objetivo). Se entrenaron las posiciones de draft 1-3, con los datos largos ponderados 2x, durante 10.000 pasos.

## Capacidades

- Decodificacion especulativa: predice hasta 3 tokens candidatos por ciclo que el modelo objetivo (Inkling-2-Mini) verifica.
- Drafting especializado en prompts largos: mejor aceptacion media por posicion de draft en contexto largo (58,0% frente a 54,5% de Intuit) y en ediciones de codigo (72,0% frente a 69,1%).
- Edicion de codigo: entrenado especificamente sobre prompts de edicion en Python y C/C++, con mediana de 4,3k tokens de prompt.
- Compatibilidad drop-in: puede sustituir al drafter de Intuit en todos los prompts, sin enrutamiento condicional.
- Integracion con inkling-kernels y oMLX sobre Apple Silicon (MLX).
- No es un modelo generativo autonomo: no produce respuestas finales, solo borradores para el modelo objetivo.

## Casos de uso

- Aceleracion de inferencia en contexto largo: desplegar el modelo como drafter de Inkling-2-Mini en oMLX para prompts de 1.024 tokens o mas, donde la model card reporta +3,0% tok/s (±1,3) con el enrutado por umbral frente al drafter de Intuit.
- Edicion de codigo asistida sobre repositorios: el drafter fue entrenado con prompts de edicion sobre ficheros de Python y C/C++ de proyectos open source, lo que lo hace adecuado para tareas de modificacion de codigo con prompts de miles de tokens (medido +1,5% ±2,1 en ediciones de 4.096 tokens).
- Sustitucion directa del drafter en produccion: al ser un checkpoint completo con el mismo layout de tensores, puede reemplazar a `intuit/Inkling-2-Mini-dspark` sin cambios en el pipeline de oMLX 0.8.5 ni enrutamiento por longitud de prompt.
- Despliegue en Apple Silicon con MLX: el formato safetensors bf16 y la libreria MLX permiten cargarlo en equipos con chip Apple M (las mediciones se hicieron en un Apple M5 Ultra).
- Inferencia con concurrencia: la model card reporta que con 8, 16 y 32 peticiones concurrentes las diferencias frente al drafter de Intuit quedan dentro del ruido (-0,6 / -0,7 / +0,4%), por lo que es seguro usarlo en servidores con batching.
- Evaluacion de tecnicas de QAT para drafters: el checkpoint documenta el proceso completo (perdida, ponderacion de datos, pasos) y sirve como referencia reproducible para entrenar drafters especializados en dominios concretos.

## Benchmarks y rendimiento

Todas las mediciones se realizaron en Apple M5 Ultra con inkling-kernels. Aceptacion media por posicion de draft sobre secuencias offline retenidas (enrutado como trunk para prompts largos, oMLX 0.8.4):

| Drafter | Long (54) | Code (90) |
|---|---|---|
| Intuit | 54,5% | 69,1% |
| Este checkpoint | 58,0% | 72,0% |

Tokens por ciclo con 3 drafts sobre secuencias offline retenidas (unico drafter, oMLX 0.8.5):

| Drafter | Short mix (385) | Long (54) | Code edits (90) |
|---|---|---|---|
| Intuit | 2,414 | 2,294 | 2,778 |
| Este checkpoint | 2,443 | 2,391 | 2,883 |

Rendimiento en vivo (muestreo, brazos intercalados y rotados):

| Escenario | Resultado |
|---|---|
| Prompts de contexto largo, enrutado (frente a Intuit) | +3,0% tok/s (±1,3), por +2,3% tokens por ciclo |
| Ediciones de 4.096 tokens, enrutado | +1,5% (±2,1) |
| Benchmark de produccion, contexto largo | 162,8 vs 157,2 tok/s (+3,6%) |
| Unico drafter frente a Intuit enrutado: chat | -0,1% tok/s (±0,7) |
| Unico drafter frente a Intuit enrutado: codigo | -0,5% (±0,7) |
| Unico drafter frente a Intuit enrutado: ediciones 4.096 tokens | 223,6 vs 223,3 tok/s (20 ejecuciones) |
| Concurrencia 8 / 16 / 32 peticiones | -0,6 / -0,7 / +0,4% (dentro del ruido) |
| Prompts largos, peticiones individuales, frente a Intuit solo | +2,7% (±1,2) |
| Aceptacion de drafts en prompts cortos (batched) | 63,4% con ambos drafters |

## Requisitos de hardware

- VRAM/tamano en disco: 0,64 GB en bf16 para el fichero del drafter; debe sumarse la memoria del modelo objetivo Inkling-2-Mini.
- Plataforma medida: Apple M5 Ultra con MLX y oMLX; no se reportan mediciones en GPU NVIDIA.
- GPU consumer: el drafter cabe holgadamente en cualquier GPU consumer, pero el modelo objetivo Inkling-2-Mini condiciona el requisito real de memoria.
- Despliegue: inkling-kernels (launcher `examples/omlx-inkling.sh`) sobre oMLX; oMLX estandar usa el drafter incluido con el modelo, no este checkpoint.
- Configuracion: ruta por defecto `$INKLING_WEIGHTS/Inkling-2-Mini-dspark-long-algr/long_trunk.safetensors` (por defecto `~/models-intuit`); variable `INKLING_DSPARK_WEIGHTS=Inkling-2-Mini=<ruta>` para fijarla; `INKLING_DSPARK_LONG_WEIGHTS=1024:<ruta>` para enrutar solo prompts de 1.024 tokens o mas.
- Throughput reportado: 162,8 tok/s en contexto largo en el benchmark de produccion (frente a 157,2 de Intuit) y 223,6 tok/s en ediciones de 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Rol | Tamano en disco | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| algr-net/Inkling-2-Mini-dspark-long-algr | Drafter MTP para Inkling-2-Mini | 0,64 GB (bf16) | Optimizado para prompts >= 1.024 tokens | +3,0% tok/s en contexto largo, nivel en corto | Apache-2.0 |
| intuit/Inkling-2-Mini-dspark | Drafter MTP original para Inkling-2-Mini | no disponible | No disponible | 54,5% aceptacion en largo, 69,1% en codigo | Apache-2.0 |
| thinkingmachines/Inkling-2-Mini | Modelo objetivo | no disponible | no disponible | no disponible | Apache-2.0 (segun la model card del drafter) |

No se dispone de datos de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Todas las mediciones se hicieron con inkling-kernels (sus kernels y depth gate); no se ha medido sobre oMLX estandar.
- En prompts cortos iguala al drafter de Intuit, no lo supera: la ganancia se concentra en prompts largos.
- Los datos de entrenamiento son ediciones de codigo en ingles y prosa de contexto largo; no se midieron otros idiomas ni otras tareas.
- No es un modelo autonomo: requiere el modelo objetivo Inkling-2-Mini y el stack inkling-kernels/oMLX; sin ellos no es utilizable.
- El nombre del fichero (`long_trunk.safetensors`) procede de su primer uso con enrutado por longitud y puede resultar confuso, ya que ahora se carga para todos los prompts.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto comunitario sin validacion externa.
- Riesgo de alucinacion: no aplica de forma directa, ya que el drafter no genera respuestas finales; los tokens propuestos se verifican contra el modelo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/algr-net/Inkling-2-Mini-dspark-long-algr
- Modelo base (drafter de Intuit): https://huggingface.co/intuit/Inkling-2-Mini-dspark
- Modelo objetivo: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- inkling-kernels: https://github.com/dkrisman/inkling-kernels
- Variante cuantizada del objetivo: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ4e-mtp
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
