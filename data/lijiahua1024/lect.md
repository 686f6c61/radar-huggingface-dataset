# LiJiaHua1024/lect

## Resumen

`lect` es un modelo de identificacion de idiomas (LID, language identification) publicado por el usuario LiJiaHua1024 bajo el identificador `LiJiaHua1024/lect`. No es un modelo generativo tipo transformer de gran tamano, sino un clasificador de texto ligero empaquetado en un formato binario propio (`.lect`) que se consume a traves de la libreria homonima `lect`, escrita en Rust. Su proposito es etiquetar fragmentos de texto con una clase de idioma y escritura siguiendo la taxonomia BCP-47, incluyendo la deteccion de texto romanizado (por ejemplo, pinyin o transliteraciones de lenguas del sur de Asia) y de contenido no linguistico.

La relevancia del modelo reside en su enfoque de rendimiento extremo: no depende de PyTorch ni de ONNX, carga en frio en 5,4 ms y ocupa unos 31,7 MB de RAM en un solo hilo de CPU, con una latencia mediana de 24,4 µs en textos cortos y 48,6 µs en textos largos. Cubre 122 clases que separan variantes de escritura y variedades cercanas (`zho_Hans` frente a `zho_Hant`, `srp_Cyrl` frente a `srp_Latn`, `ind_Latn` frente a `msa_Latn`, `nob_Latn` frente a `nno_Latn`) y anade 25 clases de romanizacion informal.

El modelo se distribuye en dos variantes: `lect_v2b.lect` (36,98 MB, cascada completa de dos etapas) y `lect_v2b_fast.lect` (33,24 MB, solo la primera etapa en INT8). Esta pensado para pipelines de preprocesamiento, filtrado de corpus y enrutamiento linguistico donde el coste por peticion debe ser minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada ortogonal de dos etapas: Stage-1 HashLinear INT8 + Stage-2 LayerNorm Dual-Head ByteCNN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificador por fragmento; evaluado en textos de 1 a 10 caracteres y textos largos) |
| Tipos de cuantizacion | INT8 en Stage-1; variante `fast` solo INT8; variante `default` con Stage-2 en precision nativa |
| Idiomas soportados | 122 clases: 95 clases nativas de idioma/escritura, 25 romanizaciones informales, `zxx_Zxxx` (no lenguaje/codigo/dominios) y `und_Zyyy` |
| Licencia | dual `MIT OR Apache-2.0` |
| Formato de pesos | binario propietario `.lect` (bundles con verificacion SHA-256) |

## Arquitectura y entrenamiento

La arquitectura es una cascada de dos etapas disenada para clasificacion de texto por bytes, sin tokenizador BPE ni vocabulario subword. La primera etapa (`Stage-1 HashLinear INT8`) aplica una proyeccion hasheada cuantizada a INT8 sobre las features de entrada, lo que permite un coste de computo muy bajo y un footprint de memoria reducido. La segunda etapa (`Stage-2 LayerNorm Dual-Head ByteCNN`) refina la decision con una red convolucional sobre bytes y dos cabezas de salida (idioma y escritura/romanizacion), normalizada con LayerNorm. La variante `fast` omite esta segunda etapa y se queda solo con el clasificador INT8, sacrificando algo de precision a cambio de latencia.

El entrenamiento uso 6,56 millones de muestras disjuntas por fuente extraidas de HPLT 2.0 Cleaned, OPUS-100 y FineWeb-2, incluyendo arabe dialectal (egipcio, levantino, darija, golfo). A ello se suman 566.909 ejemplos duros de frontera obtenidos mediante aprendizaje activo (Goldilocks) y sintesis procedimental de ortografias, romanizaciones, code-switching y ruido. Todo el conjunto se filtro contra un indice de descontaminacion congelado de 15,9 millones de hashes que cubre todas las fuentes de evaluacion.

## Capacidades

- Identificacion de idioma y escritura con etiquetas BCP-47 sobre 122 clases.
- Deteccion de texto romanizado informal (pinyin, transliteraciones del este y sureste asiatico, 14 lenguas del sur de Asia, Oriente Medio y transliteraciones cirilico-latinas).
- Distincion de variedades cercanas y sistemas de escritura: `zho_Hans`/`zho_Hant`/`yue_Hant`, `srp_Cyrl`/`srp_Latn`, `ind_Latn`/`msa_Latn`, `nob_Latn`/`nno_Latn`.
- Deteccion de code-switching y prestamos linguisticos.
- Abtencion ante ruido: clase `zxx_Zxxx` para codigo, dominios, correos, matriculas y texto sin sentido; clase `und_Zyyy` para idioma indeterminado.
- Salida con etiqueta, indicador `is_romanized` y probabilidad calibrada (ECE = 0,013 en textos cortos).
- Enrutamiento con prior del llamante (caller-prior routing).
- Ejecucion en CPU monohilo sin PyTorch ni ONNX.

## Casos de uso

