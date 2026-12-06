# ilsvls/gigaam-multilingual-v2-coreai

## Resumen

GigaAM Multilingual-v2 Core AI FP16 es una conversión del modelo de reconocimiento automático del habla ai-sage/GigaAM-Multilingual-v2, publicada por el usuario ilsvls, orientada específicamente a Apple Silicon. El paquete incluye el encoder, las cabezas RNNT (raw y e2e), el tokenizador, los extractores de features y un módulo de detección de actividad de voz (VAD), todo empaquetado para su ejecución nativa en el Apple Neural Engine (ANE). No se trata de un modelo nuevo ni reentrenado: es el checkpoint original convertido a FP16 con un ajuste del grafo de atención para la especialización del hardware de Apple.

El modelo base es un sistema RNNT (Recurrent Neural Network Transducer) multilingüe que cubre 21 idiomas, entre ellos ruso, inglés, kazajo, kirguís, uzbeco, bielorruso, francés, español, catalán, georgiano, armenio, rumano, turcomano, azerí, tayiko, alemán, italiano, neerlandés, polaco, portugués y tártaro. Su relevancia radica en que permite ejecutar ASR multilingüe de forma local en Macs con chip Apple, sin depender de servicios en la nube, con un tamaño de repositorio de 3,1 GB.

La conversión está pensada para integrarse en aplicaciones nativas que requieran transcripción con marcas de tiempo, como herramientas de dictado o subtitulado. El autor probó el modelo en un M3 Pro con macOS 27.2.1 y obtuvo un WER del 9,26% en 272 clips cortos y del 16,29% en cinco grabaciones largas (unos 63 minutos), con timestamps válidos en todos los casos. Se trata de una prueba de ingeniería local, no de un benchmark oficial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RNNT (Recurrent Neural Network Transducer) con encoder y cabezas raw/e2e, adaptada para Apple Neural Engine |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (perfil de 1024 y 3072 frames mel) |
| Tipos de cuantización | FP16 |
| Idiomas soportados | ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT |
| Formato de pesos | Core AI (paquete nativo para Apple Silicon), no safetensors ni GGUF |
| Tamaño del repositorio | 3,1 GB |
| Modelo base | ai-sage/GigaAM-Multilingual-v2 (revisión c21483b5e185ff32f6fb2e2c801f92f4e7fbfee8) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura RNNT, un esquema transducer que combina un encoder acústico con un predictor y una red de unión para alinear secuencias de audio y texto sin necesidad de segmentación previa. La conversión mantiene las cabezas RNNT originales (raw y e2e) y añade componentes auxiliares: tokenizador, extractor de features y VAD. El autor indica que adaptó el lowering del grafo de atención para la especialización del Apple Neural Engine, lo que permite ejecutar la inferencia en la NPU de los chips Apple.

No se ha reentrenado el modelo: la conversión parte del checkpoint original en FP16. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, por lo que esos datos no están disponibles en la información proporcionada. La innovación técnica destacable es la optimización del grafo para ANE y el empaquetado completo (encoder, cabezas, tokenizador, features y VAD) en un formato independiente de la aplicación.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en 21 idiomas.
- Transcripción con marcas de tiempo válidas, según las pruebas del autor.
- Detección de actividad de voz (VAD) integrada en el paquete.
- Soporte de dos perfiles de frames mel (1024 y 3072).
- Cabezas RNNT raw y e2e para distintos modos de decodificación.
- Ejecución local en Apple Silicon con aceleración por Apple Neural Engine.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Dictado por voz en aplicaciones nativas de macOS: el paquete incluye tokenizador, features y VAD, lo que permite integrar transcripción en tiempo real sin servicios externos y con la NPU del chip Apple.
- Subtitulado automático de grabaciones largas: las pruebas del autor sobre grabaciones de unos 63 minutos con timestamps válidos sugieren su uso para generar subtítulos sincronizados en flujos de postproducción.
- Transcripción multilingüe de reuniones: al cubrir 21 idiomas, puede gestionar reuniones con participantes de distintas lenguas sin cambiar de modelo.
- Herramientas de accesibilidad: conversión de voz a texto local para usuarios con dificultades auditivas o motoras, con privacidad al no enviar audio a la nube.
- Análisis de llamadas y atención al cliente: transcripción por lotes de grabaciones para extraer texto y alimentar sistemas de análisis, aprovechando el VAD para segmentar silencios.
- Investigación en ASR multilingüe: sirve como referencia de despliegue en hardware Apple para comparar latencia y WER frente a otras conversiones del mismo modelo base.
- Aplicaciones de notas de voz: integración en apps de productividad que transcriban notas dictadas localmente en Macs con chip M-series.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| WER en 272 clips cortos (M3 Pro, macOS 27.2.1) | 9,26% |
| WER en cinco grabaciones largas (~63 min) | 16,29% |
| WER corto del baseline Turbo Core AI (mismo corpus local) | 17,60% |
| WER largo del baseline Turbo Core AI (mismo corpus local) | 15,61% |

