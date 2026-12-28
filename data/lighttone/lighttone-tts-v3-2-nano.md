# LightTone/LightTone-TTS-v3.2-Nano

## Resumen

LightTone TTS v3.2 Nano es un modelo de sintesis de voz (text-to-speech) de 47,35 millones de parametros desarrollado por LightTone, orientado a inferencia TTS de alto volumen en coreano, ingles y japones. Genera audio a 44,1 kHz en tan solo cuatro pasos, lo que reduce de forma drastica el coste computacional frente a los modelos de difusion clasicos, que tipicamente requieren decenas de pasos de denoising.

El modelo se distribuye en formato ONNX y la model card reporta un rendimiento de 73,10 RPS (solicitudes por segundo) y una puntuacion UTMOS de 4,261, dos metricas que situan el modelo en un equilibrio interesante entre velocidad y calidad subjetiva de la voz. El entrenamiento y la destilacion completos llevaron aproximadamente 8,9 horas en una unica NVIDIA GeForce RTX 5090, lo que sugiere un proceso de desarrollo muy contenido y reproducible.

Incluye seis presets de voz (femenina y masculina para cada uno de los tres idiomas) empaquetados como ficheros `.ltv`. Es relevante ahora porque demuestra que un modelo de menos de 50 millones de parametros puede alcanzar audio de 44,1 kHz con calidad competitiva y un throughput elevado, abriendo la puerta a despliegues TTS en entornos con recursos limitados sin recurrir a GPU de gran formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusion/flow-matching de 4 pasos, segun la descripcion de inferencia; no se detalla la arquitectura interna) |
| Parametros totales | 47,35 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato ONNX; se desconoce si se distribuyen variantes cuantizadas) |
| Idiomas soportados | Coreano (ko), ingles (en), japones (ja) |
| Licencia | BigScience OpenRAIL-M (pesos); codigo de inferencia bajo MIT |
| Formato de pesos | ONNX; presets de voz en `.ltv` |
| Frecuencia de muestreo | 44,1 kHz |
| Pasos de inferencia | 4 |
| Throughput reportado | 73,10 RPS |
| UTMOS reportado | 4,261 |
| Voces disponibles | 6 (ko-f, ko-m, en-f, en-m, ja-f, ja-m) |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna con detalle; se limita a indicar que el modelo esta optimizado para inferencia de alto volumen y que genera audio a 44,1 kHz en cuatro pasos. Por el uso de pocos pasos de inferencia y la nomenclatura de un modelo TTS moderno de este tipo, cabe inferir un esquema de generacion basado en flow matching o destilacion de un modelo de difusion a un numero reducido de pasos, aunque el autor no explicita el tipo concreto ni la composicion de la red (encoder de texto, backbone generativo y decoder de audio).

El proceso de desarrollo reportado duro aproximadamente 8,9 horas en una RTX 5090, lo que incluye tanto el entrenamiento como la destilacion. No se detallan el numero de tokens, las horas de audio empleadas, la composicion del dataset ni si hubo fases de RLHF o DPO (en un modelo TTS estos conceptos no aplican de la misma forma que en LLM). Tampoco se especifican innovaciones tecnicas adicionales mas alla de la propia generacion en cuatro pasos y el empaquetado en ONNX para despliegue eficiente.

## Capacidades

- Sintesis de voz en coreano, ingles y japones a 44,1 kHz.
- Seis presets de voz fijos (tres femeninos y tres masculinos, uno de cada genero por idioma).
- Generacion de audio en cuatro pasos de inferencia, pensada para alto volumen (73,10 RPS reportados).
- Distribucion en ONNX, apta para despliegue en entornos de inferencia optimizados (ONNX Runtime, etc.).
- No consta soporte de clonacion de voz, control de emociones, estilo o prosodia por prompt.
- No consta soporte de tool calling ni de agentes, al no ser un modelo de lenguaje.
- No consta soporte de vision, audio de entrada ni thinking mode.
- No consta multilingue fuera de ko, en y ja; el castellano no esta soportado.

## Casos de uso

- **Atencion al cliente automatizada en coreano o japones**: el modelo puede generar respuestas habladas a 44,1 kHz con baja latencia (4 pasos) y un throughput de 73,10 RPS, adecuado para centralitas telefonicas o IVR que requieran alto volumen de sintesis concurrente.
- **Audiolibros y narracion en ingles**: los presets `en-f` y `en-m` permiten generar narracion con dos voces consistentes; el formato ONNX y los 47,35 M de parametros facilitan el procesado por lotes en CPU o GPU de gama media.
- **Locuciones para videojuegos o aplicaciones en japones**: la calidad reportada (UTMOS 4,261) y los 44,1 kHz son compatibles con dialogos no criticos o contenido de produccion ligera, generados en pipelines offline.
- **Generacion de avisos y notificaciones por voz**: al ser un modelo pequeno, se puede integrar en servicios backend que sintetizan mensajes cortos en tiempo real (confirmaciones, alertas, recordatorios) en los tres idiomas soportados.
- **Prototipado de asistentes de voz**: sirve para validar productos conversacionales en coreano, ingles o japones antes de invertir en modelos TTS comerciales de mayor coste, gracias a la licencia OpenRAIL-M y a un repo de solo 0,4 GB.
- **Accesibilidad y lectura de contenido**: lectura automatizada de articulos o mensajes en las tres lenguas mediante los presets disponibles, integrable en aplicaciones moviles o web a traves de ONNX Runtime.
- **Pipeline de doblaje o localizacion ligera**: generacion de pistas de voz para contenido interno o demostraciones en coreano, ingles y japones, con la obligacion de declarar que el audio es generado por IA.

