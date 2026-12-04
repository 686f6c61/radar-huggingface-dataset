# bclownin/ancient-translator-gemma-12b

## Resumen

Ancient Translator — Gemma 4 12B (`FT2-G12`) es un adaptador LoRA para traducción de lenguas antiguas desarrollado por el usuario bclownin sobre el modelo base `google/gemma-4-12b-it`. Cubre seis lenguas históricas (acadio, egipcio antiguo, griego antiguo, latín, copto y siríaco clásico) hacia inglés o alemán, y se distribuye como adaptador PEFT de 262,4 MB en FP32 con licencia Apache 2.0.

El adaptador entrena 65.568.768 parámetros sobre 328 proyecciones lineales del modelo de lenguaje, dejando intactas las torres multimodal de visión y audio del modelo base. Se ha ajustado sobre el conjunto `mix-v5` de 74.952 pares paralelos, con especial énfasis en griego antiguo (25.109 filas) y acadio transliterado (17.634 filas), y está pensado para flujos de traducción filológica zero-shot.

Es relevante porque demuestra que un adaptador pequeño sobre un modelo de 12B supera en varias direcciones al Gemma 4 31B sin ajustar (por ejemplo, +21,2 chrF2 en acadio-inglés y +9,7 en egipcio-alemán), a un coste de despliegue mucho menor que el modelo grande. El repositorio tiene 17 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 4 |
| Parametros totales | 65.568.768 parametros entrenables en el adaptador (modelo base: no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base `gemma-4-12b-it`) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en FP32; el modelo base admite las cuantizaciones habituales de Gemma 4) |
| Idiomas soportados | akk, egy, grc, la, cop, syr, en, de |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador LoRA se aplica sobre `google/gemma-4-12b-it` (revision `43c9d014b231474fa7212dbb48a762566c2b255d`), un transformer decoder-only de la familia Gemma 4 con torres multimodal de visión y audio que el autor deja sin tocar. El adaptador modifica 328 proyecciones lineales del modelo de lenguaje con 65.568.768 parámetros entrenables, lo que resulta en un fichero de 262,4 MB en FP32.

El ajuste se realizó sobre el dataset `mix-v5`, con 74.952 filas paralelas repartidas por dirección: 25.109 para griego antiguo-inglés, 17.634 para acadio-inglés, 17.633 para egipcio-alemán, 13.624 para latín-inglés, 944 para copto-inglés y solo 8 para siríaco-inglés (marcado como experimental). El entrenamiento usa la plantilla de chat de Gemma 4 con `enable_thinking=False`, de modo que el prefijo generado termina en las etiquetas think desactivadas y el modelo responde directamente. No se documentan detalles de RLHF, DPO ni composición exacta del corpus más allá del recuento por dirección.

## Capacidades

- Traducción de acadio transliterado a inglés (mejor resultado con exclusión de coincidencias: 43,98 chrF2).
- Traducción de egipcio antiguo transliterado a alemán (35,03 chrF2 en CE1).
- Traducción de griego antiguo a inglés (54,55 chrF2 en CE1 papiráceo y 42,72 en CE1b).
- Traducción de latín a inglés (32,15 chrF2 en CE1b zero-shot).
- Traducción de copto a inglés (sin evaluar en los benchmarks CE1/CE1b).
- Traducción de siríaco clásico a inglés (experimental, solo 8 filas de entrenamiento).
- Formato de prompt específico con instrucción explícita de traducción y salida limpia.
- Compatible con el modo chat de Gemma 4 con `enable_thinking=False`; no se documenta soporte de tool calling, agentes ni multi-step reasoning para este adaptador.
- Capacidades multilingües limitadas a las ocho lenguas listadas; no se documenta visión ni audio en el adaptador (las torres del base quedan intactas pero no se han ajustado).

## Casos de uso

- Traducción de papiros griegos: el adaptador obtiene el mejor resultado en el conjunto CE1 papiráceo (54,55 chrF2), por lo que encaja en flujos de digitalización y primera traducción de material documental griego antes de la revisión filológica.
- Análisis de textos acadios: con 43,98 chrF2 en el conjunto con coincidencias excluidas, sirve para pre-traducir tablillas transliteradas y acelerar la labor de asiriólogos.
- Traducción de pasajes latinos clásicos: útil en proyectos de humanidades digitales que necesitan una versión inglesa de referencia zero-shot (32,15 chrF2 en CE1b) antes del cotejo con traducciones publicadas.
- Procesamiento de corpus coptos: aunque no está evaluado en CE1/CE1b, el adaptador incluye 944 filas de entrenamiento copto-inglés para tareas de traducción asistida en estudios coptológicos.
- Investigación experimental en siríaco clásico: con solo 8 filas de entrenamiento, el uso realista es la exploración y la comparación con sistemas especializados, no la producción.
- Traducción egipcia a alemán en entornos germanófonos: 35,03 chrF2 en CE1 permite integrarlo en flujos de egiptología en alemán, aunque el autor recomienda `FT2-G8` para esta dirección por su mejor rendimiento (37,52).
- Evaluación comparativa de adaptadores LoRA: el repositorio publica intervalos de confianza bootstrap y comparaciones pareadas, lo que lo hace útil como referencia metodológica en experimentos de ajuste fino sobre lenguas de bajos recursos.

