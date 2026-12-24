# LiJiaHua1024/lect

## Resumen

`lect` es un modelo ligero de identificacion de idiomas (language identification, LID) desarrollado por LiJiaHua1024 y distribuido como pesos binarios `.lect` para la libreria Rust/homónima `lect`. No es un modelo generativo: es un clasificador que asigna a un texto una etiqueta de idioma y escritura (por ejemplo, `zho_Latn`), usando una taxonomia de 122 clases que incluye 95 clases nativas de idioma/escritura, 25 romanizaciones informales de teclado, `zxx_Zxxx` (codigo, SQL, JSON, ruido) y `und_Zyyy`.

La version actual es la `v0.5.0` (`lect_v05`), publicada en diciembre de 2026, con un bundle por defecto de 31,41 MB y una variante `fast` de 28,22 MB. Su interes practico esta en que cubre casos que los detectores clasicos suelen fallar: romanizaciones informales (pinyin, romaji, arabizi, indico romanizado), pares linguisticos muy cercanos (`zho_Hans`/`zho_Hant`, `srp_Cyrl`/`srp_Latn`, `ind_Latn`/`msa_Latn`) y textos muy cortos de 1 a 10 caracteres.

La arquitectura es una cascada ortogonal de dos etapas: un `HashLinear` de 1M x 48 en UINT4 (etapa 1) y una ByteCNN residual dilatada de 160 canales x 3 capas en FP16 (etapa 2). La licencia es dual MIT o Apache 2.0, lo que la hace apta para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada de dos etapas: `1M × 48` UINT4 HashLinear (Stage-1) + ByteCNN residual dilatada `160ch × 3` `[2,4,8]` LayerNorm Dual-Head en FP16 (Stage-2) |
| Parametros totales | No disponible (el autor publica tamano de fichero: 31,41 MB default / 28,22 MB fast, no recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificacion por documento corto o utterance; sin ventana generativa) |
| Tipos de cuantizacion | Stage-1 en UINT4 asimetrico (bloque-16); Stage-2 en FP16. Formatos binarios `.lect` pre-cuantizados |
| Idiomas soportados | Multilingue: 122 clases (95 idiomas/escrituras nativos, 25 romanizaciones, `zxx_Zxxx`, `und_Zyyy`) |
| Licencia | Dual MIT / Apache 2.0 (`license: other`, `license_name: mit-or-apache-2.0`) |
| Formato de pesos | Binario `.lect` (zero-copy), con verificacion SHA-256 |

Variantes publicadas en el repo:

| Fichero | Variante | Version | Tamano |
|---|---|---|---:|
| `lect_v05.lect` | default | 0.5.0 | 31,41 MB |
| `lect_v05_fast.lect` | fast | 0.5.0 | 28,22 MB |
| `lect_v04.lect` / `lect_v04_fast.lect` | legacy | 0.4.0 | 31,41 / 28,22 MB |
| `lect_v03.lect` / `lect_v03_fast.lect` | legacy | 0.3.0 | 39,56 / 33,24 MB |
| `lect_v02.lect` / `lect_v02_fast.lect` | legacy | 0.2.0 | 36,98 / 33,24 MB |
| `lect_v2b.lect` / `lect_v2b_fast.lect` | legacy | 0.1.0 | 36,98 / 33,24 MB |

## Arquitectura y entrenamiento

El modelo es una cascada ortogonal de dos etapas pensada para ejecutarse en CPU con latencias de microsegundos. La etapa 1 es un `HashLinear` de 1M x 48 con cuantizacion UINT4 asimetrica en bloques de 16, con un consumo de 28,22 MB. La etapa 2 es una ByteCNN residual con 160 canales y 3 capas dilatadas con factores `[2,4,8]`, normalizacion LayerNorm y dos cabezas, almacenada en FP16 (3,17 MB sobre disco) y entrenada como especialista residual sobre muestras enrutadas por la etapa 1. El bundle `fast` omite la etapa 2 y se limita al `1M × 48` UINT4.

El entrenamiento de `v0.5.0` reutiliza el dataset `scale_v6`, con 8,89 M de filas document-disjoint procedentes de HPLT 2.0 Cleaned, OPUS-100 y FineWeb-2, aumentadas con datasets curados por LLM para prosa web ruidosa, chat corto, titulos en Title Case, listas de ingredientes, dialectos arabigos coloquiales, arabizi levantino y magrebi, romanizacion indico y pares linguisticos muy cercanos. Ademas se anadieron 4,4 M de frases de una y dos palabras minadas de `scale_v6` con filtro de profesor (`teacher_gold_prob >= 0.65`) y verificacion de escritura, purgando 566k filas ruidosas. Todo el conjunto se filtro contra `DecontamIndex v2` (coincidencia exacta, exacta de 6–11 caracteres, romanizacion con plegado de espacios y hashes de shingles de 30 caracteres). Los splits de validacion se separan en `val_select = 100.790` y `val_cal = 100.974` para no compartir datos entre seleccion de modelo y calibracion de temperatura/cascada.

