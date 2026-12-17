# algr-net/Inkling-2-Mini-dspark-long-e51

## Resumen

Inkling-2-Mini-dspark-long-e51 es un checkpoint de drafter para decodificacion especulativa (speculative decoding) afinado por algr-net a partir de `intuit/Inkling-2-Mini-dspark`, el drafter DSpark del modelo objetivo `thinkingmachines/Inkling-2-Mini`. Su funcion no es generar texto de forma autonoma, sino proponer tokens candidatos que el modelo objetivo verifica en paralelo, acelerando la inferencia sin alterar la distribucion de salida.

El ajuste se centra en prompts largos y ediciones de codigo: se entrenaron 47 de los 54 tensores del checkpoint (capas de draft, norm final, mask embedding y fuse weights) con quantizacion-aware training sobre la cuantizacion de 4 bits usada en produccion, manteniendo intacta la Markov head de Intuit. El resultado es un drafter que iguala al de Intuit en prompts cortos y lo supera en prompts de 1.024 tokens o mas, con hasta un +3,6% de throughput en el benchmark de produccion del autor.

Es relevante ahora porque la decodificacion especulativa se ha convertido en la palanca principal de latencia en despliegues locales de modelos grandes, y este checkpoint demuestra que un drafter especializado por regimen de longitud de contexto puede aportar mejoras medibles sin cambiar el modelo objetivo ni el pipeline de inferencia. El repo ocupa 0,6 GB, usa la libreria MLX y esta pensado para los kernels de `inkling-kernels` sobre oMLX en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de draft para decodificacion especulativa (DSpark MTP): fuse weight, mask embedding, 3 capas de draft, Markov head y norm |
| Parametros totales | no disponible (el checkpoint pesa 0,64 GB en bf16 y contiene 54 tensores; el numero de parametros no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el objetivo Inkling-2-Mini no se especifica en la informacion; el drafter se evalua con prompts de 1.024 a 4.096 tokens) |
| Tipos de cuantizacion | Entrenado con quantizacion-aware training sobre la cuantizacion de 4 bits de produccion; checkpoint publicado en bf16 |
| Idiomas soportados | no disponibles (los datos de entrenamiento son prosa de contexto largo e ediciones de codigo en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`long_trunk.safetensors`, bf16, 54 tensores, sha256 `5eeaf7731721129fe7f16cee17f2b66bc4785fedd73e887b8c85a86f3c542fb3`) |

## Arquitectura y entrenamiento

El checkpoint conserva el layout exacto de `mtp.safetensors` de Intuit: fuse weight, mask embedding, tres capas de draft, Markov head y norm. Se trata de un modulo de prediccion multi-token (MTP) que propone hasta tres borradores por ciclo, verificados despues por el modelo objetivo. Del total de 54 tensores, 47 difieren del checkpoint base porque se entrenaron las capas de draft, la norm final, el mask embedding y los fuse weights; la Markov head queda sin cambios.

Los datos de entrenamiento son secuencias generadas por el propio Inkling-2-Mini sobre oMLX 0.8.4, con las top-64 log-probabilidades del siguiente token almacenadas por token: 340 secuencias de contexto largo (prompts de los corpus incluidos en oMLX) y 1.200 prompts de edicion de codigo en ingles sobre ficheros de paquetes open source de Python y C/C++, con una mediana de 4,3k tokens de prompt. La funcion de perdida combina 0,85 de total variation frente al top-32 del objetivo, 0,10 de KL y 0,15 de calibracion (para evitar que la entropia del drafter caiga por debajo de la del objetivo). Se entrenaron las posiciones de draft 1 a 3, con los datos largos ponderados 2x, durante 10.000 pasos.

## Capacidades

- Prediccion especulativa de hasta tres tokens por ciclo para el modelo objetivo Inkling-2-Mini (no genera texto de forma autonoma).
- Sustitucion directa del drafter de Intuit en todos los prompts: mismo layout de tensores y misma interfaz de carga.
- Mejora especifica en prompts de 1.024 tokens o mas y en ediciones de codigo de hasta 4.096 tokens.
- Compatibilidad con quantizacion de 4 bits de produccion gracias al quantizacion-aware training.
- Integracion con los kernels de `inkling-kernels` mediante las variables de entorno `INKLING_DSPARK_WEIGHTS` e `INKLING_DSPARK_LONG_WEIGHTS`.
- Soporte de enrutado por longitud de prompt (umbral configurable en tokens) para usar este checkpoint solo en prompts largos.
- No soporta tool calling, agentes, vision ni audio: es un modulo auxiliar de inferencia, no un modelo conversacional.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: cargar este checkpoint como drafter de `mlx-community/Inkling-2-Mini-oQ4e-mtp` en oMLX con `inkling-kernels` para reducir la latencia por token en generacion de texto en un Mac con M5 Ultra, donde el autor mide 162,8 frente a 157,2 tok/s en el benchmark de contexto largo.
- Edicion de codigo sobre ficheros grandes: en prompts de edicion con mediana de 4,3k tokens, el drafter eleva la aceptacion media por posicion del 69,1% al 72,0% en datos offline y mejora el throughput en ediciones de 4.096 tokens (+1,5% tok/s), lo que reduce el tiempo de respuesta en asistentes de refactorizacion.
- Servidores de inferencia con peticiones concurrentes: el checkpoint mantiene el rendimiento del drafter de Intuit en 8, 16 y 32 peticiones concurrentes (-0,6 / -0,7 / +0,4%, dentro del ruido), por lo que puede desplegarse en servicios con batching sin penalizar la cola.
- Despliegue con enrutado por longitud: configurar `INKLING_DSPARK_LONG_WEIGHTS=1024:<ruta>` para usar este drafter solo en prompts de 1.024 tokens o mas y mantener el de Intuit en los cortos, obteniendo +3,0% tok/s en contexto largo sin tocar el resto del trafico.
- Evaluacion de tecnicas de decodificacion especulativa: sirve como caso de estudio reproducible de quantizacion-aware training de un drafter MTP con perdida de total variation y calibracion de entropia, util para investigacion sobre aceptacion de borradores.
- Pipelines de generacion sobre documentos largos: en tareas de resumen o analisis de documentos que superan los 1.024 tokens de prompt, el drafter aporta tokens por ciclo de 2,294 a 2,391 en datos offline de contexto largo, reduciendo el coste por respuesta en entornos locales.

