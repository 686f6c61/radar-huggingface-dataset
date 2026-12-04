# Kentucky-Open-Science/Rumble-2-Flash-Astral

## Resumen

Rumble-2-Flash-Astral es un paquete de distribución (voice pack) publicado por Kentucky-Open-Science que combina tres componentes en un único instalador reproducible: el modelo de reconocimiento automático de voz Rumble 2 Flash (creado por Reson8 y cuantizado por AtomicChat a GGUF AD-Q5_K_M con proyector de audio Q8_0), el modelo de conversación local LFM2.5-1.2B-Instruct de Liquid AI en cuantización Q4_K_M, y la voz sintética inglesa Piper Lessac medium distribuida vía Sherpa-ONNX. El repositorio no contiene pesos propios: es un agregador con manifiesto, hashes SHA-256, script de descarga y licencias de cada componente.

El objetivo es habilitar un piloto de voz completamente offline en iPhone: entrada de audio mono a 16 kHz, transcripción con Rumble, razonamiento conversacional con LFM2.5 1.2B y síntesis de voz en inglés con Piper a 22.050 Hz. Para árabe, chino mandarín, francés, alemán, japonés, coreano y español el piloto delega en las voces del sistema Apple en lugar de Piper. El pack completo transfiere 1.295.943.485 bytes y ocupa 1.309.859.838 bytes tras la extracción.

La relevancia actual es doble: por un lado demuestra un patrón de empaquetado reproducible para pipelines de voz en dispositivos (manifiesto v2 con verificación de bytes y SHA-256 por entrada, reutilización de ficheros ya descargados); por otro, el modelo base de conversación, LFM2.5 1.2B, es un transformer compacto de 1.170.340.608 parámetros que cabe en un iPhone moderno cuantizado a 4 bits. La licencia es compuesta: Apache 2.0 para Rumble, LFM Open License para LFM2.5 y términos específicos de Lessac/Blizzard 2013 para la voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres etapas: Rumble 2 Flash (ASR con proyector de audio, runtime llama.cpp con libmtmd) + LFM2.5-1.2B-Instruct (transformer decoder-only) + Piper VITS (TTS) |
| Parametros totales | 1.170.340.608 (LFM2.5-1.2B-Instruct); Rumble 2 Flash: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF AD-Q5_K_M (ASR), Q8_0 (proyector de audio), Q4_K_M (chat); ONNX medium para TTS |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es (ASR y conversación); TTS Piper solo inglés (Lessac medium) |
| Licencia | Compuesta: Apache 2.0 (Rumble), LFM Open License (LFM2.5, incluye términos de uso comercial), Lessac/Blizzard 2013 (voz Piper) |
| Formato de pesos | GGUF (llama.cpp), ONNX (Piper), manifiesto JSON y hashes SHA-256 |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo; agrega artefactos ya publicados. Rumble 2 Flash es un modelo de reconocimiento de voz con un proyector de audio multimodal que se ejecuta sobre llama.cpp con libmtmd; AtomicChat publicó los pesos AD-Q5_K_M y el proyector Q8_0 en su repositorio GGUF. LFM2.5-1.2B-Instruct es un transformer decoder-only de 1.170.340.608 parámetros de Liquid AI, distribuido en Q4_K_M para caber en el presupuesto de memoria de un iPhone. Piper Lessac medium es un modelo VITS de síntesis de voz entrenado con datos Lessac/Blizzard 2013, servido mediante Sherpa-ONNX a 22.050 Hz mono.

La innovación técnica del pack no está en los modelos sino en la ingeniería de distribución: el manifiesto v2 incluye para cada entrada el recuento de bytes y el SHA-256, distingue entre `files` y `archives`, preserva las model cards originales de los componentes externos y permite reutilizar descargas previas. El instalador fija una revisión concreta de llama.cpp (commit 8af68d486a9473820d24d00af8f33334ca80124d) para garantizar reproducibilidad en el piloto. No se documentan en la información disponible los volúmenes de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en ninguno de los tres componentes.

## Capacidades

- Reconocimiento automático de voz (ASR) multilingüe en ocho idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Conversación local multi-turno mediante LFM2.5 1.2B en cuantización Q4_K_M, sin conexión a red.
- Síntesis de voz en inglés con Piper Lessac medium a 22.050 Hz mono; el resto de idiomas se delega a las voces del sistema Apple.
- Ejecución completamente offline en iOS con entrada de audio mono a 16 kHz.
- Integración mediante manifiesto JSON verificable (bytes y SHA-256) para descarga y validación de packs.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y runtime llama.cpp con libmtmd.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión, matemáticas avanzadas ni modo de razonamiento explícito.

## Casos de uso

