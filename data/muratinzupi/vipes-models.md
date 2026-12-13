# muratinzupi/vipes-models

## Resumen

`muratinzupi/vipes-models` no es un modelo de lenguaje único, sino un repositorio espejo que aloja los ficheros de modelos de voz, habla y utilidades que utiliza la aplicación Vipes. El autor, muratinzupi, publica estas copias en Hugging Face para que las descargas de la app no recaigan sobre el servidor de Vipes, y verifica la integridad de cada fichero mediante su hash SHA-256.

El contenido combina modelos de reconocimiento de voz (ASR) en formato ONNX procedentes del ecosistema sherpa-onnx / k2-fsa, voces de síntesis de voz (TTS) del proyecto Piper (VITS) en varios idiomas, y ficheros auxiliares con extensión `.wmodel` y `.json` que presumiblemente corresponden a componentes adicionales de la app. Cada fichero conserva la licencia de su publicador original, por lo que el repositorio no tiene una licencia unificada.

Es relevante para desarrolladores que quieran reproducir o auditar el stack de voz on-device de Vipes, o reutilizar los componentes individuales (ASR int8 ONNX, voces Piper) en sus propias aplicaciones. No se trata de un modelo generativo de texto ni de un LLM: no hay parámetros de lenguaje, contexto conversacional ni capacidades de razonamiento que evaluar en el sentido habitual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixta: ASR tipo encoder-decoder en ONNX (sherpa-onnx / k2-fsa); TTS VITS (Piper); ficheros `.wmodel` sin especificar |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | int8 (sufijo `.int8.onnx` en los ficheros ASR y en los paquetes TTS) |
| Idiomas soportados | Voces TTS: inglés (en_US-amy-low), persa (fa_IR-amir-medium), ruso (ru_RU-denis-medium), turco (tr_TR-fettah-medium). ASR: no disponible |
| Licencia | other (cada fichero mantiene la licencia de su publicador: Apache-2.0 en notices, Piper y sherpa-onnx según origen) |
| Formato de pesos | ONNX (`.onnx`), paquetes tar.bz2 con voces Piper y sherpa-onnx, `.wmodel`, `.json`, `.txt` |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo propio: agrupa artefactos ya entrenados por terceros. Los dos ficheros `base-encoder.int8.onnx` (29,1 MB) y `base-decoder.int8.onnx` (130,7 MB) junto con `base-tokens.txt` (816 KB) forman un sistema ASR encoder-decoder cuantizado a int8, compatible con el runtime sherpa-onnx de k2-fsa. El tamaño del vocabulario de tokens (816 KB en texto) sugiere un tokenizador de subpalabras de tamaño medio, coherente con modelos ASR multilingües o de dominio amplio.

Las voces TTS son paquetes Piper basados en VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), cuantizadas a int8: `vits-piper-en_US-amy-low` (21,1 MB), `vits-piper-fa_IR-amir-medium` (20,7 MB), `vits-piper-ru_RU-denis-medium` (21,1 MB) y `vits-piper-tr_TR-fettah-medium` (21,2 MB). También se incluye `sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2` (128,8 MB), un paquete TTS de sherpa-onnx. Los ficheros `modeller/*.wmodel` (190,1 MB, 59,7 MB y 87,6 MB) y el `.json` asociado (784 KB) no tienen descripción en la model card; por su extensión y nomenclatura parecen componentes propietarios o empaquetados de la propia app Vipes, sin información pública sobre su arquitectura ni entrenamiento.

## Capacidades

- Reconocimiento de voz (ASR) on-device mediante los ficheros ONNX encoder-decoder, ejecutables con sherpa-onnx.
- Síntesis de voz (TTS) en inglés, persa, ruso y turco mediante voces Piper VITS int8.
- Síntesis de voz adicional a través del paquete sherpa-onnx-supertonic-3-tts.
- Verificación de integridad por SHA-256 de cada fichero, pensada para que la app compruebe que la descarga es idéntica a la original.
- Componentes auxiliares `.wmodel` y `.json` cuyo propósito exacto no se documenta en la model card.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente.

## Casos de uso

