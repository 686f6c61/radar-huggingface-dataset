# Lucebox/Inkling-2-Mini-Fast-GGUF

## Resumen

LuceLoop 26B Fast es una derivada independiente del modelo Inkling 2 Mini de Thinking Machines Lab, publicada por Lucebox bajo licencia Apache 2.0. Se distribuye en formato GGUF y esta optimizada para reducir el numero de tokens de razonamiento generados sin perder precision, lo que se traduce en respuestas mas rapidas en produccion. El modelo base es un MoE con "looping" de 26.070.385.152 parametros (26,4B segun el autor) y ventana de contexto de hasta 262K tokens.

La propuesta de valor es concreta: el autor reporta una mejora de velocidad end-to-end de 2,01x con un incremento de precision de +3,8% sobre 130 preguntas oficiales de benchmark, manteniendo cero cambios en prompt, plantilla o runtime respecto al modelo base. Se incluye el especulador DSpark (`mtp.safetensors`) para decodificacion especulativa automatica en `luce_server`.

Esta pensado para despliegues locales en hardware AMD (Radeon AI PRO R9700 y Ryzen AI MAX+ / Strix Halo) mediante el motor `luce_server`, aunque los GGUF tambien son compatibles con `llama.cpp`. Su enfoque en "concise reasoning" lo hace relevante para entornos donde la latencia y el coste por token importan tanto como la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (looped MoE) |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens (262K, segun el autor) |
| Tipos de cuantizacion | UD-Q8_K_XL (Q8 dinamico), IQ4_NL (MoE IQ4_NL + attn/coda/head Q8_0), IQ4_NL completo (16GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF + `mtp.safetensors` (especulador DSpark) |

## Arquitectura y entrenamiento

El modelo base es un MoE con mecanismo de bucle (looped MoE), segun la model card del autor. No se dispone de informacion detallada sobre el numero de expertos, la proporcion de parametros activos por token ni la composicion del dataset de entrenamiento original. Tampoco se documenta si hubo etapas de RLHF o DPO en el modelo base.

La innovacion principal de esta derivada es el ajuste fino de pesos ("weight-tuned") orientado a razonamiento conciso: reduce drasticamente los tokens de pensamiento generados (hasta un 74% menos en HumanEval) manteniendo o mejorando la precision. Se acompaña del especulador DSpark (`mtp.safetensors`, 607 MiB) para decodificacion especulativa, que en `luce_server` se activa automaticamente al colocar el fichero junto al GGUF. El autor reporta una divergencia KL de 0,023 nats y un 93,4% de acuerdo Top-1 en prosa generica retenida, lo que sugiere que la distribucion general del modelo se preserva razonablemente.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico (evaluado en MATH-500 con 82,5% de acierto).
- Generacion de codigo (evaluado en HumanEval con 95,0% de acierto en ejecucion).
- Razonamiento de conocimiento general de opcion multiple (MMLU-Pro con 86,0%).
- Modo de razonamiento conciso: reduce tokens de pensamiento preservando calidad.
- Decodificacion especulativa via DSpark para acelerar la generacion.
- Compatibilidad con `luce_server` y `llama.cpp` sin cambios de prompt ni plantilla.
- Soporte de contexto largo (hasta 262K tokens en configuracion de 32 GB VRAM).
- Capacidad de despliegue multi-GPU (R9700 + Strix Halo) con reparto de expertos entre dispositivos.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido: el modelo resuelve problemas de competicion (MATH-500) con un 82,5% de acierto y tiempos medios de 106 s por bateria de 40 problemas en una R9700, adecuado para tutoria o verificacion de calculos en pipelines internos.
- Generacion de codigo en produccion: con 95,0% en HumanEval y decodificacion especulativa a 141,9 tok/s, encaja en asistentes de codigo o generacion de tests donde la latencia importa.
- Despliegue local privado: al ejecutarse en `luce_server` sobre hardware AMD (R9700, Strix Halo), permite inferencia on-premise sin salida de datos a la nube, util para sectores regulados.
- Evaluacion de conocimiento general: su rendimiento en MMLU-Pro (86,0%) lo hace util para clasificacion y respuesta a preguntas de opcion multiple en bases de conocimiento internas.
- Servicio conversacional de baja latencia: la reduccion del 50,2% en tokens generados y el 2,01x de speedup lo hacen adecuado para chatbots donde el coste por token y el tiempo de respuesta son criticos.
- Procesamiento de documentos largos: con contexto de hasta 262K tokens en 32 GB de VRAM, puede resumir o extraer informacion de contratos, informes o expedientes extensos en una sola pasada.
- Prototipado en estaciones de trabajo AMD: el build IQ4_NL de 16GB cabe en GPUs de 16 GB, lo que permite experimentar con un MoE de 26B en hardware consumer de gama alta.
- Despliegue multi-GPU en laboratorio: la configuracion dual (R9700 + Strix Halo) con reparto de expertos permite servir contexto completo sin recortar la ventana.

## Benchmarks y rendimiento

Resultados oficiales del autor, medidos en una AMD Radeon AI PRO R9700 con `luce_server`, DSpark activado, esfuerzo de razonamiento por defecto, `temp=0.0` y sin cambios de prompt, sobre 130 preguntas:

| Benchmark (split test) | Base Inkling 2 Mini (IQ4_NL) | LuceLoop 26B Fast (IQ4_NL) | Delta precision | Delta tokens | Speedup |
|---|---:|---:|---:|---:|---:|
| MATH-500 (0:40, L1-5) | 31/40 (77,5%) · 210,1 s | 33/40 (82,5%) · 106,3 s | +5,0% | -50,0% | 1,98x |
| HumanEval (0:40, exec) | 38/40 (95,0%) · 186,5 s | 38/40 (95,0%) · 84,5 s | 0,0% | -49,0% | 2,21x |
| MMLU-Pro (0:50, 10-way) | 40/50 (80,0%) · 271,1 s | 43/50 (86,0%) · 141,9 s | +6,0% | -51,3% | 1,91x |
| Combinado (130 problemas) | 109/130 (83,8%) · 667,7 s | 114/130 (87,7%) · 332,8 s | +3,8% | -50,2% | 2,01x |

Datos adicionales reportados: HumanEval DSpark pasó de 126,0 a 141,9 tok/s; los truncamientos en MATH-500 bajaron de 5/40 a 0/40; la divergencia KL en prosa generica retenida es de 0,023 nats (93,4% de acuerdo Top-1).

## Requisitos de hardware

- VRAM estimada para inferencia:
  - UD-Q8_K_XL (21,3 GiB): requiere GPUs de 24-32 GB o Strix Halo.
  - IQ4_NL mixto (16,4 GiB): requiere GPUs de 24 GB o superiores para holgura.
  - IQ4_NL completo 16GB (14,0 GiB): cabe en GPUs de 16 GB.
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GB VRAM), Ryzen AI MAX+ / Strix Halo; configuracion dual R9700 + Strix Halo para contexto completo.
- Compatibilidad con GPU consumer: si, en GPUs AMD de 16 GB o mas con el build IQ4_NL de 16GB; en NVIDIA no hay datos oficiales del autor.
- Opciones de despliegue: `luce_server` (recomendado, con decodificacion especulativa DSpark automatica), `llama.cpp`.
- Contexto maximo: hasta 262K tokens en una sola R9700 de 32 GB; `--max-ctx 65536` en el ejemplo de arranque.
- Latencia y throughput reportados: 141,9 tok/s en HumanEval con DSpark; 332,8 s para 130 problemas combinados frente a 667,7 s del base.
- Repositorio: 56,2 GB de tamano total.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | HumanEval | MMLU-Pro | Licencia | Formato |
|---|---|---:|---:|---:|---:|---|---|
| LuceLoop 26B Fast (IQ4_NL) | 26,07B (MoE) | 262K | 82,5% | 95,0% | 86,0% | Apache 2.0 | GGUF |
| Inkling 2 Mini (base, IQ4_NL) | 26,4B (MoE) | no disponible | 77,5% | 95,0% | 80,0% | Apache 2.0 | safetensors / GGUF |
| Otros modelos de 26B comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es contra el modelo base. No se dispone de datos de benchmarks de terceros ni de alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles de forma oficial; el rendimiento en castellano u otros idiomas no esta documentado y puede degradarse.
- Es una derivada de terceros no afiliada a Thinking Machines Lab; la calidad y el mantenimiento dependen de Lucebox.
- El ajuste fino hacia razonamiento conciso puede reducir la profundidad de razonamiento en tareas que requieran cadenas largas de pensamiento; el autor solo valida la preservacion de distribucion en prosa generica (KL 0,023 nats), no en todos los dominios.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se reportan evaluaciones de veracidad o calibracion.
- Los benchmarks son mediciones internas del autor en un unico hardware (R9700) y con `temp=0.0`; no han sido replicados de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribucion al modelo base y a Lucebox.
- El rendimiento optimo depende del especulador DSpark y de `luce_server`; en `llama.cpp` no se garantiza la misma aceleracion.
- El contexto de 262K solo es alcanzable en configuraciones de 32 GB de VRAM; en GPUs de 16 GB habra que reducirlo.
- No hay informacion sobre sesgos especificos, datos de entrenamiento ni procesos de alineacion del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lucebox/Inkling-2-Mini-Fast-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del motor de inferencia: https://github.com/Luce-Org/lucebox
- Organizacion en GitHub: https://github.com/Luce-Org
- Sitio web de Lucebox: https://www.lucebox.com/
- Plataforma: https://www.lucebox.com/platform
- Tienda: https://shop.lucebox.com/
- Benchmark MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Benchmark HumanEval: https://huggingface.co/datasets/openai/openai_humaneval
- Benchmark MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
