# firecrab-io/Kimi-K3.1-Pro-DSpark-exlr8-k1p5

## Resumen

Kimi-K3.1-Pro-DSpark-exlr8-k1p5 es un ajuste fino con conciencia de cuantización (quantization-aware fine-tune) del modelo borrador (draft model) `Inferact/Kimi-K3.1-Pro-DSpark`, desarrollado por el usuario `firecrab-io`. No es un modelo generativo autónomo: es un modelo de decodificación especulativa diseñado para acelerar la inferencia del modelo objetivo cuantizado a 1,5 bits `kindlingai/Kimi-K3.1-Pro-exlr8-k1p5`, dentro del stack Tessera.

El problema que resuelve es concreto: el borrador original se entrenó contra el modelo base en BF16, por lo que al emparejarlo con el objetivo cuantizado a 1,5 bits las señales internas (hidden-state taps de las capas 76, 80, 84, 88 y 92) y la distribución del siguiente token se desalinean, lo que reduce la tasa de aceptación del borrador y descalibra su cabeza de confianza. Este checkpoint reajusta los pesos del borrador usando exclusivamente completions on-policy y taps extraídos directamente del objetivo cuantizado.

El modelo tiene 2.479.976.577 parámetros en formato safetensors BF16 (4,7 GB, 62 tensores) y mantiene exactamente los mismos nombres, formas y `config.json` que el borrador original, por lo que es un reemplazo directo. Su relevancia actual radica en que la decodificación especulativa sin pérdida es una de las vías más eficaces para reducir la latencia en modelos grandes cuantizados agresivamente, y este checkpoint demuestra ganancias medibles de throughput sin alterar la distribución de salida del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificación especulativa (DSpark), transformer con hidden-state taps y cabeza de confianza; compatible con `config.json` del borrador base |
| Parametros totales | 2.479.976.577 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos en BF16; adaptado específicamente como borrador para objetivo cuantizado a 1,5 bits (EXLR8 k1p5) |
| Idiomas soportados | no disponible (los benchmarks cubren inglés, ruso y código en Python, Rust, C++, TypeScript y Go) |
| Licencia | `kimi-k3.1-pro` (license: other, con enlace a LICENSE) |
| Formato de pesos | safetensors (BF16, 62 tensores, 4,7 GB) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa de la familia DSpark, que opera leyendo hidden-state taps de capas intermedias del modelo objetivo (concretamente las capas 76, 80, 84, 88 y 92) y prediciendo varios tokens por paso con una cabeza de confianza asociada. La decodificación especulativa es sin pérdida: el borrador propone tokens que el objetivo verifica, de modo que la distribución de salida del modelo objetivo no se altera.

El entrenamiento de este checkpoint parte de los pesos de `Inferact/Kimi-K3.1-Pro-DSpark` y los adapta mediante ajuste fino con conciencia de cuantización, usando el 100 % de completions on-policy y taps exactos extraídos directamente de `Kimi-K3.1-Pro-exlr8-k1p5`. Los datos de entrenamiento incluyen trazas internas de agentes de código multi-turno además de fuentes de prompts abiertas. El propósito del ajuste es realinear tanto los taps como la distribución del siguiente token respecto al objetivo cuantizado, y recalibrar la cabeza de confianza del borrador, que en el modelo original estaba calibrada contra BF16. El checkpoint incluye parche de volcado de taps y scripts de benchmark en el repositorio complementario.

## Capacidades

- Aceleración de inferencia mediante decodificación especulativa sin pérdida sobre el objetivo `kindlingai/Kimi-K3.1-Pro-exlr8-k1p5`.
- Predicción multi-token por paso (hasta `block_size = 7` según la nota del benchmark) con cabeza de confianza calibrada contra el objetivo cuantizado.
- Mejora de aceptación en dominios de prosa (inglés y ruso), código en cinco lenguajes, JSON estructurado y modos con razonamiento (think).
- Soporte de escenarios multi-turno con tool calling (evaluado con dos prompts personalizados de agente de código).
- Compatibilidad directa con `tesserax` mediante el flag `--draft`, sin modificar el runtime.
- No genera texto de forma autónoma: su función es exclusivamente la propuesta de tokens dentro del pipeline especulativo.

## Casos de uso

