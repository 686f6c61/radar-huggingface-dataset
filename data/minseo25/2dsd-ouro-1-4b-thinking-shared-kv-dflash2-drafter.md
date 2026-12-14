# minseo25/2dsd-ouro-1.4b-thinking-shared-kv-dflash2-drafter

## Resumen

El modelo `minseo25/2dsd-ouro-1.4b-thinking-shared-kv-dflash2-drafter` es un modelo borrador (drafter) de decodificación especulativa diseñado para acelerar la inferencia de modelos de lenguaje con bucles (looped language models). Lo desarrolla Minseo Kim y colaboradores del SqueezeAILab (UC Berkeley), y se publica bajo licencia Apache 2.0. No es un modelo de propósito general, sino un componente auxiliar que se acopla a un modelo objetivo concreto: `minseo25/2dsd-ouro-1.4b-thinking-shared-kv`, una variante del Ouro-1.4B-Thinking de ByteDance con compartición de KV entre bucles.

El problema que resuelve es el coste de decodificación de los modelos con bucles, que ejecutan varias pasadas recurrentes sobre su estado oculto antes de emitir cada token. La técnica 2DSD (Two-Dimensional Speculative Decoding) explota dos ejes de paralelismo: los tokens y las profundidades de bucle, de modo que un único borrador propone tokens que el modelo objetivo verifica en el último bucle. Según la model card, esto se traduce en aceleraciones de entre 4,6× y 9,0× en throughput de decodificación sobre el modelo autorregresivo base.

El borrador tiene 414.819.584 parámetros (unos 415 millones) y un tamaño de repositorio de 0,8 GB. Está construido sobre el backbone Qwen3 y emplea los embeddings congelados y la cabeza LM del modelo objetivo. Es relevante ahora porque la decodificación especulativa se ha consolidado como la vía práctica para reducir latencia en producción, y este trabajo extiende la idea a arquitecturas con bucles, un patrón emergente en modelos de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2: backbone transformer de 5 capas con convoluciones causales intra-bloque, selector de candidatos (rango 256, top 16) y tamaño de bloque k = 16 |
| Parametros totales | 414.819.584 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | minseo25/2dsd-ouro-1.4b-thinking-shared-kv (derivado de ByteDance/Ouro-1.4B-Thinking) |
| Ancho oculto | 2048 |
| Capas del modelo objetivo usadas | 5 de 24 (indices 1, 6, 11, 16, 21) |
| Profundidades de bucle soportadas | r = 1, 2, 3, 4 (R = 4) |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

El borrador es un DFlash-2 compuesto por un backbone de 5 capas transformer con el ancho oculto del objetivo (2048) e incorpora convoluciones causales dentro de cada bloque, junto con un selector de candidatos de rango 256 que filtra los 16 tokens más probables por paso. El tamaño de bloque especulativo es k = 16. Un único borrador sirve para todas las profundidades de bucle r = 1, …, R, con R = 4, lo que evita mantener un borrador distinto por profundidad.

La entrada de contexto se construye a partir de cinco capas del modelo objetivo (índices 0-based 1, 6, 11, 16 y 21 de 24). Al generar en el bucle r, el contexto combina características del bucle R de los tokens ya confirmados con características del bucle r de los tokens en vuelo. El borrador reutiliza los embeddings congelados y la cabeza LM del objetivo, mientras que el embedding de máscara sí se entrena. El entrenamiento se realizó sobre rollouts de 13.000 prompts durante 20 épocas con tamaño de bloque 16, muestreando las profundidades de entrenamiento con probabilidades (0,5; 0,125; 0,125; 0,25) para r = 1, 2, 3, 4. No se documentan en la información disponible detalles sobre composición del dataset, uso de RLHF o DPO, ni número de tokens de entrenamiento.

La innovación clave es la verificación bidimensional: 2DSD verifica con el último bucle, de modo que conserva las salidas greedy y la distribución de muestreo del modelo objetivo, sin degradar la calidad. El pipeline de decodificación por defecto es greedy; para muestreo se emplean `--temperature 0.6 --top-p 0.95`.

## Capacidades

- Decodificación especulativa para modelos con bucles: propone bloques de hasta 16 tokens que el modelo objetivo verifica en el último bucle.
- Aceleración de inferencia sin alterar la distribución de salida del objetivo (preserva salidas greedy y muestreo).
- Soporte de múltiples profundidades de bucle (r = 1 a 4) con un único conjunto de pesos.
- Integración con el modelo objetivo Ouro-1.4B-Thinking con compartición de KV (W = 64).
- Modo de decodificación greedy y muestreo con temperatura y top-p configurables.
- No es un modelo generativo autónomo: no se usa de forma independiente, sino acoplado al objetivo y ejecutado mediante el repositorio 2DSD.
- Capacidades multilingües, tool calling, visión o audio: no disponibles (el modelo hereda lo que soporte el objetivo, pero la información no lo detalla).

## Casos de uso