La innovacion principal es la destilacion de conocimiento 3-way con Exact-LSE: un ensamble de tres arquitecturas (`HashLinear` + `xlm-roberta-base` + `cis-lmu/glot500-base`) cacheado con los 16 logits top y el `logsumexp` completo del vocabulario a `T=1.0` y `T=1.5` para preservar la masa de probabilidad de las 106 clases restantes sin distorsion por truncamiento. La etapa 2 se afina con 1,2 M de frases cortas limpias con variacion real de mayusculas/minusculas en UTF-8 y aumento online bit-exacto de "antspeak" multilingue, alcanzando un ECE de 0,0045 en `val_cal`.

## Capacidades

- Clasificacion de idioma y escritura con taxonomia de 122 clases, incluyendo separacion de `zho_Hans`, `zho_Hant` y `yue_Hant`.
- Deteccion de romanizaciones informales de teclado: pinyin compacto y espaciado, romaji, latin coreano, latin ruso, indico romanizado, arabizi levantino y magrebi (25 clases en total).
- Deteccion de codigo y no-lenguaje (`zxx_Zxxx`): codigo fuente, SQL, CLI, JSON, dominios, correos, matriculas, fechas y texto sin sentido.
- Identificacion de pares linguisticos muy cercanos: `srp_Cyrl`/`srp_Latn`, `ind_Latn`/`msa_Latn`, `nob_Latn`/`nno_Latn`.
- Salida con etiqueta, flag `is_romanized` y probabilidad calibrada (`res.label`, `res.is_romanized`, `res.prob`).
- Robustez a variaciones de capitalizacion (Title Case, ALL-CAPS), homoglifos y ortografia.
- Sin capacidades generativas: no produce texto, no hace razonamiento, tool calling ni vision.

## Casos de uso

- Enrutado de peticiones en pipelines NLP multilingues: anteponer `lect.detect()` antes de un modelo downstream para elegir tokenizer, modelo o prompt segun idioma y escritura detectados, con un coste de microsegundos por utterance.
- Moderacion y filtrado de corpus web: separar paginas o lineas en su idioma real antes de indexar, evitando mezclar `srp_Cyrl` con `srp_Latn` o `ind_Latn` con `msa_Latn` en un mismo indice.
- Analitica de chat y redes sociales: clasificar mensajes cortos de 1 a 25 caracteres (donde los detectores clasicos tienen poca senal) y detectar romanizaciones como pinyin o arabizi para dirigir el mensaje al modulo de normalizacion correcto.
- Deteccion de spam y ruido en formularios: usar la clase `zxx_Zxxx` para descartar campos que no son lenguaje natural (URLs solas, JSON pegado por error, matriculas, fechas) antes de enviar el texto a un clasificador de toxicidad.
- Preprocesado de datasets de investigacion: etiquetar automaticamente registros de HPLT, OPUS o FineWeb en un nodo CPU sin GPU, validando contra la clase `und_Zyyy` los casos ambiguos.
- Filtrado de textos de dominio especifico: clasificar listas de ingredientes, titulos en Title Case o descripciones de producto con las clases de idioma correctas, ya que el modelo se entreno especificamente sobre esos dominios.
- Transcripcion romanizada a script nativo: combinar la etiqueta (`zho_Latn`, `kor_Latn`) con el flag `is_romanized` para activar un conversor pinyin-a-Hanzi o romaji-a-kana solo cuando realmente corresponde.

## Benchmarks y rendimiento

Evaluacion publicada por el autor en `LectBench-Full v0.2` (69.605 muestras):

| Tarea | Metrica | Resultado |
|---|---|---|
| T1 Formal Shared-54 | F1 / Acc | 98,9% / 98,8% (All-covered F1: 95,8%) |
| T2 Web Shared-54 | F1 / Acc | 93,6% / 93,4% (+2,3 pp F1 sobre v0.4; +3,2 pp sobre `eldc`) |
| T3 Short Shared-54 | F1 / Acc | 95,2% / 94,6% (ECE 0,017) |
| T3 Short, 1–10 chars | Precisión | 83,1% (frente a 82,0% de `eldc`) |
| T3 Short, 11–25 chars | Precisión | 93,5% |
| T4 Informal Romanization | Macro-F1 / Acc | 63,1% / 67,7% (clases cubiertas: 91,1% / 89,3%) |
| T4 pinyin compacto | Precisión | 100,0% |
| T4 romaji | Precisión | 100,0% |
| T4 pinyin espaciado | Precisión | 98,6% |
| T4 latin coreano | Precisión | 98,0% |
| T4 latin ruso | Precisión | 96,0% |
| T4 indico latin real | Precisión | 91,8% |
| T4 arabizi real | Precisión | 86,7% (frente a 81,0% de `glotlid_v4`) |
| T5 ortografia y variedades cercanas | Strict Acc | 92,4% |

