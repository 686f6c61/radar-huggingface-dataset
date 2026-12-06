# LithosAI/Qwen3.6-35B-A3B-DSpark-NVFP4

## Resumen

Qwen3.6-35B-A3B-DSpark-NVFP4 es una cabeza de borrador (draft head) para decodificación especulativa, no un modelo generativo completo. La publica LithosAI como complemento del modelo objetivo nvidia/Qwen3.6-35B-A3B-NVFP4, y su funcion es proponer varios tokens candidatos por paso que el modelo grande verifica en paralelo, acelerando la generacion sin alterar la distribucion de salida. Emplea el mecanismo DSpark de propuestas multiples y almacena sus pesos en NVFP4 (FP4 E2M1 con escalas de bloque F8_E4M3), lo que reduce el coste de memoria y el tiempo de evaluacion de la cabeza.

El checkpoint contiene 46 matrices cuantizadas y 888.545.025 parametros, con seis capas de borrador, tamano oculto 2048, tamano intermedio 6144, 32 cabezas de consulta, ocho cabezas KV, dimension de cabeza 128 y rango Markov 256. Soporta ocho propuestas, aunque el runtime lithos-metal usa por defecto siete propuestas mas el ancla. Esta pensado para ejecutarse junto al modelo objetivo de 35B en Apple silicon mediante el motor lithos-metal, no en Transformers, vLLM ni SGLang estandar.

Su relevancia es practica: demuestra que una cabeza especulativa cuantizada a NVFP4 puede conservar el 98,4 % de la aceptacion media de la version BF16 y reducir el tiempo de ronda completa entre un 2 y un 8 % segun el contexto. Es, por tanto, una pieza de infraestructura de inferencia mas que un modelo para usar de forma autonoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpark speculative draft head (transformer con atencion GQA y capa Markov) sobre Qwen3.6-35B-A3B |
| Parametros totales | 888.545.025 |
| Parametros activos | no disponible (la cabeza no es MoE; el objetivo es A3B) |
| Longitud de contexto | 32768 tokens en la receta de servicio validada |
| Tipos de cuantizacion | NVFP4 weight-only (FP4 E2M1, dos codigos por byte U8, escalas de bloque F8_E4M3 cada 16 columnas, escala de tensor F32); W1 de Markov en BF16 |
| Idiomas soportados | no disponible (heredados del tokenizer del modelo objetivo) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (46 matrices, 0,952 GB, con indice y shards estandar) |

## Arquitectura y entrenamiento

La cabeza es un borrador especulativo de seis capas con atencion de 32 cabezas de consulta y ocho cabezas KV (GQA), dimension de cabeza 128 y tamano intermedio 6144. Incorpora una matriz Markov de rango 256 cuya primera capa (W1) se mantiene en BF16, junto con los parametros de normalizacion y confianza en su precision original. El checkpoint incluye el embedding de tokens y la proyeccion de vocabulario congelada, ambos cuantizados, y genera hasta ocho propuestas por paso de decodificacion.

La cuantizacion es exclusivamente de pesos: las activaciones se mantienen en BF16 y la acumulacion y el estado en FP32, sin calibracion ni cuantizacion de activaciones. El proceso de conversion se valido reproduciendo byte a byte el pack previamente evaluado en calidad, con las funciones de cuantizacion y descuantizacion NVFP4 en CPU desactivadas, lo que confirma que la carga solo requiere empaquetado de layout. La evaluacion de calidad se hizo con 16 prompts por 96 tokens generados (codigo, matematicas, explicaciones, escritura, chino y espanol): las 16 secuencias coincidieron exactamente con el pipeline BF16 y, sobre 64 prefijos emparejados, la aceptacion media fue de 3,859375/7 frente a 3,921875/7 en BF16.

## Capacidades

- Generacion de propuestas especulativas multiples (hasta ocho) para verificar en paralelo contra el modelo objetivo.
- Decodificacion especulativa con verificacion por filas y commit de estado entre rondas.
- Compatibilidad con decodificacion greedy en la configuracion validada.
- Cobertura multilingue en la evaluacion (codigo, matematicas, explicaciones, escritura, chino y espanol), aunque la lista oficial de idiomas no se declara.
- No incluye tool calling, function calling, agentes ni modo thinking propios: esas capacidades dependen del modelo objetivo Qwen3.6-35B-A3B.
- No soporta vision ni audio por si misma.

## Casos de uso

- Aceleracion de inferencia en Apple silicon: desplegar la cabeza junto al objetivo de 35B con lithos-metal para reducir el tiempo de ronda completa de 27,42 a 25,17 ms a contexto 128 y de 48,76 a 46,38 ms a 32K.
- Servicio de chat de baja latencia: usar el binario `python -m monolith.serve` con `--draft-block-size 7` y `--max-context 32768` para atender peticiones Chat Completions con verificacion de ocho filas.
- Reduccion de memoria en equipos de 48 GB: la cabeza ocupa 0,952 GB en NVFP4 frente a la version BF16, lo que deja mas espacio para el modelo objetivo y la cache KV.
- Evaluacion de pipelines especulativos: comparar aceptacion BF16 frente a NVFP4 con prefijos emparejados para decidir si merece la pena cuantizar la cabeza en produccion.
- Investigacion en decodificacion especulativa: estudiar el impacto del rango Markov, el numero de propuestas y la precision de pesos en la tasa de aceptacion.
- Despliegue en estaciones de trabajo Mac con M5 Max de 40 nucleos: es el unico entorno validado por el autor, con instrucciones de compilacion reproducibles en la version v0.1.2.

