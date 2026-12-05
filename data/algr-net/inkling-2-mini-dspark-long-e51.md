# algr-net/Inkling-2-Mini-dspark-long-e51

## Resumen

Inkling-2-Mini DSpark long-prompt trunk (E51) es un ajuste fino del drafter de decodificación especulativa `intuit/Inkling-2-Mini-dspark`, que a su vez actúa como modelo borrador para el modelo objetivo `thinkingmachines/Inkling-2-Mini`. Lo desarrolla el usuario algr-net y su funcion es exclusiva: acelerar la decodificación especulativa en peticiones con prompts largos (de 1.024 tokens o mas), ambito en el que el drafter original de Intuit rinde peor. No es un modelo de proposito general ni un sustituto del drafter original, sino una "troncal larga" que se enruta selectivamente por umbral de longitud.

El checkpoint se distribuye en formato MLX (safetensors en bf16, 0,64 GB, 54 tensores) con la misma estructura que el `mtp.safetensors` de Intuit: peso de fusión, embedding de máscara, tres capas de borrador, cabeza de Markov y normalización. Está pensado para ejecutarse con los kernels de decodificación de `inkling-kernels` sobre oMLX 0.8.4, y su relevancia radica en que mejora la tasa de aceptación del drafter en contextos largos sin tocar el modelo objetivo ni el drafter de prompts cortos.

La licencia es Apache-2.0, heredada del drafter base y del modelo objetivo. El modelo no publica idiomas soportados ni pipeline, y sus datos de entrenamiento se limitan a edición de código en inglés y prosa de contexto largo, por lo que su validez fuera de ese dominio no está medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador (draft model) para decodificación especulativa, con 3 capas de borrador, cabeza de Markov y embedding de máscara; mismo layout que `mtp.safetensors` de Intuit |
| Parametros totales | no disponible (pesos en bf16 de 0,64 GB, 54 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado para prompts de 1.024 tokens o mas; umbral de enrutado configurable con `INKLING_DSPARK_LONG_WEIGHTS` |
| Tipos de cuantizacion | Entrenado con quantization-aware training a traves de cuantización 4-bit; pesos distribuidos en bf16 |
| Idiomas soportados | no disponible (datos de entrenamiento en inglés: edición de código y prosa de contexto largo) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), librería MLX |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa, no un modelo generativo completo. Mantiene la arquitectura del drafter de Intuit: tres capas de borrador, una cabeza de Markov sin cambios y un embedding de máscara, con un peso de fusión que integra el drafter con el modelo objetivo. La innovación principal es que las capas de borrador se entrenaron con quantization-aware training a traves de la cuantización 4-bit que se usa en producción, de modo que el borrador ve en entrenamiento la misma precisión que en inferencia.

Los datos de entrenamiento son secuencias generadas por el propio Inkling-2-Mini en oMLX 0.8.4, almacenando por token las top-64 log-probabilidades del modelo objetivo. Se usaron 340 secuencias de contexto largo (prompts de los corpus incluidos en oMLX) y 1.200 prompts de edición de código en inglés sobre archivos de paquetes Python y C/C++ de código abierto (mediana de 4,3k tokens de prompt). La función de pérdida combina 0,85 de variación total contra las top-32 del objetivo, 0,10 de KL y 0,15 de calibración (para evitar que la entropía del drafter caiga por debajo de la del objetivo). Se entrenaron las posiciones de borrador 1-3, con los datos largos ponderados 2x, durante 10.000 pasos.

## Capacidades

- Aceleración de decodificación especulativa en peticiones con prompts de 1.024 tokens o mas, mediante enrutado por umbral de longitud.
- Generación de borradores de tokens (drafting) para el modelo objetivo `thinkingmachines/Inkling-2-Mini`, con aceptación medida por posición de borrador.
- Integración con los kernels de decodificación de `inkling-kernels` sobre oMLX 0.8.4.
- Enrutado configurable: `INKLING_DSPARK_LONG_WEIGHTS=1024:<path>` permite fijar el umbral o la ruta del checkpoint.
- Especialización en edición de código en inglés y prosa de contexto largo.
- No soporta tool calling, agentes, visión ni audio por sí mismo: es un componente de aceleración, no un modelo de chat.

## Casos de uso