## Benchmarks y rendimiento

Resultados publicados por el autor en Apple M5 Ultra con `inkling-kernels`.

Aceptacion media por posicion de draft, offline sobre secuencias held-out, como tronco enrutado para prompts largos (oMLX 0.8.4):

| Drafter | Long (54) | Code (90) |
|---|---|---|
| Intuit drafter | 54,5% | 69,1% |
| Este checkpoint | 58,0% | 72,0% |

Tokens por ciclo con 3 drafts, offline sobre secuencias held-out, como unico drafter (oMLX 0.8.5):

| Drafter | Short mix (385) | Long (54) | Code edits (90) |
|---|---|---|---|
| Intuit drafter | 2,414 | 2,294 | 2,778 |
| Este checkpoint | 2,443 | 2,391 | 2,883 |

Resultados en vivo, muestreados y con brazos intercalados y rotados frente al drafter de Intuit:

| Escenario | Diferencia |
|---|---|
| Prompts de contexto largo (enrutado) | +3,0% tok/s (±1,3), por +2,3% tokens por ciclo |
| Ediciones de 4.096 tokens (enrutado) | +1,5% (±2,1) |
| Benchmark de produccion, contexto largo | 162,8 vs 157,2 tok/s (+3,6%) |
| Chat (como unico drafter) | -0,1% tok/s (±0,7) |
| Prompts de codigo (como unico drafter) | -0,5% (±0,7) |
| Ediciones de 4.096 tokens (como unico drafter) | 223,6 vs 223,3 tok/s (20 ejecuciones cada uno) |
| 8 / 16 / 32 peticiones concurrentes | -0,6 / -0,7 / +0,4% |
| Prompts largos, peticiones unicas, frente al drafter de Intuit solo | +2,7% (±1,2) |

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 0,64 GB en bf16; en memoria unificada de Apple Silicon ocupa ese espacio mas el overhead de los kernels, y se suma al modelo objetivo cuantizado a 4 bits.
- GPU recomendadas: Apple Silicon (las mediciones se hicieron en un Apple M5 Ultra); no hay datos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada suficiente para el modelo objetivo mas 0,64 GB adicionales; no hay requisitos publicados para GPUs de consumo NVIDIA.
- Opciones de despliegue: oMLX (0.8.4 y 0.8.5) con `inkling-kernels`; el oMLX estandar usa el drafter incluido con el modelo y no permite seleccionar este checkpoint. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 162,8 tok/s en contexto largo en el benchmark de produccion del autor (frente a 157,2 con el drafter de Intuit) y 223,6 tok/s en ediciones de 4.096 tokens, ambos en Apple M5 Ultra.

## Comparativa con modelos similares

| Modelo | Rol | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| algr-net/Inkling-2-Mini-dspark-long-e51 | Drafter MTP para Inkling-2-Mini | 0,64 GB, 54 tensores | no disponible | 58,0% / 72,0% de aceptacion en long/code; +3,6% tok/s en produccion | Apache-2.0 | Hugging Face, libreria MLX |
| intuit/Inkling-2-Mini-dspark | Drafter MTP para Inkling-2-Mini | mismo layout de 54 tensores | no disponible | 54,5% / 69,1% de aceptacion en long/code | Apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini | Modelo objetivo | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La unica alternativa directamente comparable es el drafter original de Intuit, del que este checkpoint es un fine-tune: mismo tamano, mismo layout y misma licencia, con ganancia en prompts largos y paridad en cortos.

## Limitaciones y advertencias

- Todas las mediciones se hicieron con `inkling-kernels` (sus kernels y su depth gate); no se ha medido sobre oMLX estandar.
- En prompts cortos iguala al drafter de Intuit, no lo supera: la aceptacion en vivo en peticiones con batching es del 63,4% de drafts con cualquiera de los dos.
- Los datos de entrenamiento son ediciones de codigo en ingles y prosa de contexto largo; no se han medido otros idiomas ni otras tareas.
- No es un modelo autonomo: no puede usarse sin el modelo objetivo Inkling-2-Mini ni fuera del ecosistema MLX/oMLX.
- El nombre del fichero (`long_trunk.safetensors`) proviene de su primer uso con enrutado por longitud y puede resultar confuso si se carga como unico drafter.
- Al ser un drafter, su calidad afecta a la tasa de aceptacion y al throughput, pero no a la calidad final del texto, que la determina el modelo objetivo.
- Sin datos publicados sobre sesgos, tasas de alucinacion o comportamiento fuera de los regimenes evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algr-net/Inkling-2-Mini-dspark-long-e51
- Modelo base: https://huggingface.co/intuit/Inkling-2-Mini-dspark
- Modelo objetivo: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo objetivo cuantizado: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ4e-mtp
- Kernels de decodificacion: https://github.com/dkrisman/inkling-kernels
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
