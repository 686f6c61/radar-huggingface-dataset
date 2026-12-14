# fussraider/Qwen4-35B-A3B-MTP-Tuned

## Resumen

Qwen4-35B-A3B-MTP-Tuned es un conjunto de pesos de reemplazo para la cabeza de prediccion multi-token (MTP) del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario fussraider. No se trata de un modelo independiente: unicamente sustituye la cabeza borrador (draft) que se emplea en decodificacion especulativa, dejando intacto el modelo principal. Su proposito es acelerar la generacion incrementando la tasa de aceptacion de tokens especulados, sin alterar la calidad del modelo base.

El ajuste se ha realizado mediante autodestilacion sobre aproximadamente 13.300 dialogos sinteticos, mayoritariamente en ruso con algo de ingles y codigo, generados por el propio Qwen4-35B-A3B con el razonamiento desactivado. Se entrenaron 52 millones de parametros partiendo de la cabeza de la version inicial (3 de diciembre de 2026), con un rollout de borrador de 5 pasos.

La relevancia de esta publicacion es practica: en las pruebas del autor, la cabeza ajustada es aproximadamente un 30% mas rapida que la de la version inicial en ruso, ingles y codigo, y supera ligeramente a la actualizacion oficial "1207" en ruso (hasta un 16% en algunos prompts), aunque en ingles y codigo las diferencias son cercanas al ruido estadistico. El repositorio ocupa solo 0,3 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de prediccion multi-token (MTP) para decodificacion especulativa sobre Qwen4-35B-A3B (MoE) |
| Parametros totales | 52 millones entrenados (26 tensores `mtp.*`); el modelo base no se incluye |
| Parametros activos | no disponible (depende del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | Pesos en BF16 y FP32; probado con pesos NVFP4 del checkpoint base y cache KV int8 |
| Idiomas soportados | Ruso (principal), ingles; codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`mtp-tuned.safetensors` BF16 de 104 MB; `mtp-tuned-fp32.safetensors` FP32 de 208 MB) |

## Arquitectura y entrenamiento

El artefacto no es un transformer completo, sino un subconjunto de 26 tensores correspondientes a la cabeza MTP del modelo Qwen4-35B-A3B, que es un modelo de mezcla de expertos (MoE) segun los tags del repositorio. La cabeza MTP actua como modelo borrador en decodificacion especulativa: predice varios tokens por paso y el modelo principal los verifica en paralelo, aceptando los que coinciden. El repositorio incluye un script `apply_mtp.py` que inserta los tensores en copias de los shards del checkpoint que los contienen.

El entrenamiento consistio en autodestilacion: la cabeza aprendio a predecir las propias respuestas del modelo base a partir de los estados ocultos registrados en vLLM. Se usaron unos 13.300 dialogos sinteticos (prompts y respuestas generados por Qwen4-35B-A3B con razonamiento desactivado), principalmente en ruso con algo de ingles y codigo. Se entrenaron 52 millones de parametros partiendo de la cabeza de la version inicial, con un rollout de borrador de 5 pasos. Cinco tensores MTP (2 tensores empaquetados de expertos MoE y 3 tensores de indexador de atencion) no se entrenaron y deben provenir de la version inicial, no de la actualizacion "1207".

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa con la cabeza MTP; no genera contenido por si misma.
- Mejora de la tasa de tokens de salida en ruso, ingles y codigo respecto a la cabeza de la version inicial.
- Compatibilidad con configuracion de 4 tokens borrador en vLLM (`--speculative-config '{"method":"mtp","num_speculative_tokens":4}'`).
- Funciona con razonamiento activado o desactivado (los datos de entrenamiento se generaron con razonamiento desactivado).
- Distribucion de pesos en BF16 para inferencia y FP32 para reentrenamiento posterior.
- No aporta capacidades nuevas de tool calling, vision ni audio; estas dependen del modelo base.

## Casos de uso

- Servicio de inferencia en produccion con vLLM: sustituir la cabeza MTP del checkpoint base por esta version para elevar el throughput de tokens por segundo en despliegues existentes de Qwen4-35B-A3B, sin reentrenar el modelo principal.
- Asistentes conversacionales en ruso: el mayor incremento de velocidad se observa en prompts en ruso (hasta +40% frente a la cabeza inicial), por lo que encaja en aplicaciones de atencion al cliente o generacion de textos largos en ese idioma.
- Generacion de codigo asistida: mejora del orden del 3-31% en prompts de codigo, util en IDE o pipelines de CI/CD que invocan el modelo base con decodificacion especulativa.
- Despliegue en hardware limitado: al acelerar la decodificacion, reduce el tiempo de respuesta en configuraciones con GPUs modestas (probado en 2x Tesla V100 de 16 GB con pesos NVFP4 y cache KV int8).
- Experimentacion en investigacion sobre decodificacion especulativa: el repositorio incluye pesos FP32 y el script de aplicacion, lo que facilita reproducir el ajuste o continuar el entrenamiento.
- Optimizacion de costes en endpoints de inferencia: un mayor throughput por GPU permite atender mas peticiones con la misma infraestructura, especialmente en cargas dominadas por generacion de texto en ruso.
- Evaluacion comparativa de cabezas MTP: permite contrastar el rendimiento de la cabeza ajustada frente a la inicial y la "1207" en un mismo despliegue.

