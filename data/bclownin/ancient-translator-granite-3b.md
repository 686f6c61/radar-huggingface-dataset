# bclownin/ancient-translator-granite-3b

## Resumen

Ancient Translator es un adaptador LoRA sobre el modelo base `ibm-granite/granite-4.2-3b` de IBM, desarrollado por el usuario bclownin y publicado en Hugging Face. Su propósito es la traducción automatica de lenguas historicas —acadio, egipcio antiguo, griego antiguo, latin, copto y siriaco clasico— hacia ingles o aleman. El adaptador raiz (`FT1b`) se entrena sobre `mix-v5`, un corpus de 74.952 pares paralelos, y se distribuye como un unico checkpoint PEFT de 124,6 MB en FP32 con `r=16` y `alpha=32`.

El modelo resuelve un nicho concreto: la traduccion filologica de textos antiguos, donde los modelos generalistas rinden de forma muy deficiente. Segun los datos de la model card, el adaptador supera ampliamente a un modelo mucho mayor como Gemma 4 31B en la direccion acadio-ingles (chrF2 de 42,66 frente a 24,5 en modo zero-shot). La relevancia actual radica en que demuestra que un adaptador ligero sobre un modelo de 3B puede especializarse con exito en dominios de bajos recursos linguisticos.

La arquitectura subyacente es la del modelo Granite 4.2 3B de IBM (transformer denso), y el adaptador anade capacidad de traduccion multilingue historica sin modificar los pesos base. El contexto disponible depende del modelo base, y el adaptador se ha entrenado exclusivamente con prompting zero-shot, ya que los ejemplos few-shot degradan el rendimiento segun las ablaciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso `ibm-granite/granite-4.2-3b` |
| Parametros totales | Modelo base 3B; adaptador 31.129.600 parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | El adaptador se publica en FP32; el modelo base admite cuantizacion BF16 y otras del ecosistema transformers (no se detallan) |
| Idiomas soportados | akk (acadio), egy (egipcio antiguo), grc (griego antiguo), la (latin), cop (copto), syr (siriaco clasico), en (ingles), de (aleman) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |
| Tamano del adaptador | 124,6 MB (FT1b, FP32); variante B-3B: 249,1 MB (r=32, alpha=64) |
| Revision del modelo base | `4e9c275e232f10211ec88644d106a1f6a1b60e06` |
| Dataset de entrenamiento | `mix-v5`, 74.952 filas paralelas |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 (variante raiz `FT1b`) aplicado sobre el modelo denso Granite 4.2 3B. La variante `B-3B` emplea rango 32 y alpha 64, y combina preentrenamiento continuado en acadio (`B-cpt-3B`) con SFT de traduccion en un unico adaptador PEFT intercambiable sobre el modelo base estandar. Existe ademas un slot reservado (`T518`) para traduccion bidireccional latin-ingles, aun no finalizado.

El entrenamiento se realizo sobre `mix-v5`, con 74.952 pares paralelos distribuidos por direccion: 17.634 para acadio-ingles, 17.633 para egipcio-aleman, 25.109 para griego-ingles, 13.624 para latin-ingles, 944 para copto-ingles y solo 8 para siriaco-ingles. No se detalla en la informacion disponible si se aplicaron tecnicas de RLHF o DPO. Una innovacion destacable es la recomendacion explicita de usar prompting zero-shot (`k=0`) con `enable_thinking=False`: las ablaciones (`T510`) muestran que los ejemplos few-shot degradan el rendimiento (-1,7 en akk-en, -2,5 en egy-de, -4,8 en CE1 grc-en).

## Capacidades

- Traduccion de acadio transliterado a ingles (direccion principal, con mayor volumen de datos).
- Traduccion de egipcio antiguo transliterado a aleman.
- Traduccion de griego antiguo a ingles, tanto en registros papiraceos como en textos CTS.
- Traduccion de latin a ingles (evaluada en CE1b, zero-shot).
- Traduccion experimental de copto a ingles (944 filas de entrenamiento, sin benchmark held-out).
- Traduccion experimental de siriaco clasico a ingles (solo 8 filas, tratar como altamente experimental).
- Salida controlada: el prompt de evaluacion solicita "Output only the translation", y el modelo puede devolver el prefijo "Translation:" que el codigo de ejemplo elimina.
- No se documentan capacidades de tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- **Investigacion filologica asistida:** un historiador puede traducir rapidamente inscripciones acadias transliteradas para una primera lectura, gracias a los 17.634 pares de entrenamiento en esa direccion y a un chrF2 de 42,66 en CE1.
- **Catalogacion de archivos de papiros:** digitalizacion de colecciones de griego antiguo donde el modelo ofrece un chrF2 de 49,96 en el conjunto descriptivo CE1 (44 papiros), util como borrador previo a la revision humana.
- **Traduccion de textos biblicos y patristicos:** el modelo rinde bien en griego neotestamentario (chrF2 56,95 en el conjunto held-out Bible) y latin (53,34), lo que permite generar traducciones preliminares de corpus teologicos.
- **Docencia universitaria de lenguas clasicas:** apoyo a estudiantes de latin o griego antiguo que necesitan una traduccion de referencia con la que contrastar su propio analisis, con la ventaja de ejecutarse en hardware modesto.
- **Procesamiento de textos egipcios para egiptologia:** traduccion de transliteraciones al aleman (17.633 pares), adecuada para equipos germanoparlantes que trabajan con corpus egipcios.
- **Preprocesamiento en pipelines de humanidades digitales:** integracion del adaptador en flujos que alimentan bases de datos de traducciones comparadas, aprovechando el formato PEFT ligero (124,6 MB) para desplegar multiples variantes sobre un unico modelo base.
- **Exploracion de lenguas de bajos recursos:** el adaptador sirve como punto de partida para experimentar con copto o siriaco, aunque en estos casos debe tratarse como prototipo experimental.

