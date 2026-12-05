# mahmoudalyosify/BA

## Resumen

BA es un sistema de síntesis de voz (text-to-speech) con clonación de voz zero-shot desarrollado por el usuario de Hugging Face mahmoudalyosify. El modelo genera audio a 48 kHz en árabe egipcio, inglés y francés (este último en estado beta) a partir de una grabación de referencia de entre 10 y 15 segundos del hablante objetivo. Su propuesta diferencial no reside en los pesos del modelo neuronal, sino en el motor de inferencia que los orquesta: el paquete `ba_tts` gestiona la preparación del audio de referencia, la transcripción automática con Whisper, la normalización de texto (dígitos, horas, precios y símbolos), el troceado de textos largos y la inserción de una marca de agua inaudible mediante AudioSeal.

Técnicamente, BA v0.1.0 no entrena ni ajusta ningún modelo: redistribuye copia byte a byte de los pesos de VoxCPM2, un modelo TTS multilingüe de 2B parámetros (2.290.004.544 parámetros reales en safetensors) publicado por OpenBMB bajo licencia Apache-2.0. La contribución del autor es el motor de conducción y las garantías de calidad medidas sobre un conjunto de evaluación propio. Por eso el repositorio no declara relación de `base_model` con VoxCPM2: las relaciones del Hub describen pesos modificados y aquí no los hay.

