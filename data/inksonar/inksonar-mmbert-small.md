# InkSonar/inksonar-mmbert-small

## Resumen

InkSonar `mmbert-small` v2 es un modelo de clasificacion de texto especializado en deteccion de texto generado por IA, desarrollado por InkSonar sobre el encoder multilingue `jhu-clsp/mmBERT-small` y destilado a partir del modelo `ElderRyan/proseguard`. Su proposito principal es discriminar entre texto humano, texto asistido por IA y texto nativo de IA, con un enfasis particular en detectar prosa procesada por herramientas comerciales de "humanizacion" de texto. El modelo se distribuye en formato ONNX con dos variantes cuantizadas: una INT8 de 135,5 MB para servicios autoalojados en CPU y una Q4 de 51,7 MB para ejecucion en navegador mediante WebGPU/WASM sin subida de datos.

La relevancia actual del modelo radica en su enfoque en la deteccion anti-humanizer y en su soporte multilingue (ingles, espanol, portugues, chino y otros idiomas), con una longitud de contexto de 8.192 tokens. Frente al modelo base del que parte, la version INT8 mejora la tasa de deteccion de humanizadores comerciales a 1% de falsos positivos del 20,0% al 53,3% (ROC-AUC 0,9503), segun las metricas publicadas por el autor en el conjunto `golden_v1.1` de 440 documentos.

El modelo mantiene la firma de salida de cuatro cabezas de ProseGuard: clasificacion de tres clases (`Human / AI-Assisted / AI-Native`), prediccion continua de edicion, probabilidades por token y una probabilidad maxima por ventana de 64 tokens. La licencia es MIT, lo que facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT / mmBERT-small), clasificacion de texto con 4 cabezas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | INT8 (135,5 MB), Q4 para navegador (51,7 MB + 512 KB de remapeo de vocabulario) |
| Idiomas soportados | en, es, pt, zh, multilingual |
| Licencia | MIT |
| Formato de pesos | ONNX (model_int8.onnx, model_web_q4.onnx) |

## Arquitectura y entrenamiento

El modelo se basa en `jhu-clsp/mmBERT-small`, un encoder transformer multilingue de la familia ModernBERT, y se obtuvo por destilacion de conocimiento desde `ElderRyan/proseguard`. La arquitectura conserva la salida de cuatro cabezas de ProseGuard en una sola pasada: `logits_3way` con forma `[B, 3]` para las clases Human, AI-Assisted y AI-Native; `edit_pred` continuo con forma `[B]`; `token_probs` con forma `[B, L]`; y `window_max_prob` sin ramificaciones sobre ventanas de 64 tokens con forma `[B]`.

El entrenamiento se evaluo sobre un split sin fuga de datos (`golden_v1.1`, N=440) con deduplicacion por hash de 4 capas, huella de prefijo/sufijo de 120 caracteres y deduplicacion por ID de fuente, con 375 documentos estrictamente no vistos y 65 de validacion de referencia. El autor reporta que el modelo se entreno con ejemplos de humanizadores comerciales y con ensayos de aprendices de ingles como segunda lengua (ELLIPSE, anteriores a 2022) y articulos de PubMed Central de autores no anglofonos, para reducir falsos positivos sobre texto humano legitimo. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de texto en tres clases: humano, asistido por IA y nativo de IA.
- Deteccion de texto procesado por humanizadores comerciales (17 herramientas evaluadas), con mejora sustancial respecto al modelo base.
- Prediccion continua de edicion (`edit_pred`) para estimar el grado de modificacion del texto.
- Localizacion de fragmentos sospechosos a nivel de token (`token_probs`) y de ventana de 64 tokens (`window_max_prob`), con un AUC de localizacion de 0,8913 en la variante Web Q4.
- Soporte multilingue en ingles, espanol, portugues, chino y otros idiomas.
- Ejecucion en navegador via WebGPU/WASM sin subida de datos (variante Q4) y en CPU autoalojada (variante INT8).
- Compatibilidad con Text Embeddings Inference y endpoints compatibles.

## Casos de uso

- Moderacion de contenido en plataformas educativas: el modelo puede marcar ensayos o trabajos academicos como generados por IA o procesados por humanizadores, con una ventana de 8.192 tokens suficiente para analizar trabajos completos y una tasa de falsos positivos del 0,0% en la variante Web Q4 sobre ensayos de aprendices de ingles como segunda lengua.
- Deteccion en navegador sin subida de datos: la variante Q4 de 51,7 MB permite integrar la clasificacion en una extension o aplicacion web que procesa el texto localmente con WebGPU/WASM, preservando la privacidad del usuario y con latencias p50/p95 de 166,6/503,4 ms en CPU.
- Servicios de verificacion editorial autoalojados: la variante INT8 de 135,5 MB puede desplegarse en CPU con latencias p50/p95 de 156,6/448,1 ms para revisar articulos, notas de prensa o contenidos de marketing antes de su publicacion.
- Analisis forense de documentos multilingues: el soporte para espanol, portugues, chino e ingles permite clasificar textos en varios idiomas con anclas de calibracion por idioma (`calibration.json`), util en auditorias de contenido o investigaciones periodisticas.
- Integracion en pipelines de CMS o foros: la salida de cuatro cabezas permite no solo clasificar sino tambien localizar los fragmentos sospechosos mediante `token_probs` y `window_max_prob`, facilitando la revision manual de las secciones marcadas.
- Filtrado de datos para entrenamiento de modelos: el modelo puede emplearse para detectar y excluir texto generado por IA o humanizado en corpus de entrenamiento, mejorando la calidad de los datasets.
- Escalado a analisis profundo: los casos con prosa humanizada sospechosa pueden escalarse a la variante INT8 o al servicio alojado Deep Scan, que alcanza un TPR@1%FPR del 83,3% en humanizadores comerciales.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden al conjunto `golden_v1.1` (N=440) con sensibilidad estandar (>= 65% Likely AI, 35%-64% Mixed, < 35% Likely Human):