- Servicio de inferencia de Kimi-K3.1-Pro cuantizado a 1,5 bits: desplegar este borrador junto al objetivo en `tesserax` para elevar el throughput de 33,35 a 35,12 tok/s en la geomean de seis dominios de un solo flujo (ganancia del 5,30 %), sin cambiar la distribución de salida.
- Generación de código en producción: el dominio `code_nothink` pasa de 45,01 a 47,35 tok/s (+5,20 %) con aceptación del 69,1 % al 72,3 %, adecuado para pipelines de autocompletado y revisión en cinco lenguajes.
- Agentes de código multi-turno con tool calling: el benchmark personalizado sube de 35,11 a 44,72 tok/s (+27,37 %) y la aceptación del 51,5 % al 62,8 %, lo que lo hace idóneo para orquestadores de agentes con muchas llamadas encadenadas.
- Razonamiento con modo think en código: `code_think_T0` mejora un 6,09 % y `code_think_T06` (T=0,6) un 8,73 %, útil en asistentes de programación que razonan antes de responder.
- Generación de JSON estructurado y salidas con esquema fijo: aunque la mejora en arrays repetitivos es marginal por el tail-stitching del runtime, en esquemas no repetitivos y en la suite `val_v4` se observa una ganancia del 5,8 %.
- Atención a usuarios en ruso: el dominio `prose_RU_nothink` mejora un 9,34 % en throughput y la validación offline `prose_ru` muestra un +15,4 % en tokens por paso, relevante para productos multilingües con audiencia rusohablante.
- Reducción de coste en clústeres de GPUs: al aumentar tokens por paso (de 2,65 a 2,75 en prosa inglesa) se reduce el número de pasos del objetivo y, por tanto, el coste computacional por token generado en despliegues con `8x NVIDIA DGX Spark (GB10)`.

## Benchmarks y rendimiento

Throughput en vivo sobre `8x NVIDIA DGX Spark (GB10)`, `tesserax v0.6.10`, `slots = 4`, suite de 29 prompts, 512 tokens máximos de salida:

| Dominio | Stock (tok/s) | Adaptado (tok/s) | Delta | tok/step | Aceptación |
|---|---:|---:|---:|---:|---:|
| `prose_EN_nothink` | 31,75 | 32,58 | +2,61 % | 2,65 -> 2,75 | 57,8 % -> 57,7 % |
| `prose_RU_nothink` | 31,28 | 34,20 | +9,34 % | 2,54 -> 2,79 | 50,4 % -> 55,9 % |
| `code_nothink` | 45,01 | 47,35 | +5,20 % | 4,04 -> 4,27 | 69,1 % -> 72,3 % |
| `json_nothink` | 56,87 | 56,95 | +0,14 % | 5,54 -> 5,59 | 76,7 % -> 76,6 % |
| `code_think_T0` | 29,55 | 31,35 | +6,09 % | 2,40 -> 2,52 | 48,4 % -> 55,3 % |
| `code_think_T06` | 18,32 | 19,92 | +8,73 % | 2,13 -> 2,52 | 40,5 % -> 48,1 % |
| Geomean 6 dominios | 33,35 | 35,12 | +5,30 % | — | — |
| `C2_think_T0` (2 flujos) | 35,18 | 33,63 | -4,41 % | 2,34 -> 2,36 | — |
| Geomean 7 dominios | 33,61 | 34,90 | +3,86 % | — | — |
| Tool calling multi-turno | 35,11 | 44,72 | +27,37 % | 3,01 -> 4,03 | 51,5 % -> 62,8 % |
| Geomean 8 dominios | 33,79 | 36,00 | +6,54 % | — | — |

Validación offline retenida `val_v4` (n = 120, 20 secuencias por dominio), tokens por paso en greedy exacto (T=0) y esperados (T=0,6):

| Dominio | Stock (T=0 / T=0,6) | Adaptado (T=0 / T=0,6) | Ganancia | KL(1.0) |
|---|---:|---:|---:|---:|
| `prose_en` | 3,412 / 3,447 | 3,483 / 3,510 | +2,1 % / +1,8 % | 2,114 -> 1,975 |
| `prose_ru` | 3,526 / 3,497 | 4,069 / 4,043 | +15,4 % / +15,6 % | 2,430 -> 1,898 |
| `code_nothink` | 5,397 / 5,458 | 5,652 / 5,689 | +4,7 % / +4,2 % | 0,857 -> 0,734 |
| `json_nothink` | 5,835 / 5,799 | 6,17 / (no disponible) | (no disponible) | (no disponible) |

