# dbstraffin/MiniCPM5-DSpark-GGUF

## Resumen

MiniCPM5-DSpark-GGUF es un conjunto de cuantizaciones GGUF del cabezal de borrador (draft head) DSpark para decodificacion especulativa, asociado al modelo MiniCPM5-15B-A2.5B de OpenBMB. No se trata de un modelo generativo autonomo, sino de un componente auxiliar de 0,4 mil millones de parametros (428.633.601 parametros reales en safetensors) que propone tokens candidatos que el modelo objetivo de 15B verifica en paralelo. El resultado es una aceleracion de la inferencia sin alterar la salida final.

El paquete lo publica el usuario dbstraffin, que re-cuantiza la release oficial en safetensors (openbmb/MiniCPM5-15B-A2.5B-DSpark, arquitectura `dflash`) a formato GGUF mediante `llama-quantize`, sin imatrix ni fine-tuning. Los pesos son identicos al original; solo cambia el formato de almacenamiento. Su utilidad practica es permitir el uso de decodificacion especulativa DSpark en llama.cpp con un borrador de apenas cientos de MiB.

Es relevante porque reduce el coste de memoria y de ancho de banda del borrador sin sacrificar la tasa de aceptacion, siempre que se elija un nivel de cuantizacion adecuado. La model card demuestra que Q8_0 a Q4_K_M mantienen la aceptacion del BF16, mientras que Q3_K_M y Q2_K degradan el rendimiento en contextos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `dflash` (cabezal draft para decodificacion especulativa DSpark) |
| Parametros totales | 428.633.601 (0,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (probado hasta 64k en la evaluacion) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base upstream) |

## Arquitectura y entrenamiento

El modelo base upstream es un cabezal de borrador de 0,4B con arquitectura `dflash`, disenado especificamente para decodificacion especulativa sobre el objetivo MiniCPM5-15B-A2.5B. Este repositorio no entrena ni modifica el modelo: aplica una re-cuantizacion directa con `llama-quantize` (llama.cpp v1.1.1, commit 1579b02), sin imatrix y sin fine-tuning. Los pesos resultantes son identicos al release oficial en safetensors; unicamente difiere la representacion numerica.

La innovacion tecnica relevante no esta en este repositorio sino en el mecanismo DSpark: el borrador propone varios tokens por paso (2 recomendados, evaluados tambien a 4 y 6) que el modelo objetivo verifica en una sola pasada. La model card documenta que la salida greedy es byte-identica con o sin especulacion, es decir, la decodificacion especulativa no altera la respuesta; lo que varia con la cuantizacion es la tasa de aceptacion y, por tanto, la ganancia de velocidad.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa DSpark en llama.cpp.
- Integracion con llama-server mediante los flags `-hfd` / `--spec-draft-hf` y `--spec-type draft-dspark`.
- Preservacion de salida sin perdida: la salida greedy es byte-identica a la inferencia sin especulacion.
- Aceptacion mantenida respecto a BF16 en Q8_0, Q6_K, Q5_K_M y Q4_K_M.
- No es un modelo conversacional autonomo: no genera respuestas por si mismo ni soporta tool calling, agentes ni vision de forma independiente.
- Capacidades multilingues: no disponibles (heredadas del modelo objetivo, no documentadas en este repositorio).

## Casos de uso

- Aceleracion de servidores llama.cpp en produccion: se carga el borrador Q8_0 junto al objetivo MiniCPM5-15B-A2.5B Q4_K_M con `--spec-type draft-dspark` para reducir la latencia por token sin cambiar las respuestas.
- Despliegue en GPU de gama media: el borrador Q4_K_M ocupa 243 MiB, por lo que cabe holgadamente junto al modelo objetivo en tarjetas consumer, permitiendo especulacion donde un borrador BF16 resultaria incomodo.
- Generacion de codigo interactiva: en contextos de 4k a 16k sobre codigo Rust, la aceptacion se mantiene entre el 56% y el 87% segun cuantizacion, lo que acelera asistentes de autocompletado en IDE.
- Servicio de documentacion y prosa larga: en contextos de hasta 64k sobre texto repetitivo la aceptacion ronda el 95%, adecuado para resumenes y reescritura de documentos extensos.
- Prototipado e investigacion en decodificacion especulativa: permite reproducir el barrido de aceptacion de la model card con distintas cuantizaciones y longitudes de contexto en una sola GPU.
- Reduccion de coste en endpoints compatibles: al ser un borrador pequeno, se puede servir en paralelo con el objetivo sin agotar VRAM, manteniendo el throughput en cargas de inferencia por lotes pequenos.
- Validacion de calidad de cuantizacion: util como referencia para comparar aceptacion entre Q8_0 y Q2_K antes de fijar una configuracion de produccion.