## Benchmarks y rendimiento

| Metrica | LightTone TTS v3.2 Nano |
|---|---|
| UTMOS | 4,261 |
| Throughput (RPS) | 73,10 |
| Frecuencia de muestreo | 44,1 kHz |
| Pasos de inferencia | 4 |

No se han publicado resultados de benchmarks adicionales (como MOS de comparacion, WER, MCD o comparativas con otros sistemas TTS) en la informacion disponible. Los unicos datos numericos proporcionados por el autor son UTMOS y RPS.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explicita; con 47,35 M de parametros y formato ONNX, el modelo cabe con holgura en cualquier GPU consumer moderna incluso en precision completa, sin necesidad de cuantizacion.
- **GPU recomendadas**: el autor reporta entrenamiento y destilacion en una NVIDIA GeForce RTX 5090, pero no especifica requisitos de inferencia; por tamano, cualquier GPU con unos pocos GB de VRAM es suficiente.
- **Encaje en GPU consumer**: si, cabe en tarjetas consumer como RTX 3060, RTX 4060, RTX 4070 o superiores, y previsiblemente tambien en GPUs integradas o Apple Silicon via ONNX Runtime.
- **Opciones de despliegue**: ONNX Runtime (formato principal); no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no son aplicables a un modelo TTS.
- **Latencia y throughput**: 73,10 RPS reportados por el autor; la latencia por solicitud no se detalla, pero con cuatro pasos de inferencia y 47,35 M de parametros se espera baja.

## Comparativa con modelos similares

No se dispone de datos detallados de modelos comparables en la informacion proporcionada. Por categoria (TTS multilingue ligero con despliegue ONNX), alternativas habituales serian sistemas como Piper, Kokoro o XTTS, pero no se dispone de sus cifras concretas en esta ficha, por lo que no se ofrece comparativa numerica.

| Modelo | Parametros | Contexto/idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| LightTone TTS v3.2 Nano | 47,35 M | ko, en, ja | BigScience OpenRAIL-M | Hugging Face, ONNX |
| Alternativas TTS ligeras (Piper, Kokoro, XTTS) | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Cobertura idiomatica reducida**: solo coreano, ingles y japones; no hay soporte de castellano ni de otras lenguas.
- **Voces limitadas**: unicamente seis presets fijos; no se documenta clonacion de voz, control de emocion ni ajuste de estilo.
- **Riesgo de alucinacion / artefactos**: no se reportan tasas de error en pronunciacion, saltos de audio o artefactos; en modelos TTS pequenos estos problemas suelen aparecer en textos largos o con caracteres no vistos.
- **Licencia restrictiva en uso**: los pesos estan bajo BigScience OpenRAIL-M, con las obligaciones de la clausula 5 y el Anexo A; el codigo de inferencia es MIT. Es necesario revisar los terminos antes de uso comercial y derivados.
- **Declaracion obligatoria de IA**: la model card exige declarar que la voz es generada por IA cuando se comparta el audio resultante.
- **Poca informacion tecnica**: la model card no detalla arquitectura interna, dataset de entrenamiento, sesgos del corpus ni evaluacion con hablantes reales; esto limita la evaluacion rigurosa en produccion.
- **Metricas limitadas**: solo se publica UTMOS (4,261) y throughput (73,10 RPS); no hay MOS humano, WER ni comparativas con sistemas de referencia.
- **Estado del repositorio**: 0 descargas y 0 likes en el momento de la consulta, lo que no permite inferir validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/LightTone/LightTone-TTS-v3.2-Nano
- Web del proyecto: https://lighttone-tts.pages.dev/
- Demostracion de 28 segundos: https://huggingface.co/LightTone/LightTone-TTS-v3.2-Nano/resolve/main/media/intro.mp4
- Presets de voz: https://huggingface.co/LightTone/LightTone-TTS-v3.2-Nano/tree/main/voices
- Licencia de pesos (OpenRAIL-M): https://huggingface.co/LightTone/LightTone-TTS-v3.2-Nano/blob/main/LICENSE
- Licencia de codigo (MIT): https://huggingface.co/LightTone/LightTone-TTS-v3.2-Nano/blob/main/LICENSE-CODE
- Creditos de voces: https://huggingface.co/LightTone/LightTone-TTS-v3.2-Nano/blob/main/VOICES.md
- Avisos de terceros: https://huggingface.co/LightTone/LightTone-TTS-v3.2-Nano/blob/main/THIRD_PARTY_NOTICES.md
