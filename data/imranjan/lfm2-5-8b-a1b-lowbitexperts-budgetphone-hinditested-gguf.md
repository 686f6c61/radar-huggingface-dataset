# imranjan/LFM2.5-8B-A1B-LowBitExperts-BudgetPhone-HindiTested-GGUF

## Resumen

LFM2.5-8B-A1B-LowBitExperts-BudgetPhone-HindiTested-GGUF es una cuantización GGUF del modelo LiquidAI/LFM2.5-8B-A1B realizada por el usuario imranjan, orientada a ejecutar un modelo MoE en teléfonos Android con 6 GB de RAM mediante streaming de expertos desde memoria flash. El modelo base tiene 8,47 mil millones de parámetros totales de los cuales se activan aproximadamente 1,5 mil millones por token.

La innovación del repositorio consiste en reducir los pesos de los expertos enrutados (gate, up y down) a formatos Q3_K y Q4_K, manteniendo las partes densas (atención, convolución, router) en Q4_0, lo que reduce el tamaño del fichero un 14 % y permite alcanzar entre 1,5 y 1,7 veces más velocidad de decodificación en un Redmi Note 10S (Helio G95, UFS 2.2) respecto al Q4_0 oficial, sin pérdida medible de perplejidad en inglés, hindi e Hinglish.

