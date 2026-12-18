# dj-oyu/sanoTTS-jp-HN112

## Resumen

sanoTTS-jp HN112 es un modelo de síntesis de voz (text-to-speech) en japonés desarrollado por dj-oyu, orientado específicamente a microcontroladores ESP32 (CoreS3 y ESP-Mosaico) dentro del proyecto StackChan-dazo. Se trata de un modelo derivado de sanoTTS-jp v4 int8: a partir de su audio sintetizado se extrajeron características acústicas y se reentrenó la etapa de generación de onda, sustituyéndola por un decodificador de tipo armónico-ruido.

El modelo se distribuye como un único fichero binario `hn112.bin` en formato HN18 de 339.440 bytes, pensado para ejecutarse en hardware con recursos muy limitados, no como un checkpoint de pesos convencional. Es relevante porque ejemplifica la destilación de un TTS neuronal hacia un decodificador compacto ejecutable en un ESP32, un escenario poco cubierto por las fichas habituales de modelos de gran tamaño.

La información pública disponible es escasa: no se documentan parámetros, contexto ni benchmarks, y el repositorio de Hugging Face figura con 0 GB, por lo que los datos técnicos se limitan a lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de tipo armónico-ruido (harmonic-noise) para generación de onda, destilado desde sanoTTS-jp v4 int8 (teacher piper-plus) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en formato binario HN18 (int8 en el modelo base sanoTTS-jp v4) |
| Idiomas soportados | japonés (ja) |
| Licencia | sanotts-jp-model-1.0 (licencia propia; incluye condiciones de la licencia del corpus Tsukuyomi-chan) |
| Formato de pesos | binario HN18 (`hn112.bin`, 339.440 bytes), convertible con `prepare_hn112.py` para el dispositivo |
| Tamano del repo | 0.0 GB (según metadatos de Hugging Face) |
| Pipeline | text-to-speech |
| Etiquetas | esp32, stackchan, audio, text-to-speech, ja |

## Arquitectura y entrenamiento

El modelo parte de sanoTTS-jp v4 int8, un TTS destilado de un modelo profesor piper-plus. Sobre el audio sintetizado por ese modelo base se extrajeron características acústicas y se reentrenó la parte de generación de onda, que en HN112 es un decodificador armónico-ruido. No se especifica en la información disponible si existe una etapa separada de conversión texto-a-características ni su arquitectura.

El ajuste adicional de HN112 se realizó con texto del corpus UD Japanese GSD: 1.791 frases de entrenamiento y 99 de validación. El modelo base se entrenó con datos de voz de varios corpus: Tsukuyomi-chan (japonés, con restricciones de uso), LibriTTS-R (inglés, CC BY 4.0), CML-TTS (español, francés y portugués, CC BY 4.0) y AISHELL-3 (chino, Apache-2.0). No se documenta el número de tokens, horas de audio, ni si hubo etapas de RLHF o DPO (no aplicables en un TTS de este tipo).

## Capacidades

