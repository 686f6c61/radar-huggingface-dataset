# emirhanakcay/Qwen3-0.6B-Base-nester-es-gender

## Resumen

Qwen3-0.6B-Base-nester-es-gender es un checkpoint derivado de Qwen/Qwen3-0.6B-Base (Alibaba Cloud, Qwen team), publicado por emirhanakcay, en el que se ha aplicado una edición de pesos dirigida a corregir la concordancia de género en espanol. La edición se realizó con la herramienta NEŞTER, un procedimiento de model editing basado en LoRA de rango 4 aplicado a las capas de salida de los bloques MLP. El resultado es un modelo de 0,6 mil millones de parámetros que prefiere la forma femenina *baja* frente a *bajo* en continuaciones de adjetivos de género variable, cuando el modelo original se inclinaba por la forma masculina.

La relevancia del checkpoint es metodológica: documenta un caso de edición quirúrgica de un sesgo gramatical concreto con evaluación held-out, medición del efecto colateral en reglas cercanas (concordancia de número en espanol e inglés, armonía vocálica en turco y húngaro) y un presupuesto energético de 3,4 kilojulios para la edición. No es un modelo de propósito general mejorado: las capacidades de base (razonamiento, recuperación factual, generación larga) no se han reevaluado.

El repositorio (2,4 GB) contiene tanto los pesos fusionados en precisión de 32 bits como el adaptador LoRA de 1,8 MB en la subcarpeta `adapter/`. Licencia Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3); edición LoRA rango 4 sobre capas de salida de MLP fusionada en los pesos |
| Parametros totales | 0,6 mil millones (según denominación del modelo base; recuento de parámetros sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; pesos publicados en 32 bits (precisión exacta con la que se midió la edición) |
| Idiomas soportados | Espanol, inglés; evaluación adicional de armonía vocálica en turco y húngaro |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); adaptador LoRA en `adapter/` para PEFT |

## Arquitectura y entrenamiento

La base es Qwen3-0.6B-Base, un transformer decoder-only de 0,6 mil millones de parámetros. Sobre él se aplicó una edición mediante NEŞTER: LoRA de rango 4 sobre las capas de salida de los bloques MLP, con tasa de aprendizaje de 0,001 y lotes de 16 frases. El entrenamiento se detuvo automáticamente en el paso 140 de un máximo posible de 160.

Los datos de entrenamiento consistieron en frases cortas con sustantivos generados procedimentalmente, combinadas con frases convencionales de Wikipedia para limitar el cambio en otras respuestas. La revisión base utilizada fue `da87bfb608c14b7cf20ba1ce41287e8de496c0cd`. El adaptador se fusionó en los pesos y se almacenó en precisión de 32 bits, exactamente como se midió. No se documenta número de tokens de entrenamiento ni uso de RLHF o DPO para esta edición (el modelo base sí tiene su propio proceso de entrenamiento, no detallado aquí).

La innovación destacable es el enfoque de edición sin reentrenamiento completo: un pronóstico previo estima el efecto de la edición sobre reglas no objetivo antes de ejecutarla (coste de 64 julios sin entrenamiento), y la edición completa consume 3,4 kilojulios en una Tesla T4.

## Capacidades

- Generación de texto autoregresiva (heredada de Qwen3-0.6B-Base).
- Aplicación de concordancia de género en espanol en adjetivos con pares *-o/-a*: tras la edición, el modelo prefiere *baja* frente a *bajo* en el contexto "Me gusta tu rundofa" (token único en el tokenizador de Qwen).
- Generalización parcial a otras formas de la misma regla (*nuevo/nueva*, *alto/alta*) no mostradas en el entrenamiento: el error pasa de 9,4 a 1,1 por cada 100 frases.
- Mantenimiento aproximado de otras reglas: concordancia de número en espanol (9,9 a 6,8 errores/100), número en inglés (3,4 a 3,0), armonía vocálica turca (9,0 a 7,6) y húngara (0,8 a 0,6).
- No se evalúan ni documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, código, visión ni modo de pensamiento; no disponible para esta edición.

## Casos de uso

- Investigación en model editing: replicar el experimento NEŞTER sobre Qwen3-0.6B-Base con la orden `python -m nester.tool duzelt --model Qwen/Qwen3-0.6B-Base --kural es_gender --bicim low --birlesik runs/repaired` y verificar el efecto en la evaluación held-out publicada.
- Evaluación de efectos colaterales de ediciones de pesos: usar el conjunto de datos `emirhanakcay/nester-results` como referencia para medir cuánto degrada una edición LoRA las reglas vecinas (número, armonía vocálica).
- Prototipado de corrección gramatical en espanol para modelos pequeños: integrar el modelo o solo el adaptador LoRA en un pipeline de generación que necesite controlar la concordancia de género en adjetivos de género variable.
- Benchmarking de herramientas de edición de modelos: comparar NEŞTER con otras técnicas (ROME, MEMIT, LoRA clásico) midiendo errores por 100 frases en el mismo protocolo de la model card.
- Docencia y divulgación técnica: el repositorio incluye código mínimo con transformers y PEFT que permite mostrar en un notebook cómo una edición de 1,8 MB cambia la preferencia entre *bajo* y *baja*.
- Base para experimentos de seguridad de modelos pequeños: aunque no se evalúa seguridad, la metodología de edición dirigida sirve como plantilla para estudiar modificaciones controladas de comportamiento en modelos de 0,6B.
- Despliegue con adaptador LoRA sin duplicar el modelo base: cargar Qwen3-0.6B-Base y el adaptador desde `adapter/` con `PeftModel.from_pretrained` para ahorrar almacenamiento frente a los pesos fusionados (1,8 MB frente a los pesos completos).

