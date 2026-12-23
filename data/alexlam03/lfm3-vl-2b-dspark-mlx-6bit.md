# alexLam03/LFM3-VL-2B-DSpark-MLX-6bit

## Resumen

LFM3-VL-2B-DSpark-MLX-6bit es una conversion no oficial a MLX en cuantizacion de 6 bits del modelo borrador (draft model) LiquidAI/LFM3-VL-2B-DSpark, realizada por el usuario alexLam03. No es un modelo autonomo: se usa como borrador en decodificacion especulativa para acelerar la inferencia de LFM3-VL-2B (modelo multimodal de vision y lenguaje de Liquid AI) en Apple Silicon. Propone hasta 9 tokens por pasada que el modelo objetivo verifica en paralelo, descartando los incorrectos, de modo que mejora la velocidad sin alterar la calidad de las respuestas.

El repositorio ocupa 0,3 GB y el borrador cuantizado a 6 bits pesa 266 MB. Segun las mediciones del autor en un Apple M4 Pro de 24 GB con LFM3-VL-2B-MLX-8bit como objetivo, alcanza hasta 275 tokens por segundo en tareas de razonamiento sobre graficos (2,4x respecto a la decodificacion sin borrador) y 154 tokens por segundo en descripcion de fotos (1,3x). En texto sin imagenes la mejora es practicamente nula.

Su relevancia actual radica en que permite acelerar modelos de vision-lenguaje en equipos de consumo con chips de Apple, un escenario donde la memoria unificada y el ancho de banda son limitados, mediante una tecnica de decodificacion especulativa adaptada a MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa con cabeza Markov; modelo base LFM3-VL-2B-DSpark (no se detalla la arquitectura interna del transformer) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (capas lineales y cabeza Markov, group size 64); normas y cabeza de confianza de una fila en BF16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licencia "other", con restricciones para empresas con ingresos anuales de 10 millones de dolares o mas) |
| Formato de pesos | safetensors (MLX), cuantizacion afin estandar de MLX (`mx.quantize`) sin calibracion |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa derivado de LiquidAI/LFM3-VL-2B-DSpark (revision `443e8b24c83b3d04af543f42e3a6f8d25de08e51`). En cada pasada propone hasta 9 tokens candidatos que el modelo objetivo LFM3-VL-2B verifica simultaneamente; los tokens rechazados se descartan, por lo que el borrador afecta a la velocidad y no a la calidad de la salida. El borrador original fue creado por Liquid AI y esta pensado para dispositivos con menos computo, como los chips Apple M4.

La conversion a MLX cuantiza a 6 bits las capas lineales y la cabeza Markov con group size 64, manteniendo las normas y la cabeza de confianza de una fila en BF16; los nombres de los tensores no cambian. No se realizo calibracion. El repositorio incluye un script `generate.py` autonomo para Python que descarga el objetivo de 8 bits en el primer uso y mide la velocidad con y sin borrador. No se dispone de datos sobre el entrenamiento del borrador original (tokens, dataset, RLHF/DPO).

## Capacidades

- Aceleracion de inferencia multimodal (imagen-texto) mediante decodificacion especulativa sobre LFM3-VL-2B.
- Borrador de hasta 9 tokens por pasada, con reduccion automatica del numero de tokens propuestos cuando el objetivo rechaza de forma sostenida.
- Mejora especialmente el razonamiento sobre graficos (ChartQA): hasta 2,4x de velocidad con el modo de razonamiento activado.
- Mejora moderada en descripcion de fotos (COCO): hasta 1,3x.
- Sin ganancia apreciable en texto puro sin imagenes (IFEval): alrededor de 1,0x.
- Soporte de modo de razonamiento ("thinking") del modelo objetivo, con opcion `--no-thinking` en el script.
- No soporta video en el script incluido.
- No es un modelo autonomo: no genera respuestas por si mismo ni tiene capacidades propias de tool calling, agentes o multilingues documentadas.

## Casos de uso

- Aceleracion de asistentes de vision en Mac: desplegar LFM3-VL-2B con este borrador en un Apple M4 Pro de 24 GB para reducir la latencia en tareas de pregunta-respuesta sobre imagenes, con hasta 2,4x en razonamiento sobre graficos.
- Analisis de graficos y tablas en local: procesar graficos de ChartQA o informes con graficas en equipos de consumo, donde el borrador aporta la mayor ganancia de velocidad.
- Descripcion de imagenes en pipelines de catalogacion: generar descripciones de fotos (COCO) con un 1,3x de mejora, util en flujos donde la latencia importa pero el ahorro de memoria es prioritario (266 MB frente a 348 MB del borrador de 8 bits).
- Evaluacion de decodificacion especulativa: usar el script `generate.py --compare` para medir la velocidad con y sin borrador en un objetivo MLX concreto y decidir el despliegue.
- Prototipado en Apple Silicon con memoria limitada: el borrador de 6 bits ocupa 266 MB y un pico de memoria de 3,49 GB con el objetivo de 8 bits, frente a 3,57 GB del borrador de 8 bits, lo que permite ejecutarlo en Mac de 24 GB junto a otras cargas.
- Integracion en aplicaciones Swift nativas: el autor menciona un port propio en Swift sobre mlx-swift-lm con los ajustes de muestreo recomendados por Liquid AI (temperatura 0,1, top-k 50, penalizacion de repeticion 1,1), aunque ese port no forma parte del repositorio.

## Benchmarks y rendimiento

Velocidad en Apple M4 Pro, 24 GB, con LFM3-VL-2B-MLX-8bit como objetivo (tokens por segundo; entre parentesis, ganancia frente al objetivo solo):

