# ikeno-ada/zeiban

## Resumen

`zeiban` (税番) es un modelo de clasificación de texto desarrollado por el usuario `ikeno-ada` (repositorio asociado gestionado por `ikenokazuki` en GitHub) que predice códigos arancelarios a partir de la descripción de un producto: nombre, material, categorías y descripción libre. El modelo se presenta como un clasificador compacto que funciona íntegramente en CPU, sin LLM generativo ni acceso a red en inferencia, pensado para resolver un problema concreto de comercio internacional: mapear descripciones de producto a códigos HS, HTS y TARIC.

El sistema se compone de un núcleo de clasificación de `65,9 MB` (`zeiban.bin`) derivado de `google/embeddinggemma-2`, más "tariff packs" por país que aportan los dígitos adicionales: 6 dígitos HS internacionales desde el núcleo, hasta 8 dígitos CN y 10 dígitos TARIC en la Unión Europea, y hasta 10 dígitos HTS en Estados Unidos. Los pesos ocupan aproximadamente `118 MB` de memoria residente en pico (`VmHWM`) y la latencia es de `0,12 s` de mediana y `0,45 s` p95 en CPU x86-64 con AVX2, y alrededor de `0,3 s` en ARM64 con NEON.

Su relevancia radica en que ofrece una alternativa determinista y offline a los pipelines que hoy dependen de LLM para clasificación aduanera, con latencias de centenas de milisegundos, requisitos de memoria de tres cifras en megabytes y actualización de tarifas sin reentrenamiento (basta con reconstruir el pack del país afectado). La versión actual es `v0.11.0`, con datos arancelarios fijados a `2026HTSRev24` (EE. UU.) y `XI-20261221` (UE).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lector de 24 capas mixtas 2/4 bits (`g24m`) construido sobre `google/embeddinggemma-2` (hidden 512, 4 cabezas; capas `0, 1, 2, 23` en 4 bits, las 20 restantes en 2 bits, layout `k128_v1`) |
| Parametros totales | No disponible. El repo ocupa `0,9 GB`; el núcleo empaquetado `zeiban.bin` ocupa `65,9 MB` (`65.895.496` bytes) |
| Parametros activos | No disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantización mixta 2/4 bits en el núcleo (`k128_v1`); runtime Rust `int8` para inferencia |
| Idiomas soportados | Inglés y japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | Núcleo binario propietario `zeiban.bin`; packs binarios (`us`, `eu`); `vision.bin` para el pack visual; distribuciones nativas Rust (`zeiban-linux-x86_64`), WebAssembly SIMD128 (`zeiban.wasm`) y paquetes `pip`/`npm` |

## Arquitectura y entrenamiento

El núcleo `g24m` reutiliza las 24 capas de texto de `google/embeddinggemma-2` como encoder multilingüe y las cuantiza de forma heterogénea: las capas `0, 1, 2` y `23` se mantienen en 4 bits y las 20 capas intermedias en 2 bits con layout `k128_v1`. Sobre ese lector se apoya un sistema de clasificación jerárquica que primero predice el código de 6 dígitos HS (compartido internacionalmente) y después aplica "tariff packs" específicos por país para resolver los 8 y 10 dígitos mediante árboles de decisión guiados.

Los packs de país incluyen nodos de 8 y 10 dígitos, priors estructurales (rama `Other` y última rama) y un mecanismo BM25 entre países (`doc_leaf`) que se desactiva en el entrenamiento de los nodos fino-granulares de la UE. El pack de la UE se entrenó con la parte de entrenamiento de resoluciones británicas con el núcleo congelado; el pack de EE. UU. no detalla su composición de entrenamiento en la información disponible. No se reporta el número de tokens de entrenamiento ni la composición completa del dataset, ni el uso de RLHF o DPO. La actualización de tarifas se realiza reconstruyendo solo el pack del país afectado sin reentrenar el núcleo.

El modelo dispone además de un modo opcional de preguntas guiadas bilingües (`"questionMode": "guided"`, por defecto) que recorre atributo → heading de 6 dígitos → hoja de 10 dígitos, con hasta 5 opciones por pregunta, etiquetas y indicaciones en inglés y japonés, y una opción explícita "none of these" (`noneOfThese`) para descartar candidatos. Alternativamente existe un modo `"prefix"` de partición en árbol. Como complemento opcional se ofrece una base SQLite FTS5 (`zeiban-ref.sqlite`, ~`22 MB`) con búsqueda BM25 offline sobre resoluciones CBP con licencia MIT anteriores a `2025-10-01` y `117` notas legales de la USITC.

