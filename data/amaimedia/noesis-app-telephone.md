# AMAImedia/NOESIS-App-Telephone

## Resumen

NOESIS-App-Telephone es un modelo multimodal «any-to-any» publicado por AMAImedia (fundador: Ilia Bolotnikov) como parte de la plataforma NOESIS Professional Multilingual Dubbing Automation Platform, que la organizacion describe con el marco DHCF-FNO (Deterministic Hybrid Control Framework for Frozen Neural Operators). El repositorio se distribuye en formato ONNX bajo la libreria transformers, con pipeline `any-to-any`, y ocupa 33,4 GB en disco.

Los tags del modelo apuntan a una combinacion de componentes: base Qwen para el nucleo linguistico, Whisper para reconocimiento de voz, OCR, sintesis de voz (text-to-speech) y deteccion de actividad vocal (VAD). La model card no detalla la arquitectura interna ni el numero de parametros, por lo que la composicion exacta de cada modulo no puede confirmarse a partir de la informacion disponible.

Su relevancia practica esta en el enfoque: un unico paquete orientado a telefonia y doblaje multilingue con cobertura declarada de mas de 100 idiomas y licencia Apache 2.0. No obstante, el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la documentacion tecnica publicada es minima, lo que limita su evaluacion rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (tags: multimodal, omni, qwen, whisper, ocr) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en ONNX; el autor menciona quants GGUF/MoE de otros modelos, no de este) |
| Idiomas soportados | Mas de 100 (af, am, ar, as, ast, az, be, bg, bn, bs, ca, ceb, ckb, cs, cy, da, de, el, en, es, et, eu, fa, ff, fi, fil, fr, ga, gl, gn, gu, ha, he, hi, hr, hu, hy, id, ig, is, it, ja, jv, ka, kam, kea, kk, km, kmr, kn, ko, ky, lb, lg, ln, lo, lt, luo, lv, mi, mk, ml, mn, mr, ms, mt, mvy, my, ne, nl, no, nso, ny, oc, om, or, pa, pl, ps, pt, qxp, ro, ru, rw, sd, sk, skr, sl, sn, so, sr, sv, sw, ta, te, tg, th, ti, tk, tr, ug, uk, umb, ur, uz, vi, wo, xh, yo, yue, zh, zu) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (libreria transformers) |
| Tamano del repositorio | 33,4 GB |
| Pipeline | any-to-any |
| Fecha de creacion | 2026-11-01 |
| Ultima actualizacion | 2026-12-22 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo. Los tags del repositorio indican una combinacion de componentes: un nucleo Qwen (modelo de lenguaje), Whisper (reconocimiento automatico de voz), OCR, text-to-speech y voice-activity-detection, todo empaquetado como modelo multimodal «omni» y «any-to-any» en formato ONNX. No se especifica si se trata de un transformer unico con adaptadores multimodales o de un pipeline de varios modelos encadenados.

Tampoco se publican datos sobre el entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO u otras), ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card se limita a presentar el marco DHCF-FNO (Deterministic Hybrid Control Framework for Frozen Neural Operators) como contexto de la plataforma NOESIS, sin detallar como se aplica al modelo. Cualquier afirmacion sobre el proceso de entrenamiento seria especulativa.

## Capacidades