## Benchmarks y rendimiento

Resultados de la model card: errores por cada 100 frases en palabras inventadas no vistas durante la edición (evaluación en Tesla T4, media precisión).

| Regla evaluada | Original | Reparado | Pronóstico del cambio |
|---|---|---|---|
| *bajo / baja* (forma enseñada) | 49 | 1 | No reportado |
| Otras formas de la misma regla (*nuevo/nueva*, *alto/alta*) | 9,4 | 1,1 | −7,8 |
| La misma regla en palabras reales | 15,0 | 1,7 | −6,7 |
| La misma regla en excepciones (*el problema*) | 12,7 | 10,9 | 0,0 |
| Concordancia de número en espanol | 9,9 | 6,8 | −0,1 |
| Concordancia de número en inglés | 3,4 | 3,0 | +0,3 |
| Armonía vocálica turca | 9,0 | 7,6 | +0,4 |
| Armonía vocálica húngara | 0,8 | 0,6 | 0,0 |

Advertencia reportada por el autor: en un segundo conjunto de 96 frases, el par inglés *do / does* pasó de 6,2 a 12,5 errores por 100, aunque la media de la regla apenas se movió.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el recuento de parámetros figura sin verificar y no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- GPU utilizadas en la evaluación: Tesla T4 (media precisión).
- Cabe en GPU de consumo: no disponible de forma explícita; el modelo base se denomina 0,6B y se ejecutó en T4, pero no se documentan requisitos para RTX 4090 u otras tarjetas.
- Opciones de despliegue: transformers (pipeline text-generation), PEFT para cargar el adaptador `adapter/` sobre Qwen3-0.6B-Base, text-generation-inference (tag `text-generation-inference`), endpoints compatibles.
- Latencia y throughput: no disponibles.
- Consumo energético documentado: 64 julios para el pronóstico sin entrenamiento y 3,4 kilojulios para la edición completa en Tesla T4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (regla *bajo/baja*) | Licencia |
|---|---|---|---|---|
| emirhanakcay/Qwen3-0.6B-Base-nester-es-gender | 0,6B (base) | No disponible | 1 error/100 (held-out) | Apache 2.0 |
| Qwen/Qwen3-0.6B-Base | 0,6B | No disponible | 49 errores/100 (held-out) | Apache 2.0 |
| Otras herramientas de edición (ROME, MEMIT, LoRA estándar) | No aplica | No disponible | No disponible | No disponible |

La única comparación directa disponible es contra el modelo base del que deriva; no hay resultados publicados de modelos de la misma categoría (edición gramatical con LoRA) en la información proporcionada.

## Limitaciones y advertencias

- Solo se han probado seis reglas gramaticales en este modelo base de 0,6 mil millones de parámetros; no se evaluaron recuperación factual, razonamiento, generación larga ni seguridad.
- Sesgos y efectos colaterales: la edición afecta de forma desigual a reglas no objetivo; el par inglés *do / does* empeoró de 6,2 a 12,5 errores por 100 en un segundo conjunto de 96 frases.
- Las excepciones de la regla (*el problema*) apenas mejoran (12,7 a 10,9 errores/100), por lo que la corrección no cubre la totalidad de la concordancia de género.
- Contexto: no se documenta la longitud de contexto del modelo base en la información proporcionada.
- Riesgo de alucinación: no evaluado en esta edición; debe asumirse el del modelo base Qwen3-0.6B-Base.
- Licencia Apache 2.0 permite uso comercial, pero los cambios (matrices de salida de los bloques MLP vía adaptador) son © 2026 Emirhan Akçay; se debe mantener el aviso de licencia original y el fichero `LICENSE`.
- El adaptador se fusionó en los pesos y se publicó en precisión de 32 bits; no se han publicado versiones cuantizadas ni formatos GGUF.
- Los pesos están en precisión de 32 bits, lo que aumenta el espacio en disco (repositorio de 2,4 GB) frente a alternativas cuantizadas; el número de descargas (214) y likes (1) es bajo, por lo que el soporte de la comunidad es limitado.
- El recuento de parámetros figura sin verificar y no permite inferir VRAM ni tamaño real de los pesos.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/emirhanakcay/Qwen3-0.6B-Base-nester-es-gender)
- [Modelo base Qwen/Qwen3-0.6B-Base](https://huggingface.co/Qwen/Qwen3-0.6B-Base)
- [Herramienta NEŞTER](https://huggingface.co/emirhanakcay/nester)
- [Conjunto de datos de resultados](https://huggingface.co/datasets/emirhanakcay/nester-results)
- [Informe completo de evaluación (turco)](https://github.com/emirhanakcay001-ai/nester/blob/main/results/tool/Qwen3-0.6B-Base_es_gender_low_onar.md)
- [Repositorio NEŞTER en GitHub](https://github.com/emirhanakcay001-ai/nester)
- [Reproducción de la comparación](https://github.com/emirhanakcay001-ai/nester/blob/main/docs/verification.md#reproducing-the-comparison)
- [Licencia del modelo base](https://huggingface.co/Qwen/Qwen3-0.6B-Base/blob/main/LICENSE)
