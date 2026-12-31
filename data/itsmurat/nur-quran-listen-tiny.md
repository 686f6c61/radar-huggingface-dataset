# Itsmurat/Nur-Quran-listen-tiny

## Resumen

Nur-Quran-Listen-Tiny es un modelo de reconocimiento automático del habla (ASR) especializado en recitación del Corán, desarrollado por Itsmurat para la aplicación Nur Quran (app.nurquran.org). Se trata de un Conformer causal en formato ONNX cuantizado a INT8 de tan solo 19,93 MB, diseñado para funcionar en tiempo real totalmente en el dispositivo (navegador mediante ONNX Runtime Web/WebAssembly o aplicaciones móviles), lo que garantiza que el audio del usuario nunca sale del dispositivo.

El modelo resuelve un problema concreto: el seguimiento de la recitación de aprendices reales (no solo recitadores profesionales) con detección de errores fonéticos y pistas de práctica de Tajweed. La versión 2 se entrenó con una mezcla centrada en aprendices reales grabados con teléfono, lo que mejora drásticamente el rendimiento frente a la versión 1 en hablantes no vistos (del 41,4 % al 85,2 % de letras correctas reconocidas correctamente en aprendices con teléfono reales).

Su relevancia actual radica en que combina un tamaño extremadamente reducido (19,93 MB INT8) con inferencia en streaming continua (fragmentos de 320 ms, RTF = 0,024 en CPU), lo que permite desplegarlo en navegadores y móviles sin servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer causal (streaming) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (inferencia en streaming por fragmentos de 320 ms) |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | arabe (ar) |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8) |

## Arquitectura y entrenamiento

El modelo es un Conformer causal diseñado para ASR en streaming, empaquetado como ONNX INT8 de 19,93 MB. La inferencia se realiza por fragmentos de 320 ms con un RTF de 0,024 en CPU (aproximadamente 7,6 ms por fragmento), lo que permite procesamiento en tiempo real en navegador mediante ONNX Runtime Web 1.31.1 (WASM de un solo hilo, con cargador de pesos externos `splitModel`).

La versión 2 parte de la versión 1 (`best_full_fit18.pt`) y se entrenó durante 130 minutos en una GPU L4 con una mezcla equilibrada orientada al aprendiz: un 50 % de aprendices reales con teléfono procedentes de `tarteel-ai/tlog`, `RetaSy` y `sobolev210/quran-recitation-errors`; un 12 % de cadenas de palabras coránicas aisladas en orden aleatorio de `haidermasood99/quran_asr_final_wbw` para romper la autocorrección por secuencia de aleyas; y un 38 % de recitadores EveryAyah con un 22 % de cadenas multi-aleya y pausas. El objetivo era corregir los fallos de la versión 1, entrenada solo con recitadores profesionales de estudio, que se desviaba en recitaciones multi-aleya y fallaba con aprendices reales.

## Capacidades

- Reconocimiento automático del habla (ASR) en árabe coránico, orientado a recitación del Corán.
- Seguimiento en tiempo real de recitación con streaming causal (fragmentos de 320 ms, sin reinicio de estado entre aleyas).
- Detección de errores fonéticos y pistas de práctica de Tajweed (letras y vocales incorrectas, errores de Tajweed).
- Inferencia 100 % en el dispositivo mediante ONNX Runtime Web/WebAssembly y aplicaciones móviles, sin envío de audio a servidor.
- Soporte de recitaciones multi-aleya continuas (3 aleyas seguidas sin reinicio de estado).
- Multilingüe: no; solo árabe.
- Tool calling / function calling: no disponible.
- Capacidades de visión o audio adicionales: no disponibles.

## Casos de uso

- Seguimiento de recitación en tiempo real en navegador: el modelo procesa fragmentos de 320 ms en WASM con RTF de 0,024, permitiendo resaltar en pantalla las letras correctas e incorrectas mientras el aprendiz recita.
- Detección de errores de Tajweed en aplicaciones educativas: el modelo identifica letras y vocales mal pronunciadas con un 81,5 % de acierto en letras incorrectas cercanas en aprendices no vistos, ofreciendo pistas de corrección.
- Práctica de recitación multi-aleya en apps móviles: gracias al estado streaming persistente, el modelo mantiene coherencia a lo largo de 3 aleyas seguidas con un 2,92 % de errores, sin reiniciar el estado entre aleyas.
- Aplicaciones off-line de aprendizaje del Corán: al pesar 19,93 MB INT8 y ejecutarse en el dispositivo, se puede integrar en apps móviles o de escritorio sin conexión a Internet y sin problemas de privacidad.
- Evaluación automática de recitadores en procesos formativos: el modelo puede comparar la recitación del alumno con la transcripción esperada y generar un informe de errores fonéticos y de Tajweed.
- Integración en plataformas educativas basadas en web: la arquitectura ONNX y el soporte de ONNX Runtime Web permiten incrustar el modelo en páginas web con WebAssembly, sin dependencias de servidor ni GPU.
- Prototipado de asistentes de estudio de recitación con privacidad estricta: al no registrar ni enviar audio, resulta adecuado en entornos donde la privacidad del aprendiz es un requisito legal o ético.

## Benchmarks y rendimiento

| Benchmark | Nur-Quran-Listen-Tiny (v2) | Nur-Quran-Listen-Tiny (v1) | HisnLabs / tajweed-v2 |
|---|---|---|---|
| Letras correctas bien oidas en aprendices reales con telefono (no vistos) | 85,2 % | 41,4 % | 81,3 % |
| Sonidos incorrectos frente a transcripcion humana (`qdat_bench`) | 11,35 % | 14,97 % | 9,0 % |
| Vocal incorrecta puntua peor que una toma correcta (`Al-Ikhlas`) | 83,6 % | 84,0 % | 86,5 % |
| Error solo de Tajweed puntua peor que una toma correcta (`Al-Ikhlas`) | 84,1 % | 82,6 % | 87,5 % |
| Sonidos incorrectos en tres aleyas seguidas | 2,92 % | 18,88 % | 3,78 % |
| Tamano (INT8) y streaming en vivo | 19,93 MB · en vivo (320 ms) | 19,93 MB · en vivo (320 ms) | 23,17 MB · solo por lotes |

