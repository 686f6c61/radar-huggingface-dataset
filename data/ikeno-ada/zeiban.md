# ikeno-ada/zeiban

## Resumen

zeiban (税番) es un modelo pequeno de clasificacion de texto que predice el codigo arancelario HTS (Harmonized Tariff Schedule) de 10 digitos de Estados Unidos a partir de la descripcion textual de un producto (nombre, material, categorias, descripcion). Lo desarrolla el autor ikeno-ada y se distribuye bajo licencia Apache 2.0 en Hugging Face.

El modelo parte de `google/embeddinggemma-2` como base y aplica un lector de 24 capas con cuantizacion mixta 2/4 bits (`g24m`), lo que permite ejecutarlo unicamente en CPU, sin LLM y sin acceso a red en tiempo de inferencia. El bundle ocupa 81,2 MB y el pico de memoria residente es de aproximadamente 119 MB, con una latencia mediana de 0,11 s por elemento en CPU x86-64 con AVX2.

Su relevancia practica reside en que ofrece clasificacion arancelaria local y de bajo coste, con preguntas guiadas bilingues (ingles y japones) para desambiguar partidas, y un modo opcional de busqueda BM25 sobre resoluciones CBP y notas legales USITC. La version actual es la v0.7.0, con la revision arancelaria fijada en `2026HTSRev24`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 24 capas (base `google/embeddinggemma-2`), lector con cuantizacion mixta 2/4 bits (`g24m`); hidden 512, 4 cabezas; capas 0, 1, 2 y 23 en 4 bits, 20 capas restantes en 2 bits (`k128_v1`) |
| Parametros totales | No disponible (el recuento de parametros de la ficha de HF no esta verificado; no se debe inferir el tamano a partir de el) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Lector mixto 2/4 bits; runtime Rust `int8` (AVX2/NEON) y WebAssembly SIMD128; referencia en PyTorch FP32 |
| Idiomas soportados | Ingles y japones (lector multilingue unico); nombres japoneses hasta 6 digitos |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle propio de 81,2 MB (`81.177.432` bytes) para el runtime Rust/WASM; implementacion de referencia PyTorch/NumPy en el repo; paquetes `pip` y `npm` |

## Arquitectura y entrenamiento

zeiban no es un modelo generativo: es un lector de clasificacion que reutiliza las 24 capas de texto de `google/embeddinggemma-2` (hidden 512, 4 cabezas de atencion) y las cuantiza de forma mixta. Las capas 0, 1, 2 y 23 se mantienen en 4 bits y las otras 20 en 2 bits con disposicion `k128_v1`. Sobre esa representacion se aplican arbol de decision, BMX y calibracion de confianza implementados en NumPy, con un runtime nativo en Rust para x86-64 y un build WebAssembly SIMD128.

El entrenamiento y la evaluacion se documentan en el repositorio de GitHub (README en japones y en ingles), incluyendo datos, resultados negativos y el actualizador sin reentrenamiento `hts/rev_update.py`, que permite seguir revisiones nuevas del tarifario. La clasificacion se apoya en un arbol de prefijos de 2/4/6/8/10 digitos y en un modo de preguntas guiadas (`questionMode: "guided"`) que en hasta 3 turnos pregunta atributos, propone opciones de partida de 6 digitos (`diffLabel`) y finalmente hojas de 10 digitos, con un maximo de 5 opciones por turno. Existe tambien un modo `prefix`. El companion opcional `zeiban-ref.sqlite` (22,01 MB) contiene 38.828 resoluciones CBP con licencia MIT (anteriores al 2025-10-01) y 117 notas legales USITC para busqueda BM25 offline.

## Capacidades

- Clasificacion de texto de producto a codigo HTS de 10 digitos y partida de 6 digitos.
- Preguntas guiadas bilingues (ingles/japones) para desambiguar productos, con hasta 3 turnos y 5 opciones por turno.
- Modo de preguntas por prefijo (`questionMode: "prefix"`) con confirmacion.
- Confianza calibrada a 6 y 10 digitos (`sixDigitConfidence`, `confidenceScore`).
- Salida con tipo arancelario (`dutyRate`), unidades de cantidad (`units`), alternativas (`alternates`) y revision arancelaria (`htsRelease`).
- Soporte de nombres japoneses hasta 6 digitos con la redaccion oficial del anexo de la Ley Arancelaria de Japon (e-Gov Law Search, sin traduccion automatica).
- Enriquecimiento opcional con notas legales USITC y resoluciones CBP mediante BM25 offline.
- Ejecucion local en CPU, sin LLM y sin red en inferencia; paquetes `pip install zeiban` y `npm install zeiban`.
- No dispone de tool calling, agentes, vision, audio ni modo de razonamiento generativo.

## Casos de uso

