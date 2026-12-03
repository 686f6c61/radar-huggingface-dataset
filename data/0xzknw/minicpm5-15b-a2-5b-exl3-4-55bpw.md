# 0xzknw/MiniCPM5-15B-A2.5B-EXL3-4.55bpw

## Resumen

MiniCPM5-15B-A2.5B-EXL3-4.55bpw es una cuantizacion EXL3 de 4,55 bits por peso del modelo openbmb/MiniCPM5-15B-A2.5B, un Mixture-of-Experts de OpenBMB con 15.000 millones de parametros totales y 2.500 millones activos. La publica el usuario 0xzknw mediante su herramienta MLXL3 y reduce el peso de 30 GB en BF16 a 9,12 GB, manteniendo las partes criticas (atencion, shared expert, head de salida) a 8 bits y reservando la compresion agresiva para los expertos enrutados, que concentran el 90,6 % de los parametros.

El modelo base esta pensado para conversacion con modo thinking, tool calling y contexto largo. Esta version cuantizada conserva esas capacidades y anade un fichero de arquitectura propio (`mcpm5_arch.py`) que permite cargarlo en ExLlamaV3 1.6.9 sobre CUDA, ya que ExLlamaV3 aun no incluye soporte nativo de MiniCPM5. El router se mantiene sin cuantizar y en FP32, de modo que selecciona el mismo conjunto de expertos que Transformers en 512 de 512 posiciones evaluadas.

Es relevante porque demuestra que un MoE de 15B puede servirse en una GPU de consumo con unos 8,7 GiB de VRAM pico (cache de 16k tokens) conservando una fidelidad alta frente al modelo de referencia en FP32: KL media de 0,0117 nat y 95,96 % de coincidencia top-1 en 102.441 posiciones de validacion. La licencia Apache 2.0 facilita su uso comercial, aunque el soporte de la arquitectura depende de un fichero externo y no esta integrado en la libreria de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (minicpm5_moe), router estilo DeepSeek-V3 con sigmoide y correction bias, top-16 de 160 expertos |
| Parametros totales | 4.559.321.312 (segun safetensors del repo cuantizado); el modelo base declara 15B totales |
| Parametros activos | 2,5B (modelo base) |
| Longitud de contexto | No disponible en la informacion; la calibracion y evaluacion usan filas de hasta 2.048 tokens |
| Tipos de cuantizacion | EXL3: expertos gate_proj/up_proj a 4 bpw, down_proj a 5 bpw, atencion/shared expert/MLP denso de capa 0 y head a 8 bpw, embeddings/router/norms sin cuantizar; media del decoder 4,55 bpw |
| Idiomas soportados | No disponible de forma oficial; la calibracion incluye ingles, frances, chino y otras lenguas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos: 27 capas con 160 expertos enrutados cada una, mas un shared expert y un MLP denso en la capa 0. El enrutamiento sigue el esquema de DeepSeek-V3: puntuaciones sigmoides, seleccion sobre score mas correction bias, top-16 de 160 expertos y pesos renormalizados por un factor de 3,66. La atencion es gated (Q, K, V, O). En esta cuantizacion, el router se ejecuta en FP32 mediante la implementacion `ds3` de ExLlamaV3, lo que garantiza que la eleccion de expertos coincida con la referencia.

La cuantizacion EXL3 se genero con MLXL3 usando el codebook MCG (`-cb mcg --out_scales auto`) y una calibracion de 738.874 tokens en 396 filas: 250 filas de la mezcla estandar de ExLlamaV3 (web, codigo, multilingue, tecnico, wiki) y 146 filas de conversaciones generadas por el propio modelo en BF16 con la plantilla oficial, cubriendo respuestas con y sin thinking, tool calls, multi-turno, matematicas y codigo en ingles, frances y chino. Las Hessianas de los expertos se ponderan por afinidad de enrutamiento (`-mae 0.01`). No se dispone de informacion sobre el dataset de preentrenamiento ni sobre las fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat oficial.
- Modo thinking activado por defecto (`enable_thinking=True`), con cadenas de razonamiento de varios miles de tokens.
- Modo no-thinking para respuestas directas con muestreo distinto (temperatura 0,7, top-p 0,8, top-k 20).
- Tool calling / function calling: en la prueba de humo genera llamadas con el formato `<function name="..."><param name="...">...</param></function>`.
- Razonamiento matematico y generacion de codigo; la prueba libre produjo `merge_intervals` con doctests correctos.
- Capacidades multilingues: calibrado y evaluado en ingles, frances y chino, entre otros.
- Contexto largo segun el modelo base (longitud exacta no disponible en esta ficha).

## Casos de uso