## Capacidades

- Clasificación arancelaria a 6 dígitos HS de forma nativa desde el núcleo.
- Clasificación a 8 dígitos (CN en la UE) y 10 dígitos (TARIC en la UE, HTS en EE. UU.) mediante packs por país.
- Selección de país en la petición (`"tariff": "us"` o `"eu"`); admite lista `["us", "eu"]` para devolver ambos resultados en una sola llamada.
- Modo opcional con fotografía de producto (`vision.bin`, `36,2 MB`): se combina imagen y texto; disponible en el binario nativo y en `npm` (`zeiban-vision`), no en el runtime Python `zeiban.py`.
- Preguntas guiadas multibilingües (inglés/japonés) para afinar la clasificación cuando la confianza no es suficiente.
- Etiquetas y descripciones en japonés para los 6 dígitos procedentes del anexo oficial de la ley aduanera japonesa (e-Gov Law Search), sin traducción automática.
- Confianza calibrada (`sixDigitConfidence`, `confidenceScore`) y códigos alternativos (`alternates`) en la respuesta.
- Campo `htsRelease` en cada respuesta para trazabilidad de la revisión arancelaria.
- Ejecución local sin LLM y sin acceso a red durante la inferencia.
- Compatibilidad con tarifas actualizadas sin reentrenamiento del núcleo.
- Código y runtime disponibles en Rust nativo (x86-64 y ARM64) y en WebAssembly SIMD128.

## Casos de uso

- Preclasificación arancelaria en flujos de comercio electrónico: dado un producto con nombre, material y categoría, el modelo devuelve el heading HS de 6 dígitos y alternativos en menos de medio segundo en CPU, permitiendo filtrar catálogos grandes antes de una revisión humana.
- Asistencia en declaraciones aduaneras estadounidenses: el sistema devuelve el código HTS de 10 dígitos, la confianza calibrada y las preguntas guiadas; según la documentación, responder correctamente a las preguntas sube la precisión top-1 a 10 dígitos del `40,8%` al `76,0%` en tres turnos con aproximadamente `4,3` opciones por turno.
- Clasificación UE CN/TARIC: los packs europeos resuelven 8 y 10 dígitos interactivamente tras confirmar los 6; con las respuestas correctas se alcanza siempre el código de 10 dígitos con `1,2` preguntas de media y un máximo de `7`.
- Integración en ERP/gestorías aduaneras on-premise: el modelo corre en CPU con ~`118 MB` de memoria pico, lo que permite desplegarlo dentro de la infraestructura del cliente sin enviar descripciones de producto a terceros.
- Clasificación de producto con imagen en catálogos de marketplace: el pack visual eleva la precisión a 6 dígitos en productos de e-commerce con solo el nombre (`0,386` → `0,480` sobre 650 productos reservados); con descripción el efecto se difumina (`0,511` → `0,526`).
- Consulta de referencia offline: el complemento SQLite FTS5 permite buscar resoluciones CBP y notas legales de la USITC por BM25 en local, útil para justificar decisiones de clasificación sin conexión.
- Soporte a operadores japoneses exportadores: la entrada en japonés y las etiquetas de 6 dígitos en la redacción oficial del anexo de la ley aduanera japonesa reducen la fricción para equipos que trabajan en ese idioma.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor y miden precisión de clasificación, no benchmarks generales de LM.