| Suite | Metrica | Upstream small (L1) | InkSonar small INT8 (v2) | InkSonar small Web Q4 | Hosted base v2 (Ref) |
|---|---|---|---|---|---|
| EN All Human vs. 2026 Frontier AI | ROC-AUC | 0,9843 | 0,9931 | 0,9673 | 0,9981 |
| EN All Human vs. 2026 Frontier AI | TPR @ 1% FPR | 73,3% | 86,7% | 73,3% | 93,3% |
| EN Strict-Unseen vs. Frontier AI | ROC-AUC | 0,9867 | 0,9967 | 0,9759 | 1,0000 |
| EN Human vs. Commercial Humanizers (17 tools) | ROC-AUC | 0,7704 | 0,9503 | 0,8386 | 0,9863 |
| EN Human vs. Commercial Humanizers (17 tools) | TPR @ 1% FPR | 20,0% | 53,3% | 28,3% | 83,3% |
| Blind-3 Zero-Shot Humanizers (n=10) | ROC-AUC | no disponible | 0,8783 | no disponible | 0,9421 |

El autor advierte de que Blind-3 tiene una muestra pequena (n=10) con intervalos de Wilson amplios, y que los subconjuntos OOD-2026 por generador tienen n=3 cada uno. No se ejecutaron APIs comerciales cerradas (GPTZero, Pangram, Originality.ai, Copyleaks) sobre este split, por lo que no hay comparacion directa con ellas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; la variante INT8 ocupa 135,5 MB en disco y la Q4 51,7 MB, por lo que caben en memoria RAM de cualquier equipo moderno.
- GPU recomendadas: no se especifican GPU concretas; la ejecucion principal es en CPU (INT8) o en navegador con WebGPU (Q4).
- Cabe en GPU consumer: si, cualquier GPU con soporte WebGPU puede ejecutar la variante Q4 en navegador; la variante INT8 puede ejecutarse en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime, WebGPU, WASM SIMD, Text Embeddings Inference y endpoints compatibles.
- Latencia y throughput estimados: variante INT8 con p50/p95 de 156,6/448,1 ms en CPU; variante Web Q4 con p50/p95 de 166,6/503,4 ms en CPU; modelo base alojado con p50/p95 de 274,8/728,6 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InkSonar mmbert-small v2 (este modelo) | no disponible (encoder small) | 8.192 tokens | Deteccion de IA y anti-humanizer multilingue | MIT | ONNX en Hugging Face |
| ElderRyan/proseguard | no disponible | no disponible | Deteccion de IA con 4 cabezas | MIT (upstream) | Hugging Face |
| jhu-clsp/mmBERT-small | no disponible | 8.192 tokens (familia mmBERT) | Encoder multilingue base | no disponible | Hugging Face |
| InkSonar mmbert-base v2 (alojado) | no disponible (encoder base) | no disponible | Deteccion de IA y anti-humanizer (profesor) | Alojado, zero-retention | Servicio en inksonar.com |

La comparativa se limita a los modelos de la misma familia y al modelo base, ya que no hay datos publicados frente a detectores comerciales cerrados en el split evaluado.

## Limitaciones y advertencias

- La variante Web Q4 reduce la tasa de deteccion de humanizadores comerciales a 28,3% TPR@1%FPR (frente al 53,3% de la INT8) y la recuperacion en Blind-3 al 10,0%; la prosa sospechosa debe escalarse a la variante INT8 o al servicio alojado.
- Las muestras de Blind-3 (n=10) y de los subconjuntos OOD-2026 (n=3 por generador) son pequenas, con intervalos de confianza amplios.
- Los resumenes neutros cortos de `ood2026_claude-opus-5` siguen siendo dificiles (Rec@65% de 33,3% en INT8 y 0,0% en Web Q4).
- El portugues brasileno de noticias humanas mantiene un 0,0% de FPR@65%, pero presenta mayor dispersion de puntuaciones (media 22,7-29,3%) que el ingles (6,5-9,6%) o el espanol (2,7-17,4%).
- No se han probado APIs comerciales cerradas (GPTZero, Pangram, Originality.ai, Copyleaks) sobre el split `golden_v1.1`, por lo que no hay comparacion directa con ellas.
- Riesgo de alucinacion no aplica directamente al ser un modelo de clasificacion, pero si existe riesgo de falsos positivos sobre texto humano legitimo, especialmente en generos no representados en el entrenamiento.
- La licencia MIT permite uso comercial, pero el modelo alojado Deep Scan tiene condiciones de zero-retention propias.
- El modelo es un clasificador: no genera texto ni soporta tool calling ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/InkSonar/inksonar-mmbert-small
- Aplicacion en vivo: https://inksonar.com
- Informe tecnico: https://si.edu.rs/research/multilingual-anti-humanizer-ai-detection-2027/
- PDF del informe: https://huggingface.co/InkSonar/inksonar-mmbert-small/resolve/main/paper/SI-TR-2027-04.pdf
- Benchmarks: https://inksonar.com/benchmarks/
- Modelo base ProseGuard: https://huggingface.co/ElderRyan/proseguard
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-small
- Articulo arXiv referenciado en tags: arxiv:2509.06888
