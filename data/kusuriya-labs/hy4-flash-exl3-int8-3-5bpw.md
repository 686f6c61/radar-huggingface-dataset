# kusuriya-labs/Hy4-flash-EXL3-INT8-3.5bpw

## Resumen

Hy4-flash-EXL3-INT8-3.5bpw es una cuantizacion derivada del modelo Tencent Hy4-flash, publicada por kusuriya-labs. Se trata de un checkpoint de comparacion que, segun su propia model card, no alcanzo los criterios de aceptacion del autor y fue sustituido por la variante de 4 bpw. El modelo base, Hy4-flash, es un modelo de Tencent de aproximadamente 98.700 millones de parametros, del que esta version cuantiza unicamente la parte textual, dejando fuera vision y el modulo DFly.

La cuantizacion emplea el formato EXL3-INT8 mul24 con un esquema mixto de 3 y 4 bits en las capas de expertos: 10.931 expertos a 3 bits y 10.061 a 4 bits, mientras que el resto de lineales del decoder se mantienen a 4 bits y el lm_head a 6 bits. El promedio de codigo del decoder es de 3,499996 bpw y el almacenamiento real de las lineales cuantizadas es de 3,520701 bpw. Los embeddings Engram se convierten a FP8 E4M3 con escalas BF16, y routers y normalizaciones conservan su precision original.