- Asistentes de voz offline en iOS: el pack integra ASR, conversación y TTS en un único instalador de ~1,3 GB, adecuado para aplicaciones que deben funcionar sin conectividad y con verificación de integridad de los ficheros descargados.
- Dictado y transcripción local en ocho idiomas: Rumble 2 Flash transcribe audio de 16 kHz mono, lo que permite construir apps de notas de voz que no envían audio a servidores externos.
- Atención al cliente en kioscos o dispositivos empotrados: LFM2.5 1.2B gestiona conversaciones multi-turno con un presupuesto de memoria reducido gracias a la cuantización Q4_K_M, mientras Piper sintetiza respuestas en inglés.
- Accesibilidad para personas con discapacidad visual o motora: la combinación de ASR y TTS en el dispositivo permite interfaces por voz sin dependencia de la nube, con latencia controlada por el hardware local.
- Prototipado de pipelines de voz en investigación: el manifiesto con hashes SHA-256 y la revisión fijada de llama.cpp facilitan la reproducibilidad de experimentos de ASR y diálogo.
- Aplicaciones de traducción hablada asistida: el ASR cubre ocho idiomas y la conversación puede reformular en inglés, con la salida hablada en Piper; el resto de idiomas requiere las voces del sistema.
- Distribución de packs de modelos verificables: el patrón de manifiesto v2 con `files` y `archives` sirve como referencia para empaquetar otros modelos GGUF con dependencias externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el pack completo ocupa 1.309.859.838 bytes en disco tras la extracción, lo que sugiere un presupuesto de memoria en el rango de 1-2 GB para los tres componentes cargados simultáneamente.
- GPU recomendadas: no disponible; el piloto documentado se ejecuta en iPhone con llama.cpp, no en GPU de escritorio.
- Cabe en GPU de consumo: presumiblemente sí en cualquier GPU con al menos 2 GB de VRAM, dado el tamaño del pack; no confirmado en la información disponible.
- Opciones de despliegue: llama.cpp con libmtmd (revisión fijada 8af68d486a9473820d24d00af8f33334ca80124d), Sherpa-ONNX para Piper, y el instalador `download_models.py` con Python 3.11 o superior.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Rumble-2-Flash-Astral (pack) | 1,17 B (LFM2.5) + ASR + TTS | no disponible | 8 (ASR/chat), 1 (TTS) | Compuesta (Apache 2.0 + LFM Open + Lessac) | GGUF + ONNX |
| LFM2.5-1.2B-Instruct-GGUF (componente) | 1,17 B | no disponible | no disponible | LFM Open License | GGUF |
| AtomicChat/Rumble-2-Flash-GGUF (componente) | no disponible | no disponible | no disponible | Apache 2.0 | GGUF |
| Piper Lessac medium (componente) | no disponible | no aplica | en | Lessac/Blizzard 2013 | ONNX |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este pack con alternativas de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene pesos propios: es un agregador; la calidad final depende de los tres componentes upstream y de sus revisiones fijadas.
- La licencia es compuesta y requiere revisión jurídica por componente: Apache 2.0 para Rumble, LFM Open License (con términos de uso comercial específicos) para LFM2.5 y términos de Lessac/Blizzard 2013 para la voz Piper, que además identifica a Lessac/CSTR como contacto para derechos de redistribución.
- El TTS Piper solo cubre inglés; los demás idiomas dependen de las voces del sistema Apple, lo que limita la portabilidad fuera de iOS.
- El piloto documentado es un iPhone aislado con entrada de 16 kHz mono; no se documentan rendimientos en otras plataformas.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de robustez para ninguno de los componentes.
- La longitud de contexto de LFM2.5 1.2B no se especifica en la información disponible, lo que impide planificar conversaciones de contexto largo.
- El uso comercial del pack completo exige verificar simultáneamente las tres licencias; la LFM Open License puede imponer condiciones adicionales no detalladas aquí.
- El instalador requiere Python 3.11 o superior y acceso a Hugging Face y a GitHub (para el archivo de Piper en Sherpa-ONNX), por lo que la instalación inicial no es completamente offline.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kentucky-Open-Science/Rumble-2-Flash-Astral
- Modelo base ASR (AtomicChat): https://huggingface.co/AtomicChat/Rumble-2-Flash-GGUF/tree/d036f2af3cd5229375714d7f1749792cce3c6a88
- Modelo base conversacional (Liquid AI): https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct-GGUF/tree/8ed288026e23958ad9dfa92d53ed773a8eee7125
- Fuente de llama.cpp (revisión fijada): https://github.com/ggml-org/llama.cpp/tree/8af68d486a9473820d24d00af8f33334ca80124d
- Archivo de voz Piper en Sherpa-ONNX: https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-en_US-lessac-medium.tar.bz2
- Model card de Lessac: https://huggingface.co/rhasspy/piper-voices/blob/main/en/en_US/lessac/medium/MODEL_CARD
- Guía de licencias de Piper: https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/LICENSING.md
- Términos de datos Blizzard 2013: https://www.cstr.ed.ac.uk/projects/blizzard/2013/lessac_blizzard2013/license.html
- Manifiesto v1.1: https://huggingface.co/Kentucky-Open-Science/Rumble-2-Flash-Astral/blob/main/astral-manifest.json
- Hashes de ficheros instalados: https://huggingface.co/Kentucky-Open-Science/Rumble-2-Flash-Astral/blob/main/model-hashes.json
- Release v1.0: https://huggingface.co/Kentucky-Open-Science/Rumble-2-Flash-Astral/tree/v1.0