Estos datos proceden de una prueba de ingeniería local del autor, no de un benchmark oficial. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es de ASR y no de lenguaje general.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (probado en M3 Pro con macOS 27.2.1).
- VRAM estimada: no disponible; el paquete ocupa 3,1 GB en disco y se ejecuta en el Apple Neural Engine.
- GPU recomendadas: chips Apple M-series con ANE; no está pensado para GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: requiere hardware Apple; no se documenta soporte para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: runtime nativo GigaAM compatible (ver FORMAT.md y release.json); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo reporta WER y validez de timestamps.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ilsvls/gigaam-multilingual-v2-coreai | RNNT ASR, Core AI FP16 | 21 | no disponible | MIT | Hugging Face, requiere runtime nativo |
| ai-sage/GigaAM-Multilingual-v2 | RNNT ASR (base) | 21 | no disponible | MIT | Hugging Face |
| ilsvls/whisper-large-v3-turbo-coreai-pal8-ane | Whisper ASR, Core AI | no disponible | no disponible | no disponible | Hugging Face |
| ilsvls/gigaam-multilingual-v2-coreml | RNNT ASR, Core ML | 21 | no disponible | MIT | Hugging Face |

La comparativa se limita a conversiones del mismo autor y al modelo base, ya que no se dispone de datos de benchmarks oficiales frente a otros sistemas ASR. En la prueba local del autor, GigaAM Core AI superó al baseline Turbo Core AI en clips cortos (9,26% frente a 17,60%) y quedó ligeramente por detrás en grabaciones largas (16,29% frente a 15,61%).

## Limitaciones y advertencias

- Requiere un runtime nativo GigaAM compatible; no es un paquete listo para usar con frameworks estándar como transformers o llama.cpp.
- Solo se ejecuta en Apple Silicon; no hay soporte documentado para otras plataformas.
- Los resultados de WER proceden de una prueba local del autor, no de un benchmark oficial, y no son directamente comparables con otras evaluaciones.
- No se detallan sesgos conocidos ni tasas de alucinación en la información disponible.
- El rendimiento puede variar según el idioma, la calidad del audio y la duración de las grabaciones; las pruebas se hicieron con un corpus técnico local.
- La licencia MIT permite uso comercial, pero se debe conservar la atribución al equipo GigaAM y al autor de la conversión.
- El modelo base está pensado para ASR; no debe usarse para generación de texto, razonamiento ni otras tareas de lenguaje.
- Se recomienda descargar el repositorio en una revisión fijada y verificar el SHA-256 del manifiesto (f34f20e1e1e0ed8064ff05915c943f2b00244244638d63b16df6f7eb5dd9334e).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilsvls/gigaam-multilingual-v2-coreai
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Conversión Core ML: https://huggingface.co/ilsvls/gigaam-multilingual-v2-coreml
- Conversión v4 Core ML: https://huggingface.co/ilsvls/gigaam-v4-coreml
- Conversión v4 Core AI: https://huggingface.co/ilsvls/gigaam-v4-coreai
- Baseline Turbo Core AI: https://huggingface.co/ilsvls/whisper-large-v3-turbo-coreai-pal8-ane
