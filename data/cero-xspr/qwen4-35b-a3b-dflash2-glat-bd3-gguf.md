# Cero-XsPR/Qwen4-35B-A3B-DFlash2-GLAT-BD3-GGUF

## Resumen

Qwen4-35B-A3B-DFlash2-GLAT-BD3-GGUF es un repositorio de pesos borrador (*drafter*) experimentales para decodificacion especulativa del modelo Qwen4-35B-A3B, empaquetados en formato GGUF con cuantizacion Q8_0. Lo publica el usuario Cero-XsPR y contiene tres variantes de la arquitectura DFlash2: GLAT1 (5 capas), BD3 (5 capas con decodificacion en dos pasos) y NL8 (8 capas). El problema que resuelve es acelerar la generacion autoregresiva del modelo objetivo en GPUs AMD Radeon Pro VII (gfx906, 16 GiB HBM2) mediante un motor especifico.

Los drafter se han destilado a partir de Qwen/Qwen4-35B-A3B sobre una unica Radeon Pro VII con ROCm y el motor ruby-gfx906. Su interes es practico: la decodificacion especulativa permite aumentar el throughput de inferencia en hardware antiguo de AMD que no recibe soporte en los motores estandar. Segun el autor, para la distribucion cuantizada UD-IQ2_XXS, la variante GLAT1 obtiene 180,9 tok/s de media (189,9 tok/s con `--no-think`) y alcanza 4,07 tokens aceptados por ciclo con la variante original en la distribucion GSQ-RCO-IQ3_XXS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (drafter de decodificacion especulativa, estilo transformer bloque) |
| Parametros totales | no disponible (tamano del repo: 1,5 GB; 5 capas: 412 MB por archivo; 8 capas: 562 MB) |
| Parametros activos | no disponible (el modelo base Qwen4-35B-A3B es MoE, el drafter no) |
| Longitud de contexto | no disponible (en los ejemplos de uso se indica `--ctx 45056` para el modelo objetivo) |
| Tipos de cuantizacion | Q8_0 |
| Idiomas soportados | no disponibles (ingles y chino en la documentacion del repo) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Los pesos son drafter de bloques DFlash2 para el modelo objetivo Qwen4-35B-A3B. La arquitectura original procede de RadixArk y consta de cinco capas; el repositorio incluye tres variantes: GLAT1 (5 capas, decodificacion estandar), BD3 (5 capas con decodificacion en dos pasos, requiere `G9_DFLASH_BD3`) y NL8 (8 capas extendidas, no estandar, requiere un motor que soporte NL=1..16, ya que los motores convencionales fijan NL=5). Los pesos se destilaron con autodestilacion sobre la distribucion de cuantizacion UD-IQ2_XXS del modelo objetivo, en una sola AMD Radeon Pro VII (gfx906, 16 GiB HBM2) con ROCm y el motor ruby-gfx906.

El entrenamiento adapta el drafter a la distribucion cuantizada en lugar de la distribucion BF16: por ello GLAT1 rinde mejor que el drafter original 5L en UD-IQ2_XXS, mientras que en GSQ-RCO-IQ3_XXS (mas cercana a BF16) el original es ligeramente mas rapido. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Decodificacion especulativa para acelerar la inferencia de Qwen4-35B-A3B: el drafter propone multiples tokens por ciclo y el modelo objetivo los valida en paralelo.
- Funcionamiento en modo conversacional (`--chat`) y sin modo de razonamiento explicito (`--no-think`); el modelo objetivo admite etiquetas think.
- Compatibilidad de sustitucion directa (*drop-in*) para la variante GLAT1 de 5 capas con motores que soporten DFlash2 para Qwen4.
- BD3: decodificacion en bloque en dos pasos mediante la variable de entorno `G9_DFLASH_BD3`.
- NL8: variante extendida de 8 capas para motores con soporte de NL configurable.
- Soporte de cuantizacion de caché KV Q8_0 y de un limite de prompts multiples (`--mtp 4`) en los ejemplos del autor.
- No es un modelo independiente: no genera respuestas por si mismo sin el modelo objetivo Qwen4-35B-A3B.

## Casos de uso

- Acelerar el servicio de chat de Qwen4-35B-A3B en GPUs AMD antiguas (gfx906): desplegando `g9-server` con `--dflash` se obtienen 180,9 tok/s de media en la distribucion UD-IQ2_XXS, lo que viabiliza servir conversaciones multi-turno en hardware sin soporte en los motores convencionales.
- Evaluacion de rendimiento de tecnicas de decodificacion especulativa: el repositorio documeenta experimentos comparativos entre drafter original, GLAT1, BD3 y NL8 con metricas de tokens aceptados por ciclo, util para investigacion sobre decodificacion especulativa.
- Inferencia con presupuesto de potencia limitado: los datos del autor muestran 22/30 (73,3 %) en `hard_bench_30` con un limite de 190 W y un pico de 207,0 tok/s, adecuado para estaciones de trabajo con restricciones energeticas.
- Despliegue con contexto largo: los ejemplos usan `--ctx 45056` y KV en q8_0, aplicable a resumenes de documentos extensos o analisis de conversaciones largas con coste de memoria reducido.
- Generacion de codigo y tareas de razonamiento offline: cualquier tarea que requiera completaciones rapidas del modelo base se beneficia del drafter, aunque el rendimiento real dependa de la aceptacion del drafter.
- Integracion en pipelines de investigacion de GPU legacy: las patentes y parches de ruby-gfx906 permiten experimentar en gfx906 mientras que los motores principales no ofrecen soporte.

