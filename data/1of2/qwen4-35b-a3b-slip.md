# 1of2/Qwen4-35B-A3B-slip

## Resumen
`1of2/Qwen4-35B-A3B-slip` es un paquete de pesos en formato propietario `.slip` (Slipstream v2) de un modelo Qwen4-35B-A3B, publicado por el usuario 1of2 y derivado de `unsloth/Qwen4-35B-A3B-GGUF`. No es un modelo nuevo: es una redistribucion optimizada para Apple Silicon que reorganiza los expertos enrutados de un modelo MoE (35B parametros totales, 3B activos segun el nombre) e incluye una torre de vision multimodal, pesos MTP nativos y un drafter especulativo DFlash2.

Su relevancia es de infraestructura mas que de modelado: propone un formato de empaquetado que combina residencia parcial en GPU (Metal), streaming de parametros PLE desde SSD y sidecars de paginacion calibrados (`expert_prior`, `forecast_gates`) para ejecutar un MoE de 35B en Macs de 32 a 128 GiB de memoria unificada. El repo ocupa 219 GiB e incluye dos cuantizaciones (`ud-q4-k-xl` y `ud-q6-k-xl`).

La ficha se basa exclusivamente en la informacion publicada en Hugging Face y en la model card; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferido del nombre A3B y de la mencion a expertos enrutados); detalles internos no disponibles |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | 3B (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `ud-q4-k-xl` (38,55 GiB en disco) y `ud-q6-k-xl` (43,89 GiB en disco); KV en FP16 en las tres primeras capas de atencion y NVFP4 en las otras siete |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `.slip` (Slipstream v2) con sidecars `.prior.json` y `.fgates`; checkpoint selector en safetensors |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base, solo el empaquetado Slipstream: expertos enrutados intercalados, torre de vision multimodal, PLE (probablemente parameter-level embeddings) transmitidos desde SSD en Q5_1, y pesos nativos MTP (multi-token prediction) junto con un drafter DFlash2 para decodificacion especulativa. El runtime usa rechazo especulativo exacto y, en la ruta causal por defecto, DFlash2 sin MTP.

El unico entrenamiento documentado corresponde al selector F7 del paquete Q4: una correccion de rango 16 entrenada sobre 125.000 ejemplos on-policy del selector F5 y plegada en dos tablas BF16 de seleccion de tokens del drafter RadixArk DFlash2. Los datos citados son MBPP, GSM8K, Databricks Dolly 15k e entradas de vision generadas, no logs de servicio. El resto de los 1.387 tensores y cuatro assets no cambian respecto al paquete original. No hay informacion sobre el preentrenamiento del modelo Qwen4-35B-A3B subyacente (tokens, composicion del dataset, RLHF/DPO).

## Capacidades
- Generacion de texto y razonamiento (heredadas del modelo base Qwen4-35B-A3B; sin detalles publicados).
- Capacidades de vision: el paquete incluye una torre de vision multimodal.
- Decodificacion especulativa con drafter DFlash2 y pesos MTP nativos para acelerar la generacion.
- Ejecucion en Apple Silicon con residencia parcial en GPU Metal y streaming de PLE desde SSD.
- Paginacion adaptativa de expertos en Macs de 32 GiB (42-55% residentes en Q6).
- Soporte de tool calling, agentes, modo thinking o audio: no disponible en la informacion proporcionada.

## Casos de uso
- Inferencia local de un MoE de 35B en Macs de 32-48 GiB: el paquete `ud-q4-k-xl` con `memory = "auto"` permite ejecutar el modelo con expertos enrutados residentes (19,92 GiB) y PLE transmitido desde SSD (14,31 GiB), algo inviable con un GGUF convencional del mismo tamano.
- Despliegue en Macs de 64-128 GiB con residencia completa en GPU: `ud-q6-k-xl` mantiene el 100% de los expertos en GPU (24,61 GiB) mas 14,31 GiB de PLE en streaming, adecuado para estaciones de trabajo Apple Silicon dedicadas a inferencia.
- Prototipado de aplicaciones multimodales en local: la torre de vision incluida permite tareas de comprension de imagen sin depender de APIs externas, con la ventaja de privacidad de ejecutar en hardware propio.
- Aceleracion de generacion interactiva: el drafter DFlash2 con rechazo especulativo exacto reduce el coste por token en decodificacion autoregresiva, util en asistentes de chat o generacion de codigo con latencia perceptible.
- Evaluacion de tecnicas de streaming de pesos: el paquete sirve como banco de pruebas para investigar paging de expertos y sidecars calibrados (`expert_prior`, `forecast_gates`) en entornos con memoria limitada.
- Actualizacion incremental de paquetes: el mecanismo de reemplazo del selector F7 (242,5 MiB) sobre una instalacion Q4 existente permite mejorar el rendimiento sin redescargar 38,55 GiB, util en flotas con ancho de banda limitado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta mediciones del selector F7 frente al selector Q4 original en un M4 Max de 128 GiB:

| Metrica | Selector original | Selector F7 | Mejora |
|---|---|---|---|
| Throughput comprometido (panel 1) | linea base | +2,91% | 2,91% |
| Throughput comprometido (panel 2) | linea base | +3,63% | 3,63% |
| Energia por token (panel 1) | 0,8787 J | 0,8580 J | -2,36% |
| Energia por token (panel 2) | 0,9186 J | 0,8851 J | -3,64% |

Las mediciones corresponden a dos paneles held-out de 16 problemas, cuatro semillas y temperaturas 0,7 y 1,0, con expertos completamente residentes en memoria. No establecen mejoras bajo paginacion, en otro hardware ni para Q6.

## Requisitos de hardware
- RAM recomendada: >= 32 GiB para `ud-q4-k-xl`; >= 64 GiB para `ud-q6-k-xl` (aunque Q6 puede ejecutarse en 32 GiB con paginacion adaptativa de expertos, 42-55% residentes).
- Residencia en GPU Metal: 2,54 GiB fijos en Q4 y 2,89 GiB en Q6, mas los expertos enrutados (19,92 GiB en Q4, 24,61 GiB en Q6) si caben.
- PLE transmitido desde SSD: 14,31 GiB en ambas cuantizaciones, en Q5_1.
- Hardware de referencia: Apple Silicon (M4 Max de 128 GiB en las mediciones). No hay datos para GPU NVIDIA/AMD.
- Despliegue: runtime Slipstream (build `cf7b6b77` probado), con `slipstream pull` e importador `qwen4-import`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput absolutos: no disponibles; solo se publican mejoras relativas del selector F7.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| 1of2/Qwen4-35B-A3B-slip | 35B totales / 3B activos | no disponible | `.slip` (Slipstream v2) | Apache 2.0 | Optimizado para Apple Silicon con streaming de PLE |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | GGUF | no disponible | Modelo base del que deriva este paquete |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | Drafter especulativo usado por el paquete |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias
- El formato `.slip` es propietario y requiere el runtime Slipstream; no es portable a vLLM, llama.cpp u otros motores sin conversion.
- La model card advierte de que una actualizacion del binario no reemplaza un modelo ya instalado y que el manifiesto fija una version minima del runtime; builds antiguos no garantizan el mismo comportamiento de decodificacion.
- No se deben mezclar archivos `.slip` con sidecars `.prior.json` o `.fgates` de otra release: ambos estan ligados al package ID.
- Las mejoras de throughput y energia del selector F7 solo estan verificadas en un M4 Max de 128 GiB con expertos residentes; no hay evidencia bajo paginacion, en otro hardware ni para Q6.
- El rechazo especulativo exacto implica que un cambio de propuestas puede alterar el texto muestreado incluso con semilla fija.
- Riesgo de alucinacion, sesgos, limitaciones de idioma y restricciones de contexto: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `unsloth/Qwen4-35B-A3B-GGUF`, no disponible en la ficha.

## Enlaces
- Hugging Face: https://huggingface.co/1of2/Qwen4-35B-A3B-slip
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Slipstream (build probado): https://github.com/1of2-ai/slipstream/tree/cf7b6b777480806053b0f7697d3fa120ce863494
- Metodo y comprobaciones de paridad: https://github.com/1of2-ai/slipstream/blob/cf7b6b777480806053b0f7697d3fa120ce863494
- Dataset MBPP: https://github.com/google-research/google-research/tree/4f8b1d34ffe4f6440b4ed5a14af16b22699e8546/mbpp
- Dataset GSM8K: https://github.com/openai/grade-school-math/tree/3101c7d5072418e28b9008a6636bde82a006892c
- Dataset Databricks Dolly 15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k/tree/bdd27f4d94b9c1f951818a7da7fd7aeea5dbff1a
