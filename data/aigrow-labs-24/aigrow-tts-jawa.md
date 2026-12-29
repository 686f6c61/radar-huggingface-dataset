# aigrow-labs-24/aigrow-tts-jawa

## Resumen

aigrow-tts-jawa es un modelo de texto a voz (TTS) en formato ONNX para piper, desarrollado por aigrow-labs-24, orientado a javanés (con registro ngoko, krama halus y krama inggil) e indonesio con acento javanés. La versión v3 incorpora tres voces de estudio (dos masculinas y una femenina) en un único archivo ONNX de 70,3 MB, con una frecuencia de muestreo de 22,05 kHz y una velocidad declarada de 33-35 veces el tiempo real en CPU.

El modelo resuelve la síntesis de voz ligera y comercialmente utilizable para idiomas con pocos recursos como el javanés, manteniendo inteligibilidad en distintos registros de cortesía. Su relevancia radica en combinar licencia CC BY-SA 4.0, despliegue en CPU sin GPU y soporte multi-hablante en un modelo de tamaño reducido (0,2 GB de repositorio).

La arquitectura es VITS exportada a ONNX bajo la librería piper, con un modelo de 70,3 MB en el archivo de pesos principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (texto a voz de extremo a extremo), exportado a ONNX, ejecutado con piper |
| Parametros totales | no disponible (tamano del archivo ONNX: 70,3 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; no se indica longitud maxima de texto) |
| Tipos de cuantizacion | no disponible (se distribuye un unico ONNX de 70,3 MB) |
| Idiomas soportados | javanés (jv: ngoko, krama halus, krama inggil) e indonesio (id, con acento javanés) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX |
| Frecuencia de muestreo | 22,05 kHz |
| Numero de voces | 3 (speaker_id 0, 1 y 2) |
| Libreria de inferencia | piper (piper-tts) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo se basa en VITS, un sistema texto a voz de extremo a extremo con generador y vocoder acoplados, exportado a ONNX y ejecutado mediante la librería piper. La versión v3 se entrenó en tres etapas sobre una NVIDIA A100-SXM4-80GB:

1. **Stage 1 (fundamento multi-hablante en javanés):** 4.748 clips de estudio procedentes de OpenSLR 41 (5,60 horas, 36 hablantes, filtro UTMOS ≥ 2,60), con limpieza de 932 transcripciones que incluían etiquetas POS (`_nou`, `_prep`, etc.). Se partió de un warmstart de `rhasspy/piper-checkpoints` (`id/id_ID/news_tts/medium`), con `batch_size=160`, `segment_size=24576` y `bf16-mixed`, obteniendo `val_mos = 2.440`.
2. **Stage 2 (pulido de tres voces de estudio):** 499 clips de mayor calidad (UTMOS ≥ 3,05) de tres hablantes (`jvm_03727`, `jvf_03187`, `jvm_05522`), con remapeo de speaker embedding desde el Stage 1, 450 épocas y `segment_size=24576`, alcanzando `val_mel = 0.4652` y `val_mos = 2.570`.
3. **Stage 3 (pulido de vocoder con discriminadores MRD + MPD):** activación de `--model.use_mrd true`, `batch_size=64`, `segment_size=24576` y `lr=1.5e-4`, seleccionando el checkpoint de la época 250, con resultado de `val_mel = 0.4476` y `val_mos = 2.9479`.

La innovación técnica principal de v3 es la incorporación del discriminador multirresolución (MRD) junto al MPD en la etapa de pulido del vocoder, con la que el autor declara eliminar el zumbido metálico y mejorar de forma notable el registro krama inggil (UTMOS de 1,925 en v2 al redondeo de 2,50 en v3 para la voz masculina principal).

## Capacidades

- Síntesis de voz en javanés en los registros ngoko, krama halus y krama inggil, e indonesio con acento javanés.
- Modo multi-hablante con tres voces en un único archivo ONNX: `speaker_id=2` (hombre, voz por defecto), `speaker_id=1` (mujer) y `speaker_id=0` (hombre, segunda voz).
- Salida de audio a 22,05 kHz en formato WAV.
- Inferencia en CPU con una velocidad declarada de 33-35 veces el tiempo real (29,7-34,4× RT según la voz).
- Integración directa con la librería `piper-tts` mediante `PiperVoice` y `SynthesisConfig`.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- **Mensajes de bienvenida y locuciones de eventos en javanés:** el modelo permite generar avisos cortos con el registro de cortesía adecuado (ngoko o krama) y tres voces distintas para alternar locutores, con despliegue en CPU en dispositivos sin GPU.
- **Sistemas de megafonía en espacios públicos de Java:** la velocidad de 33-35× RT en CPU permite servir locuciones en tiempo real desde hardware de bajo coste, como miniordenadores, en estaciones o comercios.
- **Generación de audiolibros y contenidos educativos:** con un archivo ONNX de 70,3 MB y tres voces, se pueden narrar materiales didácticos en javanés con voces diferenciadas para narrador y personajes, sin depender de servicios cloud.
- **Accesibilidad para lectores de pantalla:** integrable en lectores de pantalla y aplicaciones de asistencia que necesiten leer texto javanés o indonesio con logat javanés en tiempo real, gracias a la ligereza del modelo y a la inferencia en CPU.
- **Locuciones para contenidos de televisión y redes sociales:** la frecuencia de 22,05 kHz y la mejora en krama inggil permiten generar borradores de voz para vídeos corporativos o informativos antes de una grabación profesional.
- **Aplicaciones de conversión de texto a voz para atención ciudadana:** permite responder consultas en javanés con el registro de cortesía apropiado en servicios públicos, manteniendo el despliegue local y la licencia comercial con atribución.
- **Prototipado de asistentes de voz multilingües:** al cubrir javanés e indonesio con acento javanés en el mismo modelo, sirve para probar flujos de asistente de voz en regiones con bilingüismo javanés-indonesio.