## Requisitos de hardware

- VRAM para el borrador: 4,7 GB en BF16 (62 tensores, 2.479.976.577 parámetros), que se suman a la memoria requerida por el modelo objetivo cuantizado a 1,5 bits.
- GPU de referencia en las mediciones: `8x NVIDIA DGX Spark (GB10)` con `tesserax v0.6.10` y `slots = 4`.
- Cabe en GPU de consumo para el componente borrador por su tamaño (4,7 GB), aunque el modelo objetivo de 1,5 bits y el runtime determinan el requisito total; no se especifican cifras de VRAM total en la información disponible.
- Despliegue: `tesserax` mediante `--draft` apuntando al directorio descargado; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la información proporcionada.
- Latencia y throughput: 80-98 ms por paso en el hardware de referencia; geomean de 35,12 tok/s en seis dominios de un solo flujo y hasta 47,35 tok/s en código sin razonamiento. Los valores absolutos varían según GPU, tamaño de lote y versión de Tessera.

## Comparativa con modelos similares

| Modelo | Parámetros | Función | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-DSpark-exlr8-k1p5 (este) | 2.479.976.577 | Borrador especulativo adaptado a objetivo 1,5 bits | no disponible | `kimi-k3.1-pro` | Hugging Face (firecrab-io) |
| Inferact/Kimi-K3.1-Pro-DSpark | no disponible | Borrador especulativo original, calibrado contra BF16 | no disponible | no disponible | Hugging Face (Inferact) |
| kindlingai/Kimi-K3.1-Pro-exlr8-k1p5 | no disponible | Modelo objetivo cuantizado a 1,5 bits (EXLR8) | no disponible | no disponible | Hugging Face (kindlingai) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a función, licencia y disponibilidad.

## Limitaciones y advertencias

- Alcance restringido: está adaptado exclusivamente para `kindlingai/Kimi-K3.1-Pro-exlr8-k1p5`. Sobre BF16, FP8 u otras cuantizaciones (por ejemplo, 2 bits `k2`) no se esperan ganancias e incluso puede degradar el rendimiento; esos casos requieren recolectar taps del objetivo correspondiente.
- Dependencia de hardware y runtime: las cifras de throughput se midieron en `8x NVIDIA DGX Spark (GB10)` con `tesserax v0.6.10` y `slots = 4`; los valores absolutos y los deltas relativos variarán en otras GPUs, lotes y versiones de Tessera.
- Varianza en `C2_think_T0`: en la ejecución con v0.6.10 midió -4,41 % (35,18 -> 33,63 tok/s) pese a subir ligeramente tokens por paso; en una medición anterior de 2 pasadas con v0.6.7 midió +8,02 % (promedio) y +15,08 % (pasada 2). Los registros JSON están en el repositorio complementario.
- Los dos prompts de tool calling multi-turno son personalizados y se reportan por separado de las geomeans de dominio general; los datos de entrenamiento incluyen trazas internas de agentes de código, lo que afecta solo al throughput, no a la precisión del objetivo.
- La decodificación especulativa es sin pérdida, por lo que este modelo no altera la distribución de salida del objetivo; no obstante, no debe usarse como modelo generativo independiente.
- Licencia `kimi-k3.1-pro` con `license: other`: es necesario revisar el archivo LICENSE para confirmar las condiciones de uso comercial y redistribución.
- Riesgo de alucinación y sesgos: no evaluados de forma específica para este checkpoint; heredados del modelo objetivo y fuera del alcance del ajuste.
- Idiomas soportados no declarados en la información disponible; los benchmarks cubren inglés, ruso y cinco lenguajes de programación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/firecrab-io/Kimi-K3.1-Pro-DSpark-exlr8-k1p5
- Modelo base: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
- Modelo objetivo cuantizado: https://huggingface.co/kindlingai/Kimi-K3.1-Pro-exlr8-k1p5
- Repositorio de código, parche de volcado de taps y scripts de benchmark: https://github.com/firecrab-io/dspark-quant-adapt
- Runtime Tessera: https://github.com/kindlingai/tessera
