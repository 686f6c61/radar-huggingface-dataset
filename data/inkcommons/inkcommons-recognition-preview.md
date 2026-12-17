# InkCommons/inkcommons-recognition-preview

## Resumen

InkCommons Recognition M2.5 research preview es un modelo experimental de reconocimiento de escritura manual sobre tinta digital (digital ink), desarrollado por InkCommons. Su tarea es transcribir palabras aisladas o lineas cortas a partir de trazos de lapiz ordenados en formato InkML, no de imagenes: no procesa fotos ni escaneos. El modelo se distribuye en safetensors con 248.702 parametros de pesos y se acompana de un decodificador CTC en Rust (con compilacion a WebAssembly) y dos modelos de lenguaje de caracteres de orden cuatro para ingles y frances.

Es relevante ahora porque propone una via de reconocimiento local y ligera, ejecutable en navegador via WASM, orientada a privacidad y a entornos sin servidor. Sin embargo, se trata de un preview de investigacion con resultados muy limitados en tinta real: el WER estricto en ingles real es del 62,54% sobre 315 muestras de solo tres escritores, y no existe evaluacion con tinta francesa real. Cualquier uso en produccion exige revision humana y validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (decodificador CTC sobre secuencias de trazos; detalles de la red no especificados) |
| Parametros totales | 248.702 (pesos completos segun metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: palabra segmentada o linea corta en InkML) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, fr (frances e ingles; resultados en linea solo con tinta sintetica) |
| Licencia | MIT |
| Formato de pesos | safetensors (bundle con `model.alphabet.txt` y modelos LM `lm/en-4.lm`, `lm/fr-4.lm`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de la red neuronal; si se especifica que el reconocimiento se realiza con decodificacion CTC (prefix beam search con anchura 4 en nativo), acompanada de dos modelos de lenguaje de caracteres de orden cuatro con suavizado Witten-Bell interpolado, uno para ingles y otro para frances. El decodificador nativo (`inkrec`) aplica peso de LM 0.35, bonus de inicio de palabra 1.5 y bonus de 1.0 por caracter colapsado, sin lexico; el wrapper JavaScript usa anchura 16, peso de LM 1 y bonus cero, y no permite fijar los parametros ajustados.

El entrenamiento combina tinta sintetica con tinta real en un esquema de adaptacion con replay. Segun los informes citados, el entrenamiento solo con sintetico daba un CER estricto medio en ingles real del 76,22%, que bajo al 14,50% con entrenamiento mixto (WER 67,09%). La variante M2.4d, que cambio los ejemplos sinteticos reproducidos durante la adaptacion, obtuvo CER real medio de 14,67% y WER de 66,03%, y mejoro el CER de linea en tableta de 2,41% a 1,62% en frances y de 2,10% a 1,42% en ingles, a costa de empeorar las palabras sinteticas aisladas. No se especifican el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento de palabras aisladas o lineas cortas escritas a mano sobre tinta digital en formato InkML.
- Decodificacion CTC con modelos de lenguaje de caracteres para ingles y frances.
- Ejecucion nativa en Rust y compilacion a WebAssembly para inferencia local en navegador.
- Generacion de multiples candidatos de transcripcion (`maxCandidates`).
- Seleccion de idioma en tiempo de inferencia (`en`, `fr`).
- No soporta: fotos, escaneos, segmentacion de pagina, transcripcion automatica sin revision, alfabetos fuera del latin.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Cuadernos digitales con revision asistida: el modelo propone transcripciones de palabras o lineas cortas en tinta InkML y el usuario las confirma o corrige; es adecuado por su ejecucion local via WASM y su licencia MIT, pero el WER real del 62,54% obliga a revision humana en cada sugerencia.
- Investigacion en reconocimiento de tinta: sirve como punto de partida reproducible para estudiar adaptacion con replay sintetico y metricas CER/WER estrictas y laxas, dado que el repositorio publica protocolos e informes de evaluacion.
- Aplicaciones de privacidad en navegador: integracion en editores web que procesan trazos sin enviar datos a servidores, usando el wrapper JavaScript y los modelos de caracteres de orden cuatro incluidos.
- Filtrado o autocompletado de formularios manuscritos de una sola palabra: aceptable como sugerencia de bajo riesgo si la interfaz muestra varias candidatas y el usuario elige.
- Prototipos de investigacion en idiomas latin con tinta sintetica: permite validar pipelines de captura de trazos y decodificacion CTC antes de disponer de datos reales etiquetados.
- Banco de pruebas de despliegue ligero: el bundle de 248.702 parametros y los LM de caracteres permiten experimentar con inferencia Rust/WASM en dispositivos sin GPU y medir latencia propia, ya que el autor no ha publicado benchmarks de latencia.

## Benchmarks y rendimiento

Resultados publicados para el checkpoint M2.4d French-weighted replay (seed 27), en porcentajes:

| Vista de test | Muestras | CER estricto | WER estricto | CER laxo | WER laxo |
|---|---:|---:|---:|---:|---:|
| PluColl palabras en ingles | 315 | 13,98 | 62,54 | 13,93 | 62,54 |
| PluColl repeticion en neerlandes | 315 | 12,95 | 61,90 | 12,95 | 61,90 |
| Tableta sintetica frances | 500 | 1,89 | 9,42 | 1,17 | 5,79 |
| Tableta sintetica ingles | 500 | 1,42 | 5,36 | 1,36 | 5,13 |
| Original sintetico frances | 500 | 2,38 | 11,77 | 1,06 | 5,32 |
| Original sintetico ingles | 500 | 1,22 | 4,69 | 1,16 | 4,47 |

Notas del autor: en ingles real, 191 de 315 transcripciones difirieron del prompt; seis predicciones inglesas contenian multiples tokens, por lo que 191 transcripciones incorrectas produjeron 197 ediciones de palabra. El CER estricto en ingles real oscilo entre 9,68% y 17,34% segun el escritor. La vista en neerlandes repite las mismas 105 palabras con los mismos tres escritores y el decodificador ingles, por lo que no evidencia cobertura de neerlandes. No hay tinta francesa real ni evaluacion de linea real. No se han publicado resultados de benchmarks de latencia en nativo ni en WebAssembly.

## Requisitos de hardware

- VRAM estimada: no disponible; con 248.702 parametros de pesos y modelos de caracteres de orden cuatro, la huella de memoria es muy reducida y cabe en CPU.
- GPU recomendadas: no aplica; no se documenta uso de GPU.
- Cabe en GPU de consumo: si, aunque el diseno apunta a ejecucion en CPU, Rust nativo y WebAssembly.
- Opciones de despliegue: binario nativo `inkrec` (Rust estable, compilacion con `cargo build --locked --release`) y modulo WebAssembly (`wasm32-unknown-unknown` con `./scripts/build-wasm.sh`).
- Latencia y throughput: no disponibles; el autor indica explicitamente que no se han medido para este checkpoint.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros sistemas de reconocimiento de tinta digital (por ejemplo, motores OCR/ICR comerciales o modelos academicos de online handwriting recognition), por lo que no se puede establecer una tabla comparativa fiable.

## Limitaciones y advertencias

- Modelo experimental de investigacion: el propio autor advierte que debe revisarse cada sugerencia contra la tinta.
- Precision baja en tinta real: WER estricto del 62,54% en ingles real con solo tres escritores; no hay datos de tinta francesa real ni de evaluacion de linea real.
- Los resultados en frances e ingles de linea provienen exclusivamente de tinta sintetica y no predicen el rendimiento en edades, dispositivos, estilos de escritura o alfabetos distintos del latin.
- No procesa fotos, escaneos ni segmentacion de pagina; la transcripcion automatica sin revision queda fuera de alcance.
- El test en neerlandes no demuestra cobertura de ese idioma.
- El wrapper JavaScript no permite fijar los parametros ajustados del decodificador; para reproducir las metricas hay que usar `inkrec` nativo.
- Requiere conservar el alfabeto byte a byte (incluido el espacio y el salto de linea final) y mantener el bundle unido bajo `models/release/m2.5-preview` con verificacion `sha256sum`.
- Licencia MIT: permite uso comercial, pero sin garantias y con la responsabilidad de validar el modelo en el dominio propio.
- Riesgo de alucinacion en el sentido de transcripciones plausibles pero incorrectas: el decodificador con LM de caracteres puede sesgar hacia palabras frecuentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/InkCommons/inkcommons-recognition-preview
- Repositorio de codigo fuente: https://github.com/InkCommons/inkcommons-recognition
- Protocolo de evaluacion: https://github.com/InkCommons/inkcommons-recognition/blob/bc1f7b5/docs/evaluation.md
- Informe M2.4c: https://github.com/InkCommons/inkcommons-recognition/blob/84e0d72/eval/reports/m2.4c-full-model.md
- Informe M2.4d: https://github.com/InkCommons/inkcommons-recognition/blob/bc1f7b5/eval/reports/m2.4d-retention.md
- Wrapper JavaScript (WASM): https://github.com/InkCommons/inkcommons-recognition/tree/bc1f7b5/crates/wasm
- Registro de datasets: https://github.com/InkCommons/inkcommons-recognition/blob/bc1f7b5/data/datasets.toml
