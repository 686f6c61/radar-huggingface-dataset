# ikeno-ada/zeiban

## Resumen

zeiban (税番) es un modelo compacto de clasificación de texto desarrollado por el usuario independiente ikeno-ada, especializado en predecir el código arancelario HTS (Harmonized Tariff Schedule) de 10 dígitos de Estados Unidos a partir de la descripción textual de un producto (nombre, material, categorías y descripción). El modelo parte de `google/embeddinggemma-2` y lo adapta mediante un lector de 24 capas con cuantización mixta (2 y 4 bits), pensado para ejecutarse exclusivamente en CPU, sin LLM generativo y sin acceso a red en tiempo de inferencia.

La propuesta técnica es un clasificador jerárquico guiado: en lugar de emitir directamente un código de 10 dígitos, el sistema plantea preguntas bilingües (inglés y japonés) en hasta tres turnos para acotar la partida de 6 dígitos y la hoja de 10 dígitos. El paquete completo ocupa 80,2 MB y consume unos 118 MB de memoria residente máxima, con una latencia mediana de 0,11 s por ítem en CPU x86-64 con AVX2 y de unos 0,3 s en ARM64 con NEON.

Es relevante ahora porque demuestra que un modelo de menos de 30 millones de parámetros, derivado de un encoder de embeddings y no de un LLM, puede resolver una tarea de clasificación normativa compleja con despliegue local trivial (`pip install zeiban` o `npm install zeiban`), sin PyTorch en producción y con actualización de la tarifa sin reentrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder derivado de `google/embeddinggemma-2` (24 capas, hidden 512, 4 cabezas) con lector de cuantización mixta 2/4 bits (`g24m`) |
| Parámetros totales | 29.361.920 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta 2/4 bits en layout `k128_v1` (capas 0, 1, 2 y 23 a 4 bits; 20 capas restantes a 2 bits); runtime `int8` en Rust y FP32 en PyTorch |
| Idiomas soportados | Inglés y japonés |
| Licencia | Apache 2.0 |
| Formato de pesos | `zeiban.bin` (bundle binario de 80.247.212 bytes), `zeiban.json`, implementación de referencia en PyTorch/NumPy (`zeiban.py`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo reutiliza las 24 capas de texto de `google/embeddinggemma-2` (dimensión oculta 512, 4 cabezas de atención) como lector de representaciones, sobre las que se construye un clasificador jerárquico de códigos HTS. La innovación principal es la compresión agresiva: las capas 0, 1, 2 y 23 se mantienen a 4 bits y las 20 restantes a 2 bits en un layout `k128_v1`, lo que da un bundle de 80,2 MB. El runtime nativo está escrito en Rust con kernels SIMD (`int8`, AVX2 en x86-64, NEON en ARM64) y existe una build WebAssembly con SIMD128.

El entrenamiento y la evaluación se documentan en el repositorio de GitHub del autor, que incluye un write-up completo con datos, entrenamiento, evaluación y resultados negativos. El sistema incorpora un árbol de decisión sobre la jerarquía arancelaria (partida de 6 dígitos, hoja de 10 dígitos), calibración de confianza, búsqueda BM25 sobre un companion SQLite FTS5 con 38.828 resoluciones CBP con licencia MIT (anteriores a 2025-10-01) y 117 notas legales USITC, y un actualizador sin reentrenamiento (`hts/rev_update.py`) que sigue nuevas revisiones de la tarifa. La versión actual está anclada a la revisión `2026HTSRev22` y cada respuesta incluye el campo `htsRelease`. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Clasificación de productos en códigos HTS de 10 dígitos a partir de nombre, material, categorías y descripción.
- Predicción de la partida de 6 dígitos con confianza calibrada (`sixDigitConfidence`), que es el nivel recomendado para uso operativo.
- Preguntas guiadas bilingües (inglés y japonés) en hasta 3 turnos: pregunta de atributo, partida de 6 dígitos y hoja de 10 dígitos, con un máximo de 5 opciones por turno.
- Modo de preguntas por prefijo (`questionMode: "prefix"`) como alternativa al modo guiado.
- Devolución de alternativas (`alternates`), puntuaciones (`scores`, `codes`), tipo de derecho arancelario (`dutyRate`) y unidades de cantidad (`units`).
- Enriquecimiento opcional con notas legales USITC y precedentes CBP mediante búsqueda BM25 offline (`zeiban-ref.sqlite`).
- Entrada multilingüe inglés y japonés con un único lector multilingüe.
- Ejecución local en CPU sin LLM y sin red en inferencia; paquetes pip y npm listos tras la instalación.
- Actualización de la tarifa sin reentrenamiento mediante el script `hts/rev_update.py`.

## Casos de uso

- Clasificación previa de mercancías en comercio internacional: el modelo genera una partida de 6 dígitos con confianza calibrada a partir de la descripción del producto, útil como primera pasada antes de la revisión por un especialista aduanero.
- Asistencia a despachantes y agentes de aduanas: las preguntas guiadas resuelven ambigüedades en hasta 3 turnos con 5 opciones por turno, lo que reduce el tiempo de codificación manual de productos textiles, por ejemplo.
- Enriquecimiento de catálogos de e-commerce: integración vía `pip install zeiban` para asignar códigos HTS a fichas de producto de forma masiva en CPU, con latencia mediana de 0,11 s por ítem en x86-64.
- Herramientas de escritorio o web offline: la build WebAssembly con SIMD128 permite clasificar productos en el navegador sin enviar datos a servidores externos, relevante para información comercial sensible.
- Auditoría y trazabilidad documental: el companion SQLite FTS5 recupera precedentes CBP y notas legales USITC offline (p50 de 20,1 ms) para respaldar una clasificación con referencias.
- Sistemas de gestión aduanera en producción con requisitos de memoria estrictos: el consumo pico de unos 118 MB de RAM permite desplegarlo en contenedores pequeños o dispositivos ARM64 con NEON.
- Investigación sobre clasificación jerárquica de normativa: el write-up del autor documenta datos, entrenamiento, evaluación y resultados negativos, útil como referencia metodológica.

## Benchmarks y rendimiento

Los datos publicados en la model card son métricas de evaluación propia del autor, no benchmarks estándar de la comunidad:

| Métrica | Resultado |
|---|---|
| Precisión top-1 a 10 dígitos (inglés principal, sin preguntas) | 40,8% |
| Precisión top-1 a 10 dígitos (inglés principal, con preguntas guiadas, hasta 3 turnos, ~4,3 opciones/turno) | 76,0% |
| `sixDigitConfidence >= 0,9` | 146 de 720 ítems de test, correcto el 95,2% de las veces |
| `confidenceScore >= 0,9` a 10 dígitos | 20 de 622 ítems, correcto el 80,0% de las veces |
| Latencia mediana por ítem (x86-64 con AVX2) | 0,11 s (p95 de 0,40 s) |
| Latencia por ítem (ARM64 con NEON) | ~0,3 s |
| Consistencia Rust FP32 frente a Python | 16/16 dentro de 5,9e-05 |
| Búsqueda BM25 de referencia | p50 de 20,1 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para CPU exclusivamente.
- Memoria RAM: pico residente de unos 118 MB (`VmHWM`) con el bundle de 80,2 MB.
- GPU: no requiere GPU; no se documenta soporte CUDA en la información disponible.
- CPU: x86-64 con AVX2 (runtime Rust `int8`) o ARM64 con NEON; la build WebAssembly requiere SIMD128.
- Cabe en cualquier equipo de consumo, incluidos portátiles modestos y dispositivos ARM64.
- Despliegue: binario nativo Rust (`zeiban-linux-x86_64`), WebAssembly (`zeiban.wasm`), paquete `pip install zeiban` (sin PyTorch) y paquete `npm install zeiban`; implementación de referencia en PyTorch/NumPy incluida en el repositorio.
- Latencia: mediana de 0,11 s y p95 de 0,40 s por ítem en x86-64; ~0,3 s en ARM64.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de clasificación arancelaria HTS en la documentación proporcionada. Como referencia de la familia base:

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeiban (ikeno-ada) | 29,4 M | no disponible | Clasificación HTS 10 dígitos | Apache 2.0 | Hugging Face, pip, npm |
| google/embeddinggemma-2 | no disponible en la información | no disponible | Embeddings multilingües | no disponible en la información | Hugging Face |
| Alternativas de clasificación HTS | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El código top-1 de 10 dígitos no es suficientemente preciso para presentar una declaración aduanera tal cual (40,8% sin preguntas); debe usarse la partida de 6 dígitos, la confianza calibrada, las alternativas y las preguntas guiadas.
- La confianza debe leerse principalmente a 6 dígitos; a 10 dígitos, `confidenceScore >= 0,9` solo se emite en 20 de 622 ítems.
- No constituye asesoramiento legal ni una resolución aduanera vinculante.
- Los tipos arancelarios corresponden a las columnas básicas de la tarifa y no incluyen derechos adicionales.
- Idiomas limitados a inglés y japonés; no se documenta soporte de castellano.
- La tarifa está anclada a la revisión `2026HTSRev22`; es necesario ejecutar el actualizador para revisiones posteriores.
- Las resoluciones CBP del companion de referencia son anteriores a 2025-10-01.
- La implementación en Rust con `int8` por defecto puede diferir hasta ~0,2-0,3 puntos de score respecto al redondeo dinámico `int8` de 24 capas.
- No se documentan sesgos específicos ni tasas de alucinación en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no sustituye la validación por un experto en clasificación arancelaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikeno-ada/zeiban
- Repositorio GitHub: https://github.com/ikenokazuki/zeiban
- README en inglés: https://github.com/ikenokazuki/zeiban/blob/main/README.en.md
- README completo en japonés (write-up): https://github.com/ikenokazuki/zeiban/blob/main/README.md
- Changelog: https://github.com/ikenokazuki/zeiban/blob/main/CHANGELOG.en.md
- Modelo base: https://huggingface.co/google/embeddinggemma-2
