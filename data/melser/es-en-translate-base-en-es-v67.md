# melser/es-en-translate-base-en-es-v67

## Resumen

`melser/es-en-translate-base-en-es-v67` es un modelo de traduccion automatica neuronal encoder-decoder basado en la arquitectura Marian (familia OPUS-MT) desarrollado por el usuario melser. Se trata de un fine-tuning del modelo multilingue `Helsinki-NLP/opus-mt-tc-big-en-cat_oci_spa` especializado en la direccion ingles a espanol (en→es), con aproximadamente 232 millones de parametros y un tamano de repositorio de 1,2 GB.

El modelo forma parte de la familia de estudiantes "es-en-translate" y corresponde a la version v67. Su entrenamiento combina una fase de "lengthmix" (20.000 pares originales mas 5.000 pares concatenados de 3 a 5 frases, 300 pasos) con una fase de adaptacion al dominio social, en la que texto social monolingue fue traducido por `hy-mt3-1.8b` y filtrado con comet-qe antes de mezclarse con los datos de lengthmix (800 pasos totales de adaptacion social).

Es relevante porque ofrece una alternativa local y ligera para traduccion en→es de calidad, con exportacion a CTranslate2 int8 y metricas publicadas en WMT24++, FLORES-200 y OPUS test. El modelo espera el prefijo de idioma objetivo `>>spa<<` al inicio del texto fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian encoder-decoder (transformer seq2seq) |
| Parametros totales | 232.383.876 (~234M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (max_len de evaluacion: 256 tokens) |
| Tipos de cuantizacion | int8 (exportacion CTranslate2) |
| Idiomas soportados | en, es |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (transformers); exportacion CTranslate2 int8 en `ctranslate2/base-en-es-int8` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Marian, un transformer encoder-decoder disenado para traduccion automatica neuronal, heredada del modelo base multilingue `Helsinki-NLP/opus-mt-tc-big-en-cat_oci_spa`. Al ser un derivado de OPUS-big multilingue, requiere el prefijo de idioma objetivo `>>spa<<` al comienzo del texto fuente para indicar la direccion de traduccion.

El entrenamiento se estructura en dos fases. La primera, "lengthmix", utiliza 20.000 pares originales mas 5.000 pares concatenados de 3 a 5 frases durante 300 pasos, con el objetivo de mejorar el comportamiento en entradas de longitud variable. La segunda fase adapta el modelo al dominio social: texto social monolingue traducido por `hy-mt3-1.8b`, filtrado con comet-qe bajo criterios permisivos y mezclado con los datos de lengthmix, acumulando 800 pasos de adaptacion social para el modelo base. La seleccion del checkpoint v67 mantiene sin cambios el checkpoint de v66, ya que la continuacion social escalada no aporto una mejora clara y fue descartada. No se menciona el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Traduccion automatica de texto de ingles a espanol (en→es).
- Generacion de texto seq2seq mediante la libreria `transformers` (clases `MarianMTModel` y `MarianTokenizer`).
- Soporte de decodificacion con beam search (beam 2 recomendado; beam 1 mas rapido pero de menor calidad).
- Exportacion a CTranslate2 int8 para inferencia optimizada.
- Manejo de entradas de longitud variable gracias al entrenamiento con lengthmix (pares concatenados de 3 a 5 frases).
- Adaptacion al dominio social (texto informal de redes sociales) mediante la fase de adaptacion social.
- Capacidad multilingue limitada: el modelo base es multilingue, pero este checkpoint esta especializado en en→es.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Traduccion de contenido web y articulos: el modelo puede traducir parrafos en ingles a espanol con el prefijo `>>spa<<`, usando beam 2 para priorizar calidad sobre velocidad en procesos batch.
- Localizacion de documentacion tecnica: integrado en pipelines de CI/CD para traducir documentacion en ingles a espanol antes de publicarla, aprovechando su ligereza (~234M de parametros) y su exportacion a CTranslate2 int8.
- Traduccion de publicaciones en redes sociales: la fase de adaptacion al dominio social lo hace adecuado para traducir texto informal, comentarios y publicaciones cortas con jerga o frases coloquiales.
- Atencion al cliente multilingue: como componente de traduccion en sistemas de soporte que reciben mensajes en ingles y necesitan respuesta o clasificacion en espanol, con latencia baja en GPU T4 (61,63 frases/s) o CPU Xeon (7,71 frases/s).
- Traduccion de subtitulos y transcripciones: el entrenamiento con pares concatenados de 3 a 5 frases favorece la coherencia en segmentos consecutivos, util para subtitulado.
- Procesamiento de corpus para investigacion: generacion de traducciones en→es a gran escala para construir datasets, con la ventaja de ejecutarse en hardware modesto y sin dependencia de APIs externas.
- Traduccion en entornos con recursos limitados: despliegue en CPU (7,71 frases/s con batch 32 e intra_threads 4) o en GPUs consumer gracias a su tamano reducido y cuantizacion int8.

## Benchmarks y rendimiento

Evaluacion con BLEU usando la exportacion CTranslate2 int8 y beam 2 (en→es):

| Benchmark | Frases | BLEU |
|---|---|---|
| WMT24++ es-MX (max_len=256) | 959 | 38,4 |
| FLORES-200 devtest | 1012 | 28,81 |
| OPUS test | 300 | 39,61 |

Rendimiento medido (en→es):

| Entorno | Configuracion | Velocidad |
|---|---|---|
| Tesla T4 | CTranslate2 int8, batch 96 | 61,63 frases/s |
| Xeon CPU | batch 32, intra_threads 4 | 7,71 frases/s |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp32 (~234M de parametros) y menos de 500 MB en int8 con CTranslate2.
- GPU recomendadas: Tesla T4 (velocidad medida de 61,63 frases/s con CTranslate2 int8 y batch 96); cualquier GPU con al menos 1-2 GB de VRAM es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en GPUs de gama baja.
- Opciones de despliegue: `transformers` (MarianMTModel), CTranslate2 (exportacion int8 incluida en el repositorio), y cualquier runtime compatible con modelos seq2seq de Hugging Face.
- Latencia y throughput estimados: 61,63 frases/s en Tesla T4 (int8, batch 96) y 7,71 frases/s en CPU Xeon (batch 32, intra_threads 4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| melser/es-en-translate-base-en-es-v67 | ~234M | no disponible (max_len eval 256) | 38,4 BLEU WMT24++ es-MX; 28,81 FLORES-200; 39,61 OPUS test | CC-BY-4.0 | Hugging Face |
| Helsinki-NLP/opus-mt-tc-big-en-cat_oci_spa (modelo base) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| hy-mt3-1.8b (usado para generar datos de adaptacion) | ~1,8B (segun nombre) | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion de rendimiento no puede completarse.

## Limitaciones y advertencias

- El modelo solo cubre la direccion en→es; no se documenta soporte para es→en ni para otros pares de idiomas.
- Requiere el prefijo `>>spa<<` al inicio del texto fuente; omitirlo puede degradar la calidad de la traduccion.
- Riesgo de alucinacion y errores en entradas fuera de dominio: el modelo esta especializado en texto general y social, no en dominios tecnicos o legales.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el autor advierte de revisar las licencias de los corpus OPUS subyacentes antes de redistribuir.
- El checkpoint v67 es identico al v66; la continuacion social escalada se descarto por no aportar mejoras claras.
- Sin datos publicados sobre sesgos, comportamiento en contextos largos (mas alla de 256 tokens en evaluacion) ni cobertura de variantes dialectales del espanol.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- La fecha de creacion y actualizacion del repositorio (2026-12-17) es posterior a la fecha actual conocida; conviene verificar la integridad del repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/melser/es-en-translate-base-en-es-v67
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-cat_oci_spa
- Repositorio de scripts de entrenamiento y evaluacion: https://github.com/nglmercer/es-en-translate
- Notas de version y metricas completas: https://github.com/nglmercer/es-en-translate/blob/main/release/README.md