## Benchmarks y rendimiento

Tasa de aceptacion del borrador (2 tokens por paso, decodificacion greedy, objetivo MiniCPM5-15B-A2.5B Q4_K_M, RTX 2000 Ada):

| Borrador | Prosa 4k | Prosa 16k | Prosa 64k | Codigo 4k | Codigo 16k | Codigo 64k |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 100% | 100% | 95,5% | 84,4% | 60,3% | 47,0% |
| Q8_0 | 100% | 100% | 95,5% | 87,2% | 60,3% | 47,0% |
| Q6_K | 100% | 100% | 95,5% | 84,4% | 54,9% | 44,1% |
| Q5_K_M | 100% | 100% | 95,5% | 84,4% | 58,5% | 41,4% |
| Q4_K_M | 100% | 100% | 95,5% | 84,4% | 56,7% | 48,5% |
| Q3_K_M | 100% | 100% | 92,2% | 79,0% | 57,5% | 48,5% |
| Q2_K | 100% | 98,8% | 75,5% | 77,5% | 33,1% | 24,4% |

La model card advierte que el corpus de prosa es un pasaje repetido, por lo que su aceptacion absoluta es un limite superior; el corpus de codigo (un archivo Rust no visto) es la referencia realista. El resultado robusto es el orden entre cuantizaciones, consistente en ambos corpus y verificado tambien en llama.cpp (BF16 / Q8_0 / Q4_K_M a 64k de prosa: 98% / 98% / 94%). No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del borrador: 439 MiB (Q8_0), 340 MiB (Q6_K), 290 MiB (Q5_K_M), 243 MiB (Q4_K_M), 197 MiB (Q3_K_M), 152 MiB (Q2_K).
- VRAM total: debe sumarse a la del objetivo MiniCPM5-15B-A2.5B; con Q4_K_M del objetivo y Q8_0 del borrador el consumo combinado es moderado para una GPU de 24 GB.
- GPU validadas: RTX 2000 Ada (usada en la evaluacion). Otras GPU no fueron probadas segun la model card.
- Cabe en GPU consumer: si, el borrador por si solo ocupa menos de 0,5 GB; el limite real es el modelo objetivo.
- Despliegue: llama.cpp (llama-server con `-hfd` y `--spec-type draft-dspark`). No se documenta soporte para vLLM, TGI ni Ollama en este repositorio.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; solo tasas de aceptacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Formato |
|---|---|---|---|---|---|
| MiniCPM5-DSpark-GGUF (este) | 0,4B | no disponible (probado 64k) | Borrador especulativo DSpark | Apache-2.0 | GGUF |
| openbmb/MiniCPM5-15B-A2.5B-DSpark (upstream) | 0,4B | no disponible | Borrador especulativo DSpark | Apache-2.0 | safetensors |
| MiniCPM5-15B-A2.5B (objetivo) | 15B (2,5B activos) | no disponible | Modelo generativo objetivo | Apache-2.0 | safetensors / GGUF |

No se dispone de datos de otros borradores especulativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el objetivo MiniCPM5-15B-A2.5B y un motor compatible con DSpark (llama.cpp).
- Q3_K_M diverge en profundidad y Q2_K colapsa la aceptacion (24,4% en codigo a 64k), eliminando la ganancia de velocidad; para servicio en contexto largo usar Q4_K_M o superior.
- La aceptacion depende del dominio: la prosa repetida infla las cifras; el codigo novel es la referencia realista.
- No probado con otras cuantizaciones del objetivo, imatrix, fine-tuning, muestreo no greedy, servicio concurrente por lotes, otros dominios ni otro hardware.
- Riesgo de sesgos y alucinaciones: no evaluado en este repositorio; se hereda del modelo objetivo.
- Idiomas soportados no documentados.
- Licencia Apache-2.0 heredada del release de OpenBMB; permite uso comercial, pero conviene verificar los terminos del modelo objetivo.
- Validar la tasa de aceptacion en la carga de trabajo propia antes de desplegar un borrador de baja precision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dbstraffin/MiniCPM5-DSpark-GGUF
- Modelo base upstream: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Modelo objetivo: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
