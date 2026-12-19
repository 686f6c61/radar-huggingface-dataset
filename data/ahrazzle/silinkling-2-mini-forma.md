# ahrazzle/SilInkling-2-Mini-FormA

## Resumen
SilInkling-2-Mini-FormA es una version cuantizada de Inkling-2-Mini, un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado originalmente por Thinking Machines. El modelo base tiene 26,39B parametros totales, con 5,35B activos en configuracion K=3, y una arquitectura de 24 capas fisicas con un nucleo recurrente (capas 6 a 17 ejecutadas tres veces, equivalentes a 48 capas logicas). La version FormA ha sido producida por Moissanite Labs / Foundation-0 mediante cuantizacion en retícula A_16 Block-H4 con codificacion Extended Hamming [16, 11, 4] y refinamiento sin retropropagacion de 168 tensores del nucleo recurrente.

El objetivo declarado es ejecutar el modelo en una GPU de consumo de 8 GiB (RTX 3080 Laptop) con 31 GiB de RAM de sistema, logrando 6,1063 GiB de VRAM pico asignada y una velocidad de 3,608 tok/s. El modelo esta marcado por sus propios autores como KILL_FALSIFIED con solo 1 de 4 suites de aceptacion superadas, lo que indica que varias metricas pre-registradas no alcanzaron los umbrales estrictos definidos (memoria reservada 6,9629 GiB frente a limite de 6,5 GiB, reduccion de "chatter" del 48,88% frente al 60% objetivo, y un aumento de +0,008869 nats en la NLL de GSM8K en K=3). Es un experimento de investigacion sobre cuantizacion en retícula y despliegue en hardware limitado, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo recurrente (24 capas fisicas, capas 6-17 con 3 pasadas = 48 capas logicas), 128 expertos enrutados por capa con top-8 |
| Parametros totales | 26,39B (modelo base); 25,48B pesos cuantizados en esta version (13,32B segun metadatos del Hub) |
| Parametros activos | 5,35B en K=3 |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Retícula A_16 Block-H4 Extended Hamming [16, 11, 4], 3,0 bpw en expertos de capas 0-19, 4,5 bpw en capas 20-23; nucleo recurrente en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (heredada de Inkling-2-Mini) |
| Formato de pesos | Safetensors (25 shards, 14.218.151.341 B / 13,2417 GiB) |

## Arquitectura y entrenamiento
El modelo base Inkling-2-Mini emplea una arquitectura MoE con 24 capas fisicas, de las cuales las capas 6 a 17 se ejecutan tres veces (nucleo recurrente), resultando en 48 capas logicas efectivas. Cada capa contiene 128 expertos enrutados con seleccion top-8 por token. Esta version FormA aplica cuantizacion en retícula A_16 Block-H4 con codificacion Extended Hamming [16, 11, 4] para correccion de errores, con objetivos de 3,0 bpw en expertos de capas 0-19 y 4,5 bpw en capas 20-23. Los 168 tensores del nucleo recurrente se mantienen en BF16 sin cuantizar.

El refinamiento se realiza mediante una estrategia de evolucion (zero-backprop) sobre los 168 tensores del nucleo, sin gradientes y sin modificar los pesos de los expertos enrutados (0 de 24,46B modificados). Incluye un cache de expertos HYST_2 con pool limitado en bytes ponderado por frecuencia de uso, y prefix hoisting de las primeras 6 capas (calculadas una vez y reutilizadas). No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto en ingles
- Razonamiento y matematicas (evaluado en GSM8K y Countdown, con resultados mixtos)
- Soporte de conversacion multi-turno (pipeline text-generation, tag conversational)
- Capacidad de ejecucion en hardware de consumo con VRAM limitada (8 GiB)
- Refinamiento de nucleo recurrente sin retropropagacion
- Cache de expertos con tasa de acierto del 86,07%
- No incluye vision: el vision tower ha sido omitido en esta version
- No se menciona soporte de tool calling, function calling ni agentes en la informacion disponible