## Benchmarks y rendimiento

Resultados zero-shot (`k=0`) con decodificacion greedy y chrF2 a nivel de corpus (char_order=6, word_order=0, beta=2), intervalos de confianza al 95% sobre 2.000 remuestreos bootstrap por familia (seed=1729):

| Benchmark y direccion | Items | FT1b (3B) | B-3B (3B CPT acadio) | FT2-G8 (8B) | FT2-G12 (12B) | Gemma 4 31B (k=0 / k=3) |
|---|---:|---:|---:|---:|---:|---:|
| CE1 akk-en (gated) | 300 | 42,66 [39,15; 46,17] | 44,68 [41,03; 48,61] | 46,26 | 45,73 | 24,5 / 28,29 |
| CE1 egy-de (gated) | 300 | 35,06 [32,28; 38,02] | 34,61 [31,98; 37,50] | 37,52 | 35,03 | 25,3 / 27,23 |
| CE1 grc-en (descriptivo) | 44 | 49,96 [45,84; 54,00] | 50,76 [46,45; 54,69] | 53,59 | 54,55 | 49,4 / 49,94 |
| CE1b grc-en (gated) | 50 | 39,16 [37,30; 40,94] | — | 41,04 | 42,72 | 44,0 / 43,82 |
| CE1b lat-en (gated) | 52 | 29,35 [22,40; 36,97] | — | 30,79 | 32,15 | 33,0 / 33,01 (k=0) |

Prueba de sensibilidad con hits excluidos (`T402`), eliminando 50 items con solapamiento en `mix-v5`:
- akk-en (n=258): FT1b 40,46 (+15,79 [+12,09; +19,63] frente a Gemma 31B 24,66); B-3B 42,14 (+1,68 [+0,29; +3,16] frente a FT1b).
- egy-de (n=292): FT1b 34,81 (+9,58 [+6,07; +12,80] frente a Gemma 31B 25,23).

Conjunto held-out Bible (300 versiculos de dominio publico, descriptivo): grc_nt 56,95; lat 53,34; lxx 53,75. La informacion proporcionada se interrumpe en este punto; no se detallan mas resultados de runtime.

## Requisitos de hardware

- **VRAM estimada:** el modelo base de 3B en BF16 requiere aproximadamente 6-7 GB de VRAM; el adaptador anade unos pocos cientos de MB. En cuantizacion de 4 bits podria caber en torno a 2-3 GB.
- **GPU recomendadas:** se documenta ejecucion en una RTX 4060 Ti en BF16; tambien son adecuadas RTX 4090, A100 y H100 para mayor throughput.
- **Consumer GPU:** si, cabe en GPUs de consumo con 8 GB o mas en BF16, y en GPUs de 4-6 GB con cuantizacion.
- **Opciones de despliegue:** transformers + peft (documentado en la model card); el modelo base admite vLLM, TGI y llama.cpp, aunque la carga de adaptadores PEFT depende del soporte de cada runtime.
- **Latencia y throughput:** no disponibles en la informacion proporcionada; solo se indica que se ejecuto en RTX 4060 Ti BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF2 akk-en (CE1) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Ancient Translator FT1b (este) | 3B + LoRA r=16 | no disponible | 42,66 | Apache 2.0 | Hugging Face |
| Ancient Translator B-3B | 3B + LoRA r=32 | no disponible | 44,68 | Apache 2.0 | Hugging Face |
| FT2-G8 | 8B | no disponible | 46,26 | no disponible | no disponible |
| FT2-G12 | 12B | no disponible | 45,73 | no disponible | no disponible |
| Gemma 4 31B (stock) | 31B | no disponible | 24,5 (k=0) | no disponible | no disponible |

La comparativa se limita a las variantes del propio autor y al modelo generalista Gemma 4 31B incluido en la model card; no se dispone de datos de otros adaptadores especializados en lenguas antiguas.

## Limitaciones y advertencias

- **Sesgos:** no documentados en la informacion disponible; al entrenarse sobre corpus historicos, puede heredar sesgos de las traducciones de referencia.
- **Alucinacion:** riesgo relevante en lenguas con pocos datos (siriaco con solo 8 filas, copto con 944), donde el modelo puede generar traducciones plausibles pero incorrectas.
- **Limitaciones de idioma:** el siriaco clasico debe tratarse como experimental; el copto no tiene evaluacion held-out. El rendimiento en latin es el mas bajo de las direcciones evaluadas (chrF2 29,35 en CE1b).
- **Prompting:** el uso de ejemplos few-shot degrada el rendimiento; debe emplearse zero-shot con `enable_thinking=False`.
- **Solapamiento de datos:** `mix-v5` contiene 269 filas con solapamiento respecto a conjuntos base (50 items CE1), lo que infla las metricas; las cifras con hits excluidos son mas realistas.
- **Licencia:** Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Granite 4.2 3B y de los corpus de entrenamiento.
- **Produccion:** requiere revision humana en contextos academicos o editoriales; no debe usarse como traduccion final sin validacion filologica.

## Enlaces

- Hugging Face: https://huggingface.co/bclownin/ancient-translator-granite-3b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Variante B-3B: https://huggingface.co/bclownin/ancient-translator-granite-3b/tree/main/variants/b3b-akkadian-cpt
- Variante T518 (reservada): https://huggingface.co/bclownin/ancient-translator-granite-3b/tree/main/variants/t518-latin-bidirectional
- Libreria PEFT: https://github.com/huggingface/peft