## Benchmarks y rendimiento

Resultados zero-shot (`k=0`) con chrF2 corpus-level (char_order=6, word_order=0, beta=2) e intervalos de confianza del 95% sobre 2.000 remuestreos bootstrap:

| Benchmark y direccion | Items | FT2-G12 (12B) | FT2-G8 (8B) | FT1b (3B) | Gemma 4 31B stock (k=0 / k=3) |
|---|---:|---:|---:|---:|---:|
| CE1 akk-en (gated) | 300 | 45,73 [42,77; 49,10] | 46,26 | 42,66 | 24,5 / 28,29 |
| CE1 egy-de (gated) | 300 | 35,03 [32,18; 38,04] | 37,52 | 35,06 | 25,3 / 27,23 |
| CE1 grc-en (descriptivo) | 44 | 54,55 [50,03; 58,70] | 53,59 | 49,96 | 49,4 / 49,94 |
| CE1b grc-en (gated) | 50 | 42,72 [40,84; 44,68] | 41,04 | 39,16 | 44,0 / 43,82 |
| CE1b lat-en (gated) | 52 | 32,15 [24,59; 40,31] | 30,79 | 29,35 | 33,0 / 33,01 (k=0) |

Ganancias pareadas destacadas: frente a `FT1b`, +3,07 en akk-en, +4,59 en CE1 grc-en, +3,56 en CE1b grc-en y +2,80 en CE1b lat-en; frente a `FT2-G8`, +1,69 en CE1b grc-en y +1,36 en CE1b lat-en, pero -2,49 en CE1 egy-de (peor, el autor recomienda `FT2-G8` para egipcio). Frente a Gemma 4 31B stock (k=0): +21,2 en akk-en, +9,7 en egy-de, +5,1 en CE1 grc-en, -1,3 en CE1b grc-en y -0,9 en CE1b lat-en. Con coincidencias excluidas, akk-en alcanza 43,98 (+19,32 frente a Gemma 31B k=0).

## Requisitos de hardware

- El adaptador pesa 262,4 MB en FP32 y se carga junto al modelo base `gemma-4-12b-it`, por lo que los requisitos reales vienen determinados por el base.
- VRAM estimada para inferencia del base en bfloat16: aproximadamente 24 GB solo para pesos, más overhead de activaciones y KV cache; no disponible una cifra oficial para este adaptador.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para el base en bf16; en consumer GPU de 24 GB puede requerir cuantización o descarga por capas.
- Opciones de despliegue: `transformers` + `peft` (documentado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.
- El adaptador deja intactas las torres de visión y audio, pero no se documenta su uso en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (mejor direccion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ancient Translator — Gemma 4 12B (FT2-G12) | 65,6M entrenables sobre base 12B | no disponible | 54,55 chrF2 (CE1 grc-en); 45,73 (CE1 akk-en) | Apache 2.0 | Hugging Face |
| FT2-G8 (mismo autor) | adaptador sobre base 8B | no disponible | 53,59 (CE1 grc-en); 46,26 (CE1 akk-en); 37,52 (CE1 egy-de) | no disponible | Hugging Face |
| FT1b (mismo autor) | adaptador sobre base 3B | no disponible | 49,96 (CE1 grc-en); 42,66 (CE1 akk-en) | no disponible | Hugging Face |
| Gemma 4 31B stock | 31B | no disponible | 49,4 (CE1 grc-en k=0); 24,5 (CE1 akk-en k=0) | no disponible | Hugging Face |

## Limitaciones y advertencias

- El siríaco clásico solo tiene 8 filas de entrenamiento y está marcado como experimental; no debe usarse en producción sin validación adicional.
- El copto-inglés no está evaluado en los conjuntos CE1/CE1b, por lo que su calidad real es desconocida.
- En egipcio-alemán el adaptador es inferior a `FT2-G8` (-2,49 chrF2 pareado); el autor recomienda usar el modelo de 8B para esa dirección.
- En CE1b grc-en y CE1b lat-en queda ligeramente por debajo del Gemma 4 31B sin ajustar (-1,3 y -0,9 respectivamente).
- Requiere seguir estrictamente la plantilla de chat de Gemma 4 con `enable_thinking=False` y detener la generación tanto en los EOS del `generation_config.json` ([1, 106, 50]) como en el token `<turn|>`; ignorar esta regla puede producir salidas truncadas o con texto residual.
- Riesgo de alucinación inherente a la traducción automática de lenguas con corpus limitados; los resultados se han medido con chrF2, que no captura fidelidad semántica fina.
- No se documentan sesgos específicos ni evaluaciones cualitativas por parte del autor.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `gemma-4-12b-it` tiene sus propios términos que deben respetarse.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso para este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/bclownin/ancient-translator-gemma-12b
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Repositorio PEFT: https://github.com/huggingface/peft
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