Rendimiento de la variante `fast` (solo etapa 1): 95,42% sobre `eld` 60L y 89,25% sobre `lingua` 75L; latencia P50 de 2,6–5,4 µs en textos cortos con 28,2 MB de RAM.

En la model card solo aparecen como comparativas directas `eldc` (en T3 y T4 Arabizi) y `glotlid_v4` (en T4 Arabizi). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia exclusivamente en CPU: la variante `fast` requiere 28,22 MB de RAM; el bundle default, 31,41 MB en disco mas el overhead del interprete.
- No requiere GPU; puede ejecutarse en contenedores sin aceleracion, nodos de borde o entornos serverless.
- Opciones de despliegue: libreria Python `lect` (instalable via `pip install lect`), con descarga y verificacion SHA-256 automaticas a `~/.cache/lect/`. Tambien se distribuye como libreria Rust homonima via GitHub. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo).
- Latencia: 2,6–5,4 µs P50 en textos cortos con la variante `fast` segun la model card. El throughput no esta publicado; si se dispone de decenas de miles de llamadas por segundo en un solo nucleo, la model card no lo confirma explicitamente.
- Consumo de memoria: 28,22 MB para `fast` (etapa 1); el bundle default anade ~3,17 MB de la etapa 2 mas las estructuras de ejecucion.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Clases | Romanizacion | Licencia | Disponibilidad |
|---|---|---|---:|---|---|---|
| `lect` v0.5.0 | Cascada HashLinear + ByteCNN | 31,41 MB (default) / 28,22 MB (fast) | 122 | Si (25 clases) | MIT / Apache 2.0 | Hugging Face + GitHub |
| `eld` / `eldc` | Clasificador ligero | No disponible | 60 clases en la eval `eld` | Parcial | No disponible | Referenciado en la model card |
| `lingua` | Detector estadistico | No disponible | 75 idiomas en la eval `lingua` | No disponible | Apache 2.0 (no confirmado en la informacion) | Referenciado en la model card |
| `glotlid_v4` | Clasificador neuronal multilingue | No disponible | No disponible | Soportada (81,0% en arabizi real) | No disponible | Referenciado en la model card |

Datos tomados exclusivamente de la model card. Para los modelos comparados solo se dispone de los procentajes citados en las metricas, no de sus fichas completas.

## Limitaciones y advertencias

- La licencia declarada es dual MIT / Apache 2.0, pero el campo de licencia de la model card es `other` con `license_name: mit-or-apache-2.0`; conviene verificar los terminos exactos en `LICENSE-MIT` antes de integrarlo en un producto comercial.
- La tarea T4 (romanizacion informal) es la mas debil: Macro-F1 global de 63,1% y 67,7% de exactitud global, muy por debajo del 91,1% sobre las 25 clases cubiertas. Los textos romanizados pertenecientes a clases fuera de esa lista se clasificaran erroneamente.
- El modelo tiene una taxonomia cerrada de 122 clases; idiomas o escrituras fuera de esa lista caeran en `und_Zyyy` o en la clase mas probable, sin aviso explicito al usuario.
- La calibracion de probabilidades solo esta verificada en `val_cal` (ECE 0,0045) y en T3 Short (ECE 0,017); no hay datos de calibracion para dominios muy distintos como patentes, subtitulos o texto medico.
- Al ser un clasificador, no genera texto y no puede "razonar" sobre la incertidumbre; los umbrales de confianza deben fijarse a partir de la probabilidad devuelta.
- La deteccion de `zxx_Zxxx` puede confundir codigo o JSON corto con texto real y viceversa; el autor no publica metricas especificas para esa clase.
- El modelo es de una sola pasada y no tiene contexto generativo; para documentos largos hay que aplicar segmentacion y agregacion externa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que aun no ha sido ampliamente validado por la comunidad.
- Los ficheros legacy (`v0.1.0` a `v0.4.0`) se conservan para compatibilidad con versiones antiguas de la libreria; no se recomienda mezclar versiones de pesos y libreria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiJiaHua1024/lect
- Repositorio de la libreria `lect` (Rust): https://github.com/LiJiaHua1024/lect
- Licencia MIT: https://github.com/LiJiaHua1024/lect/blob/main/LICENSE-MIT
- Libreria en PyPI: https://pypi.org/project/lect/
