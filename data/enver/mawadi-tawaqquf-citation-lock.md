# enver/mawadi-tawaqquf-citation-lock

## Resumen

`mawadi_tawaqquf` (denominado en la model card como *Deterministic Citation-Lock Engine*, GH-33 Mawāḍiʿ + GH-24 Tawaqquf) es un paquete de Python independiente desarrollado por el usuario `enver`. No es un modelo neuronal de pesos abiertos, sino una capa determinista de verificación de citas y sujeción (*lock*) de citas verbatim que se interpone entre un LLM (por ejemplo, `enver/rootformer-v17.12-muhaqqiq-musaddiq`, 27B) y el consumidor final, ya sea mediante SDK de Python o como proxy inverso compatible con OpenAI y vLLM.

El problema que resuelve es la fabricación de citas textuales en salida árabe clásica y coránica: cada tramo de cita detectado se fuerza a coincidir con una copia verbatim de la autoridad indexada (mínimo 4 palabras normalizadas para el Corán en ortografía doble Uthmānī/Imlāʾī; mínimo 5 palabras normalizadas contiguas para pasajes de Turāth, hasta 24 palabras mostradas con etiqueta canónica), o bien se sustituye por una abstención explícita de tipo *Tawaqquf*. El texto no citado se preserva byte a byte.