Es relevante ahora porque demuestra que un modelo de 8B con arquitectura MoE puede desplegarse en hardware de gama baja usando recuperación selectiva de expertos desde almacenamiento, lo que abre la puerta a asistentes de IA locales en dispositivos móviles sin conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture-of-experts (MoE), derivado de LiquidAI/LFM2.5-8B-A1B |
| Parametros totales | 8.467.856.832 |
| Parametros activos | Aproximadamente 1,5 mil millones por token (segun la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q3_K para gate y up de expertos enrutados, Q4_K para down de expertos enrutados, Q6_K para embeddings, Q4_0 para el resto |
| Idiomas soportados | en, hi (con pruebas adicionales en Hinglish; el modelo base no declara hindi oficialmente) |
| Licencia | lfm1.0 (licencia "other" con license_name lfm1.0) |
| Formato de pesos | GGUF (fichero único de 4.158.389.600 bytes, 3,87 GiB) |

## Arquitectura y entrenamiento

El modelo base, LiquidAI/LFM2.5-8B-A1B, utiliza una arquitectura mixture-of-experts con aproximadamente 8,3B de pesos totales y cerca de 1,5B activos por token. Este repositorio no entrena ni ajusta el modelo: aplica una recuantización selectiva sobre el GGUF Q8_0 oficial usando `llama-quantize` con `--allow-requantize`, base Q4_0 y reglas específicas por tensor (Q3_K para `ffn_gate_exps` y `ffn_up_exps`, Q4_K para `ffn_down_exps`, Q6_K para embeddings, Q4_0 para el resto).

La decisión técnica clave es mantener los tensores densos en Q4_0 (más rápidos en núcleos ARM sin i8mm) y comprimir más los expertos enrutados, que en un móvil con caché de expertos limitada se leen frecuentemente desde flash: menos bytes por fallo de caché y mayor tasa de aciertos. No se usó matriz de importancia ni formatos IQ, porque en Cortex-A76 los IQ decodificaban entre 2 y 3 veces más lento que Q3_K, y las matrices de importancia sobre Q4_0 empeoraban la perplejidad en inglés e hindi un 5–8 %.

## Capacidades

- Generación de texto conversacional multilingüe (inglés, hindi y Hinglish en pruebas).
- Capacidad de modo de razonamiento (etiquetas think), desactivado en las pruebas publicadas.
- Ejecución local en dispositivos Android con llama.cpp y el motor BigMoeOnEdge (`bmoe-cli`).
- Streaming de expertos desde almacenamiento flash con caché en RAM.
- Generación de código (evaluada en una de las pruebas de velocidad).
- Respuestas a preguntas de conocimiento escolar en inglés, hindi e Hinglish.
- No se documentan tool calling, function calling ni visión en la información disponible.

## Casos de uso

- Asistente conversacional offline en móviles de gama baja: el modelo puede ejecutarse en un Android con 6 GB de RAM y UFS 2.2 leyendo expertos desde flash, con 1,5–1,7 tok/s frente a 1,0 tok/s del Q4_0 oficial.
- Responder preguntas en hindi o Hinglish en dispositivos sin conectividad: el autor midió preguntas de nivel escolar en hindi (14/20 aciertos, igual que Q4_0) e Hinglish (6/12 frente a 9/12, diferencia dentro del ruido con la muestra).
- Generación de fragmentos de código en local: las pruebas de velocidad incluyen un prompt de código donde el fichero rinde 1,67 tok/s frente a 1,02 del Q4_0 oficial.
- Prototipado de aplicaciones Android con IA local: integración vía llama.cpp y `bmoe-cli`, con un espacio de Hugging Face que estima tokens/s según el tamaño de caché y la velocidad de flash del teléfono.
- Evaluación de técnicas de cuantización MoE por capas para investigadores que quieran comparar formatos K-quant sin matriz de importancia.
- Casos de privacidad donde los datos no deben salir del dispositivo: al ejecutarse completamente en local, no requiere red.
- Test de perplejidad y calidad en modelos MoE cuantizados usando los datos publicados (WikiText-2, Wikipedia hindi, CMU Hinglish DoG).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Se documentan, no obstante, pruebas de velocidad y calidad propias del autor:

| Prueba (Redmi Note 10S, 2 hilos A76, caché 1500 MiB, greedy, thinking off) | Q4_0 oficial (tok/s) | Este fichero (tok/s) | Factor |
|---|---|---|---|
| Inglés (nevera) | 1,00 | 1,53 | 1,5× |
| Inglés (historia) | 1,05 | 1,71 | 1,6× |
| Código | 1,02 | 1,67 | 1,6× |
| Hindi | 1,41 | 2,31 | 1,6× |
| Hinglish | 1,39 | 1,58 | 1,1× |

| Calidad (perplejidad, 512 tokens, intervalos bootstrap al 90 %) | Inglés | Hindi | Hinglish |
|---|---|---|---|
| Este fichero frente a Q4_0 | +1,3 % [−2,2; +4,9] | −0,9 % [−2,7; +1,0] | +2,1 % [−1,7; +5,6] |

| Preguntas tipo test (40 preguntas, 4 rotaciones de opciones) | Q4_0 | Este fichero |
|---|---|---|
| Inglés (8) | 8 | 8 |
| Hindi (20) | 14 | 14 |
| Hinglish (12) | 9 | 6 |
| Total (40) | 31 | 28 |

El autor advierte que son pruebas pequeñas en un único teléfono y que la velocidad de lectura aleatoria de su flash varía entre 213 y 415 MB/s de una ejecución a otra, lo que provoca fluctuaciones de hasta 2×.

## Requisitos de hardware

- VRAM/RAM: el fichero ocupa 3,87 GiB; el autor lo probó en un dispositivo con 6 GB de RAM y caché de expertos de 1500 MiB.
- GPU/SoC recomendados: probado en MediaTek Helio G95 (2× Cortex-A76 + 6× A55, 6 GB LPDDR4X, UFS 2.2, Android 12).
- En GPU de consumo: no disponible; las pruebas publicadas son solo en APU móvil.
- Motores de despliegue: llama.cpp y BigMoeOnEdge (`bmoe-cli` v0.38.0); llama.cpp con `llama-quantize` para reproducir la cuantización. No se describe soporte en vLLM, TGI ni Ollama.
- Latencia: primer token entre 30 y 32 segundos en el dispositivo de prueba (frente a 45–50 s del Q4_0 oficial).
- Throughput: 1,53–2,31 tok/s según prompt e idioma; 1,8–2,5 tok/s en condiciones favorables de flash; considerando que el hindi consume aproximadamente 2,6 tokens por palabra frente a 1,3–1,4 en inglés, por palabra es más lento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fichero (LFM2.5-8B-A1B LowBitExperts GGUF) | 8,47B totales / ~1,5B activos | No disponible | 1,5–1,6× más rápido que Q4_0 en Redmi Note 10S; perplejidad sin pérdida medible | lfm1.0 | Hugging Face (492 descargas) |
| Q4_0 oficial de LiquidAI/LFM2.5-8B-A1B | 8,47B totales / ~1,5B activos | No disponible | Referencia; 1,00–1,41 tok/s en el mismo teléfono | lfm1.0 | Q8_0/Q4_0 oficiales de LiquidAI |
| Q8_0 oficial de LiquidAI/LFM2.5-8B-A1B | 8,47B totales / ~1,5B activos | No disponible | No probado en teléfono en la model card | lfm1.0 | Hugging Face |
| Versiones con matriz de importancia (B y C, no publicadas) | Igual | No disponible | Pierden 5–8 % de perplejidad en inglés e hindi | No aplica | No publicadas |

## Limitaciones y advertencias

- Es un trabajo derivado no afiliado ni respaldado por Liquid AI; LFM y Liquid AI son marcas de sus titulares.
- El modelo base no declara el hindi como idioma oficial; las pruebas en hindi son mediciones, no validación de entrenamiento.
- En Hinglish la calidad cae: 6/12 preguntas frente a 9/12; el autor lo considera cerca del ruido dado el tamaño de la muestra, pero es el idioma donde se nota primero la pérdida de bits.
- En el prompt de Hinglish el fichero responde en inglés en lugar de devanagari, lo que reduce la ganancia de velocidad medida.
- La velocidad depende mucho del almacenamiento: se midió 213–415 MB/s en el mismo teléfono en ejecuciones distintas, con variaciones de hasta 2×.
- La longitud de contexto no está documentada en la información disponible.
- La licencia lfm1.0 puede imponer restricciones de uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de producción.
- Perplejidad e intervalos de confianza incluyen cero, pero el autor insiste en que son pruebas pequeñas y en un único dispositivo; no deben interpretarse como una validación exhaustiva.
- El repositorio tiene 0 likes y 492 descargas; no hay evidencia de despliegue en producción.
- No se documenta soporte de tool calling, visión, audio ni longitudes de contexto extensas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/imranjan/LFM2.5-8B-A1B-LowBitExperts-BudgetPhone-HindiTested-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Calculadora de velocidad para móviles: https://huggingface.co/spaces/imranjan/phone-moe-calculator
- Licencia (archivo en el repositorio): https://huggingface.co/imranjan/LFM2.5-8B-A1B-LowBitExperts-BudgetPhone-HindiTested-GGUF/blob/main/LICENSE
