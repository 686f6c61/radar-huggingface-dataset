# algr-net/Inkling-2-Mini-dspark-long-algr

## Resumen

Inkling-2-Mini-dspark-long-algr es un fine-tune del drafter de decodificación especulativa DSpark de Intuit (`intuit/Inkling-2-Mini-dspark`), que a su vez actúa como modelo borrador para el modelo objetivo `thinkingmachines/Inkling-2-Mini`. Lo desarrolla el usuario algr-net y su propósito es muy concreto: servir como "trunk" (rama) de borrador especializada en prompts largos, de 1.024 tokens o más, dentro de un pipeline de decodificación especulativa sobre Apple Silicon con MLX.

El checkpoint no es un modelo generativo autónomo, sino un componente de aceleración de inferencia. Se integra en el ecosistema `inkling-kernels` (kernels de decodificación para `mlx-community/Inkling-2-Mini-oQ4e-mtp` sobre oMLX 0.8.4) y se enruta únicamente para peticiones largas; los prompts cortos siguen usando el drafter original de Intuit. El repositorio pesa 0,6 GB y contiene un único fichero de pesos en bf16.

La relevancia es acotada pero clara para quien opera Inkling-2-Mini en hardware Apple: mejoras medidas de hasta +3,6 % en tokens por segundo en el benchmark de producción con contexto largo, y una tasa de aceptación por posición de borrador que sube del 54,5 % al 58,0 % en secuencias largas retenidas. Es un artefacto de optimización, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa (3 capas de borrador, cabeza Markov, fuse weight, mask embedding, norm); derivado de la arquitectura DSpark/MTP de Inkling-2-Mini |
| Parametros totales | no disponible (el repo contiene 54 tensores, 0,64 GB en bf16) |
| Parametros activos | no disponible |
| Longitud de contexto | Entrenado y enrutado para prompts de 1.024 tokens o más (umbral configurable) |
| Tipos de cuantizacion | Entrenado con quantization-aware training a través de la cuantización 4-bit usada en producción; pesos publicados en bf16 |
| Idiomas soportados | no disponible oficialmente; los datos de entrenamiento son inglés (ediciones de código y prosa de contexto largo) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`long_trunk.safetensors`, bf16, 54 tensores) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa con la misma estructura que el `mtp.safetensors` de Intuit: fuse weight, mask embedding, tres capas de borrador, cabeza Markov y normalización. La cabeza Markov se mantiene sin cambios respecto al drafter original. La innovación principal es que las capas de borrador se entrenaron con quantization-aware training atravesando la cuantización 4-bit que se usa en producción, de modo que el borrador ve durante el entrenamiento la misma distribución de pesos cuantizados que encontrará en inferencia.

Los datos de entrenamiento son secuencias generadas por el propio Inkling-2-Mini sobre oMLX 0.8.4, almacenando por token las top-64 log-probabilidades del siguiente token del modelo objetivo. El corpus consta de 340 secuencias de contexto largo (prompts de los corpora incluidos en oMLX) y 1.200 prompts de edición de código en inglés sobre ficheros fuente de paquetes Python y C/C++ de código abierto (mediana de 4,3k tokens de prompt). La función de pérdida combina 0,85 de variación total contra el top-32 del objetivo, 0,10 de KL y 0,15 de calibración (para evitar que la entropía del drafter caiga por debajo de la del objetivo). Se entrenaron las posiciones de borrador 1-3, con los datos largos ponderados 2x, durante 10.000 pasos.

## Capacidades

- Generación de borradores de tokens para decodificación especulativa: propone tokens candidatos que el modelo objetivo Inkling-2-Mini verifica, acelerando la decodificación.
- Especialización en prompts largos: entrenado específicamente para peticiones de 1.024 tokens o más.
- Especialización en edición de código: parte del corpus de entrenamiento son ediciones de código en inglés sobre Python y C/C++.
- Integración con enrutado por umbral: soporta configuración vía `INKLING_DSPARK_LONG_WEIGHTS=1024:<path>` para fijar umbral y ruta.
- Operación en MLX sobre Apple Silicon: diseñado para los kernels de `inkling-kernels` y oMLX 0.8.4.
- No soporta tool calling, agentes, visión, audio ni modo thinking de forma autónoma: es un componente interno de inferencia.

## Casos de uso

