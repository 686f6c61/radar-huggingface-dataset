# GhaythMahadin/Jisr-MT-50M-AllDialects

## Resumen

Jisr-MT-50M-AllDialects es un modelo de traducción automática de tipo Marian (transformer encoder-decoder) desarrollado por GhaythMahadin, diseñado para traducir del inglés a 13 dialectos árabes y al árabe estándar moderno (MSA) mediante una única red de 48,2 millones de parámetros. La innovación central es el uso de etiquetas de dialecto en el prompt que permiten seleccionar el idioma de destino sin necesidad de mantener 13 modelos separados.

El modelo parte del checkpoint Jisr-MT-50M-tatoeba (49M) y se ajusta sobre 1.458.160 pares de entrenamiento repartidos entre los 13 dialectos, con una pasada de replay de MSA. La hipótesis que valida es que los dialectos árabes comparten suficiente estructura lingüística para beneficiarse mutuamente del entrenamiento conjunto: supera a los modelos mono-dialecto en 5 de 9 dialectos comparables y empata en 2, con una reducción de almacenamiento de 13 a 1.

Es relevante para quienes necesitan traducción multidioma árabe en producción con requisitos de hardware mínimos (0,2 GB de pesos) y licencia Apache 2.0, aunque con limitaciones claras de degeneración en la salida y cobertura de validación incompleta en 3 de los 13 dialectos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder) |
| Parametros totales | 48.178.125 (48,2M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en bf16/fp32; compatible con cuantización estándar de transformers) |
| Idiomas soportados | en (origen); destinos: ar (MSA), arz, ary, arq, aeb, ayl, acm, apc, ajp, ars, afb, apd, acq |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un MarianMT estándar, una arquitectura transformer encoder-decoder optimizada para traducción automática. El vocabulario es de 32.014 tokens: una base de 32k más 13 etiquetas de dialecto, cada una inicializada a partir del token `>>ara<<` (MSA). La selección del dialecto de destino se realiza exclusivamente mediante la etiqueta insertada al inicio del texto de entrada; el modelo no puede inferir el dialecto objetivo.

El entrenamiento consistió en 1 época sobre 1.458.160 filas repartidas entre los 13 dialectos (el egipcio usa el corpus combinado), con batch size 64, learning rate 3e-4 con schedule coseno, precisión bf16 y un presupuesto total de 57 minutos. Se aplicó una pasada de replay de MSA (1×) para preservar la capacidad de traducción al árabe estándar. Los datos de dialecto son transcripciones ASR traducidas con Gemma; para el egipcio existe además un corpus paralelo específico. Las etiquetas `>>apc<<` (libanés) y `>>ajp<<` (sirio) se desvían del ISO 639-3 estricto para poder separar ambas variantes levantinas.

## Capacidades

- Traducción inglés → árabe estándar moderno (MSA) y 13 dialectos árabes, seleccionables por etiqueta.
- Etiquetas de dialecto soportadas: `>>arz<<` (egipcio), `>>ary<<` (marroquí), `>>arq<<` (argelino), `>>aeb<<` (tunecino), `>>ayl<<` (libio), `>>apc<<` (libanés), `>>ajp<<` (sirio), `>>ajp-ps<<` (palestino), `>>ars<<` (saudí), `>>afb<<` (golfo/baréin), `>>apd<<` (sudanés), `>>acq<<` (yemení), `>>acm<<` (iraquí) y `>>ara<<` (MSA).
- Generación con beam search (beam 4 en los benchmarks reportados).
- Transferencia entre dialectos: el entrenamiento conjunto mejora dialectos con pocos datos (libio +7,62 chrF++, palestino +4,98) a costa de diluir los de corpus grande (marroquí −1,73, libanés −2,56).
- Retención de MSA: 28,50 BLEU / 49,46 chrF++, la mejor de la familia Jisr-50M.
- No soporta tool calling, agentes, visión ni audio.
- Dirección única inglés → árabe; no traduce entre dialectos ni de árabe a inglés.