- Servicio de razonamiento matemático de baja latencia: acoplado al objetivo Ouro-1.4B-Thinking, permite servir consultas de tipo GSM8K o MATH-500 con un throughput de 588 a 728 tok/s en H100 NVL, adecuado para asistentes interactivos que resuelven problemas paso a paso.
- Generación de código en pipelines de CI/CD: con 818 tok/s en HumanEval+ y 1.090 tok/s en MBPP+, el borrador hace viable la generación y verificación de parches o tests dentro de flujos automatizados donde la latencia por invocación es crítica.
- Evaluación masiva de benchmarks de razonamiento: al multiplicar por 6,37× el throughput medio, permite ejecutar suites completas (AIME, GPQA-Diamond, OlympiadBench) en una fracción del tiempo, útil para investigación y comparativas de modelos.
- Despliegue de agentes multi-paso: en tareas que encadenan muchas llamadas cortas al modelo, la reducción de latencia por token se acumula y mejora la experiencia en bucles de razonamiento y uso de herramientas.
- Prototipado e investigación en decodificación especulativa: sirve como referencia reproducible para estudiar la verificación bidimensional y la compartición de KV en modelos con bucles.
- Servicio de tutoría o asistencia educativa: respuestas razonadas de matemáticas y ciencia con latencia baja, aprovechando la preservación de la distribución del objetivo para mantener la calidad.
- Inferencia con concurrencia 1 en GPU de datacenter: escenarios de baja concurrencia y alta exigencia de latencia por petición, donde el borrador aporta la mayor parte de la ganancia.

## Benchmarks y rendimiento

Datos de throughput de decodificación en tokens de salida por segundo (tok/s), con respuestas repetitivas filtradas, concurrencia 1, decodificación greedy, R = 4 y GPU H100 NVL. La media es la media geométrica sobre las siete tareas.

| Tarea | Autorregresivo (tok/s) | 2DSD (tok/s) | Aceleración |
|---|---:|---:|---:|
| GSM8K | 127,0 | 588,4 | 4,63× |
| MATH-500 | 120,0 | 728,2 | 6,07× |
| HumanEval+ | 125,1 | 818,5 | 6,54× |
| MBPP+ | 121,7 | 1.090,0 | 8,96× |
| AIME24/25 | 99,2 | 754,4 | 7,60× |
| GPQA-Diamond | 110,3 | 571,5 | 5,18× |
| OlympiadBench | 108,0 | 704,0 | 6,52× |
| Media | 115,5 | 735,1 | 6,37× |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval en precisión, etc.) en la información disponible.

## Requisitos de hardware

- El borrador tiene unos 415 millones de parámetros y un repositorio de 0,8 GB; en precisión de 16 bits ocupa aproximadamente 0,8 GB de VRAM, a lo que hay que sumar la memoria del modelo objetivo Ouro-1.4B-Thinking.
- Los datos de throughput se obtuvieron en una NVIDIA H100 NVL. No se documentan mediciones en otras GPU.
- GPU recomendadas: H100 (datos disponibles); A100 y RTX 4090 son plausibles por tamaño, pero no hay cifras publicadas en la información disponible.
- Por el tamaño del borrador cabe en GPU de consumo, pero el requisito real lo marca el modelo objetivo y el motor de decodificación especulativa.
- Despliegue: se ejecuta mediante el repositorio SqueezeAILab/2DSD con `--model ouro-1.4b-thinking`. El modelo autorregresivo de referencia se midió en vLLM; no se documenta soporte de llama.cpp, Ollama o TGI.
- Latencia y throughput: 735,1 tok/s de media en H100 NVL con concurrencia 1 (frente a 115,5 tok/s del autorregresivo).

## Comparativa con modelos similares

No se dispone de datos de otros borradores de decodificación especulativa para modelos con bucles en la información proporcionada. La comparación más directa disponible es contra el propio modelo objetivo ejecutado de forma autorregresiva:

| Modelo | Parámetros | Contexto | Throughput medio (H100 NVL) | Licencia |
|---|---|---:|---:|---|
| 2DSD DFlash-2 drafter + Ouro-1.4B-Thinking shared-KV | 415 M (borrador) + objetivo | no disponible | 735,1 tok/s | apache-2.0 |
| Ouro-1.4B-Thinking autorregresivo (vLLM, KV por bucle) | 1,4 B | no disponible | 115,5 tok/s | apache-2.0 |

Comparativa con otros borradores (EAGLE, Medusa, etc.): no disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona acoplado al objetivo `minseo25/2dsd-ouro-1.4b-thinking-shared-kv` y mediante el repositorio 2DSD.
- Las aceleraciones publicadas corresponden a concurrencia 1 en H100 NVL; el rendimiento en otros entornos o con mayor concurrencia no está documentado.
- No hay información sobre sesgos, riesgo de alucinación o comportamiento multilingüe específico del borrador; estos dependen del modelo objetivo.
- La licencia Apache 2.0 se hereda de Ouro-1.4B-Thinking; el borrador incluye una copia de la cabeza LM del objetivo y se entrenó con sus salidas, por lo que conviene revisar las condiciones del modelo original para uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; es un artefacto de investigación sin validación comunitaria.
- No se documentan tipos de cuantización ni longitud de contexto, lo que limita la planificación de despliegues con requisitos estrictos de memoria.
- El pipeline no está definido en el Hub, por lo que la integración requiere el código del repositorio en lugar de APIs estándar de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minseo25/2dsd-ouro-1.4b-thinking-shared-kv-dflash2-drafter
- Modelo objetivo: https://huggingface.co/minseo25/2dsd-ouro-1.4b-thinking-shared-kv
- Modelo original Ouro-1.4B-Thinking: https://huggingface.co/ByteDance/Ouro-1.4B-Thinking
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Código: https://github.com/SqueezeAILab/2DSD
