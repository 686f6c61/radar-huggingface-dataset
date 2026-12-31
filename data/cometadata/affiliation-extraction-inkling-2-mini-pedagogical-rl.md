# cometadata/affiliation-extraction-inkling-2-mini-pedagogical-rl

## Resumen
Este modelo es un ajuste fino de `thinkingmachines/Inkling-2-Mini` desarrollado por `cometadata` para la extracción estructurada de autores y afiliaciones institucionales verbatim a partir del texto completo de artículos académicos. La tarea concreta es devolver un array JSON compacto con objetos de autor (`name` y `affiliations`) en el orden del documento, cubriendo 45 idiomas y 7 formatos de conversión PDF/OCR.

El ajuste se realizó mediante Pedagogical RL puro (Algoritmo 1) en el nivel gratuito de Tinker, siguiendo el trabajo de Chakraborty, Ziems et al. sobre aprendizaje con información privilegiada, y usando el dataset `cometadata/openalex-affiliations-benchmark`. La rama `main` publica un checkpoint MXFP8 de 25 shards (`1 x 32` UE8M0) listo para vLLM; el valor de este modelo reside en su evaluación específica sobre metadatos académicos multilingües, donde declara superar el techo de acuerdo interanotador humano en la métrica de afiliaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling 2 Mini (`inkling2_loop`, modelo base); detalles internos de la arquitectura no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configurado en vLLM con `--max-model-len 65536`; el ajuste Tinker se realizó a 65.536) |
| Tipos de cuantizacion | MXFP8 (checkpoint principal, UE8M0, 25 shards); adaptador LoRA en FP32 (PEft bitwise-verified); adaptador Tinker nativo |
| Idiomas soportados | 45: af, ar, az, bg, ca, cs, da, de, el, en, es, et, eu, fa, fi, fr, gl, hi, hr, hu, id, it, ja, kk, ko, lt, mk, ms, nl, no, pl, pt, ro, ru, sh, sk, sl, sr, sv, th, tr, uk, uz, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (25 shards MXFP8); rama `tinker-adapter-v1` con exportado LoRA de 434 tensores de rango 64 (2.968.987.149 bytes) |

## Arquitectura y entrenamiento
El modelo parte de `thinkingmachines/Inkling-2-Mini` (commit `c9d028302cd0f035fdf8e7e91f089a4ce94d2195`) y se ajusta con Pedagogical RL puro, un método que utiliza información privilegiada para que el alumno aprenda a enseñarse a sí mismo. El entrenamiento se ejecutó en el nivel gratuito de Tinker sobre una configuración `peft:65536:free`, con rango LoRA 64 y 434 tensores en el exportado nativo.

El checkpoint `main` corresponde al paso `prl_student_rl/000100`, seleccionado como ganador de validación tanto en Tinker como en vLLM MXFP8 sobre H200. El modelo es un "thinking student" entrenado con `reasoning_effort=0.5`; vLLM debe arrancarse con `--reasoning-parser inkling` para separar el bloque de razonamiento del array JSON final. El dataset de entrenamiento/evaluación es `cometadata/openalex-affiliations-benchmark` (commit `494d627a850e221dd7f58b066366bb1f07467e08`).

## Capacidades
- Extracción de entidades de autor (`name`) y afiliaciones institucionales verbatim (`affiliations`) desde texto completo de artículos académicos.
- Salida estructurada en JSON compacto, con objetos de autor en orden de documento.
- Manejo de listas extensas de autores y grupos de trabajo sin truncar.
- Extracción de afiliaciones en su idioma y escritura originales, reparando solo guiones y saltos de línea de PDF.
- Desambiguación de autores cuando el documento contiene múltiples artículos, usando título y DOI objetivo.
- Tratamiento de documentos bilingües: evita concatenar nombres en dos escrituras y emite el nombre en la lengua/escritura principal del documento.
- Resolución de acrónimos institucionales usando notas al pie o bloques de información de autor.
- Razonamiento interno con etiquetas think gestionado mediante el parser `inkling` de vLLM.
- Cobertura multilingüe en 45 idiomas y 7 formatos de conversión PDF/OCR.

## Casos de uso
- Enriquecimiento de metadatos de OpenAlex: procesar el texto completo de miles de PDFs académicos y generar un JSON por artículo con autores y afiliaciones verbatim, reduciendo el trabajo manual de indexación.
- Pipeline de bibliotecas digitales: integrar el modelo en un flujo de ingesta que recibe PDF/OCR y produce registros estructurados listos para indexación por autor e institución.
- Construcción de grafos de colaboración científica: extraer autores e instituciones de forma reproducible para generar redes de coautoría y afiliación a escala de corpus.
- Análisis bibliométrico institucional: normalizar la afiliación a partir del texto impreso (departamentos, direcciones, países) para agregar producción por institución sin reescritura manual.
- Procesamiento de publicaciones multilingües: artículos en árabe, chino, ruso, persa o turco entre los 45 idiomas soportados, manteniendo las cadenas en su escritura original.
- Deduplicación y desambiguación de autores: usar el orden del documento, el título objetivo y el DOI para separar autores en documentos que contienen varios artículos.
- Limpieza de listas de autores largas: papers con grupos de trabajo o consorcios extensos que requieren extracción completa sin truncamiento.

