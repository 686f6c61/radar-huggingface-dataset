# bclownin/ancient-translator-granite-3b

## Resumen

Ancient Translator — Granite 3B es un adaptador LoRA (PEFT) sobre el modelo base `ibm-granite/granite-4.2-3b` de IBM, desarrollado por el usuario bclownin. Su propósito es la traducción automática de lenguas históricas y antiguas al inglés y al alemán: acadio (transliterado), egipcio antiguo (transliterado), griego antiguo, latín, copto y siríaco clásico. El adaptador raíz (`FT1b`) se entrenó sobre un corpus paralelo propio denominado `mix-v5` con 74.952 filas, y se complementa con variantes específicas como `B-3B` (con preentrenamiento continuado en acadio) y un espacio reservado para traducción bidireccional de latín.

El modelo resuelve un nicho muy concreto: la traducción filológica de textos antiguos, un dominio donde los modelos generalistas rinden mal por escasez de datos y por la naturaleza transliterada de las fuentes. Al construirse como adaptador sobre un modelo de 3B, el coste de inferencia es bajo y el despliegue sencillo, lo que permite ejecutarlo en hardware modesto. La relevancia actual radica en que demuestra que el ajuste fino con LoRA sobre un modelo base pequeño puede superar a modelos mucho mayores (como Gemma 4 31B) en tareas de traducción de lenguas antiguas, según las métricas chrF2 publicadas por el autor.

El adaptador pesa 124,6 MB en FP32 (31.129.600 parámetros entrenables, r=16, alpha=32), con una variante `B-3B` de rango 32 (249,1 MB). El contexto y el resto de capacidades heredan las del modelo base Granite 4.2 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `ibm-granite/granite-4.2-3b` |
| Parametros totales | 31.129.600 parámetros entrenables en el adaptador raíz (r=16, alpha=32); variante `B-3B` con r=32, alpha=64 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Granite 4.2 3B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en FP32; puede combinarse con cuantizaciones del modelo base) |
| Idiomas soportados | akk (acadio), egy (egipcio antiguo), grc (griego antiguo), la (latín), cop (copto), syr (siríaco clásico), en (inglés), de (alemán) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT; requiere el modelo base en safetensors/transformers) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango sobre el modelo causal `ibm-granite/granite-4.2-3b` (revisión `4e9c275e232f10211ec88644d106a1f6a1b60e06`). El adaptador raíz `FT1b` emplea rango r=16 y alpha=32, con 31.129.600 parámetros entrenables en FP32 (124,6 MB). La variante `B-3B` usa r=32 y alpha=64 (249,1 MB) e integra preentrenamiento continuado en acadio (`B-cpt-3B`) más SFT de traducción en un único adaptador PEFT.

El entrenamiento se realizó sobre el corpus `mix-v5`, con 74.952 filas paralelas repartidas en seis direcciones: `akk->en` (17.634 filas), `egy->de` (17.633), `grc->en` (25.109), `lat->en` (13.624), `cop->en` (944) y `syr->en` (8). La dirección `syr->en` tiene tan solo 8 filas y el autor la marca como experimental. No se especifican en la información disponible el número total de tokens, la composición detallada del dataset ni si hubo RLHF o DPO. El autor recomienda prompting zero-shot (`k=0`) con la plantilla de chat de Granite y `enable_thinking=False`; en ablaciones pareadas (`T510`) el few-shot de 3 ejemplos degradó el rendimiento en todas las direcciones probadas (`-1,7` en `akk-en`, `-2,5` en `egy-de`, `-4,8` en `CE1 grc-en`).

## Capacidades

- Traducción de lenguas antiguas al inglés y al alemán en seis direcciones: acadio→inglés, egipcio antiguo→alemán, griego antiguo→inglés, latín→inglés, copto→inglés y siríaco clásico→inglés.
- Traducción de textos transliterados (acadio y egipcio antiguo se manejan en transliteración, no en escritura original).
- Prompting zero-shot con plantilla de chat de Granite y modo de pensamiento desactivado (`enable_thinking=False`).
- Variante `B-3B` con preentrenamiento continuado en acadio que mejora la dirección `akk->en` en +2,02 chrF2.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Traducción filológica de tablillas acadias: el adaptador `B-3B` traduce transliteraciones acadias al inglés con chrF2 de 44,68 en el benchmark CE1, útil para investigadores que necesitan una primera versión de trabajo antes de la revisión experta.
- Procesamiento de papiros y textos griegos antiguos: la dirección `grc->en` alcanza 49,96 chrF2 en el conjunto descriptivo CE1 (44 papiros) y 39,16 en CE1b (50 textos CTS), adecuada para triaje y búsqueda semántica en corpus clásicos.
- Traducción de inscripciones egipcias transliteradas al alemán: la dirección `egy->de` obtiene 35,06 chrF2 en CE1 (300 ítems), útil para proyectos de egiptología en alemán.
- Traducción de textos latinos para investigación: la dirección `lat->en` obtiene 29,35 chrF2 en CE1b (52 textos CTS, zero-shot), apropiada para borradores y no para traducción publicable.
- Integración en pipelines de humanidades digitales: al ser un adaptador LoRA sobre un modelo de 3B, puede desplegarse en una GPU consumer y servir traducciones por lotes de corpus completos.
- Experimentación académica con lenguas de bajos recursos: el repositorio incluye variantes y scripts de evaluación reproducibles (chrF2 con intervalos de confianza bootstrap de 2.000 remuestras), útil para comparar estrategias de ajuste fino.
- Exploración de copto y siríaco clásico: direcciones con muy pocos datos (944 y 8 filas respectivamente) que el autor marca como no evaluadas o experimentales, útiles solo como punto de partida para ampliar el corpus.