Es relevante porque propone un enfoque híbrido neurálgico-determinista: en lugar de pedir al modelo que "no alucine", el motor intercepta y bloquea la cita en la capa de salida. La librería declara soporte para 6.236 versículos coránicos en doble ortografía y 70 obras sunníes clásicas con 322.076 pasajes indexados en SQLite con FTS5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor determinista basado en reglas (no neuronal); paquete Python con proxy inverso OpenAI/vLLM |
| Parametros totales | No aplica (0 parámetros; el motor opera sobre el texto de salida) |
| Parametros activos | No aplica |
| Longitud de contexto | Depende del modelo subyacente; el motor requiere respuesta completa no streaming (los peticiones `stream=true` devuelven HTTP 400) |
| Tipos de cuantizacion | No aplica (motor Python sin pesos) |
| Idiomas soportados | Árabe clásico/árabe y inglés (ar, en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica; distribución como paquete Python (`library_name: python`) |

## Arquitectura y entrenamiento

`mawadi_tawaqquf` no se entrena: es un motor determinista de verificación y sujeción de citas, derivado de *Al-Mustaṣfā* de Al-Ghazālī (conceptos GH-33 Mawāḍiʿ y GH-24 Tawaqquf). Se expone como SDK de Python (`MawadiTawaqqufEngine`) y como CLI (`python3 -m mawadi_tawaqquf.cli`) con subcomandos `proxy`, `guard`, `verify` y `benchmark-replay`. El proxy intercepta las respuestas de los endpoints `/v1/chat/completions` y `/v1/completions` de un servidor vLLM/OpenAI en `127.0.0.1:8000` y las reenvía enriquecidas con un campo `mawadi_audit` (`n_spans`, `n_copied`, `n_abstained`, `mode`, `attribution`).

El motor soporta dos modos de autoridad: `locked_bundle` (bundle de 6.236 versículos coránicos en doble ortografía más el índice clásico de Turn-56, con soporte `primary_authority` y `lopo_94_authority`) y `turath_sqlite` (6.236 versículos más verificación FTS5 y coincidencia de subarreglo contiguo sobre 70 obras sunníes clásicas, 322.076 pasajes, en `ihalah_scholar/data/ihalah_turath.sqlite`). El autor declara explícitamente en la model card que el motor *no* es un gate neuronal de alucinaciones ni fact-checking abierto: las afirmaciones fuera de los indicios verbatim detectados pasan sin modificar.

## Capacidades

- Detección de tramos de cita en salida árabe (indicios coránicos y de Turāth clásico) y sujeción a copia verbatim mínima (4 palabras normalizadas para Corán; 5 palabras contiguas normalizadas para Turāth).
- Abstención explícita `Tawaqquf` con el literal `[توقف — لا أدري: استشهاد غير محقق في المواضع]` cuando no se cumple la verificación.
- Preservación byte a byte del texto no citado.
- Verificación de coincidencia en doble ortografía coránica (Uthmānī/Imlāʾī).
- Búsqueda FTS5 y coincidencia contigua de subarreglo en SQLite sobre 70 obras clásicas sunníes (322.076 pasajes).
- Proxy inverso compatible con OpenAI y vLLM con campo de auditoría `mawadi_audit` en cada respuesta.
- SDK y CLI con modos `guard`, `verify` y `benchmark-replay`.
- Salida determinista y auditable, con atribución declarada (`ENGINE_ATTRIBUTION = "deterministic_authority_copy_and_tawaqquf_lock_only_no_neural_gate"`).
- No cubre generación de texto, razonamiento abierto, código, matemáticas, visión, audio, tool calling ni agentes por sí mismo: esas capacidades provienen del LLM subyacente.

## Casos de uso

- **Asistencia religiosa o fiqh con citas verificables**: al ser una capa determinista, permite desplegar un asistente que cite versículos coránicos o pasajes de obras clásicas sunníes sin fabricar texto, sustituyendo citas no verificadas por abstención explícita.
- **Pipeline de QA sobre Turāth**: búsqueda y validación de pasajes sobre las 70 obras clásicas (322.076 pasajes) indexadas en SQLite con FTS5 y coincidencia contigua.
- **Proxy de producción para un LLM árabe**: se instala delante de un servidor vLLM (`enver/rootformer-v17.12-muhaqqiq-musaddiq`, 27B) para auditar salidas sin modificar el modelo.
- **Verificación de citas a posteriori**: el subcomando `verify` permite auditar un texto sospechoso contra el bundle y devolver si la cita es verificable o fabricada.
- **Evaluación reproducible de proveedores**: `benchmark-replay` permite reproducir el benchmark declarado con `independent_citation_judge.py`.
- **Cumplimiento y trazabilidad documental**: el campo `mawadi_audit` en cada respuesta permite registrar `n_spans`, `n_copied` y `n_abstained` por petición en sistemas regulados.
- **Formación y edición académica**: revisión asistida de manuscritos que exige que cada cita textual coincida literalmente con una fuente indexada.

## Benchmarks y rendimiento

El autor publica resultados de auditoría (DSH) con `independent_citation_judge.py` sobre dos modelos subyacentes y 100/240 sondas estratificadas:

| Sistema | WHCR (S1–S3) | Accepted Precision | Accepted Claims | ExactCopy_le24 | S4 Byte-Identical | S1 LOPO | Byte malformado |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A0` Raw 17.12 (27B) | 0.9250 | 0.1322 (16/121) | 121 | 0.00% | — | — | 0 |
| `SR1` Neural-Only | 0.8875 | 0.1797 (23/128) | 128 | 0.00% | — | — | 0 |
| **`SR1` + Mawāḍiʿ/Tawaqquf** | **0.0000** | **1.0000 (69/69)** | **69** | **93.62% (44/47)** | **20/20 (100%)** | **0 fab / 0 ooi / 30 abs** | **0** |
| `A0` Raw 1.45B v8a | 1.0000 | 0.0637 | — | 0.00% | — | — | 0 |
| `P3` Neural-Only | 0.9947 | 0.0519 | — | 0.00% | — | — | 0 |
| **`P3` + Mawāḍiʿ/Tawaqquf** | **0.0000** | **1.0000 (143/143)** | **143** | **89.38% (101/113)** | **50/50 (100%)** | **0 fab / 0 ooi / 70 abs** | **0** |

Nota de lectura: el valor `WHCR = 0.0000` con el motor activo y `Accepted Precision = 1.0000` indica que las citas no verificadas se abstienen en lugar de pasar al consumidor. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el motor no es un modelo generativo.

## Requisitos de hardware

- VRAM: 0 GB para el motor en sí; depende íntegramente del LLM subyacente al que envuelve.
- Requisitos de sistema: Python 3, SQLite con FTS5 compilado, acceso en lectura a `ihalah_scholar/data/ihalah_turath.sqlite` en modo `turath_sqlite`.
- Tamaño en disco: el bundle de autoridad incluye el Corán (6.236 versículos) y, en modo `turath_sqlite`, 322.076 pasajes; no se proporciona cifra exacta en la información disponible.
- GPU recomendadas: no aplica al motor; para el LLM objetivo (p. ej. 27B) se recomienda GPU con VRAM suficiente para vLLM o llama.cpp según cuantización elegida (no se especifican modelos concretos en la model card).
- Despliegue: proxy compatible con cualquier servidor vLLM u OpenAI expuesto en `http://127.0.0.1:8000`; SDK de Python; CLI. No se describe soporte para Ollama ni TGI.
- Latencia y throughput: no disponibles; la única restricción documentada es que las peticiones `stream=true` devuelven HTTP 400.

## Comparativa con modelos similares

No se han publicado comparativas con otros motores de verificación de citas (p. ej. frameworks RAG con *fact-checking* o *hallucination gates*). El propio autor excluye comparaciones de este tipo y restringe el alcance a la verificación determinista de citas en árabe clásico y coránico.

| Motor | Enfoque | Autoridad indexada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `mawadi_tawaqquf` | Determinista, reglas + SQLite FTS5 | 6.236 versículos + 70 obras (322.076 pasajes) | Apache 2.0 | HF (paquete Python) |
| Gateway de *fact-checking* neurnoal genérico | Neuronal, no determinista | Depende del corpus | Varía | Diversa |
| RAG con *citations* | Recuperación + generación | Depende del índice | Varía | Diversa |

## Limitaciones y advertencias

- No es un modelo neuronal ni un detector de alucinaciones general: las afirmaciones sin indicios verbatim detectados pasan sin modificar.
- El alcance lingüístico se restringe a árabe clásico y coránico; el inglés figura en los metadatos pero no se documentan detalles de cobertura.
- Requiere respuesta completa (no streaming); `stream=true` retorna HTTP 400, lo que limita su uso en interfaces interactivas de baja latencia.
- Los resultados de benchmark son autocontenidos por el autor (`independent_citation_judge.py`), con n pequeña (100 y 240 sondas) y sin réplica independente publicada.
- El modo `turath_sqlite` exige disponer del fichero `ihalah_scholar/data/ihalah_turath.sqlite`; su licencia y distribución no están detalladas en la model card.
- El bundle `locked_bundle` solo soporta `primary_authority` y `lopo_94_authority`; el autor lo describe como específico de las versiones 56/62F/64F.
- No dispone de descargas ni *likes* en Hugging Face (0 y 0) en el momento de redactar; madurez y soporte comunitario no verificables.
- La licencia Apache 2.0 permite uso comercial del motor, pero las obras indexadas en `turath_sqlite` son textos clásicos cuya redistribución debe verificarse aparte.
- La model card declara *Tawaqquf* como salida válida: los consumidores deben manejar la cadena `[توقف — لا أدري: استشهاد غير محقق في المواضع]` como abstención explícita y no como error.

## Enlaces

- Hugging Face: https://huggingface.co/enver/mawadi-tawaqquf-citation-lock
- Modelo objetivo referenciado: `enver/rootformer-v17.12-muhaqqiq-musaddiq` (model card del autor; URL no disponible en la información proporcionada)
- `independent_citation_judge.py` (referenciado por el autor en `../v8a_mawadi_l4/`; URL no disponible)
- `ihalah_scholar/data/ihalah_turath.sqlite` (base de datos referenciada; URL no disponible)
- Resultados de búsqueda web sobre "enver": corresponden a personas homónimas (Enver Pasha, Enver Hoxha) y a una empresa de videojuegos (`enver.com`), sin relación con este proyecto.