- Clasificacion arancelaria en preprocesos de importacion: para cada producto descrito se obtiene una partida de 6 digitos con confianza calibrada, que el operador revisa antes de presentar la declaracion; el modelo cabe en 119 MB de RAM y funciona en CPU sin red.
- Asistencia en despachos de aduanas: el modo de preguntas guiadas permite al sistema solicitar hasta 3 aclaraciones al usuario (material, atributos, partida) y elevar la precision de 10 digitos del 40,8 % al 76,0 % con unas 4,3 opciones por turno.
- Catalogo de comercio electronico: clasificacion masiva de fichas de producto en lotes, con latencia mediana de 0,11 s por elemento en x86-64 AVX2, adecuada para pipelines de miles de referencias.
- Busqueda de precedentes y notas legales: el companion SQLite FTS5 permite recuperar resoluciones CBP y notas USITC por BM25 (p50 de 20,1 ms) para justificar la clasificacion ante un auditor.
- Integracion en herramientas de escritorio o navegador: el build WebAssembly con SIMD128 y el paquete npm permiten clasificar en cliente sin servidor ni conexion.
- Flujos bilingues para operadores japoneses: entrada en japones con etiquetas oficiales de hasta 6 digitos y salida en ingles para las lineas de 8 y 10 digitos.
- Actualizacion de tarifario sin reentrenamiento: el script `hts/rev_update.py` permite seguir revisiones nuevas del HTS manteniendo el mismo modelo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision top-1 a 10 digitos (ingles, principal) | 40,8 % |
| Precision a 10 digitos con preguntas guiadas (<=3 turnos) | 76,0 % |
| Opciones por turno en modo guiado | ~4,3 |
| Confianza a 6 digitos `>= 0,9` | 146 de 720 elementos de test, acierto 95,2 % |
| Confianza a 10 digitos `>= 0,9` | 20 de 622 elementos, acierto 80,0 % |
| Latencia mediana / p95 (x86-64 AVX2) | 0,11 s / 0,42 s por elemento |
| Latencia en ARM64 NEON | ~0,3 s por elemento |
| Memoria pico residente (`VmHWM`) | ~119 MB |
| Tamano del bundle | 81,2 MB (`81.177.432` bytes) |
| Companion SQLite FTS5 | 22,01 MB, p50 20,1 ms, 38.828 resoluciones CBP y 117 notas USITC |
| Paridad Rust FP32 vs Python | 16/16 dentro de 5,9e-05 |
| Diferencia Rust int8 AVX2 vs Python | hasta ~0,2-0,3 en puntuaciones por redondeo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son las metricas propias del autor sobre su conjunto de evaluacion.

## Requisitos de hardware

- Inferencia solo en CPU; no requiere GPU.
- Memoria: ~119 MB de pico residente (`VmHWM`) con el runtime Rust; el companion SQLite anade 22,01 MB en disco y 0 KB de RAM anonima.
- CPU recomendadas: x86-64 con AVX2 (latencia mediana 0,11 s) y ARM64 con NEON (~0,3 s).
- Cabe en cualquier maquina de consumo, incluidos portatiles y dispositivos ARM; no hay requisito de VRAM.
- Despliegue: binario Rust `zeiban-linux-x86_64`, WebAssembly `zeiban.wasm` con SIMD128, paquetes `pip install zeiban` y `npm install zeiban`, o la implementacion de referencia PyTorch/NumPy (`zeiban.py`, FP32).
- La version v0.2.1 media 61,0 MB y 6-36 ms; la v0.7.0 actual es mas grande y lenta a cambio de mayor cobertura.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables publicados de clasificacion arancelaria HTS con estas caracteristicas; la comparativa con alternativas concretas queda como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeiban v0.7.0 | No disponible | No disponible | 40,8 % top-1 a 10 digitos; 76,0 % con preguntas guiadas | Apache 2.0 | Hugging Face, pip, npm, GitHub |
| Alternativas HTS | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El codigo top-1 de 10 digitos no es suficientemente preciso para presentar una declaracion de aduanas tal cual; debe usarse la partida de 6 digitos, la confianza calibrada, las alternativas y las preguntas guiadas.
- La confianza debe leerse principalmente a 6 digitos: `sixDigitConfidence >= 0,9` se concede a 146 de 720 elementos y acierta el 95,2 %; a 10 digitos, `confidenceScore >= 0,9` se concede a 20 de 622 y acierta el 80,0 %.
- No es asesoramiento legal ni una resolucion aduanera; los tipos arancelarios son las columnas basicas del tarifario y no incluyen derechos adicionales.
- Solo admite entrada en ingles y japones; las lineas de 8 y 10 digitos permanecen en ingles.
- La revision arancelaria esta fijada en `2026HTSRev24`; es necesario ejecutar el actualizador para revisiones posteriores.
- El runtime Rust `int8` AVX2 puede diferir hasta ~0,2-0,3 en puntuaciones respecto a la referencia Python FP32 por redondeos; para maxima fidelidad usar `ZEIBAN_FP32=1`.
- El companion de resoluciones CBP solo cubre resoluciones anteriores al 2025-10-01 y 117 notas legales USITC.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no sustituye la validacion de un especialista en aduanas.

## Enlaces

- Hugging Face: https://huggingface.co/ikeno-ada/zeiban
- Repositorio GitHub: https://github.com/ikenokazuki/zeiban
- README en ingles: https://github.com/ikenokazuki/zeiban/blob/main/README.en.md
- README en japones (documento completo): https://github.com/ikenokazuki/zeiban/blob/main/README.md
- Changelog: https://github.com/ikenokazuki/zeiban/blob/main/CHANGELOG.en.md
- Modelo base: https://huggingface.co/google/embeddinggemma-2