- Aceleración de asistentes de código con prompts largos: en peticiones de edición sobre archivos de mas de 1.024 tokens, el checkpoint se enruta como troncal larga y eleva la tasa de aceptación del drafter, reduciendo el coste por token generado.
- Edición de código en producción sobre archivos grandes: con prompts de mediana de 4,3k tokens, el modelo se entrenó específicamente para este escenario y mejora la aceptación en posiciones de borrador 1-3.
- Despliegue local en Apple Silicon: al ejecutarse con MLX sobre oMLX 0.8.4, permite acelerar la inferencia de Inkling-2-Mini en equipos con chip M5 Ultra sin infraestructura de GPU dedicada.
- Procesamiento de documentos largos: para resúmenes o transformaciones sobre prosa de contexto largo, el enrutado por umbral evita degradar los prompts cortos, que siguen usando el drafter de Intuit.
- Optimización de pipelines de generación por lotes: en cargas con prompts largos homogéneos, el checkpoint reduce el número de ciclos de verificación necesarios al aumentar los tokens aceptados por ciclo.
- Evaluación comparativa de drafters: sirve como referencia para medir el impacto del entrenamiento con quantization-aware training y del enrutado por longitud frente al drafter original.

## Benchmarks y rendimiento

Resultados publicados por el autor en Apple M5 Ultra con oMLX 0.8.4 e inkling-kernels. Aceptación media por posición de borrador en secuencias retenidas offline:

| Modelo | Long (54 secuencias) | Code (90 secuencias) |
|---|---|---|
| Drafter de Intuit | 54,5% | 69,1% |
| Este checkpoint | 58,0% | 72,0% |

Resultados en vivo, con brazos intercalados y rotados frente al drafter de Intuit:

| Escenario | Mejora |
|---|---|
| Prompts de contexto largo | +3,0% tok/s (±1,3), desde +2,3% tokens por ciclo |
| Ediciones de 4.096 tokens | +1,5% (±2,1) |
| Benchmark de producción (contexto largo) | 162,8 vs 157,2 tok/s (+3,6%) |

Los prompts cortos no se enrutan a este checkpoint. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0,64 GB para los pesos en bf16; el consumo real depende del modelo objetivo Inkling-2-Mini y de los kernels de decodificación.
- GPU recomendadas: el autor midió en Apple M5 Ultra; no se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, por tamano de pesos, aunque la librería MLX está orientada a Apple Silicon.
- Opciones de despliegue: MLX sobre oMLX 0.8.4 con `inkling-kernels` (lanzador `examples/omlx-inkling.sh`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 162,8 tok/s en contexto largo frente a 157,2 tok/s del drafter de Intuit en el benchmark de producción del autor.
- Descarga: `hf download algr-net/Inkling-2-Mini-dspark-long-e51 e51_long_trunk.safetensors --local-dir ~/models-intuit/long-trunk-e51`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Aceptación (long) | Licencia |
|---|---|---|---|---|---|
| Este checkpoint (E51) | Drafter de contexto largo | 0,64 GB bf16 | Prompts de 1.024+ tokens | 58,0% | Apache-2.0 |
| intuit/Inkling-2-Mini-dspark | Drafter base | no disponible | no disponible | 54,5% | Apache-2.0 |
| thinkingmachines/Inkling-2-Mini | Modelo objetivo | no disponible | no disponible | no aplica | Apache-2.0 |

No se dispone de datos de otros drafters comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo se midió como troncal enrutada para prompts de 1.024+ tokens con la puerta de profundidad de inkling-kernels; no se midió como sustituto general del drafter de Intuit.
- Los datos de entrenamiento son edición de código en inglés y prosa de contexto largo; otros idiomas y tareas no se midieron.
- oMLX estándar no enruta por petición: es necesario usar el lanzador de inkling-kernels o configurar `INKLING_DSPARK_LONG_WEIGHTS`.
- Dependencia fuerte de la versión de oMLX (0.8.4) y de los kernels de decodificación; cambios de versión pueden alterar el rendimiento.
- No es un modelo de chat ni de propósito general: no debe evaluarse con benchmarks de razonamiento o generación.
- La licencia Apache-2.0 permite uso comercial, pero el checkpoint es una versión modificada del drafter de Intuit y hereda sus condiciones.
- Las mejoras medidas son modestas (+3,0% tok/s en contexto largo) y con intervalos de confianza que en el caso de ediciones de 4.096 tokens incluyen el cero (±2,1).

## Enlaces

- Hugging Face: https://huggingface.co/algr-net/Inkling-2-Mini-dspark-long-e51
- Modelo base: https://huggingface.co/intuit/Inkling-2-Mini-dspark
- Modelo objetivo: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Kernels de decodificación: https://github.com/dkrisman/inkling-kernels
- Modelo cuantizado de referencia: https://huggingface.co/mlx-community/Inkling-2-Mini-oQ4e-mtp
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