La relevancia actual del proyecto es doble. Por un lado, cubre un hueco poco atendido en TTS: el árabe egipcio coloquial con clonación de voz, un dialecto con escasa representación en sistemas comerciales. Por otro, incorpora por diseño mecanismos de consentimiento y trazabilidad (marca de agua verificable, rechazo de audio de referencia ruidoso o demasiado corto) que responden a las crecientes exigencias regulatorias sobre deepfakes de audio. La licencia propia `ba-community-license-1.0` impone restricciones adicionales sobre los pesos Apache-2.0 originales, lo que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal basada en VoxCPM2 (2B parámetros); el motor BA orquesta preparación de referencia, ASR con Whisper large-v3-turbo, normalización de texto, troceado y watermarking AudioSeal |
| Parametros totales | 2.290.004.544 (2,29B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el motor acepta hasta 5.000 caracteres de texto, troceados por frases |
| Tipos de cuantizacion | no disponible (pesos safetensors sin cuantización publicada) |
| Idiomas soportados | Árabe egipcio (`arz`), inglés (`en`), francés (`fr`, beta); árabe estándar (`ar`) listado en tags |
| Licencia | `ba-community-license-1.0` (pesos base VoxCPM2 bajo Apache-2.0) |
| Formato de pesos | safetensors |
| Frecuencia de muestreo de salida | 48 kHz |
| Duracion de referencia para clonacion | 10–15 segundos de audio limpio |
| Tamano del repositorio | 5,0 GB |
| Modelo base | openbmb/VoxCPM2 (commit 7936080b41163874f38610f46f438e2c0757f9fd) |
| Pipeline | text-to-speech |
| Fecha de creacion | 12 de noviembre de 2026 |

## Arquitectura y entrenamiento

BA no entrena nada: los pesos son una copia sin modificar de VoxCPM2, un modelo de síntesis de voz de 2B parámetros y 48 kHz desarrollado por OpenBMB y publicado bajo Apache-2.0. La model card no detalla la arquitectura interna de VoxCPM2 (si es un transformer autorregresivo, un modelo de difusión o una combinación), el volumen de datos de entrenamiento ni si hubo etapas de RLHF o ajuste por preferencias; esa información pertenece a la model card del modelo base y no se reproduce aquí. Lo que sí documenta BA es el proceso de selección: VoxCPM2 se eligió tras una comparativa ("bake-off") de ocho sistemas de clonación de voz sobre árabe egipcio, con el criterio de que los pesos tuvieran licencia permisiva y datos de entrenamiento documentados. Según el autor, fue el único sistema elegible cuyo output en egipcio un clasificador de dialecto etiquetó como egipcio la mayor parte del tiempo.

La innovación real de BA está en el motor `ba_tts`, distribuido como wheel de Python. Este motor realiza cinco funciones encadenadas: (1) prepara la grabación de referencia (mono, recortada a habla, normalizada en sonoridad, seleccionando el tramo más limpio, y rechazando audio ruidoso, clipado o demasiado corto); (2) transcribe la referencia con Whisper large-v3-turbo si el usuario no aporta transcripción, y clona usando referencia más transcripción; (3) normaliza el texto escrito, convirtiendo dígitos, horas, precios, porcentajes y símbolos a palabras en egipcio, inglés o francés, y transliterando préstamos del inglés al alfabeto árabe en texto egipcio; (4) trocea textos largos por límites de frase, valida cada fragmento (duración frente a longitud del texto, audio vacío o clipado) y regenera los fallos con una semilla nueva; y (5) normaliza la sonoridad del resultado e inserta una marca de agua AudioSeal de Meta. El sistema expone parámetros de `seed`, `cfg_value` e `inference_timesteps`, lo que sugiere un proceso de generación iterativo controlable, aunque la model card no especifica el método exacto.

## Capacidades

- Síntesis de voz multilingüe en árabe egipcio coloquial, inglés y francés (beta) a 48 kHz.
- Clonación de voz zero-shot a partir de 10–15 segundos de audio de referencia, con o sin transcripción aportada por el usuario.
- Uso de múltiples grabaciones de referencia para una misma voz (`create_voice(["a.wav", "b.wav"])`).
- Persistencia de voces clonadas en disco (`voice.save("me.npz")` y `Voice.load("me.npz")`).
- Transcripción automática de la referencia con Whisper large-v3-turbo cuando no se proporciona texto.
- Normalización de texto específica por idioma: horas, precios, porcentajes, dígitos y símbolos; transliteración de préstamos ingleses en texto egipcio.
- Troceado automático de textos largos (hasta 5.000 caracteres) con validación y regeneración de fragmentos fallidos.
- Watermarking de audio con AudioSeal y función de detección (`detect_watermark`) que devuelve si el audio está marcado, la puntuación y la coincidencia de bits.
- Interfaz de línea de comandos (`ba-tts`) con opciones de referencia, idioma, texto, salida, guardado de voz y detección de marca de agua.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni agentes; es un modelo exclusivamente de TTS.

## Casos de uso

- **Doblaje y localización al árabe egipcio**: el modelo permite generar voces sintéticas en dialecto egipcio para vídeos, audiolibros o material formativo, un idioma con poca cobertura en TTS comerciales. La clonación con 10–15 segundos permite mantener la identidad de un narrador a lo largo de un proyecto.
- **Locución personal para creadores de contenido**: un creador graba 15 segundos de su propia voz y genera narraciones en inglés, francés o egipcio sin grabar cada pieza. El watermarking AudioSeal permite demostrar que el audio es sintético.
- **Accesibilidad y lectura en voz alta**: conversión de textos largos (hasta 5.000 caracteres, troceados automáticamente) en audio natural en la voz del propio usuario, útil para personas con discapacidad visual o para consumir documentos en movilidad.
- **Prototipado de asistentes de voz en dialecto egipcio**: equipos que construyen interfaces conversacionales para el mercado egipcio pueden integrar `ba_tts` como capa de síntesis y evaluar la naturalidad del dialecto antes de invertir en un modelo propio.
- **Generación de audio para formación y e-learning**: producción de locuciones en varios idiomas con una sola voz de referencia, manteniendo coherencia de timbre entre módulos en egipcio, inglés y francés (este último en beta).
- **Investigación en clonación de voz y watermarking**: el paquete incluye funciones de detección de marca de agua y rechazo de referencias de baja calidad, lo que lo convierte en una base reproducible para estudiar trazabilidad de audio sintético y sesgos de dialecto.
- **Pruebas de consentimiento y compliance**: organizaciones que necesitan demostrar que un audio sintético fue generado con consentimiento pueden usar el flujo de la demo (casilla de consentimiento) y la verificación de watermark como parte de su cadena de custodia.

## Benchmarks y rendimiento

La model card publica resultados medidos sobre un conjunto de evaluación propio: 12 voces de referencia de FLEURS (6 egipcias, 3 inglesas, 3 francesas; clips limpios de 8–15 s) y 40 textos. No se comparan con otros modelos en forma de tabla de benchmarks estándar (MMLU, HumanEval, etc.), que no aplican a un modelo TTS.

| Idioma | Estado | Tasa de fallo | Inteligibilidad | Similitud de hablante (ECAPA) | Cuota de dialecto egipcio |
|---|---|---|---|---|---|
| Árabe egipcio (`arz`) | listado | 0/130 | CER 0,030 (límite 0,171) | 0,769 (umbral 0,696) | 0,889 (umbral 0,54) |
| Inglés (`en`) | listado | 0/64 | WER 0,003 (límite 0,08) | 0,779 (umbral 0,699) | – |
| Francés (`fr`) | beta | 0/82 | WER 0,030 (límite 0,10) | 0,792 (umbral 0,720) | – |

El criterio de admisión (gate G3) exige tasa de fallo ≤5%, inteligibilidad dentro de un límite fijo, similitud de hablante ≥80% de la similitud entre dos grabaciones reales del mismo hablante y, para egipcio, una cuota de dialecto ≥60% de la medida sobre habla egipcia coloquial real. El francés supera el mismo gate pero se marca beta porque se apoya en solo tres voces de referencia francesas, no tiene ajustes de generación propios (usa los valores del inglés) y es el idioma más reciente.

## Requisitos de hardware

- **VRAM estimada en inferencia**: 8,11 GB asignados y 10,99 GB reservados en pico, según las pruebas del autor. Una GPU con 12 GB o más es recomendable para evitar problemas de reserva.
- **GPU recomendadas**: cualquier GPU CUDA con ≥12 GB, como RTX 3090, RTX 4090, A10G, L4, A100 o H100. En ZeroGPU (demo del Space) la primera petición tras una pausa tarda unos 30 s y las siguientes unos 10 s para una frase corta.
- **Consumer GPU**: sí cabe en GPUs de consumo de gama alta (RTX 3090/4090 con 24 GB); en tarjetas de 12 GB el margen es ajustado por la reserva de memoria.
- **CPU**: funciona pero es lento, según la model card; no se publican cifras de latencia en CPU.
- **Opciones de despliegue**: paquete Python `ba_tts` (wheel), interfaz de línea de comandos `ba-tts` y demo en Hugging Face Spaces con ZeroGPU. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que en general no aplican a modelos TTS de este tipo.
- **Latencia y throughput**: no se publican cifras de throughput; solo la latencia orientativa de la demo (≈30 s en frío, ≈10 s en caliente para una frase corta).

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos entre BA y otros sistemas TTS en la información proporcionada. La model card menciona que VoxCPM2 se eligió tras comparar ocho sistemas de clonación de voz sobre árabe egipcio, pero no publica la tabla con esos ocho sistemas ni sus resultados. Se indica a continuación lo que sí es comparable a nivel de ficha:

| Modelo | Parámetros | Idiomas | Licencia | Clonación zero-shot | Watermarking |
|---|---|---|---|---|---|
| BA (VoxCPM2 + motor ba_tts) | 2,29B | arz, en, fr (beta) | ba-community-license-1.0 | Sí (10–15 s) | Sí (AudioSeal) |
| VoxCPM2 (modelo base) | 2B | multilingüe (según model card del base) | Apache-2.0 | Sí | No documentado |
| Alternativas TTS comerciales | no disponible | no disponible | propietaria | variable | variable |

No se han publicado resultados de benchmarks comparativos en la información disponible.

## Limitaciones y advertencias

- **Licencia restrictiva**: los pesos base son Apache-2.0, pero BA se distribuye bajo `ba-community-license-1.0`, una licencia propia que puede imponer condiciones adicionales al uso comercial. Es imprescindible leer el archivo `LICENSE` antes de desplegar en producción.
- **Riesgo de uso malintencionado**: la clonación de voz permite suplantación de identidad. El autor exige usar solo la propia voz o voces con permiso explícito, e incorpora watermarking AudioSeal, pero la marca de agua es detectable, no preventiva.
- **Francés en beta**: solo tres voces de referencia francesas, sin ajuste de generación propio (usa los valores del inglés) y es el idioma más reciente; la calidad puede ser menos estable que en egipcio o inglés.
- **Uso cruzado entre idiomas**: una voz egipcia hablando inglés o francés funciona, pero con menor similitud de hablante, según la propia model card.
- **Dependencia de la calidad de la referencia**: el motor rechaza audio ruidoso, clipado o demasiado corto, pero una referencia mediocre degradará el resultado; no hay garantía de clonación fiel con grabaciones de baja calidad.
- **Sesgos de dialecto y hablante**: la evaluación se hizo con 12 voces de FLEURS; no hay datos sobre sesgos de género, edad o acento más allá de esa muestra, ni sobre dialectos árabes distintos del egipcio.
- **Riesgo de alucinación de audio**: como todo TTS generativo, puede producir pronunciaciones incorrectas, omisiones o artefactos en textos largos o con nombres propios; el motor regenera fragmentos fallidos, pero no elimina el riesgo.
- **Sin datos de arquitectura interna**: la model card no detalla la arquitectura de VoxCPM2 ni su dataset de entrenamiento, lo que dificulta evaluar riesgos de contaminación o sesgos de los datos originales.
- **Contexto limitado a 5.000 caracteres**: textos más largos deben dividirse manualmente en varias llamadas.
- **Madurez**: versión v0.1.0, con 120 descargas y 2 likes en el momento de la consulta; no hay evidencia de uso en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahmoudalyosify/BA
- Demo (Space): https://huggingface.co/spaces/mahmoudalyosify/BA
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- AudioSeal (watermarking): https://huggingface.co/facebook/audioseal
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Wheel del motor BA: https://huggingface.co/mahmoudalyosify/BA/resolve/main/ba_tts-0.1.0-py3-none-any.whl
- Paper referenciado (arXiv:2509.24650): https://arxiv.org/abs/2509.24650
- Paper referenciado (arXiv:2212.04356): https://arxiv.org/abs/2212.04356
- Paper referenciado (arXiv:2205.12446): https://arxiv.org/abs/2205.12446