- Asistente conversacional en produccion: el modelo gestiona dialogos multi-turno con modo thinking y tool calling, y su tamano cuantizado (9,12 GB) permite desplegarlo en una sola GPU de consumo con cache de 16k tokens.
- Generacion de codigo asistida: el soporte de tool calling y la fidelidad alta en dominios de codigo (KL media 0,0064 y 97,3 % top-1) lo hacen adecuado para autocompletado, generacion de tests y refactorizacion integrada en editores o pipelines de CI/CD.
- Agentes con razonamiento multi-paso: las cadenas de thinking largas y la llamada a funciones permiten construir agentes que planifican, invocan APIs y sintetizan resultados, reservando `max_new_tokens` amplio.
- Atencion al cliente automatizada: respuestas en varios idiomas con plantilla de chat oficial y modo no-thinking para latencia baja en consultas simples.
- Procesamiento de documentacion tecnica: resumen y extraccion sobre textos en ingles y frances, con perdida de calidad algo mayor en frances (KL 0,0138, 93,1 % top-1) que en ingles.
- Prototipado e investigacion en local: al caber en GPUs de consumo, sirve para experimentar con MoE, enrutamiento y decodificacion sin infraestructura de datacenter.
- Evaluacion de tecnicas de cuantizacion: el repo documenta metodologia de calibracion y metricas KL, util como referencia para comparar esquemas EXL3 frente a BF16 y FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad de cuantizacion frente al modelo de referencia en FP32, sobre 59 filas de validacion y 102.441 posiciones:

| Modelo | KL media (nat) | KL mediana | KL p99 | Coincidencia top-1 | ΔNLL |
|---|---|---|---|---|---|
| Esta cuantizacion EXL3 4,55 bpw | 0,0117 | 0,0025 | 0,124 | 95,96 % | +0,0048 |
| Modelo oficial en BF16 (escala) | 0,0040 | 0,0009 | 0,039 | 97,49 % | −0,0006 |
| FP16 sin cuantizar en ExLlamaV3 (escala) | 0,0014 | 0,0001 | 0,015 | 98,85 % | −0,0007 |

Desglose por dominio de la cuantizacion (KL media / top-1): codigo 0,0064 / 97,3 %; prosa en ingles 0,0084 / 96,0 %; prosa en frances 0,0138 / 93,1 %; tokens escritos por el modelo en conversaciones 0,0108 / 96,2 %. El router rapido FP16 `dots` ofrece la misma calidad que el FP32 (diferencia pareada de −0,00005 nat, IC 95 % [−0,00017, +0,00005]).

## Requisitos de hardware

- VRAM estimada: unos 9,12 GB de pesos; el autor reporta un pico de 8,7 GiB con cache de 16k tokens.
- GPU recomendadas: cualquier GPU CUDA con al menos 12 GB de VRAM para contexto moderado; A100, H100 o RTX 4090 para contextos mayores y mayor throughput.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4080 y modelos con 12 GB o mas, segun el contexto configurado.
- Despliegue: ExLlamaV3 1.6.9 sobre CUDA, importando `mcpm5_arch` antes de cargar el modelo. No hay soporte nativo de MiniCPM5 en ExLlamaV3 ni soporte nativo en Apple Silicon dentro de MLXL3.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-EXL3 4,55 bpw (esta ficha) | 15B (4,56B en safetensors del repo) | 2,5B | No disponible | Apache 2.0 | EXL3, ExLlamaV3 con fichero de arquitectura externo |
| openbmb/MiniCPM5-15B-A2.5B (BF16) | 15B | 2,5B | No disponible | Apache 2.0 | safetensors, Transformers |
| FP16 sin cuantizar en ExLlamaV3 (referencia del autor) | 15B | 2,5B | No disponible | Apache 2.0 | ExLlamaV3 |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a otras familias de modelos del mismo tamano.

## Limitaciones y advertencias

- Las cifras de calidad miden fidelidad de distribucion next-token sobre la continuacion real, no rendimiento en tareas ni evaluacion humana.
- El frances y las lenguas menos representadas pierden mas calidad que el ingles y el codigo.
- La calibracion y la evaluacion usan filas de como maximo 2.048 tokens; el comportamiento en contexto largo no esta validado en esta ficha.
- El soporte de la arquitectura MiniCPM5 en ExLlamaV3 es externo (`mcpm5_arch.py`); futuras versiones de la libreria podrian romper la compatibilidad.
- No hay soporte nativo en Apple Silicon dentro de MLXL3.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones especificas de sesgo.
- El modo thinking esta activado por defecto y genera cadenas de varios miles de tokens, lo que incrementa coste y latencia si no se ajusta `max_new_tokens`.
- El numero de parametros del repo cuantizado (4,56B) no coincide con los 15B del modelo base; conviene verificar la integridad de los pesos antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus dependencias deben revisarse por separado.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/0xzknw/MiniCPM5-15B-A2.5B-EXL3-4.55bpw
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Herramienta MLXL3: https://github.com/0xZKnw/mlxl3
