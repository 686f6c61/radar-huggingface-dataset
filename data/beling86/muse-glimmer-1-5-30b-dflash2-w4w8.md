# Beling86/Muse-Glimmer-1.5-30B-DFlash2-W4W8

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-W4W8 es una cuantizacion W4/W8 simetrica en formato Marlin (`auto_round:auto_gptq`, `group_size=128`) del modelo borrador `DFlash2DraftModel` de `meta-models/Muse-Glimmer-1.5-30B-assistant`, publicada por el usuario Beling86. Se trata de un modelo auxiliar de decodificacion especulativa, no de un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo objetivo (en este caso la variante W8A8-INT8 del mismo autor) valida, acelerando la inferencia sin alterar la distribucion final.

El artefacto pesa 2,089 GiB, un 59,5 % menos que los 5,16 GiB en BF16 de referencia, y esta preparado para ejecutarse en vLLM sobre GPUs sm80 (Ampere) mediante kernels Marlin. La cuantizacion se evaluo y alineo con QAT frente a `Beling86/Muse-Glimmer-1.5-30B-W8A8-INT8`, manteniendo una tasa de aceptacion codiciosa (`al_greedy`) de 3,348 frente a 3,391 en BF16, una perdida de solo 0,043.

Su relevancia practica es acotada pero concreta: permite desplegar decodificacion especulativa de bajo coste en memoria en GPUs de gama media con compute capability 8.0, reduciendo la huella del borrador a unos 2 GiB. La licencia es Apache 2.0 y el formato de pesos es safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DFlash2DraftModel` (modelo borrador de decodificacion especulativa, base Qwen3) |
| Parametros totales | 780.401.664 segun metadatos del Hub (el nombre comercial indica 30B, correspondiente al modelo asistido, no al borrador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4 g128 simetrica (Marlin) y W8 g128 simetrica (Marlin); capas residuales en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,2 GB) |

## Arquitectura y entrenamiento

El modelo es un borrador (`DFlash2DraftModel`) para decodificacion especulativa construido sobre la familia Qwen3. La arquitectura del borrador incluye proyecciones de atencion `q_proj`, `k_proj`, `v_proj`, `o_proj`, modulos convolucionales (`attention_conv`, `mlp_conv`), un `candidate_selector` y capas MLP con `gate_proj`, `up_proj` y `down_proj`. El mapa de precision aplicado es asimetrico por tipo de capa: los MLP de las capas 0 a 4 se cuantizan a W4 g128 simetrica, `fc` y `o_proj` de las capas 0 a 4 a W8 g128 simetrica, y las proyecciones q/k/v, las convoluciones, el selector de candidatos y las normalizaciones se mantienen en BF16 por compatibilidad con vLLM.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La cuantizacion se realizo con AutoRound (`auto_round:auto_gptq`) y se alineo mediante QAT frente a la variante W8A8-INT8, lo que explica la baja degradacion en la tasa de aceptacion. El bloque de evaluacion emplea `block_size=16` sobre 256 bloques reservados (held-out).

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa en vLLM.
- Integracion con el modelo objetivo `Muse-Glimmer-1.5-30B-assistant` (y su variante W8A8-INT8) para acelerar la inferencia.
- Ejecucion con kernels Marlin en GPUs sm80 (Ampere) y superiores.
- Soporte de cuantizacion mixta W4/W8 con `group_size=128` simetrico.
- No es un modelo de proposito general: no se documentan capacidades de chat, codigo, matematicas, vision, tool calling ni agentes.
- Soporte multilingue: no disponible.

## Casos de uso

- Aceleracion de inferencia en produccion: el borrador propone tokens candidatos que el modelo objetivo valida en bloque (`block_size=16`), reduciendo el numero de pasos de decodificacion del modelo de 30B y, por tanto, la latencia por token generado.
- Despliegue en GPUs Ampere de gama media: al ocupar 2,089 GiB en lugar de 5,16 GiB en BF16, el borrador cabe junto al modelo objetivo en tarjetas con 24 GB (RTX 3090, A10) donde la version BF16 no dejaria margen.
- Servicio de chat de baja latencia: combinado con la variante W8A8-INT8 del modelo objetivo, permite servir conversaciones interactivas con menor tiempo hasta el primer token y mayor throughput por GPU.
- Evaluacion comparativa de cuantizaciones: el artefacto sirve como referencia reproducible para medir el impacto de W4/W8 en la tasa de aceptacion (`al_greedy` de 3,348 frente a 3,391 en BF16).
- Pipelines de investigacion sobre decodificacion especulativa: permite experimentar con distintos `block_size` y politicas de aceptacion sin necesidad de reentrenar el borrador.
- Reduccion de coste en clusters de inferencia: al disminuir la huella del borrador un 59,5 %, se libera memoria para aumentar el tamano de lote o la longitud de contexto del modelo objetivo en el mismo hardware.

## Benchmarks y rendimiento

| Metrica | W4W8 (este modelo) | BF16 | Delta |
|---|---|---|---|
| Tamano | 2,089 GiB | 5,16 GiB | -59,5 % |
| `al_greedy` (block_size=16, 256 bloques) | 3,348 | 3,391 | -0,043 |

Aceptacion por posicion (primeras 8 posiciones): 63,7 %, 45,3 %, 36,3 %, 26,2 %, 24,2 %, 22,7 %, 16,8 % y 18,4 %.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es un borrador de decodificacion especulativa y no un modelo generativo evaluado de forma autonoma.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GiB para los pesos del borrador; hay que sumar la memoria del modelo objetivo y la cache KV.
- GPUs recomendadas: sm80 o superior por el requisito de kernels Marlin (A100, A10, A30, RTX 3090, RTX 4090, H100).
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090 (24 GB), siempre que el modelo objetivo y la cache KV quepan en el resto de la memoria.
- Opciones de despliegue: vLLM con soporte de `DFlash2DraftModel`; no se documenta compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la ganancia depende del modelo objetivo, del `block_size` y de la tasa de aceptacion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DFlash2-W4W8 | 780.401.664 (metadatos) | W4/W8 Marlin g128 | 2,089 GiB | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-DFlash2 (BF16) | no disponible | BF16 | 5,16 GiB | Apache 2.0 | Referencia del autor |
| Muse-Glimmer-1.5-30B-W8A8-INT8 | no disponible | W8A8 INT8 | no disponible | Apache 2.0 | Hugging Face (Beling86) |

No se dispone de datos de otros borradores de decodificacion especulativa comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo borrador: no debe usarse como modelo generativo autonomo, ya que su salida son candidatos que requieren validacion por el modelo objetivo.
- La tasa de aceptacion depende del modelo objetivo; los valores publicados (3,348) se midieron contra `Muse-Glimmer-1.5-30B-W8A8-INT8` y pueden variar con otros objetivos.
- Requiere kernels Marlin y GPUs sm80 o superiores; no funciona en arquitecturas anteriores ni en backends sin soporte de `DFlash2DraftModel`.
- El numero de parametros de los metadatos del Hub (780.401.664) no coincide con el nombre comercial (30B), que corresponde al modelo asistido; hay que verificar la configuracion antes de dimensionar el despliegue.
- No se documentan idiomas soportados ni evaluaciones de sesgo o alucinacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B-assistant`.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/Muse-Glimmer-1.5-30B-DFlash2-W4W8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Variante W8A8-INT8 de referencia: https://huggingface.co/Beling86/Muse-Glimmer-1.5-30B-W8A8-INT8
