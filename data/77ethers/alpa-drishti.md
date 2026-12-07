# 77ethers/alpa-drishti

## Resumen

Alpa-Dṛṣṭi es un pipeline de OCR para sánscrito en escritura devanagari, publicado por el usuario 77ethers bajo licencia Apache-2.0. No es un modelo de lenguaje generativo, sino un sistema de visión por computador en tres etapas (detección de líneas, reconocimiento de texto y reordenación lingüística) diseñado específicamente para digitalizar texto sánscrito impreso. Su rasgo más distintivo es que está empaquetado para ejecutarse íntegramente en el navegador mediante WebAssembly y en dispositivos móviles, sin necesidad de servidor.

El modelo forma parte del ecosistema "Alpa" del mismo autor, junto con `77ethers/alpa` (voz) y `77ethers/alpa-sense`, y actúa como su componente de entrada visual. La versión publicada (`v1`) está orientada a sánscrito impreso, no manuscrito. Combina un detector DBNet++ basado en PP-OCRv6 con un reconocedor destilado de 3,02 millones de parámetros y un módulo de reordenación que aplica un modelo de lenguaje de caracteres de 5-gramas y un léxico sánscrito.

La relevancia actual radica en su enfoque de despliegue: pesos cuantizados a int8 (W8A32) que suman en torno a 7 MiB en total, con inferencia verificada en Node 22 sobre WebAssembly con latencias del orden de decenas a centenares de milisegundos por línea en CPU de dos núcleos. Esto lo sitúa como una alternativa ligera y sin dependencias de servidor para proyectos de digitalización de corpus sánscritos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres etapas: detector DBNet++ (LCNetV4 + RepLKFPN) + reconocedor LightSVTR con cabeza CTC + reordenador lingüístico (5-gramas + léxico) |
| Parametros totales | Reconocedor: 3.024.880 parámetros de inferencia; detector no disponible; total del pipeline no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de OCR, no de lenguaje); entrada por línea de imagen |
| Tipos de cuantizacion | W8A32 (pesos int8 simétricos por canal, activaciones fp32 dinámicas) |
| Idiomas soportados | Sánscrito (sa), escritura devanagari |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios propios (`.bin`) para WebAssembly/ONNX; también exportable a ONNX int8_w8a32 |

## Arquitectura y entrenamiento

El pipeline consta de tres etapas encadenadas. La primera es un detector de líneas impresas con dos variantes: una "balanced" basada en `PP-OCRv6_small_det` (LCNetV4 + RepLKFPN, DBNet++, 3,005 MiB en W8A32) y una "fast" basada en `PP-OCRv6_tiny_det` (0,602 MiB), pensada para móviles con RAM restringida. Ambas incorporan fusión de clústeres horizontales en la misma línea y relleno asimétrico que preserva la *śirorekhā* (la línea horizontal superior característica del devanagari).

La segunda etapa es el reconocedor `Alpa-Dṛṣṭi-S v1` (3,556 MiB, 3.024.880 parámetros de inferencia): un LCNetV4 a 64 px de altura en BGR, un cuello LightSVTR de dos capas y una cabeza CTC de 112 símbolos con vocabulario canónico NFC en sánscrito. Fue destilado de un profesor `PP-OCRv6_medium` de 15,54 millones de parámetros mediante CTC + NRTR + destilación KL por paso temporal. El conjunto de entrenamiento combina 18.561 líneas reales de sánscrito (escaneos de Purāṇa de `snskrt` y 30 ediciones de Archive.org anteriores a 1928), 151.850 líneas de IIIT-H `Mozhi` y páginas sintéticas generadas con HarfBuzz/RAQM, todo bajo licencias Apache-2.0, MIT, CC-BY-4.0 o dominio público.

La tercera etapa es un reordenador lingüístico y métrico activado cuando la confianza es inferior a 0,92: aplica búsqueda por haz de prefijos CTC (beam=6, top_k=6) puntuada con un modelo de lenguaje de caracteres sánscritos de 5-gramas (2,500 MiB, empaquetado en `uint64`), un léxico Ambuda de 70.480 palabras (0,672 MiB), restricciones ortácticas del devanagari y puntuación de cadencia silábica Chandas. La cuantización W8A32 evita el recorte estático de activaciones que perjudica a escaneos de baja resolución o papel irregular.