## Benchmarks y rendimiento

Mediciones del autor en AMD Radeon Pro VII 16 GiB (ROCm gfx906):

| Prueba | Variante | Resultado |
|---|---|---|
| Decodificacion media, suite ALL8 | GLAT1 sobre UD-IQ2_XXS | 180,9 tok/s |
| Decodificacion media, suite ALL8 (sin think) | GLAT1 sobre UD-IQ2_XXS | 189,9 tok/s |
| `hard_bench_30`, 190 W | GLAT1 sobre UD-IQ2_XXS | 22/30 (73,3 %), 152,5 tok/s media, pico 207,0 tok/s |
| `--chat`, 512 tokens greedy | Original RadixArk 5L DFlash2 sobre GSQ-RCO-IQ3_XXS | 199,1 tok/s, 4,07 aceptados/ciclo, confianza 1,00 |
| `--chat`, 512 tokens greedy | GLAT1 sobre GSQ-RCO-IQ3_XXS | 195,6 tok/s, 3,83 aceptados/ciclo, confianza 1,04 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores corresponden a throughput de decodificacion especulativa.

## Requisitos de hardware

- VRAM estimada para el drafter: 412 MB por archivo de 5 capas y 562 MB para el de 8 capas en Q8_0; el consumo total depende del modelo objetivo Qwen4-35B-A3B cuantizado, cuya VRAM no se detalla en la informacion disponible.
- GPU validada por el autor: AMD Radeon Pro VII 16 GiB HBM2 (gfx906) con ROCm.
- GPU recomendadas: no hay datos para NVIDIA; el autor solo reporta resultados en gfx906. El motor ruby-gfx906 se distribuye para ROCm gfx906, por lo que las tarjetas AMD de esa generacion son las plenamente soportadas.
- Cabe en GPU de consumo: no disponible; no se proporcionan mediciones con tarjetas de consumo.
- Opciones de despliegue: `g9-server` de ruby-gfx906 con las opciones `--dflash`, `--mtp 4`, `--kv q8_0` y `--ctx 45056`; ademas de la variable de entorno `G9_DFLASH_BD3` para la variante BD3. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 180,9 tok/s de media (189,9 tok/s sin think) con GLAT1 en UD-IQ2_XXS; 199,1 tok/s con el drafter original en GSQ-RCO-IQ3_XXS.

## Comparativa con modelos similares

| Modelo | Capas | Tamano | Distribucion objetivo | Distribucion de pesos | Motor | Rendimiento medido | Licencia |
|---|---|---|---|---|---|---|---|
| DFlash2 GLAT1 (este repo) | 5 | 412 MB | UD-IQ2_XXS | Q8_0 | ruby-gfx906 o motores DFlash2 Qwen4 | 180,9 tok/s en IQ2_XXS; 195,6 tok/s en IQ3_XXS | Apache-2.0 |
| DFlash2 BD3 (este repo) | 5 | 412 MB | UD-IQ2_XXS | Q8_0 | ruby-gfx906 con `G9_DFLASH_BD3` | no disponible | Apache-2.0 |
| DFlash2 NL8 (este repo) | 8 | 562 MB | UD-IQ2_XXS | Q8_0 | ruby-gfx906 (NL configurable) | no disponible | Apache-2.0 |
| DFlash2 original RadixArk 5L | 5 | no disponible | BF16 | no disponible | compatibilidad DFlash2 | 199,1 tok/s en GSQ-RCO-IQ3_XXS | no disponible |
| Modelos Qwen4-35B-A3B (modelo objetivo) | no disponible | 35B A3B | no disponible | multiples cuantizaciones GGUF | motores compatibles GGUF | no aplica (no es un drafter) | Apache-2.0 |

## Limitaciones y advertencias

- Es un drafter experimental, no un modelo conversacional autonomo: requiere siempre el modelo objetivo Qwen4-35B-A3B y el motor adecuado.
- Compatibilidad limitada: los motores estandar fijan NL=5, por lo que NL8 no funciona sin ruby-gfx906; BD3 requiere la variable `G9_DFLASH_BD3`.
- Los pesos estan adaptados a UD-IQ2_XXS; en distribuciones cercanas a BF16 (por ejemplo GSQ-RCO-IQ3_XXS) el drafter original es mas rapido (199,1 frente a 195,6 tok/s), por lo que el rendimiento depende de la cuantizacion del objetivo.
- Solo hay mediciones publicadas en una AMD Radeon Pro VII gfx906 con ROCm; el rendimiento en otras GPU no esta verificado.
- Documentacion bilingue (ingles y chino) con especificaciones incompletas: no se indican idiomas del modelo, parametros exactos del drafter ni volumen de entrenamiento.
- Al depender de un motor especifico y experimentos en hardware poco comun, el riesgo de roturas con actualizaciones futuras es elevado para uso en produccion.
- No se han publicado evaluaciones de calidad (perplejidad, benchmarks de tareas) del modelo base ni del drafter en esta ficha.
- Licencia Apache-2.0 declarada; conviene verificar las licencias de los componentes heredados (arquitectura DFlash2 de RadixArk y patrones de ruby-gfx906).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Cero-XsPR/Qwen4-35B-A3B-DFlash2-GLAT-BD3-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia ruby-gfx906: https://github.com/Cero-Xspr/ruby-gfx906