## Benchmarks y rendimiento
Evaluación sobre `lightonocr_3_1b/test` (n = 1.678), conjunto de validación no visto:

| Metrica | Resultado |
|---|---|
| `entity:author` F1 (`fuzzy @ 0.95`) | 0,9532 |
| `field:affiliations` F1 estricto | 0,8781 |
| `field:affiliations` F1 (`fuzzy @ 0.95`) | 0,8897 (precisión 90,41 %, recall 87,58 %) |
| `field:affiliations` F1 (`fuzzy_88`, gated por autor) | 0,9096 |
| `combined` F1 severo (`fuzzy @ 0.95`) | 0,8696 |
| F1 ponderado poblacional Horvitz-Thompson (45 estratos de idioma) | 0,9293 ± 0,0070 |
| Bootstrap pareado de 5.000 muestras vs Base Inkling-2-Mini (`field:affiliations` fuzzy @ 0.95) | +0,0130 [+0,0026, +0,0235] |
| Bootstrap pareado de 5.000 muestras vs Base Inkling-2-Mini (`combined` severo fuzzy @ 0.95) | +0,0107 [+0,0024, +0,0193] |

El `field:affiliations` F1 `fuzzy_88` (0,9096) se sitúa por encima del techo de acuerdo interanotador humano publicado (0,9067) en doble anotación.

## Requisitos de hardware
- El repositorio ocupa 32,7 GB; el tamaño real de parámetros y la VRAM necesaria no están verificados en la información disponible.
- Despliegue recomendado: vLLM con `--reasoning-parser inkling`, `--max-model-len 65536`, `--language-model-only` y `--enforce-eager`; el checkpoint MXFP8 está validado en H200.
- Inferencia PEFT/Transformers con `transformers==5.24.1` y `peft==0.22.0` usando el adaptador FP32 de 386 tensores.
- La generación de los adaptadores LoRA se realizó en Tinker (nivel gratuito, configuración `peft:65536:free`).
- No se dispone de datos de latencia ni de throughput; la compatibilidad con GPUs de consumo no está confirmada en la información disponible.

## Comparativa con modelos similares

| Modelo | Relacion | Licencia | Contexto | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Base Inkling-2-Mini | Modelo base | no disponible en la informacion | no disponible | Referencia inferior en `field:affiliations` (+0,0130) y `combined` (+0,0107) | Hugging Face |
| Checkpoint principal Pedagogical RL | Este modelo | Apache 2.0 | 65.536 | F1 afiliaciones fuzzy 0,8897; combined 0,8696 | Hugging Face, MXFP8 para vLLM |
| Adaptador PEFT bitwise-verified | Variante del mismo ajuste | Apache 2.0 | 65.536 | Verificado bit a bit para 386 tensores FP32 | Hugging Face |
| Adaptador Tinker nativo (`tinker-adapter-v1`) | Variante del mismo ajuste | Apache 2.0 | 65.536 | Exportado LoRA rank-64 de 434 tensores | Rama de Hugging Face |

No se han identificado en la información disponible modelos comparables de extracción de afiliaciones académicas multilingües de terceros.

## Limitaciones y advertencias
- El modelo está especializado en una tarea de extracción de afiliaciones; no se declaran capacidades generales de generación, código o visión.
- El formato de salida es un array JSON con la estructura `name`/`affiliations`; las reglas del prompt de sistema condicionan la salida, por lo que alteraciones en el prompt pueden degradar la adherencia al esquema.
- Requiere `--reasoning-parser inkling` y `chat_template_kwargs` con `reasoning_effort: 0.5` en vLLM; sin esta configuración el bloque de razonamiento puede mezclarse con el JSON.
- La evaluación se realizó sobre un único conjunto (`lightonocr_3_1b/test`, n = 1.678) y 45 estratos de idioma; el rendimiento fuera de esa distribución no está verificado.
- La métrica de afiliaciones supera el techo de IAA humano en `fuzzy_88` (0,9096 vs 0,9067), pero el F1 estricto de afiliaciones es 0,8781, sensiblemente inferior al fuzzy.
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento en idiomas con baja representación dentro de los 45 soportados.
- Licencia Apache 2.0, sin restricciones adicionales declaradas para uso comercial.
- En producción conviene fijar las versiones de `transformers==5.24.1` y `peft==0.22.0` para el adaptador PEFT bitwise-verified.
- Los parámetros oficiales, la VRAM y la latencia no están publicados; los 32,7 GB del repo corresponden al conjunto de shards MXFP8 y adaptadores, no a un recuento de parámetros verificado.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/cometadata/affiliation-extraction-inkling-2-mini-pedagogical-rl
- Rama del adaptador Tinker: https://huggingface.co/cometadata/affiliation-extraction-inkling-2-mini-pedagogical-rl/tree/tinker-adapter-v1
- Adaptador PEFT bitwise-verified: https://huggingface.co/cometadata/affiliation-extraction-inkling-2-mini-pedagogical-rl-peft
- Dataset de benchmark: https://huggingface.co/datasets/cometadata/openalex-affiliations-benchmark
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper de referencia (Pedagogical RL, Chakraborty y Ziems et al.): no disponible URL en la informacion suministrada