## Capacidades

- Detección y reconocimiento de líneas de texto sánscrito impreso en devanagari.
- Ejecución íntegra en navegador mediante WebAssembly (Node 22 V8 verificado), sin servidor.
- Ejecución en dispositivos móviles con heap WASM reducido (102,88 MiB con el detector tiny a 640 px).
- Dos modos de detector: balanced (mayor precisión) y fast (menor huella de memoria).
- Reordenación lingüística opcional con modelo de 5-gramas, léxico y restricciones ortácticas.
- Puntuación de cadencia métrica (Chandas) para verso sánscrito.
- Salida en vocabulario canónico NFC de 112 símbolos.
- No soporta tool calling, agentes, visión general, audio ni razonamiento multi-paso: su alcance es exclusivamente OCR de sánscrito impreso.

## Casos de uso

- Digitalización de corpus sánscritos impresos: el pipeline convierte escaneos de ediciones antiguas (incluidas pre-1928 de Archive.org) en texto Unicode NFC, aprovechando el detector con relleno que preserva la *śirorekhā*.
- Aplicación web sin servidor de consulta de textos: al ejecutarse en WebAssembly, permite ofrecer OCR de sánscrito en el navegador sin backend ni costes de infraestructura, como demuestra el espacio en alpa.blog/drishti.
- Digitalización móvil de textos devanagari: con el detector tiny y un heap de ~103 MiB, cabe en dispositivos con RAM limitada para capturar y reconocer líneas sobre la marcha.
- Procesamiento por lotes de bibliotecas digitales: la variante balanced con reordenación alcanza un 84,04 % de precisión por palabra en el conjunto Process-Venue Val (n=692), adecuada para pipelines de catalogación masiva.
- Análisis métrico de verso sánscrito: la etapa de reordenación puntúa la cadencia Chandas, útil para estudios de prosodia y edición crítica de ślokas.
- Investigación en OCR de escrituras de baja资源: sirve como referencia reproducible (Apache-2.0, pesos y checksums publicados) para experimentos de destilación y cuantización en lenguas clásicas.
- Integración como entrada visual en asistentes del ecosistema Alpa: actúa como componente de lectura para `77ethers/alpa` y `77ethers/alpa-sense`.

## Benchmarks y rendimiento

Resultados verificados por el autor en CPU Xeon de 2 vCPU a 2,30 GHz:

| Benchmark | Runtime | WordAcc | AlpaCER | CER mediana | Errores catastroficos | Akṣara ER | Velocidad media |
|---|---|---:|---:|---:|---:|---:|---:|
| Sarvam `san` (n=325) | PP-OCRv6_small_det + PP-OCRv5_rec | 34,63 % | 22,093 % | 19,178 % | 11,08 % | 34,100 % | 280,88 ms/img |
| Sarvam `san` (n=325) | ONNX int8_w8a32 | 69,65 % | 8,873 % | 3,636 % | 30 | no disponible | 405,18 ms/img |
| Sarvam `san` (n=325) | C99/WASM W8A32 Stage-3 | 70,36 % | 8,463 % | 3,571 % | 29 | 11,384 % | 767,01 ms/img |
| Sarvam `san` (n=285 únicos) | C99/WASM W8A32 Stage-3 | 77,68 % | 3,892 % | 2,866 % | 0 | 6,688 % | no disponible |
| Sarvam `san` (n=325/285) | C99/WASM W8A32 tiny_det Stage-3 | 67,04 % / 74,13 % | 10,264 % / 5,907 % | 4,054 % / 3,125 % | 46 / 17 | 13,219 % / 8,734 % | 751,26 ms/img |
| Process-Venue Val (n=692) | C99/WASM W8A32 Greedy/Stage-3 | 83,91 % / 84,043 % | 1,923 % / 1,950 % | 0,000 % | 6 (0,87 %) | 2,897 % / 3,093 % | 41,85 ms/crop |
| Alpa-173 E2E (n=173 ślokas) | C99/WASM W8A32 Greedy/S3 | 95,712 % / 95,175 % | 0,316 % / 0,339 % | 0,000 % | 0 / 173 | 0,190 % / 0,176 % | 538,17 ms/śloka |