## Benchmarks y rendimiento

Métricas chrF2 a nivel de corpus (sacrebleu, `char_order=6, word_order=0, beta=2`), zero-shot (`k=0`), decodificación greedy, con intervalos de confianza del 95 % por bootstrap de 2.000 remuestras (`seed=1729`):

| Benchmark y direccion | Items | FT1b (3B) | B-3B (3B Akk CPT) | FT2-G8 (8B) | FT2-G12 (12B) | Gemma 4 31B (k=0 / k=3) |
|---|---:|---:|---:|---:|---:|---:|
| CE1 `akk-en` (gated) | 300 | 42,66 [39,15; 46,17] | 44,68 [41,03; 48,61] | 46,26 | 45,73 | 24,5 / 28,29 |
| CE1 `egy-de` (gated) | 300 | 35,06 [32,28; 38,02] | 34,61 [31,98; 37,50] | 37,52 | 35,03 | 25,3 / 27,23 |
| CE1 `grc-en` (descriptive) | 44 | 49,96 [45,84; 54,00] | 50,76 [46,45; 54,69] | 53,59 | 54,55 | 49,4 / 49,94 |
| CE1b `grc-en` (gated) | 50 | 39,16 [37,30; 40,94] | — | 41,04 | 42,72 | 44,0 / 43,82 |
| CE1b `lat-en` (gated) | 52 | 29,35 [22,40; 36,97] | — | 30,79 | 32,xx (no disponible) | no disponible |

Nota: la fila de `lat-en` para FT2-G12 aparece truncada en la información disponible; no se reproduce el valor completo. Las direcciones `cop-en` y `syr-en` no están evaluadas en CE1/CE1b (sin pares held-out o con demasiadas pocas filas).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 124,6 MB (FP32) o 249,1 MB (`B-3B`); el modelo base Granite 4.2 3B en bfloat16 requiere aproximadamente 6-7 GB de VRAM, y en cuantización de 4 bits alrededor de 2-3 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16; RTX 3060/4060 o superiores para cuantización 4-bit; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; también en GPUs de 8 GB con cuantización.
- Opciones de despliegue: `transformers` + `peft` (documentado en la model card); el adaptador puede fusionarse con el modelo base para usar vLLM, TGI o llama.cpp, aunque no se documentan procedimientos específicos en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF2 CE1 `akk-en` | chrF2 CE1 `egy-de` | Licencia | Disponibilidad |
|---|---|---|---|---:|---:|---|---|
| Ancient Translator Granite 3B (FT1b) | 3B + LoRA r=16 | no disponible | 42,66 | 35,06 | apache-2.0 | Hugging Face (PEFT) |
| Ancient Translator Granite 3B (B-3B) | 3B + LoRA r=32 | no disponible | 44,68 | 34,61 | apache-2.0 | Hugging Face (PEFT) |
| FT2-G8 (8B, del mismo autor) | 8B | no disponible | 46,26 | 37,52 | no disponible | no disponible en la información |
| FT2-G12 (12B, del mismo autor) | 12B | no disponible | 45,73 | 35,03 | no disponible | no disponible en la información |
| Gemma 4 31B (stock) | 31B | no disponible | 24,5 (k=0) / 28,29 (k=3) | 25,3 (k=0) / 27,23 (k=3) | no disponible | no disponible en la información |

El adaptador de 3B supera ampliamente a Gemma 4 31B sin ajuste en acadio y egipcio, y queda por debajo de los modelos ajustados más grandes del mismo autor (FT2-G8 y FT2-G12) en la mayoría de direcciones, con la excepción de `B-3B` en `akk-en` (44,68), que supera a FT2-G12 (45,73 está por encima; B-3B queda por debajo de FT2-G8 pero por encima de FT2-G12 en `akk-en` según la tabla: 44,68 frente a 45,73 de FT2-G12, por lo que queda ligeramente por debajo). En `grc-en` CE1b, Gemma 4 31B (44,0) supera al adaptador de 3B (39,16).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al tratarse de un corpus filológico, los sesgos reflejarán la selección de textos del dataset `mix-v5`.
- Riesgo de alucinación: relevante en traducción de lenguas antiguas, donde el modelo puede generar traducciones plausibles pero incorrectas; el autor recomienda revisión experta.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; las direcciones `cop-en` (944 filas) y `syr-en` (8 filas) no están evaluadas o son experimentales y no deben usarse en producción sin validación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Granite 4.2 3B tiene su propia licencia que debe verificarse; el adaptador hereda las restricciones del modelo base.
- Caveats para producción: el autor recomienda zero-shot (`k=0`) y advierte que el few-shot degrada el rendimiento; la variante `t518-latin-bidirectional` está reservada y no entrenada; el modelo está pensado para traducción de lenguas antiguas y no para tareas generales.
- La dirección `lat-en` tiene intervalos de confianza amplios ([22,40; 36,97]) por el reducido tamaño del conjunto de evaluación (52 ítems), lo que indica alta incertidumbre.

## Enlaces

- Hugging Face: https://huggingface.co/bclownin/ancient-translator-granite-3b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Variante Greco-Romana relacionada: https://huggingface.co/bclownin/ancient-translator-minicpm5-2b-greco-roman
- Informe técnico: https://huggingface.co/bclownin/ancient-corpus-technical-report
- Repositorio GitHub: https://github.com/b-clown-code/ancient-text-research