| Conjunto / metrica | Resultado |
|---|---|
| Precision top-1 6 digitos (resoluciones UK held-out, pack EU) | `70,0%` |
| Precision top-1 8 digitos UE sin preguntas | `48,8%` (top-5 `74,6%`) |
| Precision top-1 10 digitos UE sin preguntas | `47,1%` (top-5 `72,3%`) |
| Precision top-1 10 digitos UE version `v0.8.0` | `46,6%` / `41,4%` (8 y 10 respectivamente) |
| Precision top-1 10 digitos US con preguntas guiadas (ingles, <=3 turnos) | `76,0%` (frente a `40,8%` sin preguntas) |
| Preguntas necesarias UE tras 6 digitos con respuesta correcta | `1,2` de media, maximo `7` |
| Cobertura de `sixDigitConfidence >= 0.9` | `146` de `720` items; acierta `95,2%` |
| Cobertura de `confidenceScore >= 0.9` a 10 digitos | `20` de `622` items; acierta `80,0%` |
| Precision 6 digitos con foto en e-commerce (solo nombre) | `0,386` → `0,480` |
| Precision 6 digitos con foto y descripcion | `0,511` → `0,526` (dentro del ruido) |
| Latencia mediana / p95 (x86-64 AVX2) | `0,12 s` / `0,45 s` |
| Latencia ARM64 NEON | ~`0,3 s` |

No se han publicado resultados de benchmarks generales de LM (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: ~`118 MB` de memoria residente máxima (`VmHWM`) con núcleo y packs; el repo completo ocupa `0,9 GB`.
- CPU: x86-64 con AVX2 (latencia mediana `0,12 s`, p95 `0,45 s`) o ARM64 con NEON (~`0,3 s`); no requiere GPU.
- GPU recomendadas: no aplica; el modelo está diseñado para ejecutarse en CPU.
- Compatibilidad con GPU de consumo: no aplica. El runtime distribuido es Rust `int8` nativo y WebAssembly SIMD128, no un pipeline de `transformers` sobre CUDA.
- Opciones de despliegue: `pip install zeiban` con extras `zeiban[us]`, `zeiban[eu]`, `zeiban[vision]`; `npm install zeiban` con `zeiban-tariff-us`, `zeiban-tariff-eu`, `zeiban-vision`; binario nativo `zeiban-linux-x86_64`; WebAssembly `zeiban.wasm` (SIMD128). El runtime Python `zeiban.py` no lee fotografías.
- Throughput: no disponible de forma agregada; la latencia por ítem arriba indicada permite estimar del orden de varios ítems por segundo por núcleo.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de clasificación arancelaria en la información proporcionada. La comparación se ofrece frente a los enfoques alternativos habituales para esta tarea.

| Modelo / enfoque | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zeiban` (este modelo) | Núcleo `65,9 MB` (cuantizado 2/4 bits); repo `0,9 GB` | No disponible | 6 dígitos `70,0%`; 10 dígitos US `76,0%` con preguntas | Apache 2.0 | Hugging Face + GitHub + pip/npm |
| LLM generalista prompteado para clasificación HS | Miles de millones (típico) | Decenas de miles de tokens | No disponible en la fuente | Variable según el modelo | Amplia |
| Clasificador supervisado clásico (TF-IDF + lineal) | Orden de MB | No aplica (no generativo) | No disponible en la fuente | Según dataset | Amplia, a medida |
| Motor de tarifas oficial (consulta de base de datos) | No aplica | No aplica | Exacto si la consulta es correcta; no clasifica | Según organismo | Oficial por país |

## Limitaciones y advertencias

- El código top-1 de 10 dígitos no tiene precisión suficiente para presentar una declaración aduanera tal cual, incluso en Estados Unidos; el autor recomienda usar el código de 6 dígitos, la confianza calibrada, los alternativos y las preguntas guiadas.
- En la UE los 8 y 10 dígitos están pensados para resolverse mediante preguntas: sin preguntas la precisión top-1 es `48,8%` a 8 dígitos y `47,1%` a 10 dígitos sobre resoluciones UK reservadas.
- La confianza debe interpretarse principalmente a 6 dígitos; a 10 dígitos la casuística con `confidenceScore >= 0.9` cubre solo `20` de `622` ítems.
- El pack de la UE no incluye tipos arancelarios ni unidades.
- Los tipos de arancel disponibles en el pack de EE. UU. corresponden a las columnas básicas del HTS y no incluyen derechos adicionales.
- El modelo no ofrece asesoramiento legal ni constituye una resolución aduanera.
- El pack visual solo está disponible en el binario nativo y en `npm`; el runtime Python `zeiban.py` no procesa imágenes.
- Las líneas de 8 y 10 dígitos permanecen en inglés; solo los 6 dígitos tienen etiquetas en japonés.
- Contexto máximo no documentado en la información disponible; la entrada está orientada a descripciones de producto más que a textos extensos.
- Sesgos concretos no documentados en la información disponible.
