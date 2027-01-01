# ArifiLabs/Kale-TTS-1-Nano-GGUF

## Resumen

Kale-TTS-1-Nano-GGUF es una conversión cuantizada del modelo de síntesis de voz neuronal Kale-TTS-1-Nano, desarrollado originalmente por Kale Computer y empaquetado por Arifi Labs en un único archivo GGUF de 22,6 MiB. El modelo original se distribuía como un grafo ONNX acompañado de scripts G2P en Node.js; esta versión elimina por completo esas dependencias al embebir los pesos, diez voces en inglés estadounidense y británico, los léxicos CMUdict y la red neuronal KG2P (BiGRU) en un solo archivo.

La propuesta es una TTS en inglés pensada para inferencia en CPU pura: según la model card, alcanza 118,5x tiempo real en CPU y 90,9x RT (35,0 ms para 3,18 s de audio) verificado con `llama-voice.cpp v0.7.3`, sin consumo de VRAM. Con 16.259.571 parámetros, se sitúa como una opción extremadamente ligera para síntesis de voz local.

Es relevante por su minimalismo: un solo archivo de 22,6 MiB, licencia Apache-2.0, y compatibilidad con un runtime C++20 nativo, lo que lo hace atractivo para entornos sin GPU o con recursos muy limitados. Existe un aviso de deprecación: Arifi Labs planea sustituir `llama-voice.cpp` por "Sada", su motor de audio Vulkan, dejando este repositorio como archivo histórico cuando se publique.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (TTS neuronal con KG2P BiGRU, según model card; arquitectura del modelo base no detallada) |
| Parametros totales | 16.259.571 (metadatos del Hub) |
| Parametros activos | No aplica (no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (archivo GGUF único de 22,6 MiB; cuantización concreta no especificada) |
| Idiomas soportados | Inglés (variantes US y UK) |
| Licencia | Apache-2.0 (pesos; runtime y scripts de conversión bajo MITNC-1.0) |
| Formato de pesos | GGUF (archivo `kale-nano.gguf`, 22,6 MiB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original más allá de indicar que se distribuye como grafo ONNX acompañado de scripts G2P en Node.js (`to_ids.mjs`) y tensores de voz. El empaquetado GGUF integra además una red neuronal KG2P basada en BiGRU y los léxicos CMUdict, junto con diez voces en inglés estadounidense y británico, en un único archivo autocontenido.

No se han publicado en la información disponible los detalles de entrenamiento: número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas de ajuste. Tampoco se documentan innovaciones técnicas más allá de la conversión a GGUF y la integración del G2P neuronal en el propio archivo. La model card reporta paridad de forma de onda con el original (`cos = 0.9996`), lo que sugiere una conversión fiel del grafo original.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés con salida de audio a 24 kHz.
- Diez voces en inglés estadounidense y británico (por ejemplo, la voz `kenzie` en el ejemplo de la model card).
- Conversión grafema-fonema neuronal (KG2P con BiGRU) integrada en el GGUF.
- Léxicos CMUdict embebidos para pronuncación de palabras en inglés.
- Inferencia en CPU pura sin GPU (0 MiB VRAM), a 90,9–118,5x tiempo real según la model card.
- Ejecución sin Python ni Node.js mediante `llama-voice-cli`.
- No se documentan capacidades de tool calling, agentes, reasoning, visión, audio de entrada ni multilingüismo más allá del inglés.

## Casos de uso

- Síntesis de voz local en dispositivos sin GPU: el modelo corre en CPU pura con 0 MiB de VRAM, lo que permite integrar TTS en netbooks, Raspberry Pi o servidores sin aceleración gráfica.
- Generación de audiolibros o locuciones en inglés: con 118,5x RT, un texto de una hora se sintetiza en menos de un minuto, viable para pipelines por lotes.
- Asistentes de voz embebidos en aplicaciones de escritorio o CLI: el runtime C++20 `llama-voice.cpp` y el GGUF único simplifican la distribución sin dependencias de Python/Node.
- Sistemas de respuesta por voz (IVR, notificaciones) con diez voces US/UK para adaptar el timbre al contexto.
- Prototipado rápido de interfaces habladas: el tamaño de 22,6 MiB facilita incluirlo en contenedores mínimos o binarios distribuibles.
- Evaluación comparativa de motores TTS en CPU: la model card ofrece un comparador en vivo frente a 25 modelos, útil para seleccionar motor según requisitos de latencia y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, por tratarse de un modelo TTS. Los únicos datos de rendimiento reportados por el autor son:

| Metrica | Valor | Contexto |
|---|---|---|
| Velocidad en CPU | 118,5x tiempo real | Medición del autor en CPU pura |
| Velocidad verificada | 90,9x RT (35,0 ms / 3,18 s de audio) | `llama-voice.cpp v0.7.3` |
| Paridad de forma de onda | cos = 0,9996 | Frente al modelo ONNX original |
| VRAM consumida | 0 MiB | Inferencia en CPU |
| Tamano del GGUF | 22,6 MiB | Archivo único `kale-nano.gguf` |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 MiB (inferencia en CPU pura).
- GPU recomendadas: no aplica; el modelo está diseñado para CPU.
- Cabe en cualquier equipo: 22,6 MiB de disco y sin requisito de GPU.
- Opciones de despliegue: `llama-voice.cpp` (v0.7.3 verificado) mediante `llama-voice-cli`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 90,9x tiempo real verificado (35,0 ms para 3,18 s de audio) y hasta 118,5x RT según el autor.
- Salida de audio a 24 kHz.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Tamano GGUF | Velocidad CPU | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Kale-TTS-1-Nano-GGUF | 16,26 M | Inglés (US/UK) | 22,6 MiB | 90,9–118,5x RT | Apache-2.0 | llama-voice.cpp |
| Kokoro-82M-GGUF | 82 M (según nombre) | 9 idiomas | No disponible en la información | No disponible | No disponible en la información | No disponible en la información |

La model card recomienda Kale-TTS-1-Nano-GGUF para TTS en inglés en CPU pura con el menor tamaño y mayor velocidad, y Kokoro-82M-GGUF para mayor riqueza vocal y cobertura de 9 idiomas. No se dispone en la información proporcionada de más modelos comparables ni de sus especificaciones completas.

## Limitaciones y advertencias

- Solo soporta inglés (variantes US y UK); no hay soporte multilingüe.
- El repositorio está marcado como archivo histórico futuro: Arifi Labs sustituirá `llama-voice.cpp` por "Sada" (motor Vulkan), y este GGUF dejará de recibir mantenimiento cuando eso ocurra.
- Con 16,26 M de parámetros, la calidad vocal será previsiblemente inferior a la de modelos más grandes como Kokoro-82M; el autor lo reconoce al recomendar Kokoro para "mayor riqueza vocal".
- No se documentan sesgos, tasas de alucinación ni evaluación de calidad subjetiva (MOS) en la información disponible.
- El runtime `llama-voice.cpp` y los scripts de conversión usan licencia MITNC-1.0, distinta de la Apache-2.0 de los pesos; conviene revisar sus términos antes de uso comercial.
- El aviso de deprecación indica que el flujo actual depende de `llama-voice.cpp v0.7.3`; versiones futuras del runtime podrían no ser compatibles.
- No se detalla la cuantización exacta del archivo GGUF, lo que dificulta estimar posibles pérdidas de calidad frente al ONNX original más allá del dato de paridad reportado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Kale-TTS-1-Nano-GGUF
- Modelo base: https://huggingface.co/KaleComputer/kale-tts-1-nano
- Runtime C++20 `llama-voice.cpp` (v0.7.3): https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en vivo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space interactivo: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Colección de voces GGUF: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