- Aceleración de inferencia con contexto largo en Apple Silicon: desplegar Inkling-2-Mini en un Mac con oMLX 0.8.4 y enrutar las peticiones de 1.024+ tokens a este drafter para obtener hasta +3,6 % de tokens por segundo en el benchmark de producción.
- Asistentes de edición de código con repositorios grandes: los prompts de edición de código de mediana 4,3k tokens se benefician de la tasa de aceptación mejorada (72,0 % frente a 69,1 % en secuencias de código retenidas), útil en herramientas de refactorización asistida.
- Procesamiento de documentos largos en local: resúmenes o extracción sobre textos que superan el umbral de 1.024 tokens, donde la rama larga del drafter rinde mejor que el drafter original.
- Pipelines de CI/CD con verificación de código: integrar el modelo como parte del stack de inferencia para tareas de análisis o generación de parches sobre ficheros fuente extensos.
- Investigación en decodificación especulativa: servir como referencia reproducible (entrada E51 de `NOTES.md` en inkling-kernels) para estudiar quantization-aware training en drafters y enrutado por longitud de prompt.
- Despliegue con enrutado selectivo: mantener el drafter de Intuit para prompts cortos y este checkpoint para largos, configurando el umbral con `INKLING_DSPARK_LONG_WEIGHTS` para equilibrar latencia y throughput según la carga.

## Benchmarks y rendimiento

Resultados publicados por el autor (Apple M5 Ultra, oMLX 0.8.4 con inkling-kernels). Aceptación media por posición de borrador en secuencias retenidas offline:

| Metrica | Drafter de Intuit | Este checkpoint |
|---|---|---|
| Aceptación, contexto largo (54 secuencias) | 54,5 % | 58,0 % |
| Aceptación, código (90 secuencias) | 69,1 % | 72,0 % |

Resultados en vivo, con brazos intercalados y rotados, frente al drafter de Intuit:

| Escenario | Mejora |
|---|---|
| Prompts de contexto largo | +3,0 % tok/s (±1,3), a partir de +2,3 % tokens por ciclo |
| Ediciones de 4.096 tokens | +1,5 % (±2,1) |
| Benchmark de producción, contexto largo | 162,8 vs 157,2 tok/s (+3,6 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es un generador autónomo sino un drafter.

## Requisitos de hardware

- VRAM/unified memory: el fichero de pesos ocupa 0,64 GB en bf16; el consumo real depende del modelo objetivo Inkling-2-Mini y de la cuantización 4-bit usada en producción.
- GPU recomendadas: Apple Silicon; las mediciones se hicieron en un Apple M5 Ultra.
- Cabe en GPU consumer: sí, en equipos Apple Silicon con memoria unificada suficiente para alojar también el modelo objetivo; no está pensado para GPU NVIDIA.
- Opciones de despliegue: MLX con oMLX 0.8.4 y los kernels de `inkling-kernels`; el launcher `examples/omlx-inkling.sh` localiza el fichero en `$INKLING_WEIGHTS/Inkling-2-Mini-dspark-long-algr/long_trunk.safetensors` (por defecto `~/models-intuit`).
- Latencia y throughput: 162,8 tok/s en el benchmark de producción con contexto largo frente a 157,2 tok/s del drafter original, en Apple M5 Ultra.
- Nota: oMLX estándar no enruta por petición; se requiere el launcher de inkling-kernels o configuración manual del umbral.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto de uso | Aceptación (largo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-dspark-long-algr | Drafter especializado en prompts largos | 1.024+ tokens | 58,0 % | Apache-2.0 | Hugging Face (algr-net) |
| intuit/Inkling-2-Mini-dspark | Drafter general DSpark | Todos los prompts | 54,5 % | Apache-2.0 | Hugging Face (intuit) |
| thinkingmachines/Inkling-2-Mini | Modelo objetivo | no disponible | no aplica | no disponible | Hugging Face (thinkingmachines) |

No se dispone de datos sobre otros drafters comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo se midió como trunk enrutado para prompts de 1.024+ tokens con la depth gate de inkling-kernels; no se midió como reemplazo general del drafter de Intuit.
- Los datos de entrenamiento son ediciones de código en inglés y prosa de contexto largo; otros idiomas y tareas no se midieron.
- No es un modelo generativo autónomo: no debe usarse directamente para generar texto, responder preguntas ni tareas de agente.
- Dependencia estricta del ecosistema MLX/oMLX 0.8.4 e inkling-kernels; oMLX estándar no enruta por petición.
- El rendimiento depende del modelo objetivo y de su cuantización 4-bit; cambios en el objetivo pueden degradar la tasa de aceptación.
- Los resultados publicados provienen de un único entorno (Apple M5 Ultra) y de mediciones del propio autor; no hay validación independiente.
- Licencia Apache-2.0 permite uso comercial, pero al ser una versión modificada del drafter de Intuit conviene conservar los avisos de atribución correspondientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/algr-net/Inkling-2-Mini-dspark-long-algr
- Modelo base: https://huggingface.co/intuit/Inkling-2-Mini-dspark
- Modelo objetivo: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pesos cuantizados del objetivo: `mlx-community/Inkling-2-Mini-oQ4e-mtp` (referenciado en la model card)
- Repositorio de kernels: https://github.com/dkrisman/inkling-kernels
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
