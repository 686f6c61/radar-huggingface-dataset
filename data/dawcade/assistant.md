# Dawcade/assistant

## Resumen

Dawcade/assistant es un repositorio de artefactos auxiliares publicado por Dawcade para la app homónima (Android/iOS), no un modelo fundacional independiente. Contiene un adaptador LoRA en formato GGUF (rango 16, pesos f16) entrenado sobre el modelo base google/gemma-4-E4B-it-qat-q4_0-unquantized, junto con los ficheros de un motor de síntesis de voz (FastPitch de NVIDIA en ONNX) y los diccionarios de pronunciación asociados (CMUdict y lista de heterónimos).

El propósito del repositorio es servir de distribución reproducible para el runtime llama.cpp de la app: cada fichero está fijado y verificado por SHA-256. El LoRA se aplica tras el turno de sistema y está entrenado específicamente sobre conversaciones de uso de herramientas (tool calling) propias de la aplicación.

Su relevancia es acotada: no aporta un modelo nuevo, sino un ejemplo práctico de despliegue on-device que combina un LLM cuantizado con adaptación LoRA y un pipeline TTS ligero. El tamaño total del repositorio es de 0,4 GB y la licencia es mixta (Apache 2.0, CC-BY 4.0 y BSD según el componente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16, f16) sobre Gemma 4 E4B; TTS FastPitch (ONNX, pesos 16-bit) |
| Parametros totales | No disponible (el repositorio no contiene pesos completos del LLM base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (heredada del base QAT); LoRA en f16; ONNX con pesos 16-bit |
| Idiomas soportados | No disponible para el LLM; TTS limitado a en-US |
| Licencia | Mixta: Apache 2.0 (LoRA), CC-BY 4.0 (FastPitch), BSD (CMUdict), Apache 2.0 (heterónimos) |
| Formato de pesos | GGUF (LoRA), ONNX (TTS), TXT (diccionarios) |

## Arquitectura y entrenamiento

El componente principal es un adaptador LoRA de rango 16 con pesos en f16, entrenado por Dawcade sobre conversaciones de uso de herramientas generadas por la propia app. El adaptador se aplica sobre Gemma 4 E4B en su variante QAT Q4_0, es decir, un modelo cuantizado con cuantización consciente del entrenamiento, lo que reduce la pérdida de calidad frente a una cuantización post-hoc. El adaptador se inyecta después del turno de sistema en el runtime llama.cpp de la aplicación.

El pipeline de voz emplea FastPitch de NVIDIA (originalmente entrenado sobre LJSpeech, dominio público), convertido a ONNX con pesos de 16 bits, y cuya salida se procesa posteriormente para producir una voz robótica. La pronunciación se resuelve con CMUdict (revisión de NVIDIA NeMo) y una lista de heterónimos de NeMo. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el adaptador.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Gemma 4 E4B (no verificables a partir de este repositorio).
- Soporte de tool calling / function calling, que es el foco explícito del entrenamiento del LoRA.
- Aplicación de adaptadores LoRA sobre modelos GGUF cuantizados en llama.cpp.
- Síntesis de voz en inglés estadounidense (en-US) mediante FastPitch en ONNX.
- Resolución de pronunciación con CMUdict y manejo de heterónimos.
- Ejecución on-device en Android e iOS con verificación de integridad por SHA-256.
- Capacidades multilingües: no disponibles (el TTS está limitado a en-US).

## Casos de uso

- Asistente conversacional on-device en móvil: la app carga Gemma 4 E4B Q4_0 y aplica el LoRA tras el turno de sistema para habilitar llamadas a herramientas locales sin salir del dispositivo, reduciendo latencia y preservando privacidad.
- Integración de tool calling en apps Android/iOS: el adaptador está entrenado sobre conversaciones de herramientas de la propia app, por lo que sirve como referencia para ajustar un LLM cuantizado a un esquema concreto de funciones.
- Respuesta por voz en asistentes móviles: el pipeline FastPitch ONNX + CMUdict permite sintetizar respuestas en en-US con un coste computacional bajo y sin dependencias de red.
- Distribución reproducible de artefactos de IA: el repositorio ejemplifica cómo fijar y verificar por SHA-256 los ficheros que una app descarga en tiempo de ejecución.
- Prototipado de adaptadores LoRA sobre modelos QAT: útil para estudiar cómo se comporta un LoRA de rango 16 en f16 aplicado sobre un base Q4_0 en llama.cpp.
- Evaluación de pipelines TTS ligeros: FastPitch en ONNX con pesos de 16 bits es un punto de partida para experimentar con voces sintéticas en apps móviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no contiene los pesos completos del LLM base; solo el LoRA y los artefactos TTS).
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no determinable a partir de esta información; el despliegue objetivo es on-device (Android/iOS).
- Opciones de despliegue: llama.cpp (runtime de la app) para el LLM con LoRA; ONNX Runtime para FastPitch; el repositorio no documenta vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dawcade/assistant | LoRA + TTS on-device | No disponible | No disponible | Mixta (Apache 2.0 / CC-BY 4.0 / BSD) | Hugging Face, 78 descargas |
| google/gemma-4-E4B-it-qat-q4_0-unquantized | LLM base | No disponible en esta ficha | No disponible | Apache 2.0 (según el repositorio) | Hugging Face |
| nvidia/tts_en_fastpitch | TTS en-US | No disponible | No aplica | CC-BY 4.0 | Hugging Face |

La comparativa es limitada porque Dawcade/assistant no es un modelo completo, sino un conjunto de adaptadores y artefactos para una app concreta. Frente al modelo base de Gemma 4 E4B, la diferencia es la adaptación LoRA a tool calling y el pipeline TTS; frente a FastPitch original, la diferencia es la exportación a ONNX con pesos de 16 bits.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base google/gemma-4-E4B-it-qat-q4_0-unquantized para funcionar.
- El TTS está limitado a en-US; no hay soporte multilingüe documentado.
- La licencia es mixta y depende del componente; el uso comercial debe verificar cada licencia (Apache 2.0, CC-BY 4.0 con atribución a NVIDIA, BSD de CMU).
- El LoRA está entrenado sobre conversaciones de herramientas de la app Dawcade; su generalización fuera de ese esquema no está documentada.
- No se publican benchmarks, tamaño de dataset de entrenamiento ni detalles de evaluación.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño del modelo a partir de él.
- La app verifica integridad por SHA-256; modificar los ficheros rompe la carga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dawcade/assistant
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- FastPitch de NVIDIA: https://huggingface.co/nvidia/tts_en_fastpitch
- Licencia CC-BY 4.0: https://creativecommons.org/licenses/by/4.0/
