# kevinhermawan/whisper-large-v2-CoreAI

## Resumen

Whisper large-v2 Core AI es una conversion del modelo de reconocimiento automatico del habla (ASR) Whisper large-v2 de OpenAI al formato Core AI de Apple, orientada a inferencia en dispositivo (on-device). El autor de la conversion es Kevin Hermawan, que publica el artefacto en Hugging Face bajo licencia MIT, manteniendo la licencia original de OpenAI. El modelo resuelve el problema de transcribir audio a texto en multiples idiomas sin depender de servicios en la nube, algo relevante para aplicaciones de privacidad, entornos sin conectividad y reduccion de costes de inferencia.

La arquitectura subyacente es el transformer encoder-decoder original de Whisper, con aproximadamente 1550 millones de parametros en la variante large-v2 y una ventana de audio de 30 segundos por inferencia. El repositorio empaqueta el modelo en tres artefactos `.aimodel` (features, encoder y decoder) en float16, junto con los ficheros `tokens.json` y `manifest.json` que contienen el vocabulario y las constantes de decodificacion.

La relevancia actual radica en que Core AI es el runtime de Apple para modelos en dispositivo, y esta conversion permite ejecutar un ASR de alta calidad en hardware Apple sin reentrenar ni reescribir el modelo. El tamano del repositorio es de 3,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v2) |
| Parametros totales | aproximadamente 1550 millones (variante large-v2 de Whisper) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana de inferencia |
| Tipos de cuantizacion | float16 en encoder y decoder; features en float32 |
| Idiomas soportados | 99 idiomas, incluidos es, en, fr, de, it, pt, zh, ja, ko, ar, hi, ru y otros |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | `.aimodel` (Core AI), `tokens.json`, `manifest.json` |

## Arquitectura y entrenamiento

El modelo base es Whisper large-v2 de OpenAI, un transformer encoder-decoder entrenado con supervision debil a gran escala sobre pares audio-texto de internet, segun el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022). El encoder procesa espectrogramas log-mel de 30 segundos y el decoder genera tokens autoregresivamente con atencion cruzada sobre la salida del encoder.

La conversion a Core AI separa el modelo en tres artefactos: `features.aimodel` calcula las caracteristicas log-mel a partir de 30 segundos de audio mono a 16 kHz (salida en float16, computo interno en float32); `encoder.aimodel` recibe esas caracteristicas y emite las claves y valores de atencion cruzada de cada capa del decoder; `decoder.aimodel` recibe tokens y emite logits junto con las puntuaciones de atencion cruzada de las cabezas de alineacion. El autor indica que, sobre la grabacion de prueba `jfk.flac` de OpenAI, los tokens greedy del modelo convertido coinciden con `generate` de Transformers. No se detalla en la informacion disponible si hubo etapas adicionales de RLHF o DPO en el modelo base.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en 99 idiomas.
- Traduccion de voz a texto en ingles a partir de audio en otros idiomas (capacidad heredada de Whisper).
- Deteccion de idioma y de actividad de voz.
- Alineacion temporal mediante las cabezas de atencion cruzada incluidas en el decoder.
- Ejecucion en dispositivo en hardware Apple mediante el runtime Core AI.
- Inferencia con ventanas de 30 segundos de audio; el manejo de audio mas largo requiere segmentacion por parte de la aplicacion.
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo puramente ASR.

## Casos de uso

- Transcripcion de reuniones en local: la aplicacion segmenta el audio en ventanas de 30 segundos y ejecuta el encoder y decoder en el dispositivo, evitando enviar audio confidencial a servidores externos.
- Subtitulado de video en tiempo casi real: el decoder emite tokens y puntuaciones de alineacion que permiten generar subtitulos con marcas temporales sin conexion.
- Dictado por voz en aplicaciones macOS/iOS: integracion del artefacto Core AI en apps nativas para convertir voz en texto con latencia baja y sin coste por peticion.
- Atencion al cliente en kioscos o terminales sin red: transcripcion on-device de consultas habladas en varios idiomas antes de procesar la respuesta.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en entornos donde no se permite subir audio a la nube.
- Archivado y busqueda de grabaciones: transcripcion por lotes de audios historicos en estaciones de trabajo Apple, con la salida en texto indexable.
- Investigacion en ASR multilingue: uso del modelo convertido como referencia o baseline reproducible en formato Core AI para comparar con otras implementaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que, en la grabacion `jfk.flac`, los tokens greedy del modelo convertido coinciden con `generate` de Transformers, lo que valida la fidelidad de la conversion pero no aporta metricas de WER.

## Requisitos de hardware

- VRAM/RAM: el repositorio ocupa 3,1 GB; la inferencia en float16 requiere del orden de 3 GB de memoria para los pesos, mas memoria para activaciones y buffers de audio.
- Hardware objetivo: dispositivos Apple compatibles con el runtime Core AI (Mac con chip Apple Silicon y, previsiblemente, iPhone/iPad segun soporte del runtime).
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato `.aimodel` esta pensado para Core AI; para esas GPU habria que usar el modelo original de Whisper en PyTorch.
- Despliegue: runtime Core AI de Apple; no se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kevinhermawan/whisper-large-v2-CoreAI | aproximadamente 1550 M | 30 s | 99 | MIT | Core AI (`.aimodel`) |
| openai/whisper-large-v2 | aproximadamente 1550 M | 30 s | 99 | MIT | safetensors / PyTorch |
| openai/whisper-large-v3 | aproximadamente 1550 M | 30 s | 99 | MIT | safetensors / PyTorch |
| whisper-small | aproximadamente 244 M | 30 s | 99 | MIT | safetensors / PyTorch |

La comparativa se limita a variantes de la familia Whisper porque no se dispone de datos de otros modelos ASR en la informacion proporcionada. La diferencia principal de esta ficha frente al modelo original es el formato de despliegue (Core AI frente a PyTorch) y la precision float16.

## Limitaciones y advertencias

- Es una conversion, no un modelo nuevo: hereda los sesgos y errores del Whisper large-v2 original.
- Riesgo de alucinacion en audio con ruido, silencios largos o habla solapada, comportamiento documentado en la familia Whisper.
- Ventana fija de 30 segundos: audios mas largos requieren segmentacion y pueden perder contexto entre ventanas.
- El rendimiento varia mucho entre idiomas; los idiomas con menos datos de entrenamiento tienen mayor tasa de error.
- Solo funciona con el runtime Core AI de Apple; no es portable a otras plataformas sin reconversion.
- No se especifican requisitos minimos de version del sistema operativo ni del runtime Core AI.
- La licencia MIT permite uso comercial, pero el autor aclara que el repositorio no esta afiliado ni respaldado por Apple u OpenAI.
- No se han publicado metricas de WER ni de latencia para esta conversion concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kevinhermawan/whisper-large-v2-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-large-v2
- Paper de Whisper: https://arxiv.org/abs/2212.04356