- Síntesis de voz en japonés a partir de texto, orientada a dispositivos embebidos ESP32 (CoreS3 y ESP-Mosaico).
- Generación de onda mediante decodificador armónico-ruido, con un artefacto de 339.440 bytes apto para firmware.
- Integración con el proyecto StackChan-dazo mediante el script `prepare_hn112.py`, que convierte el binario HN18 al formato del dispositivo.
- Soporte de un único idioma: japonés.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- Robots de escritorio con ESP32 (StackChan / CoreS3): el modelo permite dotar de voz japonesa a un dispositivo con memoria flash y RAM muy limitadas, usando el binario HN18 de 339 KB y el flujo de conversión de StackChan-dazo.
- Asistentes de voz embebidos en japonés: integrado en firmware de agentes, puede leer respuestas de un LLM o de un sistema de reglas en japonés sin depender de servicios TTS en la nube.
- Dispositivos IoT con avisos hablados: notificaciones, alarmas y estados del dispositivo en japonés con un coste de almacenamiento inferior a 350 KB.
- Prototipos de interacción humano-robot: evaluación de interfaces de voz en plataformas ESP-Mosaico antes de escalar a hardware más potente.
- Educación y demostraciones de TTS neuronal destilado: ejemplo reproducible de cómo sustituir la etapa de generación de onda de un TTS por un decodificador compacto entrenado con 1.791 frases.
- Aplicaciones de accesibilidad en japonés sobre hardware de bajo coste: lectura de texto en dispositivos con presupuesto de memoria reducido, siempre que se cumplan las restricciones de la licencia del corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para ejecutarse en microcontroladores ESP32 (CoreS3, ESP-Mosaico), no en GPU.
- GPU recomendadas: no disponible; no se documenta ejecución en GPU.
- Consumer GPU: no disponible; el artefacto HN18 de 339.440 bytes está orientado a firmware, no a inferencia en GPU de escritorio.
- Opciones de despliegue: firmware StackChan-dazo con `prepare_hn112.py`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del artefacto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanoTTS-jp HN112 | TTS embebido (ESP32) | 339.440 bytes (HN18) | Japonés | sanotts-jp-model-1.0 | Hugging Face + StackChan-dazo |
| sanoTTS-jp v4 int8 | TTS destilado (modelo base) | no disponible | Japonés (base multiidioma) | sanoTTS-jp Model License 1.0 | GitHub (ayutaz/sanoTTS-jp) |
| piper-plus (profesor) | TTS neuronal | no disponible | Multiidioma | no disponible en la información | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con voz de un personaje concreto (Tsukuyomi-chan), la voz generada queda ligada a ese timbre y a sus restricciones.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero no se documenta la fidelidad de la síntesis ni la tasa de errores de pronunciación.
- Limitaciones de idioma: solo japonés; no hay soporte documentado de otros idiomas pese a que el modelo base usó corpus multilingües.
- Restricciones de licencia: la licencia sanotts-jp-model-1.0 y la del corpus Tsukuyomi-chan prohíben usar el audio generado para criticar o atacar a personas, para posicionamientos políticos o religiosos, para contenido explícito sin zonificación y para permitir reutilización secundaria por terceros. La redistribución exige mantener la atribución (§3.1) y las restricciones de uso (§3.2) en el destino.
- Uso comercial: no se autoriza de forma genérica; debe revisarse la licencia del modelo y la del corpus antes de cualquier explotación comercial.
- Caveats de producción: el repositorio figura con 0 GB y 0 descargas, sin benchmarks ni pruebas publicadas; el artefacto requiere conversión previa con `prepare_hn112.py` y verificación de integridad (SHA-256 `97a1c1d0d4f4e8adf41536967799274676558986046cf8e453f543fcdba52461`).

## Enlaces

- Hugging Face: https://huggingface.co/dj-oyu/sanoTTS-jp-HN112
- Licencia del modelo: https://huggingface.co/dj-oyu/sanoTTS-jp-HN112/blob/main/LICENSE-MODEL.md
- Proyecto StackChan-dazo: https://github.com/dj-oyu/StackChan-dazo
- Script de conversión: https://github.com/dj-oyu/StackChan-dazo/blob/main/firmware/agent/prepare_hn112.py
- sanoTTS-jp (modelo base): https://github.com/ayutaz/sanoTTS-jp
- Release sanoTTS-jp v4 int8: https://github.com/ayutaz/sanoTTS-jp/releases/tag/v1.2.0
- Corpus Tsukuyomi-chan: https://tyc.rei-yumesaki.net/material/corpus/
- UD Japanese GSD: https://github.com/UniversalDependencies/UD_Japanese-GSD
- LibriTTS-R: https://www.openslr.org/141/
- CML-TTS: https://github.com/freds0/CML-TTS-Dataset
- AISHELL-3: https://www.aishelltech.com/aishell_3