- Integración de ASR en una app móvil o de escritorio: usar `base-encoder.int8.onnx`, `base-decoder.int8.onnx` y `base-tokens.txt` con el runtime sherpa-onnx para transcribir voz sin conexión, aprovechando el formato int8 para reducir memoria.
- Síntesis de voz multilingüe en local: cargar los paquetes Piper (en_US, fa_IR, ru_RU, tr_TR) con un motor Piper o sherpa-onnx para generar audio en esos cuatro idiomas sin depender de servicios en la nube.
- Réplica del stack de voz de Vipes: descargar los ficheros y verificar sus hashes SHA-256 para auditar exactamente qué modelos usa la aplicación y con qué licencias.
- Pruebas de calidad de voces TTS: comparar las variantes `low` y `medium` de Piper (en_US-amy-low frente a las `medium` de fa/ru/tr) para evaluar el compromiso entre tamaño y naturalidad en un idioma concreto.
- Desarrollo de asistentes de voz embebidos: combinar el ASR sherpa-onnx con una voz Piper para construir un pipeline de voz a voz completamente on-device en dispositivos con recursos limitados.
- Investigación en TTS/ASR de bajo consumo: usar los ficheros int8 como referencia de modelos ligeros para experimentos de despliegue en CPU o en hardware embebido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER, MOS, latencia ni throughput para ninguno de los ficheros.

## Requisitos de hardware

- VRAM/RAM estimada: los ficheros ASR suman unos 160 MB en int8; cada voz Piper ronda los 21 MB; el paquete supertonic ocupa 128,8 MB; los `.wmodel` suman hasta 337 MB. El conjunto completo del repo es de 0,7 GB.
- GPU recomendadas: no se especifican; por el formato int8 ONNX y el runtime sherpa-onnx, el diseño apunta a ejecución en CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles o embebidos; no requiere GPU dedicada.
- Opciones de despliegue: sherpa-onnx (runtime nativo para los ficheros ASR y TTS), Piper para las voces VITS, y ONNX Runtime para los `.onnx`. No hay indicios de soporte para vLLM, TGI o llama.cpp, que no aplican a este tipo de modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vipes-models (este repo) | Espejo de ASR + TTS | 0,7 GB total | ASR n/d; TTS en/fa/ru/tr | other (mixta por fichero) | Hugging Face |
| sherpa-onnx (k2-fsa) | Runtime y modelos ASR/TTS | Variable | Múltiples | Apache-2.0 (mayoría) | GitHub / HF |
| Piper (rhasspy) | TTS VITS | ~20-60 MB por voz | Decenas de idiomas | MIT (mayoría de voces) | GitHub / HF |
| Whisper (OpenAI) | ASR | 39 MB – 1,5 GB | ~99 idiomas | MIT | HF / OpenAI |

La comparación es aproximada: este repositorio no aporta modelos nuevos, sino copias de componentes de sherpa-onnx y Piper, por lo que su rendimiento equivale al de los originales. No se dispone de datos para comparar calidades de forma cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni usarse como LLM, chatbot ni sistema de razonamiento.
- La licencia es "other" y cada fichero conserva la de su publicador; es imprescindible revisar `models/notices/Apache-2.0.txt` y `models/notices/NOTICE.txt`, así como las licencias de Piper y sherpa-onnx, antes de uso comercial.
- La model card no documenta la arquitectura, el entrenamiento ni los idiomas del ASR; el uso en producción requiere validación propia.
- Los ficheros `.wmodel` y el `.json` de `modeller/` carecen de descripción; su naturaleza y licencia no están claras.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha (2026-12-12), lo que sugiere un espejo reciente sin validación comunitaria.
- Al ser un espejo, la disponibilidad y actualización dependen del autor; si los originales cambian, este repo puede quedar desfasado.
- No hay información sobre sesgos, tasas de alucinación (no aplica a ASR/TTS en el sentido habitual) ni cobertura lingüística del ASR.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/muratinzupi/vipes-models
- sherpa-onnx (k2-fsa): https://github.com/k2-fsa/sherpa-onnx
- Piper (rhasspy): https://github.com/rhasspy/piper
- ONNX Runtime: https://onnxruntime.ai
- No se han encontrado en la información proporcionada enlaces a papers, blogs, demos ni a la web oficial de la app Vipes.