## Benchmarks y rendimiento

Los datos publicados por el autor son de UTMOS22 (evaluación subjetiva automática de calidad de voz) sobre seis frases de prueba por registro:

| Modelo / voz | Mean UTMOS | Ngoko Jatim | Krama Halus | Krama Inggil | Ngoko expresivo | Dialogo sapaan |
|---|---:|---:|---:|---:|---:|---:|
| Baseline v2 (`jvm_05522`, 198 clips) | 2,451 | 2,53 | 2,35 | 1,93 | 2,49 | 2,63 |
| v3 MRD (`speaker_id=2`, hombre) | 2,658 | 2,64 | 2,52 | 2,50 | 2,80 | 2,81 |
| v3 MRD (`speaker_id=1`, mujer) | 2,493 | 2,44 | 2,56 | 2,23 | 2,69 | 2,42 |

Métricas de entrenamiento declaradas:

| Metrica | v2 | v3 |
|---|---|---|
| `val_mel` | 0,489 | 0,4476 |
| `val_mos` | 2,886 | 2,9479 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Inferencia únicamente en CPU: el modelo declara entre 29,7 y 34,4 veces el tiempo real en CPU, lo que implica que un minuto de audio se sintetiza en aproximadamente 1,7-2 segundos de CPU.
- VRAM: no requiere GPU; el archivo ONNX ocupa 70,3 MB y la memoria de trabajo cabe sobradamente en cualquier máquina actual.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3090, RTX 4060, etc.), aunque no es necesario su uso.
- Despliegue mediante la librería `piper-tts` (instalación con `pip install piper-tts`); no se documenta soporte con vLLM, llama.cpp, Ollama ni TGI, al tratarse de un modelo TTS y no de un LLM.
- Throughput estimado: 33,5× RT para `speaker_id=2`, 34,4× RT para `speaker_id=1` y 29,7× RT para `speaker_id=0`, medido en CPU según el autor.
- El entrenamiento se realizó en NVIDIA A100-SXM4-80GB, dato relevante solo si se pretende reentrenar.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Voces | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| aigrow-tts-jawa v3 | TTS VITS/ONNX (piper) | jv, id | 3 | 70,3 MB ONNX | CC BY-SA 4.0 | Hugging Face |
| Piper `id_ID-news_tts-medium` (Rhasspy) | TTS VITS/ONNX (piper) | id | 1 | no disponible | MIT | Hugging Face / Rhasspy |
| OpenSLR 41 (corpus, no modelo) | Dataset de voz | jv | 36 hablantes | 5,60 h usadas en entrenamiento | CC BY-SA 4.0 | OpenSLR |

No se dispone de datos de benchmarks comparativos directos con otros modelos TTS de javanés en la información proporcionada; la única comparación publicada es frente a la versión v2 del propio modelo.

## Limitaciones y advertencias

- La licencia CC BY-SA 4.0 permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede afectar a la distribución de productos derivados.
- Las voces provienen de OpenSLR 41 (Google y Universitas Gadjah Mada), con datos de 36 hablantes en la etapa de fundamento; no se documenta evaluación de sesgos por género, edad o variante dialectal más allá de los tres hablantes finales.
- El modelo está entrenado para javanés e indonesio con acento javanés; no se garantiza un rendimiento correcto en otros idiomas o en indonesio estándar sin acento javanés.
- Los benchmarks publicados son automáticos (UTMOS) y sobre seis frases de prueba, sin evaluación humana formal ni tamaños de muestra amplios; los resultados presentados son del autor del modelo.
- No se documenta longitud máxima de texto por síntesis ni comportamiento en entradas con caracteres no contemplados.
- Versión creada el 28 de diciembre de 2026, sin descargas ni likes registrados en la fecha de consulta; no hay evidencia de uso en producción externo.
- Al ser un modelo TTS, no debe esperarse razonamiento, generación de código ni capacidades de agente.

## Enlaces

- Hugging Face: https://huggingface.co/aigrow-labs-24/aigrow-tts-jawa
- Corpus OpenSLR 41: https://openslr.org/41/
- Checkpoints base de Piper: Rhasspy Piper Voices (`rhasspy/piper-checkpoints`, subconjunto `id/id_ID/news_tts/medium`, MIT License)