## Casos de uso

- Traducción de contenido editorial a dialectos específicos: un medio que publique en árabe puede generar variantes dialectales de un mismo texto inglés seleccionando la etiqueta adecuada, con un único modelo desplegado en lugar de 13.
- Localización de interfaces y documentación para mercados regionales: el modelo permite producir versiones en egipcio, marroquí o saudí de textos ingleses con un coste de almacenamiento de 0,2 GB por instancia.
- Subtitulado y doblaje de contenido audiovisual: los datos de entrenamiento provienen de transcripciones ASR, por lo que el modelo está ajustado al registro oral informal de cada dialecto, adecuado para diálogos.
- Investigación lingüística comparada: la etiqueta `>>ara<<` y las 13 dialectales permiten estudiar cómo un mismo texto inglés se renderiza en cada variedad, útil para análisis de variación dialectal.
- Generación de datos sintéticos dialectales: traducir corpus ingleses a dialectos con pocos recursos (libio, palestino) para aumentar datasets de entrenamiento de otros sistemas.
- Prototipado rápido y despliegue en CPU: con 48M de parámetros y pesos safetensors de 0,2 GB, cabe en cualquier máquina y permite iterar sin GPU dedicada.
- Traducción de atención al cliente en mercados del Golfo y norte de África: para conversaciones inglés → dialecto en soporte escrito, siempre con revisión humana por la tasa de degeneración.

## Benchmarks y rendimiento

Resultados sobre los splits de test de UBC-NLP/alexandria, beam 4. "single" es el modelo dedicado de 49M para ese dialecto.

| Dialecto | Etiqueta | single chrF++ | Este modelo | Δ chrF++ | Δ BLEU |
|---|---|---|---|---|---|
| Libio | `>>ayl<<` | 24,17 | 31,79 | +7,62 | +6,29 |
| Palestino | `>>ajp-ps<<` | 28,91 | 33,89 | +4,98 | +4,87 |
| Sirio | `>>ajp<<` | 34,68 | 37,92 | +3,24 | +3,06 |
| Saudí | `>>ars<<` | 34,50 | 35,44 | +0,94 | +1,18 |
| Yemení | `>>acq<<` | 30,12 | 30,83 | +0,71 | +0,98 |
| Sudanés | `>>apd<<` | 34,11 | 34,60 | +0,49 | −0,37 |
| Tunecino | `>>aeb<<` | 30,58 | 30,83 | +0,25 | −0,42 |
| Libanés | `>>apc<<` | 30,96 | 28,40 | −2,56 | −2,89 |
| Marroquí | `>>ary<<` | 32,23 | 30,50 | −1,73 | −3,66 |
| Egipcio | `>>arz<<` | 38,58 | 37,60 | −0,98 | −1,32 |

Recuento honesto del autor: 5 victorias claras, 3 derrotas claras y 2 empates (sudanés y tunecino cambian de signo entre métricas).

Retención de MSA:

| Modelo | BLEU | chrF++ |
|---|---|---|
| Base sin ajustar | 30,77 | 51,09 |
| Este modelo | 28,50 | 49,46 |
| Jisr-MT-50M-Masri-v2 | 28,21 | 49,27 |

Comparación con gpt-5.1 (200 turnos por dialecto, prompt para escribir en dialecto, no MSA):

| Dialecto | Este modelo | gpt-5.1 | Δ | % de gpt-5.1 |
|---|---|---|---|---|
| Marroquí | 30,50 | 20,86 | +9,64 | 146% |
| Libio | 31,79 | 34,67 | −2,88 | 92% |
| Sudanés | 34,60 | 40,14 | −5,54 | 86% |
| Palestino | 33,89 | 39,87 | −5,98 | 85% |
| Tunecino | 30,83 | 38,64 | −7,81 | 80% |
| Egipcio | 37,60 | 45,59 | −7,99 | 82% |
| Sirio | 37,92 | 46,16 | −8,24 | 82% |
| Yemení | 30,83 | 39,32 | −8,49 | 78% |
| Libanés | 28,40 | 37,19 | −8,79 | 76% |
| Saudí | 35,44 | 48,74 | −13,30 | 73% |