| Benchmark WASM en app real (`onnxruntime-web 1.31.1`) | v2 + `quran-asr-tiny` (39 MB) | v2 solo (20 MB) | v1 + `quran-asr-tiny` (39 MB) | `tajweed-v2` + `quran-asr-tiny` (42 MB) |
|---|---|---|---|---|
| Telefonos RetaSy no vistos: palabras correctas | 94,1 % (208/221) | 83,3 % (184/221) | 92,8 % (205/221) | 95,5 % (211/221) |
| Telefonos RetaSy no vistos: letras incorrectas cercanas detectadas | 81,5 % (141/173) | 93,1 % | 22,0 % (38/173) | 65,3 % (113/173) |
| Telefonos RetaSy no vistos: letra exacta resaltada | 74,6 % (129/173) | 74,6 % | 12,1 % (21/173) | 59,0 % (102/173) |
| Telefonos RetaSy no vistos: letras incorrectas lejanas detectadas | 82,3 % (177/215) | 93,5 % | 47,9 % (103/215) | 75,3 % (162/215) |
| Telefonos RetaSy no vistos: vocales incorrectas detectadas | 81,0 % (145/179) | 89,9 % | 22,3 % (40/179) | 73,7 % (132/179) |

Otros datos de entrenamiento y evaluación: la PER de validación en aprendices no vistos bajó del 51,22 % al 13,56 % tras 130 minutos de entrenamiento en GPU L4. El modelo v2 produce un 42 % menos de pistas falsas que `tajweed-v2` (23 frente a 40 en 221 palabras) y una inferencia WASM entre un 20 % y un 38 % más rápida. La información proporcionada no incluye resultados de MMLU, HumanEval ni GSM8K, ya que se trata de un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo ONNX INT8 de 19,93 MB, la inferencia se ejecuta en CPU; no se especifica VRAM necesaria. El modelo completo con `quran-asr-tiny` ocupa 38,8 MB.
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU y WebAssembly. El entrenamiento se realizó en GPU NVIDIA L4.
- Cabe en GPU de consumo: sí, con un consumo de memoria mínimo (decenas de MB), aunque el uso previsto es en CPU/navegador.
- Opciones de despliegue: ONNX Runtime Web 1.31.1 (WASM de un solo hilo con cargador de pesos externos `splitModel`), aplicaciones móviles con ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR ONNX).
- Latencia y throughput: 7,6 ms por fragmento de 320 ms en CPU, RTF = 0,024. Inferencia WASM entre un 20 % y un 38 % más rápida que la versión 1 y que `tajweed-v2`.

## Comparativa con modelos similares

| Modelo | Tamano (INT8) | Streaming | Letras correctas en aprendices no vistos | Sonidos incorrectos `qdat_bench` | Error en 3 aleyas seguidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Nur-Quran-Listen-Tiny (v2) | 19,93 MB | En vivo (320 ms) | 85,2 % | 11,35 % | 2,92 % | MIT | Hugging Face (Itsmurat/Nur-Quran-listen-tiny) |
| Nur-Quran-Listen-Tiny (v1) | 19,93 MB | En vivo (320 ms) | 41,4 % | 14,97 % | 18,88 % | MIT | Hugging Face |
| HisnLabs / tajweed-v2 | 23,17 MB | Solo por lotes | 81,3 % | 9,0 % | 3,78 % | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en árabe coránico; no es un ASR generalista y no se ha evaluado para otros idiomas o dominios.
- El rendimiento en `qdat_bench` (11,35 % de sonidos incorrectos) es ligeramente inferior al de `tajweed-v2` (9,0 %), y en los benchmarks de `Al-Ikhlas` `tajweed-v2` obtiene mejores puntuaciones (86,5 % y 87,5 % frente a 83,6 % y 84,1 %).
- La versión 2 se entrenó con datos de aprendices que incluyen RetaSy y `sobolev210/quran-recitation-errors`, por lo que puede existir cierta ventaja frente a esos conjuntos; los benchmarks WASM emplean hablantes disjuntos para mitigar este sesgo, pero conviene verificar en producción con datos propios.
- Riesgo de alucinación o autocorrección por secuencia: la versión 1 mostraba autocorrección de aleyas; la versión 2 lo mitiga con un 12 % de cadenas de palabras aisladas, pero no se dispone de garantías formales de comportamiento fuera de los conjuntos evaluados.
- Licencia MIT: permite uso comercial, aunque no se detallan condiciones adicionales de atribución o de responsabilidad en la información proporcionada.
- El modelo está diseñado para inferencia en streaming por fragmentos de 320 ms; no se han publicado especificaciones de longitud de contexto ni de latencias en otros tamaños de fragmento.
- No se dispone de información sobre sesgos, robustez frente a ruido de fondo severo, acentos no árabes ni recitadores infantiles más allá de lo incluido en `qdat_bench`.

## Enlaces

- Hugging Face: https://huggingface.co/Itsmurat/Nur-Quran-listen-tiny
- Aplicación Nur Quran: https://app.nurquran.org
- Dataset `obadx/qdat_bench`: https://huggingface.co/datasets/obadx/qdat_bench
- Dataset Surah Al-Ikhlas Error Detection: https://data.mendeley.com/datasets/sxtmmr6mvk/1