## Benchmarks y rendimiento

Tiempos medidos en un Apple M5 Max de 40 nucleos y 48 GB, con 11 pares alternos tras tres calentamientos (milisegundos):

| Contexto | Borrador BF16 | Borrador NVFP4 | Ronda completa BF16 | Ronda completa NVFP4 |
|---|---:|---:|---:|---:|
| 128 | 5,62 | 3,00 | 27,42 | 25,17 |
| 4K | 6,56 | 3,89 | 30,07 | 27,49 |
| 8K | 7,25 | 4,71 | 32,29 | 29,50 |
| 16K | 9,32 | 6,76 | 36,75 | 34,43 |
| 32K | 13,91 | 11,27 | 48,76 | 46,38 |

Calidad de aceptacion (64 prefijos emparejados, siete propuestas mas ancla, greedy):

| Metrica | BF16 | NVFP4 | Retencion |
|---|---:|---:|---:|
| Propuestas aceptadas medias | 3,921875/7 | 3,859375/7 | 98,4 % |
| Secuencias identicas (16 prompts x 96 tokens) | 16/16 | 16/16 | 100 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores miden la cabeza especulativa, no la calidad del modelo objetivo.

## Requisitos de hardware

- VRAM o memoria unificada para la cabeza: 0,952 GB en NVFP4; la version BF16 equivalente ocupa mas y no se detalla.
- Memoria total recomendada: 48 GB de memoria unificada en el equipo validado (M5 Max de 40 nucleos), suficiente para objetivo de 35B, cabeza y cache KV a 32K.
- GPU: no se han validado GPU NVIDIA (A100, H100, RTX 4090) ni consumer; el layout NVFP4 no garantiza compatibilidad con Transformers, SGLang o vLLM estandar.
- Opciones de despliegue: exclusivamente lithos-metal v0.1.2 con el loader DSpark; se incluye un parche de runtime para versiones anteriores (`lithos-metal-runtime.patch`).
- Latencia: ronda completa de 25,17 a 46,38 ms segun contexto; el borrador aporta entre 2,6 y 2,6 ms de ahorro absoluto por ronda en los extremos medidos.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LithosAI/Qwen3.6-35B-A3B-DSpark-NVFP4 | 888,5 M (cabeza) | 32K validado | NVFP4 weight-only | Apache-2.0 | Hugging Face, runtime lithos-metal |
| Version BF16 de la misma cabeza DSpark | no disponible | 32K | BF16 | Apache-2.0 (presumible) | Referencia interna del autor |
| nvidia/Qwen3.6-35B-A3B-NVFP4 (objetivo) | 35B totales, A3B activos | no disponible | NVFP4 | no disponible en la informacion | Hugging Face, runtime lithos-metal |

No se dispone de datos de otras cabezas especulativas comparables (EAGLE, Medusa, lookahead) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el objetivo nvidia/Qwen3.6-35B-A3B-NVFP4 y su tokenizer y plantilla de chat.
- Compatibilidad restringida: el layout NVFP4 no implica funcionamiento con Transformers, SGLang, vLLM ni otros loaders DSpark; solo lithos-metal v0.1.2 esta validado.
- La ganancia de latencia es modesta en ronda completa (2-8 %) y depende de la tasa de aceptacion real de cada peticion; la aceptacion medida (3,86/7) no es una estimacion para peticiones arbitrarias.
- Diferencias numericas abiertas entre objetivo/HF y entre modo plano y especulativo en el pipeline experimental de 35B.
- El gather del embedding cuantizado debe aplicar su escala de tensor; omitirla provoca una perdida severa de aceptacion y no es una evaluacion valida del export.
- La evaluacion de calidad se limita a 16 prompts y 96 tokens por prompt; no mide precision general del modelo.
- Licencia Apache-2.0 para pesos, con avisos adicionales en `WEIGHT_NOTICES.md`; el exportador y el parche de runtime derivan del proyecto lithos-metal (Apache-2.0).
- No se declara lista de idiomas soportados ni comportamiento ante sesgos o alucinaciones de la cabeza, que hereda los del objetivo.
- Fecha de creacion del repositorio (2026-10-04) y bajo numero de descargas (78): ecosistema muy reciente y poca validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LithosAI/Qwen3.6-35B-A3B-DSpark-NVFP4
- Modelo objetivo: https://huggingface.co/nvidia/Qwen3.6-35B-A3B-NVFP4
- Runtime lithos-metal: https://github.com/lithos-ai/lithos-metal
- Release v0.1.2: https://github.com/lithos-ai/lithos-metal/releases/tag/v0.1.2
- Instrucciones de instalacion: https://github.com/lithos-ai/lithos-metal/blob/v0.1.2/docs/installation.md
- Notas de soporte del pipeline hibrido MoE: https://github.com/lithos-ai/lithos-metal/blob/v0.1.2/docs/qwen-hybrid-moe.md
- Validacion del export: `validation.json` en el repositorio del modelo
- Conversion y politica de cuantizacion: `conversion.json` en el repositorio del modelo