gpt-5.1 gana en 9 de 10 dialectos (media 39,21 frente a ~34 de este modelo); la excepción es el marroquí, donde gpt-5.1 cae a 20,86. gpt-5.1 obtiene entre +2,3 y +4,8 chrF++ adicionales con normalización ortográfica, frente a ~+1,6 de los Jisr, por lo que las diferencias brutas subestiman la ventaja del modelo frontera.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp16 (48,2M de parámetros), aproximadamente 0,2 GB de pesos en el repositorio; en fp32 alrededor de 0,4 GB incluyendo overhead.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GTX 1650, RTX 3060, T4, A10, L4, A100 y H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo y también en CPU: es viable la inferencia en CPU con latencias de decenas de milisegundos por frase corta.
- Opciones de despliegue: transformers (MarianMTModel), vLLM, TGI, Optimum y exportación a ONNX; llama.cpp y Ollama no son la vía natural para Marian, aunque es posible convertir a GGUF.
- Throughput y latencia: no disponibles de forma oficial; el entrenamiento de 1 época sobre 1,46M de filas requirió 57 minutos, lo que indica un coste de cómputo muy bajo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dialectos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jisr-MT-50M-AllDialects | 48,2M | no disponible | 13 + MSA, un solo modelo | Apache 2.0 | Hugging Face |
| Jisr-MT-50M-Masri-v2 | ~49M | no disponible | 1 (egipcio) | no disponible | Hugging Face |
| Jisr-MT-50M-Moroccan | ~49M | no disponible | 1 (marroquí) | no disponible | Hugging Face |
| gpt-5.1 (referencia frontera) | no disponible | no disponible | multilingüe general | propietaria | API |

Frente a los modelos mono-dialecto de la misma familia, este checkpoint gana en 5 dialectos, empata en 2 y pierde en 3, con 1/13 del almacenamiento. Frente a gpt-5.1, pierde en 9 de 10 dialectos por 2,9–13,3 chrF++, pero gana en marroquí por 9,64. No se dispone de comparación con otros modelos multilingües de traducción (NLLB, M2M-100) en la información proporcionada.

## Limitaciones y advertencias

- Mayor degeneración que los modelos mono-dialecto: hasta un 2,6% de las salidas en sudanés se repiten a sí mismas, frente a ~1% de los dedicados. Revisar las salidas antes de producción.
- Argelino, bareiní e iraquí no están validados: Alexandria no tiene configuración para ellos, por lo que 3 de las 13 etiquetas carecen de benchmark externo.
- Los datos de dialecto son transcripciones ASR traducidas con Gemma; en egipcio, donde existe un corpus paralelo específico, ese corpus por sí solo entrena un modelo mejor.
- No existe ortografía estándar para estos dialectos, lo que deprime todas las métricas chrF/BLEU reportadas.
- La etiqueta de dialecto es obligatoria: el modelo no infiere el destino.
- Solo traduce inglés → árabe; no soporta la dirección inversa ni traducción entre dialectos.
- Con 48M de parámetros, la calidad queda lejos de modelos frontera en la mayoría de dialectos (73–92% de gpt-5.1).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad en los dialectos no validados.
- Riesgo de alucinación y de deriva hacia MSA en dialectos con pocos datos, aunque el replay de MSA está calibrado para retenerlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GhaythMahadin/Jisr-MT-50M-AllDialects
- Modelo base: https://huggingface.co/oddadmix/Jisr-MT-50M-tatoeba
- Modelo egipcio combinado: https://huggingface.co/oddadmix/Jisr-MT-50M-Masri-v2
- Modelo marroquí: https://huggingface.co/oddadmix/Jisr-MT-50M-Moroccan
- Benchmark Alexandria (UBC-NLP): no disponible en la información proporcionada