| Build | Tamano | Graficos, thinking on | Graficos, thinking off | Fotos | Solo texto | Memoria pico |
|---|---:|---:|---:|---:|---:|---:|
| Sin borrador | - | 115 | 116 | 116 | 116 | 3,22 GB |
| DSpark 8-bit | 348 MB | 271 (x2,4) | 206 (x1,8) | 167 (x1,4) | 116 (x1,0) | 3,57 GB |
| DSpark 6-bit | 266 MB | 275 (x2,4) | 206 (x1,8) | 154 (x1,3) | 121 (x1,0) | 3,49 GB |
| DSpark 4-bit | 184 MB | 261 (x2,3) | 196 (x1,7) | 153 (x1,3) | 114 (x1,0) | 3,40 GB |

Tasa de aceptacion (tokens producidos por pasada del objetivo, thinking off; entre parentesis, cambio frente a BF16):

| Build | Tamano | Graficos | Fotos | Solo texto |
|---|---:|---:|---:|---:|
| BF16 original | 655 MB | 3,79 | 2,88 | 2,18 |
| DSpark 8-bit | 348 MB | 3,79 (+0,1%) | 2,91 (+1,2%) | 2,18 (+0,1%) |
| DSpark 6-bit | 266 MB | 3,86 (+1,8%) | 2,90 (+0,9%) | 2,17 (-0,4%) |
| DSpark 4-bit | 184 MB | 3,72 (-1,7%) | 2,88 (-0,1%) | 2,10 (-3,8%) |

Notas de medicion del autor: 10 prompts por columna (ChartQA para graficos, COCO para fotos, IFEval para texto), hasta 256 tokens nuevos con thinking on y 160 con thinking off, excluyendo el procesamiento de imagen y prompt; maximo 6 tokens borrador por pasada en la medicion de velocidad. La tasa de aceptacion se midio con 24 prompts por columna, hasta 256 tokens nuevos y decodificacion greedy. En una ejecucion greedy con el build de 6 bits, las respuestas coincidieron con la decodificacion normal salvo cuando dos tokens siguientes estaban a menos de 0,125 logits de distancia.

## Requisitos de hardware

- VRAM/memoria: el borrador ocupa 266 MB; el pico de memoria medido con el objetivo de 8 bits es de 3,49 GB en Apple M4 Pro de 24 GB (frente a 3,22 GB sin borrador).
- GPU recomendadas: chips Apple Silicon; el autor lo prueba en Apple M4 Pro con 24 GB. Liquid AI disena DSpark para dispositivos con menos computo, como Apple M4.
- Cabe en GPU de consumo: si, en Mac con Apple Silicon; no hay datos para GPU NVIDIA.
- Opciones de despliegue: MLX con `mlx-vlm` (probado con 0.8.6) mediante el script `generate.py` incluido; el autor menciona un port en Swift sobre mlx-swift-lm que no forma parte del repo. No hay datos de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 275 tokens por segundo en graficos con thinking on y 154 en fotos (objetivo de 8 bits, M4 Pro 24 GB).
- Alternativas de la misma familia: DFlash2 en 8, 6 y 4 bits para chips mas nuevos.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento (graficos, thinking on) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| DSpark 6-bit (este) | 266 MB | no disponible | 275 tok/s (x2,4) | LFM Open License v1.0 | Hugging Face, MLX |
| DSpark 8-bit | 348 MB | no disponible | 271 tok/s (x2,4) | LFM Open License v1.0 | Hugging Face, MLX |
| DSpark 4-bit | 184 MB | no disponible | 261 tok/s (x2,3) | LFM Open License v1.0 | Hugging Face, MLX |
| DSpark BF16 original | 655 MB | no disponible | no disponible | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| DFlash2 8/6/4-bit | no disponible | no disponible | no disponible | LFM Open License v1.0 | Hugging Face, MLX |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere LFM3-VL-2B como objetivo y no puede usarse solo.
- En texto puro sin imagenes no aporta mejora de velocidad (1,0x) y la aceptacion puede caer ligeramente (-0,4% frente a BF16).
- Conversion no oficial, no respaldada por Liquid AI; el port en Swift del borrador es del autor y no esta en el repositorio.
- La licencia LFM Open License v1.0 restringe el uso comercial a empresas con ingresos anuales de 10 millones de dolares o mas.
- Riesgo de diferencias en la salida: con decodificacion greedy, las respuestas pueden diferir de la decodificacion normal cuando dos tokens estan a menos de 0,125 logits de distancia, por el redondeo afin de MLX.
- No hay datos publicados de sesgos, alucinacion, idiomas soportados ni longitud de contexto.
- El script incluido no soporta video.
- Las diferencias de varios por ciento entre builds son ruido por el muestreo aleatorio; las diferencias de 1-3% en aceptacion son aproximadas.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alexLam03/LFM3-VL-2B-DSpark-MLX-6bit
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B-DSpark
- Modelo objetivo: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Objetivo MLX 8-bit: https://huggingface.co/LiquidAI/LFM3-VL-2B-MLX-8bit
- Variante DSpark 8-bit: https://huggingface.co/alexLam03/LFM3-VL-2B-DSpark-MLX-8bit
- Variante DSpark 4-bit: https://huggingface.co/alexLam03/LFM3-VL-2B-DSpark-MLX-4bit
- Variante DFlash2 8-bit: https://huggingface.co/alexLam03/LFM3-VL-2B-DFlash2-MLX-8bit
- Variante DFlash2 6-bit: https://huggingface.co/alexLam03/LFM3-VL-2B-DFlash2-MLX-6bit
- Variante DFlash2 4-bit: https://huggingface.co/alexLam03/LFM3-VL-2B-DFlash2-MLX-4bit
- Libreria MLX Swift LM: https://github.com/ml-explore/mlx-swift-lm
