# InkSonar/inksonar-mmbert-small

## Resumen

InkSonar `inksonar-mmbert-small` es un clasificador de texto multilingue especializado en la deteccion de texto generado por IA, con enfasis en la deteccion de contenido procesado por "humanizers" comerciales. Lo desarrolla InkSonar y se distribuye bajo licencia MIT en formato ONNX. Se construye mediante destilacion de conocimiento a partir de `ElderRyan/proseguard` y de la arquitectura `jhu-clsp/mmBERT-small` (familia ModernBERT), lo que le permite procesar contextos de 8.192 tokens con un coste computacional bajo.

El modelo resuelve un problema concreto para equipos que necesitan verificar autoria de textos sin enviar datos a servicios en la nube: ofrece inferencia local en CPU (135,5 MB en INT8) y en navegador sin subida de datos (51,7 MB en cuantizacion Q4 para WebGPU/WASM). Su salida mantiene la firma de cuatro cabezas de ProseGuard: clasificacion ternaria (`Human / AI-Assisted / AI-Native`), prediccion de edicion, probabilidades por token y una probabilidad maxima por ventana de 64 tokens.

Es relevante ahora porque incorpora deteccion especifica de reescritura con humanizers comerciales (Phrasly, StealthGPT, WriteHuman) y soporta ingles, espanol, portugues y chino, con calibracion por idioma y un enfoque explicito de cumplimiento del RGPD al no requerir transferencia de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | INT8 (135,5 MB), Q4 Web (51,7 MB), FP/ONNX base (repo de 0,2 GB) |
| Idiomas soportados | Ingles, espanol, portugues, chino, multilingue |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model_int8.onnx`, `web/model_web_q4.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder de la familia ModernBERT optimizado para contextos largos y multilingues, y de `ElderRyan/proseguard` como modelo base con cabezas de clasificacion especializadas. InkSonar aplica destilacion de conocimiento desde un modelo profesor `mmbert-base` v2 alojado, obteniendo una variante `small` con cuatro cabezas de salida en una sola pasada: `logits_3way` (Human / AI-Assisted / AI-Native), `edit_pred` continuo, `token_probs` por token y `window_max_prob` sobre ventanas de 64 tokens sin ramificacion.

El entrenamiento se evalua sobre un split sin fuga de datos denominado `golden_v1.1` (440 documentos: 375 estrictamente no vistos y 65 de validacion de referencia), con deduplicacion por hash de cuatro capas, huella de prefijo/sufijo de 120 caracteres e identificador de fuente. El conjunto incluye ensayos reales de aprendices de ingles como segunda lengua anteriores a 2022 (ELLIPSE) y articulos de PubMed Central de autores no angloparlantes. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Clasificacion de texto en tres categorias: humano, asistido por IA y generado por IA.
- Deteccion de texto reescrito con humanizers comerciales (Phrasly, StealthGPT, WriteHuman).
- Prediccion continua de edicion (`edit_pred`) para estimar el grado de modificacion del texto.
- Localizacion a nivel de frase mediante `token_probs` y probabilidad maxima por ventana de 64 tokens.
- Soporte multilingue: ingles, espanol, portugues y chino, con anclas de calibracion por idioma.
- Capacidad de procesar documentos largos gracias a un contexto de 8.192 tokens.
- Ejecucion local en CPU, en navegador via WebGPU/WASM y en CLI offline.
- Integracion con herramientas de procesamiento de PDF y DOCX para analisis de documentos.
- No dispone de generacion de texto, razonamiento, codigo ni capacidades de vision o audio: es exclusivamente un clasificador.

## Casos de uso

- Revision editorial en medios y editoriales: el modelo puede clasificar articulos recibidos y marcar aquellos con alta probabilidad de generacion por IA antes de la revision humana, usando el contexto de 8.192 tokens para evaluar textos completos sin fragmentar.
- Cumplimiento del RGPD en entornos sanitarios o legales: al ejecutarse en local con ONNX INT8 (135,5 MB), permite verificar autoria de documentos sin enviar contenido a terceros, evitando transferencias internacionales de datos.
- Deteccion de fraude academico en plataformas educativas: el modelo distingue entre texto humano, asistido y generado, y su calibracion para ensayos de aprendices de ingles como segunda lengua reduce falsos positivos en trabajos de estudiantes no nativos.
- Moderacion de contenido en foros y comunidades: integrado via CLI o API local, permite filtrar mensajes generados automaticamente y detectar cuentas que emplean humanizers para evadir controles.
- Analisis forense de documentos en investigaciones internas: las probabilidades por token y la probabilidad maxima por ventana permiten senalar que frases concretas de un PDF o DOCX presentan indicios de generacion automatica.
- Verificacion en navegador para portales de noticias: la variante Web Q4 (51,7 MB) se ejecuta en el cliente via WebGPU/WASM sin subir el texto, ofreciendo una primera criba de privacidad total antes de escalar a analisis mas profundos.
- Integracion en pipelines de gestion documental: la salida estructurada de cuatro cabezas facilita almacenar puntuaciones por documento y por frase en bases de datos para auditorias posteriores.

## Benchmarks y rendimiento

Evaluacion sobre `golden_v1.1` (N=440) con sensibilidad estandar (>= 65% probable IA, 35-64% mixto, < 35% probable humano):