Su relevancia es limitada y de caracter tecnico: sirve como referencia para evaluar el impacto del esquema mixto 3/4 bits frente a la version aceptada de 4 bpw, pero no esta pensado para produccion. Requiere una implementacion especifica de shelf (PR #39, sin fusionar a fecha de 25 de noviembre de 2026) y no puede cargarse con Transformers de forma aislada. El repositorio sera eliminado tras el 31 de diciembre de 2026, al haberse consolidado en el repositorio unificado `kusuriya-labs/Hy4-flash-EXL3-INT8` bajo la revision `3.5bpw`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos (MoE) segun el modelo base Hy4-flash; detalles completos no disponibles |
| Parametros totales | 98.691.493.157 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8 mul24; mezcla 3/4 bits en expertos (10.931 a 3 bits, 10.061 a 4 bits), 4 bits en el resto de lineales del decoder, 6 bits en lm_head; Engram en FP8 E4M3 con escalas BF16; embed_tokens en Int8W32 (grupo 32, escalas FP16) |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License 1.0 (no equivalente a Apache 2.0) |
| Formato de pesos | safetensors (EXL3); requiere runtime shelf |

## Arquitectura y entrenamiento

El modelo base es Tencent Hy4-flash, del que esta ficha no dispone de detalles de arquitectura mas alla de la presencia de capas de expertos (MoE) y de un modulo de embeddings denominado Engram. La cuantizacion no reentrena el modelo: se aplica sobre el revision `d88c9dfd96ba4f2e6b92adba0b8e8f1c8696f959` del modelo original mediante las herramientas `tools/hy4_flash` de `rocm_exl3_forme`, y se documenta en `conversion_report.json`, `mixed_plan.json` y el index del repositorio.

La calibracion utilizo 128 filas de 1024 tokens procesadas con el tokenizer de Hy4 sobre el corpus mixto estandar de EXL3 (c4, code, multilingual, technical, wiki, tiny y tokens aleatorios). El esquema mixto asigna 3 bits a 10.931 expertos y 4 bits a 10.061, con el resto de lineales cuantizadas a 4 bits y el lm_head a 6 bits. Los tensores de datos suman 134.017.854.504 bytes (aproximadamente 124,82 GiB), excluyendo vision y DFly. No se ha realizado ningun ajuste fino ni evaluacion de calidad (PPL u otras) sobre esta variante.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Hy4-flash, en la medida en que la cuantizacion los preserve; no se han publicado evaluaciones de calidad de esta variante.
- Soporte de decodificacion especulativa mediante el drafter DFly2, aunque el drafter utilizado en las mediciones es el de 4 bpw y no existe uno re-cuantizado especifico para 3,5 bpw.
- Capacidades multimodales (vision) no incluidas en este checkpoint.
- Soporte de tool calling, agentes, modo thinking o capacidades multilingues: no disponible en la informacion proporcionada.
- Carga unicamente a traves de la implementacion shelf (PR #39, sin fusionar a 25 de noviembre de 2026); Transformers por si solo no puede cargar estos pesos.

## Casos de uso

- Comparacion de esquemas de cuantizacion: sirve para medir la degradacion de logits y de velocidad entre un esquema mixto 3/4 bits y el de 4 bits aceptado, usando el mismo corpus de calibracion y el mismo runtime.
- Validacion de implementaciones de EXL3 en hardware AMD: las mediciones publicadas se hicieron con EP=3 sobre una R9700 y dos V620, por lo que el checkpoint es util para reproducir y contrastar el rendimiento de shelf en esa configuracion.
- Pruebas de decodificacion especulativa: permite evaluar la tasa de aceptacion de candidatos del drafter DFly2 (1,37 candidatos por verificacion frente a 2,85 en 4 bpw) en un escenario de menor precision.
- Investigacion sobre cuantizacion mixta de MoE: el desglose de expertos a 3 y 4 bits y el tratamiento diferenciado de lm_head y Engram ofrecen un caso de estudio concreto para analizar el impacto de la asignacion de bits por modulo.
- Verificacion de equivalencia funcional: la model card reporta coincidencia entre generacion normal y generacion greedy con DFly para 256 tokens, lo que permite usar el checkpoint en pruebas de regresion de runtimes de inferencia.
- Entornos de investigacion con hardware AMD y tolerancia a precision reducida: util para experimentar con cargas de ~125 GiB en configuraciones multi-GPU sin requisitos de calidad estrictos.

## Benchmarks y rendimiento

| Metrica | 3.5 bpw | 4 bpw (referencia) |
|---|---|---|
| Prefill pp2048 | 641,54 tok/s | no disponible |
| Decode con DFly2 | 25,06 tok/s | 50,65 tok/s |
| Candidatos aceptados por verificacion DFly2 | 1,37 | 2,85 |
| L2 relativo de logits finales frente a CPU | 0,153211 | 0,151771 (control de orden de acumulacion CPU) |
| Diferencia frente al control CPU | 0,00144 | no aplica |

Mediciones realizadas con una build de desarrollo no fusionada con soporte para Hy4, en EP=3 (una R9700 y dos V620). No se han publicado resultados de PPL ni de benchmarks de calidad. La velocidad depende de la carga de trabajo.

## Requisitos de hardware

- VRAM estimada: los tensores de datos suman 134.017.854.504 bytes (unos 124,82 GiB); se necesita un total de memoria agregada superior a esa cifra para cargar los pesos.
- GPU: las mediciones publicadas usan una Radeon R9700 junto a dos Radeon V620 (EP=3), entorno AMD ROCm; no hay datos de rendimiento en GPU NVIDIA.
- GPU de consumo: no cabe en una unica GPU de consumo; requiere multiples GPU o agregacion de memoria.
- Despliegue: exclusivamente mediante la implementacion shelf (PR #39, sin fusionar); no compatible con Transformers de forma aislada. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: 641,54 tok/s en prefill pp2048 y 25,06 tok/s en decode con DFly2 en la configuracion citada; el objetivo de 40 tok/s en decode no se alcanzo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| Hy4-flash-EXL3-INT8-3.5bpw (este) | 98.691.493.157 | no disponible | EXL3 mixta 3/4 bits | Tencent Hy License 1.0 | Checkpoint de comparacion, no aceptado |
| Hy4-flash-EXL3-INT8-4bpw | mismo modelo base | no disponible | EXL3 4 bits | Tencent Hy License 1.0 | Version aceptada por el autor |
| Hy4-flash (base) | mismo modelo base | no disponible | BF16 original | Tencent Hy License 1.0 | Modelo original de Tencent |

No se dispone de datos de benchmarks de calidad ni de contexto para establecer comparaciones con alternativas de otros autores.

## Limitaciones y advertencias

- Checkpoint explicitamente marcado como no aceptado: no alcanzo el objetivo de 40 tok/s en decode ni el criterio de logits (L2 relativo 0,153211 frente a 0,151771 del control CPU).
- Sin evaluacion de calidad: no se han realizado pruebas de PPL ni de benchmarks, por lo que se desconoce la degradacion real frente al modelo base o a la version de 4 bpw.
- Dependencia de software no fusionado: requiere shelf PR #39; Transformers no puede cargar los pesos, lo que limita su uso en produccion.
- Repositorio en retirada: sera eliminado tras el 31 de diciembre de 2026; las descargas nuevas deben hacerse desde `kusuriya-labs/Hy4-flash-EXL3-INT8` con `--revision 3.5bpw`.
- Sin drafter especifico: no existe un DFly2 re-cuantizado para 3,5 bpw; las mediciones usan el drafter de 4 bpw, lo que afecta a la tasa de aceptacion.
- Sin vision ni DFly incluidos en los pesos.
- Licencia restrictiva: Tencent Hy License 1.0, no Apache 2.0; la seccion 10 exige licencia escrita adicional para negocios MaaS con ingresos anuales superiores a 50 millones de USD o mas de 100 millones de usuarios activos mensuales, con excepcion para uso interno segun la seccion 10.3. La redistribucion exige incluir la licencia, indicar cambios y mantener avisos.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben asumirse los del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kusuriya-labs/Hy4-flash-EXL3-INT8-3.5bpw
- Repositorio unificado: https://huggingface.co/kusuriya-labs/Hy4-flash-EXL3-INT8/tree/3.5bpw
- Version aceptada de 4 bpw: https://huggingface.co/kusuriya-labs/Hy4-flash-EXL3-INT8-4bpw
- Drafter DFly2 para 4 bpw: https://huggingface.co/kusuriya-labs/Hy4-flash-DFly-EXL3-INT8-4bpw
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Implementacion shelf (PR #39): https://github.com/kusuriya-labs/shelf/pull/39
- Repositorio shelf: https://github.com/kusuriya-labs/shelf