Latencia en Node 22 V8 WebAssembly: con `wasm_mt` (2 hilos, small_det a 960 px, heap de 219,94 MiB) la mediana por línea PV es de 66,53 ms y la mediana E2E en Sarvam (16 muestras) de 244,36 ms (p95 461,23 ms). Con `wasm_st` (1 hilo) sube a 106,48 ms por línea y 406,79 ms E2E (p95 698,42 ms). Con tiny_det a 640 px y 2 hilos, 70,19 ms por línea y 237,47 ms E2E. La paridad numérica frente a PyTorch FP32 es de 8/8 coincidencias greedy y una diferencia máxima de logits de 2,098e-05.

## Requisitos de hardware

- VRAM de GPU: no aplica; el modelo está diseñado para CPU y WebAssembly, no para GPU.
- GPU recomendadas: no aplica.
- Cabe en GPU de consumo: no aplica; se ejecuta en CPU de navegador y móvil.
- Memoria: heap WASM de 219,94 MiB con detector balanced a 960 px; 102,88 MiB con detector tiny a 640 px.
- Tamaño de pesos: detector balanced 3,005 MiB, detector tiny 0,602 MiB, reconocedor 3,556 MiB, LM de 5-gramas 2,500 MiB, léxico 0,672 MiB.
- Opciones de despliegue: WebAssembly (Node 22 V8 verificado), ONNX Runtime con int8_w8a32; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: medianas de 41,85 a 106,48 ms por línea/crop según configuración; E2E de 237 a 407 ms por imagen en CPU de 2 vCPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Alpa-Dṛṣṭi (este) | OCR devanagari (3 etapas) | 3,02 M (reconocedor) | Sánscrito | Apache-2.0 | WASM, ONNX |
| PP-OCRv6_small/tiny | OCR generalista (detector base) | no disponible | Multilingüe | Apache-2.0 | ONNX, Paddle |
| PP-OCRv5_rec | OCR generalista (reconocedor base) | no disponible | Multilingüe | Apache-2.0 | ONNX, Paddle |
| Sarvam indic-ocr (referencia de benchmark) | OCR índico | no disponible | Lenguas índicas | no disponible | no disponible |

El autor compara directamente contra la combinación PP-OCRv6_small_det + PP-OCRv5_rec, sobre la que Alpa-Dṛṣṭi mejora la precisión por palabra en Sarvam `san` de 34,63 % a 70,36 % y reduce el CER mediano de 19,178 % a 3,571 %. No se dispone de datos de otros sistemas de OCR específicos de sánscrito en la información proporcionada.

## Limitaciones y advertencias

- Alcance restringido a sánscrito impreso en devanagari; no cubre manuscritos, otras escrituras índicas ni sánscrito en transliteración latina.
- El conjunto Sarvam-325 contiene 40 imágenes duplicadas multilínea con verdad parcial de una sola línea; los 29 errores catastróficos se concentran ahí, aunque en las 285 imágenes únicas el recuento es cero.
- El detector tiny reduce precisión de forma apreciable (WordAcc 67,04 % frente a 70,36 % en Sarvam-325), por lo que su uso debe limitarse a entornos con RAM muy restringida.
- La etapa de reordenación solo se activa con confianza inferior a 0,92; su efecto en textos muy degradados no está cuantificado de forma independiente.
- Riesgo de alucinación léxica: el reordenador puede forzar palabras del léxico Ambuda sobre lecturas ambiguas, sustituyendo un token correcto por uno válido pero erróneo.
- El modelo está entrenado sobre corpus históricos y sintéticos; puede presentar sesgo hacia tipografías y ediciones concretas (Purāṇa, Archive.org pre-1928, IIIT-H Mozhi).
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; los pesos son binarios propios y requieren el runtime WASM del proyecto.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de 0,0 GB en el momento de la consulta, lo que sugiere que los artefactos pueden no estar completamente subidos o que el proyecto es muy reciente.
- No debe confundirse con un modelo de lenguaje: no genera texto libre, no responde preguntas ni admite instrucciones.

## Enlaces

- Hugging Face: https://huggingface.co/77ethers/alpa-drishti
- Demo WebAssembly: https://alpa.blog/drishti/
- Modelo relacionado (voz): https://huggingface.co/77ethers/alpa
- Modelo relacionado (sense): https://huggingface.co/77ethers/alpa-sense