- Filtrado de corpus multilingue: clasificar documentos de HPLT, FineWeb o Common Crawl por idioma y escritura antes de entrenar modelos, usando la variante `fast` para throughput masivo y la `default` para los casos dudosos.
- Enrutamiento linguistico en pipelines de traduccion: decidir a que modelo o motor de traduccion enviar cada fragmento segun la etiqueta LID y el indicador de romanizacion, con latencia de decenas de microsegundos por peticion.
- Deteccion de texto romanizado en entradas de usuario: identificar pinyin, hinglish u otras transliteraciones en chats y formularios para normalizar antes del procesamiento posterior.
- Moderacion y limpieza de contenido: usar la abtencion ante ruido (`zxx_Zxxx`) para descartar correos, URLs, matriculas y cadenas sin sentido antes de pasarlas a modelos mayores.
- Preprocesamiento en aplicaciones de bajos recursos: integrar el modelo en un servicio Rust o en un binario embebido donde no hay GPU ni runtime de Python disponible, gracias a sus 31,7 MB de RAM y 5,4 ms de carga en frio.
- Analisis de conversaciones con code-switching: etiquetar turnos que mezclan idiomas o escrituras para segmentar y analizar por separado cada variedad.
- Enrutamiento con prior del llamante: en sistemas con conocimiento previo del idioma esperado, usar la senal de prior para resolver casos ambiguos (evaluado en T8 con 91,0% de acierto).

## Benchmarks y rendimiento

Resultados publicados en `LectBench-Full v0.2` (69.605 muestras):

| Tarea | Metrica | Resultado |
|---|---|---|
| T1 Formal Shared-54 | F1 / Acc | 98,9% / 98,8% |
| T2 Web Shared-54 | F1 / Acc | 92,5% / 92,5% |
| T3 Short Shared-54 | F1 / Acc | 94,2% / 93,4% |
| T3 Short (1–10 caracteres) | Acc | 81,0% |
| T3 Short | ECE | 0,013 |
| T4 Informal Romanization | Macro-F1 / Acc | 55,9% / 60,3% |
| T4 Informal Romanization (`fast`) | Macro-F1 / Acc | 56,5% / 61,5% |
| T5 Orthography & Close Varieties | Strict Acc | 88,8% |
| T6 Loanwords & Code-Switching | All Acc | 87,4% |
| T7 Noise Abstention | pAUC@10% / Rec@1% FPR | 0,961 / 94,6% |
| T8 Caller-Prior Routing | Acc | 91,0% |

Rendimiento en CPU monohilo: 31,7 MB de RAM neta, 5,4 ms de carga en frio, 24,4 µs P50 en textos cortos, 48,6 µs P50 en textos largos. La variante `fast` reporta ~19,5 µs P50 en textos cortos.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- RAM: 31,7 MB netos en ejecucion monohilo.
- GPU: no necesaria ni soportada por la libreria de referencia (sin PyTorch ni ONNX).
- Cabe en cualquier CPU consumer y en entornos embebidos; el bundle ocupa 36,98 MB (`default`) o 33,24 MB (`fast`) en disco.
- Despliegue: libreria `lect` instalable via `pip install lect`, con nucleo en Rust; descarga y verifica el bundle por SHA-256 en `~/.cache/lect/` en el primer uso.
- Latencia: 24,4 µs P50 (corto) y 48,6 µs P50 (largo) en la variante `default`; ~19,5 µs P50 en `fast`. Throughput no publicado de forma explicita.

## Comparativa con modelos similares

| Modelo | Tipo | Clases / cobertura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lect` (este modelo) | Cascada HashLinear INT8 + ByteCNN, binario Rust | 122 clases con escritura y romanizacion | Por fragmento | MIT OR Apache-2.0 | Hugging Face, libreria `lect` |
| fastText `lid.176` | Bolsa de ngrams + regresion lineal | 176 idiomas, sin separacion de escritura | Por fragmento | MIT (modelo) | Ampliamente desplegado |
| CLD3 (Google) | Red neuronal ligera | ~100 idiomas | Por fragmento | Apache-2.0 | Codigo abierto |
| GlotLID | Transformer multilingue | ~2000 etiquetas | 512 tokens | Apache-2.0 | Hugging Face |

No se han publicado comparaciones directas con estos modelos en la informacion disponible; la tabla recoge solo caracteristicas estructurales conocidas de cada uno.

## Limitaciones y advertencias

- El rendimiento en romanizacion informal es limitado: 55,9% Macro-F1 en T4, muy por debajo de las tareas formales.
- En textos muy cortos (1–10 caracteres) la exactitud cae al 81,0%, insuficiente para decisiones criticas sin contexto adicional.
- La separacion de variedades cercanas (`ind_Latn`/`msa_Latn`, `nob_Latn`/`nno_Latn`) alcanza 88,8% de exactitud estricta, con confusiones esperables en textos ambiguos.
- El formato de pesos es propietario (`.lect`) y solo se consume con la libreria `lect`; no hay exportacion a safetensors, GGUF ni ONNX documentada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el modelo se creo en diciembre de 2026; se trata de un artefacto muy reciente y sin validacion independiente.
- La model card no documenta sesgos por variedad dialectal ni por origen del corpus; el entrenamiento con FineWeb-2 y HPLT puede heredar sesgos de representacion de esas fuentes.
- La licencia dual `MIT OR Apache-2.0` permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento (HPLT, OPUS-100, FineWeb-2) si se requiere trazabilidad legal estricta.
- El autor no publica informacion sobre calibracion fuera de T3 ni sobre comportamiento en dominios especializados (medico, legal, tecnico).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiJiaHua1024/lect
- Repositorio de la libreria `lect`: https://github.com/LiJiaHua1024/lect