## Casos de uso
- Investigacion en cuantizacion de modelos MoE: el modelo sirve como banco de pruebas para evaluar tecnicas de retícula A_16 con correccion de errores Extended Hamming y su impacto en la calidad (NLL de Countdown y GSM8K) frente al modelo base en BF16.
- Despliegue experimental en portatiles con GPU de 8 GiB: permite ejecutar un modelo de 26,39B parametros en una RTX 3080 Laptop con 31 GiB de RAM de sistema, util para prototipado local sin acceso a clusters.
- Estudio de estrategias de cache de expertos: el cache HYST_2 con tasa de acierto del 86,07% y reduccion de chatter del 48,88% permite analizar el equilibrio entre memoria y latencia en arquitecturas MoE.
- Evaluacion de refinamiento sin gradientes: los 168 tensores del nucleo recurrente ajustados por estrategia de evolucion permiten comparar tecnicas de optimizacion zero-backprop frente a fine-tuning tradicional.
- Generacion de texto en ingles para tareas de conversacion: el modelo mantiene la funcionalidad de text-generation del base, aunque con las limitaciones de calidad documentadas.
- Benchmarking de latencia y consumo energetico: con 3,608 tok/s y 11,668025 J/tok en la build pre-hardening, sirve para medir eficiencia energetica de inferencia cuantizada en GPU de consumo.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia / Nota |
|---|---|---|
| Countdown NLL (K=3) | 1,237713 | Mejora desde 1,262549 antes del refinamiento |
| GSM8K NLL (K=3) | +0,008869 nats | Empeora respecto al base |
| VRAM pico asignada | 6,1063 GiB | Objetivo: 8 GiB GPU |
| VRAM reservada | 6,9629 GiB | Limite pre-registrado: 6,5 GiB (no superado) |
| Velocidad | 3,608 tok/s | K=3, build pre-hardening |
| Consumo energetico | 11,668025 J/tok | Build pre-hardening |
| Tasa de acierto de cache | 86,07% | Cache de serving |
| Reduccion de chatter | 48,88% | Objetivo: 60% (no superado) |
| Contraction rho4 (K=4) | 0,676245 | Limite: < 0,618 (no superado) |
| cos34 | 0,267666 | Limite: > 0,75 (no superado) |
| Errores SECDED [16,11,4] | 0 | Sin errores de correccion |
| Gate outcome | KILL_FALSIFIED | 1/4 suites superadas |

No se han publicado resultados de MMLU, HumanEval u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 6,1063 GiB pico asignada, 6,9629 GiB reservada; nominal 10,0202 GiB de wire de computo (10,8829 GiB text wire)
- GPU recomendada por el autor: NVIDIA RTX 3080 Laptop (8 GiB, clase 80 W)
- RAM de sistema: 31 GiB
- Cabe en GPU de consumo de 8 GiB; no se especifican otras GPU compatibles
- Despliegue: transformers con from_pretrained y trust_remote_code=True; no se mencionan vLLM, llama.cpp, Ollama ni TGI
- Latencia y throughput: 3,608 tok/s en K=3 (build pre-hardening); 11,668025 J/tok
- El modelo requiere 25 shards safetensors con tablas CSR dispersas de overflow

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SilInkling-2-Mini-FormA | 26,39B total / 5,35B activos (K=3) | No disponible | 3,608 tok/s, Countdown NLL 1,237713, gate KILL_FALSIFIED | Apache 2.0 | Hugging Face (1.186 descargas) |
| thinkingmachines/Inkling-2-Mini (base) | 26,39B total / 5,35B activos | No disponible | Referencia BF16; Countdown NLL 1,262549 antes del refinamiento | Apache 2.0 | Hugging Face |
| Otros modelos MoE de ~26B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias
- El release esta marcado como KILL_FALSIFIED con solo 1 de 4 suites de aceptacion superadas: la memoria reservada (6,9629 GiB) supera el limite de 6,5 GiB, la reduccion de chatter (48,88%) no alcanza el 60% objetivo, y la NLL de GSM8K empeora +0,008869 nats en K=3.
- La contraccion K=4 (rho4 = 0,676245) y la similitud cos34 (0,267666) no cumplen los umbrales pre-registrados, lo que indica inestabilidad en la coherencia de multiples pasadas del nucleo recurrente.
- Solo soporta ingles; no hay soporte multilingue.
- No incluye vision: el vision tower ha sido omitido, por lo que no procesa imagenes.
- Los resultados de Pass@1 se basan en muestras muy pequenas (n=4 / n=2), lo que limita la significancia estadistica.
- El rendimiento (3,608 tok/s) es bajo para uso interactivo en produccion.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo personalizado del autor.
- La licencia Apache 2.0 permite uso comercial, pero el estado experimental y los fallos de gate desaconsejan su uso en produccion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni longitud de contexto.
- El modelo base tiene 26,39B parametros totales pero solo 5,35B activos en K=3; el comportamiento con otros valores de K no esta documentado en detalle.

## Enlaces
- Hugging Face: https://huggingface.co/ahrazzle/SilInkling-2-Mini-FormA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/LICENSE
- Coleccion de LLMs cuantizados: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub (toolkit de cuantizacion): https://github.com/Moissanite-Labs/siliquant