| Suite | Metrica | Upstream small (L1) | InkSonar small INT8 (v2) | InkSonar small Web Q4 | Hosted base v2 (Ref) |
|---|---|---|---|---|---|
| Humanizers comerciales | TPR@1%FPR | 20,0% | 53,3% | 28,3% | 83,3% |
| Humanizers comerciales | ROC-AUC | no disponible | 0,9503 | no disponible | no disponible |
| Blind-3 (phrasly, stealthgpt, writehuman) | ROC-AUC | no disponible | 0,8783 | no disponible | 0,9421 |
| Blind-3 | Rec@65% | no disponible | no disponible | 10,0% | no disponible |
| ESL ingles (40 ensayos pre-2022) | FPR@65% | no disponible | 5,0% (IC 95%: 1,4-16,5%) | 0,0% (IC 95%: 0,0-8,8%) | no disponible |
| PubMed Central no angloparlante (20 docs) | FPR@65% | no disponible | 0,0% | 0,0% | no disponible |
| ood2026_claude-opus-5 (resumenes neutros cortos) | Rec@65% | no disponible | 33,3% | 0,0% | no disponible |
| Localizacion de fragmentos a nivel de frase | AUC | no disponible | 0,8913 (Web Q4) | 0,8913 | no disponible |

Latencia medida en CPU: p50/p95 de 156,6/448,1 ms para INT8 y 166,6/503,4 ms para Web Q4. El modelo base alojado (296 MB INT8) registra 274,8/728,6 ms.

## Requisitos de hardware

- Inferencia en CPU: viable con la variante INT8 (135,5 MB) y latencias p50 de ~157 ms; no requiere GPU.
- Inferencia en navegador: variante Web Q4 (51,7 MB) con WebGPU o WASM, sin requisitos de VRAM dedicada.
- GPU: no se especifican GPU recomendadas; el modelo esta orientado a CPU y navegador, no a aceleracion en GPU de datacenter.
- Cabe en cualquier equipo consumer: el tamano del repo es de 0,2 GB y la variante Web Q4 ocupa 51,7 MB.
- Despliegue: ONNX Runtime, navegador via WebGPU/WASM, CLI local (`inksonar-local`), y compatibilidad declarada con Text Embeddings Inference y endpoints compatibles.
- Throughput: no disponible mas alla de las latencias p50/p95 indicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InkSonar mmbert-small | no disponible (repo 0,2 GB) | 8.192 tokens | Deteccion IA multilingue + humanizers, ONNX local | MIT | Hugging Face, CLI, navegador |
| ElderRyan/proseguard | no disponible | no disponible | Deteccion IA, modelo base upstream | MIT (segun model card) | Hugging Face |
| jhu-clsp/mmBERT-small | no disponible | 8.192 tokens (familia mmBERT) | Encoder multilingue general | no disponible | Hugging Face |
| InkSonar mmbert-base v2 (hosted) | no disponible (296 MB INT8) | no disponible | Profesor alojado, maximo recall | Alojado, retencion cero | Servicio en inksonar.com |

No se dispone de comparativas publicadas frente a detectores comerciales cerrados (GPTZero, Pangram, Originality.ai, Copyleaks): la model card indica explicitamente que no se ejecutaron sobre `golden_v1.1` y que no se hace ninguna afirmacion comparativa directa.

## Limitaciones y advertencias

- Riesgo de falsos positivos en textos humanos de aprendices de ingles como segunda lengua: 5,0% FPR@65% en la variante INT8 (IC 95%: 1,4-16,5%).
- La variante Web Q4 reduce notablemente el recall frente a humanizers comerciales (28,3% TPR@1%FPR frente a 53,3% en INT8); la propia model card recomienda escalar a INT8 o al servicio alojado cuando haya sospecha.
- Rendimiento limitado en resumenes neutros cortos generados por modelos frontera recientes (Rec@65% de 33,3% en INT8 y 0,0% en Web Q4 sobre `ood2026_claude-opus-5`).
- Muestras pequenas en subconjuntos criticos: Blind-3 tiene n=10 documentos y los subconjuntos por generador de OOD-2026 tienen n=3, con intervalos de confianza amplios.
- Mayor dispersion de puntuaciones en noticias humanas en portugues de Brasil (media 22,7-29,3%) que en ingles (6,5-9,6%) o espanol (2,7-17,4%), aunque el FPR@65% se mantiene en 0,0%.
- No se ha evaluado frente a detectores comerciales cerrados, por lo que no hay evidencia de superioridad o paridad frente a ellos.
- Es un clasificador: no genera texto ni razona; su uso en produccion debe combinarse con revision humana, especialmente en contextos academicos o legales.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base `ElderRyan/proseguard` y `jhu-clsp/mmBERT-small` tienen condiciones propias que conviene verificar antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/InkSonar/inksonar-mmbert-small
- Aplicacion web: https://inksonar.com
- CLI local (GitHub): https://github.com/Lavande/inksonar-local
- DOI (Zenodo): https://zenodo.org/badge/DOI/10.5281/zenodo.25519163.svg
- Informe tecnico: https://si.edu.rs/research/multilingual-anti-humanizer-ai-detection-2027/
- PDF del informe: https://huggingface.co/InkSonar/inksonar-mmbert-small/resolve/main/paper/SI-TR-2027-04.pdf
- Benchmarks: https://inksonar.com/benchmarks/
- Detector privado en navegador: https://inksonar.com/private-ai-detector/
- Modelo base ProseGuard: https://huggingface.co/ElderRyan/proseguard
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Paper arXiv: arxiv:2509.06888