- Generacion de texto multilingue con cobertura declarada de mas de 100 idiomas, incluidos espanol, catalan, euskera y gallego.
- Reconocimiento automatico de voz (ASR) mediante componente Whisper.
- Sintesis de voz (text-to-speech).
- Deteccion de actividad vocal (VAD), util para segmentar audio en llamadas y grabaciones.
- OCR, segun los tags del repositorio.
- Procesamiento multimodal «any-to-any» (entrada y salida en multiples modalidades), segun el pipeline declarado.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Doblaje automatizado multilingue: el modelo se presenta como parte de la plataforma NOESIS de doblaje; combinando ASR, traduccion y TTS en un mismo paquete se podria transcribir audio original, traducirlo a cualquiera de los mas de 100 idiomas soportados y regenerar la voz, reduciendo la integracion de varios proveedores.
- Atencion telefonica automatizada: con VAD para detectar turnos de habla, ASR para transcribir al cliente y TTS para responder, el modelo encaja en flujos de IVR o agentes de voz, aunque la ausencia de datos de latencia impide garantizar requisitos de tiempo real.
- Transcripcion y traduccion de llamadas: procesar grabaciones de call center para generar transcripciones en el idioma original y traducciones, aprovechando la cobertura de idiomas poco frecuentes (por ejemplo, ceb, ckb, kmr, luo, umb).
- Digitalizacion de documentos con OCR: extraer texto de imagenes o PDF escaneados y pasarlo al nucleo linguistico para resumen, traduccion o clasificacion.
- Accesibilidad: convertir texto a voz en mas de 100 idiomas para lectores de pantalla o contenidos educativos.
- Localizacion de contenido audiovisual: generar subtitulos y pistas de audio dobladas para plataformas con audiencias en idiomas minoritarios, donde los proveedores comerciales tienen menos cobertura.
- Prototipado de asistentes de voz en ONNX Runtime: al distribuirse en ONNX, puede integrarse en entornos de inferencia sin depender de PyTorch, aunque el tamano del repositorio (33,4 GB) exige planificacion de almacenamiento y memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 33,4 GB en formato ONNX, lo que da una cota inferior orientativa del espacio necesario para cargar los pesos, pero se desconoce cuantos componentes se cargan simultaneamente y si hay cuantizacion disponible.
- GPU recomendadas: no disponibles. Con 33,4 GB de pesos, una GPU de 24 GB (RTX 3090, RTX 4090) probablemente no permita cargar el paquete completo en VRAM; harian falta GPUs de 40-80 GB (A100 40/80 GB, H100) o carga parcial en CPU/RAM.
- GPU de consumo: no confirmado; el propio autor indica que su equipo local es una RTX 3060 Laptop de 6 GB, insuficiente para un paquete de este tamano sin cuantizacion, y que los trabajos de 9B o superiores requieren GPUs alquiladas tipo H200/Blackwell.
- Opciones de despliegue: al estar en ONNX, la via natural es ONNX Runtime; tambien podria servirse con transformers. No hay confirmacion de soporte para vLLM, llama.cpp, Ollama o TGI, ni quants GGUF publicados de este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOESIS-App-Telephone | No disponible | No disponible | Texto, audio, OCR, TTS, VAD (segun tags) | Apache 2.0 | Repositorio HF, 0 descargas |
| Qwen2-Audio | No disponible en esta ficha | No disponible en esta ficha | Texto y audio | Apache 2.0 (segun familia Qwen) | Publicado en HF |
| Whisper (OpenAI) | Hasta 1.550 M | 30 s por ventana de audio | Audio a texto | MIT | Publicado en HF |

La comparativa es aproximada: NOESIS-App-Telephone agrupa varias capacidades (ASR, TTS, OCR, LLM) en un solo repositorio, mientras que Qwen2-Audio y Whisper cubren subconjuntos. No hay datos publicados de rendimiento que permitan comparar calidad.

## Limitaciones y advertencias

- Ausencia de documentacion tecnica: no se publican parametros, contexto, arquitectura ni datos de entrenamiento, lo que impide evaluar el modelo con rigor.
- Sin benchmarks: no hay resultados de MMLU, HumanEval, WER u otras metricas que respalden las capacidades declaradas.
- Riesgo de alucinacion: al no documentarse el entrenamiento ni la alineacion, no puede estimarse el nivel de alucinacion del componente linguistico.
- Sesgos: no disponibles; la cobertura de mas de 100 idiomas no garantiza calidad homogenea entre ellos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias de los componentes subyacentes (Qwen, Whisper) por si imponen condiciones adicionales.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; el proyecto se presenta como investigacion independiente financiada por donaciones, sin evidencia de uso en produccion.
- Tamano: 33,4 GB en ONNX complica el despliegue en hardware de consumo y no se ofrecen cuantizaciones.
- Soporte de agentes y tool calling no documentado; no asumir su disponibilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AMAImedia/NOESIS-App-Telephone
- Web de la organizacion: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn del fundador: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
- Boosty (donaciones): https://boosty.to/amaimediacom
- DonateX: https://donatex.gg/widgets/donation-goal/89bc59e8-b69c-467a-9aa0-5e1c3f8842d6
- DonationAlerts: https://www.donationalerts.com/r/djbionicl
