# 0WD0/wime-syllable-40m

## Resumen

wime-syllable-40m es el modelo de sílabas del método de entrada chino de doble pinyin wime para Emacs, desarrollado por el usuario 0WD0. Su función es puntuar un carácter chino por cada sílaba pinyin introducida, condicionado por el texto previo al cursor, y se combina con un modelo de lenguaje grande (Qwen3.5-2B-Base o Qwen3.5-9B-Base) para decodificar frases completas en una GPU local.

Con 40,0 millones de parámetros, el modelo emplea una arquitectura de transductor: una red causal de caracteres de 8 capas (448 de ancho) procesa el contexto y los caracteres ya emitidos, un codificador bidireccional de 6 capas (384 de ancho) procesa las sílabas, y las 4 capas superiores de caracteres atienden al codificador mediante atención cruzada. El modelo es independiente del diseño de teclado y acepta sílabas con inicial, final y tono opcional, de modo que entradas sin tono, con tono o a medio escribir comparten el mismo modelo.

Es relevante porque demuestra que un modelo pequeño y especializado (40M) puede resolver la parte de puntuación de un método de entrada neuronal sin depender exclusivamente de un LLM, reduciendo el coste computacional de la decodificación en local y permitiendo integrarse en un editor como Emacs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor: red causal de caracteres (8 capas, 448) + codificador bidireccional de sílabas (6 capas, 384) + atención cruzada y cabeza conjunta |
| Parametros totales | 40.005.952 (40,0M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 64 caracteres de contexto izquierdo |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | Chino (zh), solo chino simplificado |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (FP16), formato `wime-syllable-transducer-v1`, sha256 `b7a2381c23dd7d7fee8e559e0da6e826c594c0a07d944d89f82fc3e23038be83` |

## Arquitectura y entrenamiento

El modelo es un transductor neuronal con dos ramas. La rama de caracteres es una red causal de 8 capas y 448 de ancho que lee el contexto izquierdo (hasta 64 caracteres) y los caracteres ya generados. La rama de sílabas es un codificador bidireccional de 6 capas y 384 de ancho que codifica cada sílaba como inicial, final y tono opcional, permitiendo partes desconocidas. Las 4 capas superiores de la red de caracteres atienden al codificador mediante atención cruzada, y una cabeza conjunta puntúa el carácter de cada sílaba a través de la embedding de caracteres compartida (tied). El vocabulario tiene 13.254 tokens, de los cuales 12.408 son caracteres chinos.

La red de caracteres parte de un modelo de lenguaje de caracteres preentrenado sobre la parte china de C4 y LCCC, que wime ajustó a entrada condicionada por pinyin; el codificador, la atención cruzada y la cabeza conjunta se entrenan de forma conjunta. El entrenamiento constó de 24.000 pasos con 384 estados (frases completas, prefijos, continuaciones tras un commit y un 10% de tramos cortos de 2 a 7 caracteres) sobre 1,32 millones de frases, con un 70% de composiciones sin tono, un 4% de cuota técnica, dropout 0,05, label smoothing 0,02 y weight decay 0,03 en pesos 2D+ (esquema coseno hasta el 2% del LR máximo). Las fuentes de datos incluyen C4 (parte china), LCCC, CHID, WildChat-1M, Wikipedia china (2026-10-01), Fineweb-Edu-Chinese-V2.1, MNBVC (Zhihu, foro, wiki y noticias) y documentación técnica (Python, Kubernetes, OpenHarmony, React, Vue, MDN, Apache Doris, PaddlePaddle, TRPL, Rust by Example, RIME).

## Capacidades

- Puntuación de un carácter chino por sílaba pinyin, condicionada por el contexto izquierdo.
- Acepta sílabas con inicial, final y tono opcional; también entradas a medio escribir o sin tono.
- Independiente del diseño de teclado: sirve para Microsoft, Xiaohe, Sogou y Ziranma (solo Microsoft fue evaluado).
- Integración con un LLM (Qwen3.5-2B-Base o Qwen3.5-9B-Base) para decodificación de frases completas.
- Aplicación de códigos auxiliares (shape codes) y tonos tecleados como restricciones en la búsqueda de wime.
- Soporte de tonos de cita (citation tones) evaluado.
- No es un modelo de propósito general: no genera texto libre, no hace tool calling ni razonamiento multi-paso.

## Casos de uso

- Método de entrada chino en Emacs: el modelo puntúa cada sílaba pinyin y wime lo fusiona con un LLM para proponer la frase completa, permitiendo escribir chino en local con GPU.
- Decodificación de doble pinyin sin tonos: al aceptar inicial y final con tono desconocido, cubre el caso de tecleo habitual sin tonos en Microsoft, Xiaohe, Sogou o Ziranma.
- Corrección de prefijos y continuaciones: el modelo está entrenado con prefijos y continuaciones tras un commit, lo que permite sugerir el siguiente carácter tras confirmar parte de la frase.
- Restricción por tonos tecleados: cuando el usuario introduce tonos, wime los aplica como restricción en la búsqueda, mejorando la precisión de la selección de carácter.
- Integración en pipelines de entrada personalizados: al ser un transductor de 40M en FP16, puede cargarse en una GPU modesta junto a un LLM pequeño para decodificación local.
- Evaluación de métodos de entrada neuronales: sirve como componente de referencia para comparar estrategias de fusión con LLM (pesos 1,5, 1,8, 2,5) y tamaño de haz (beam 32).

## Benchmarks y rendimiento

Precisión de frase del decodificador completo de wime (este modelo más Qwen3.5-2B-Base con peso 1,8 frente a v3 con peso 1,5, beam 32), doble pinyin Microsoft sin tonos, cada frase tecleada tras su contexto izquierdo real:

| Conjunto | Casos | Este modelo (v4) | v3 anterior (mismo decodificador) |
|---|---:|---:|---:|
| `dev-v2` (completo) | 759 | 711 | 708 |
| `dev-v2` (prefijo / continuación) | 193 / 193 | 182 / 189 | 182 / 186 |
| `balanced-dev-v1` (completo) | 591 | 567 | 566 |
| Suites de regresión (6 suites) | 535 | 512 | 505 |
| `test-v3` (antes reservado) | 208 | 186 | 186 |
| Solo transductor (`dev-v2` / `balanced-dev-v1`, sin LM) | 759 / 591 | 577 / 411 | 529 / 383 |
| Tonos de cita (`dev-v2` / `balanced-dev-v1`) | 759 / 591 | 742 / 575 | 740 / 573 |

Con Qwen3.5-9B-Base (peso 2,5), este modelo alcanza 572/591 (96,8%) en `balanced-dev-v1`.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 80 MB en FP16 para los 40,0M de parámetros (el repositorio ocupa 0,2 GB).
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre; el modelo se usa junto a un LLM (Qwen3.5-2B-Base o Qwen3.5-9B-Base), que domina el consumo de memoria.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna; el LLM acompañante condiciona el requisito real (2B en FP16 ~4 GB, 9B en FP16 ~18 GB).
- Opciones de despliegue: carga mediante el runtime propio de wime (`wime_runtime/transducer.py` y `wime_runtime/charlm.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en la información proporcionada. El modelo es un componente específico de un método de entrada (transductor de sílabas pinyin) y no un LLM de propósito general; la comparación relevante es con versiones anteriores del propio wime (v3 frente a v4), cuyos resultados se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- Los caracteres fuera de los 12.408 que conoce reciben casi cero probabilidad, por lo que el decodificador no puede producirlos; wime los ofrece desde su retícula de diccionario.
- Entrenado y evaluado solo en chino simplificado.
- Las lecturas de los datos de entrenamiento son automáticas (basadas en G2PW), no revisadas manualmente.
- Licencia CC-BY-SA-4.0, la más restrictiva de las fuentes de entrenamiento; conviene revisar los términos de origen para uso comercial.
- Depende del runtime de wime para cargarse; no es un modelo autónomo de uso general.
- No se documentan sesgos específicos ni tasas de alucinación; el riesgo se limita a la selección de caracteres en el contexto del método de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/0WD0/wime-syllable-40m
- Repositorio wime: https://github.com/0WD0/wime
- Qwen3.5-2B-Base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Qwen3.5-9B-Base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