## Benchmarks y rendimiento

Los datos proceden de las pruebas del autor: tokens de salida por segundo, una peticion a la vez, 2x Tesla V100 de 16 GB, fork de vLLM para V100, pesos NVFP4, cache KV int8, hasta 512 tokens, cinco prompts, por lo que son indicativos.

Frente a la cabeza de la version inicial (decodificacion greedy, 3 tokens borrador):

| Prompt | Cabeza inicial | Esta cabeza | Ganancia |
|---|---|---|---|
| Relato en ruso | 145 | 185 | +28% |
| Explicacion de hipoteca en ruso | 199 | 278 | +40% |
| Resumen de historia en ruso | 152 | 205 | +35% |
| Funcion Python (prompt en ruso) | 215 | 281 | +31% |
| Explicacion en ingles | 205 | 268 | +31% |

Frente a la cabeza oficial "1207" (4 tokens borrador, top_k 20, top_p 0.95, 8 semillas por prompt, 4 en la fila de razonamiento):

| Prompt | Cabeza 1207 | Esta cabeza | Diferencia |
|---|---|---|---|
| Relato en ruso, T=0.5 | 137 | 159 | +16% |
| Historia en ruso, T=0.5 | 160 | 184 | +15% |
| Hipoteca en ruso, T=0.5 | 245 | 256 | +4% |
| Funcion Python (prompt en ruso), T=0.5 | 279 | 286 | +3% |
| Explicacion en ingles, T=0.5 | 218 | 221 | +1% |
| Los cinco, T=0.5 | 194 | 211 | +9% |
| Los cinco, T=1.0 | 190 | 204 | +7% |
| Los cinco, razonamiento alto, T=0.5 | 191 | 189 | -1% |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del modelo base Qwen4-35B-A3B; la cabeza anade solo 104 MB en BF16 o 208 MB en FP32.
- Configuracion probada por el autor: 2x Tesla V100 de 16 GB con pesos NVFP4 y cache KV int8.
- GPUs recomendadas: no disponible de forma especifica; el modelo base requiere GPUs de clase数据中心 (A100, H100) o consumer de gama alta segun cuantizacion.
- Cabe en consumer GPU: no confirmado para el modelo base completo; la cabeza en si es minima.
- Opciones de despliegue: vLLM con soporte MTP (probado con un fork para V100); otros motores no probados.
- Latencia y throughput estimados: entre 159 y 286 tokens/s en las pruebas del autor segun prompt e idioma.

## Comparativa con modelos similares

| Aspecto | Qwen4-35B-A3B-MTP-Tuned | Cabeza MTP inicial (3 dic 2026) | Cabeza MTP oficial 1207 |
|---|---|---|---|
| Tipo | Cabeza MTP ajustada | Cabeza MTP original | Cabeza MTP actualizada |
| Parametros entrenados | 52 M (26 tensores) | no disponible | no disponible |
| Velocidad en ruso | +28% a +40% vs inicial | referencia | +4% a +16% por debajo |
| Velocidad en ingles/codigo | +1% a +31% vs inicial | referencia | practicamente igual |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Disponibilidad | Hugging Face (fussraider) | integrada en el modelo base | integrada en el modelo base |

## Limitaciones y advertencias

- No es un modelo independiente: solo funciona aplicado sobre un checkpoint de Qwen4-35B-A3B.
- Los cinco tensores MTP no entrenados deben provenir de la version inicial (3 de diciembre de 2026); mezclarlos con los de la actualizacion "1207" no se ha probado.
- Solo se ha validado con RadixArk/Qwen4-35B-A3B-NVFP4 (revision 7d83fac3); los checkpoints oficiales BF16/FP8 no se han probado.
- Las pruebas de velocidad usan solo cinco prompts y un hardware concreto (2x V100), por lo que los numeros son indicativos y pueden no reproducirse.
- En ingles, codigo y razonamiento las diferencias frente a la cabeza "1207" son cercanas al ruido; con razonamiento alto el rendimiento es ligeramente inferior (-1%).
- El entrenamiento se hizo con razonamiento desactivado; el comportamiento con razonamiento activado no esta optimizado.
- Sesgos y riesgo de alucinacion: no documentados para esta cabeza; hereda los del modelo base.
- Uso comercial permitido bajo Apache 2.0, con la unica modificacion de los 26 tensores MTP reentrenados.

## Enlaces

- Hugging Face: https://huggingface.co/fussraider/Qwen4-35B-A3B-MTP-Tuned
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint probado: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
