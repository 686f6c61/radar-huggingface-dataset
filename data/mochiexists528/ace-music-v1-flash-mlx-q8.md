# mochiexists528/ace-music-v1-flash-mlx-q8

## Resumen

ACE Music v1 Flash MLX phone set es una conversión cuantizada del modelo de generación de música a partir de texto ACE Music v1 Flash, publicada por el usuario mochiexists528 y orientada a ejecutarse en iPhone mediante MLX Swift. El modelo original lo desarrolla ACE Music (TimeDomain, Inc.) y esta copia redistribuye los pesos convertidos a formato MLX con cuantización de 4 y 8 bits para reducir el tamaño a unos 3,8 GB (4,0 GB con el drafter opcional).

La relevancia de esta ficha radica en que demuestra la viabilidad de generar canciones de 30 segundos en un dispositivo móvil de consumo (iPhone con 12 GB de RAM) en 47 segundos, con un pico de memoria de 2,0 GB, manteniendo una paridad numérica muy alta con la referencia Python del publicador. Es un caso práctico de destilación de un pipeline multimodal complejo (language model + DiT + decodificador de audio) a un entorno de inferencia local en iOS.

La arquitectura combina un language model Qwen3.5 2B en bucle, un backbone DiT, encoders de prompt y letra, un decodificador de audio y un modelo borrador opcional (DSpark) para decodificación especulativa. La licencia es la ACE Music v1 Flash Community License, que no es open source y restringe el uso comercial en apps centradas en generación musical.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal: language model Qwen3.5 2B en bucle + backbone DiT + encoders de prompt y letra + decodificador de audio + drafter DSpark opcional |
| Parametros totales | no disponible (tamano del repo 4,3 GB; pesos convertidos ~3,8 GB, ~4,0 GB con drafter) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit group 64 (LM, encoders, drafter), MLX 8-bit group 64 (DiT), float16 (decodificador de audio) |
| Idiomas soportados | no disponible |
| Licencia | ace-music-v1-flash-community-license (no open source) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El pipeline está compuesto por varias piezas encadenadas. El language model es un Qwen3.5 2B que opera en bucle (loop pass) para producir la representación musical; el backbone DiT (Diffusion Transformer) genera los latentes de audio; dos encoders procesan el prompt de texto y la letra; y un decodificador de audio convierte los latentes en señal de audio. Opcionalmente se incluye un modelo borrador DSpark para decodificación especulativa, cuyas tablas de vocabulario (`embed_tokens`, `lm_head`, `markov_head.*`) se recortaron a las 32.770 filas de la etapa musical más la fila de máscara, registradas como `stage_rows` (233 MB frente a 2,9 GB del vocabulario completo).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La innovación técnica destacable de esta conversión es la cuantización selectiva: el DiT se mantiene en 8 bits porque una versión de 4 bits mostraba deriva audible (la comprobación de cuantización reporta una diferencia de 0,19–0,26 dB log-mel frente a los renders en bf16), mientras que el LM y los encoders bajan a 4 bits. El decodificador de audio pasa de float32 a float16. Todos los ficheros de pesos se convirtieron y reagruparon para el loader de acestep-swift.

## Capacidades

- Generación de música a partir de texto (text-to-music) y con letra.
- Generación de canciones de 30 segundos en dispositivo móvil.
- Ejecución local en iOS mediante MLX Swift, sin depender de la nube.
- Decodificación especulativa opcional mediante el drafter DSpark.
- Control del número de pasadas del language model en bucle (loop depth).
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio de entrada en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Generación de música en apps móviles iOS: el modelo se integra con MLX Swift y produce una canción de 30 segundos en 47 segundos en un iPhone de 12 GB de RAM, con 2,0 GB de pico de memoria, lo que permite ofrecer generación musical offline sin servidor.
- Prototipado de bandas sonoras para vídeo o juegos: un editor de vídeo o un juego puede generar pistas cortas a partir de un prompt de texto en el propio dispositivo, aprovechando la exención de la licencia para productos cuyo propósito principal no es la generación musical (§4.3(a)).
- Investigación en inferencia local de modelos generativos de audio: el pipeline sirve como referencia reproducible de cuantización selectiva (4-bit LM, 8-bit DiT, fp16 decoder) con métricas de paridad frente a la referencia Python del publicador.
- Evaluación de decodificación especulativa en dispositivos móviles: el drafter DSpark permite medir el compromiso entre velocidad (50 → 62-65 tokens/s a loop depth 2) y memoria (221 MB) frente a la ejecución sin drafter (99 tokens/s a loop depth 1).
- Demos educativas de generación musical: la licencia exige mostrar el texto "ACE Music" enlazado a acemusic.ai en la página "acerca de" y en la ficha de la tienda, lo que encaja en aplicaciones demostrativas y formativas.
- Asistentes o herramientas creativas multimodales: un asistente que incorpore generación musical puntual como función secundaria queda exento de la necesidad de licencia escrita adicional según §4.3(a).
- Benchmarking de cuantización de DiT: el modelo documenta que el DiT en 4 bits presenta deriva audible, lo que lo convierte en un caso de estudio para decidir precisiones por componente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se reportan métricas internas de paridad y rendimiento del autor:

| Metrica | Valor |
|---|---|
| Paridad top-1 de tokens frente a referencia MLX Python | 17/17 |
| Similitud coseno de encoders de texto | 0,9999 |
| L2 relativo de latentes DiT | 0,0095 |
| SNR del decodificador | 48 dB |
| Diferencia log-mel DiT 8-bit vs bf16 | 0,19–0,26 dB |
| Tiempo de generación en iPhone (iPhone19,4, 12 GB) | 47 s para canción de 30 s |
| Pico de memoria en iPhone | 2,0 GB |
| Throughput con drafter a loop depth 2 | 50 → 62-65 tokens/s (mejora 24-31%) |
| Throughput sin drafter a loop depth 1 | 99 tokens/s |
| Memoria del drafter | 221 MB |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: alrededor de 2,0 GB de pico en iPhone con un modelo residente a la vez; el repo completo ocupa 4,3 GB en disco (3,8 GB de pesos, 4,0 GB con drafter).
- GPU recomendadas: Apple Silicon (iPhone19,4 con 12 GB de RAM medido); no se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en consumer GPU: sí, en hardware Apple Silicon con al menos 12 GB de memoria unificada; no se especifican otros dispositivos.
- Opciones de despliegue: MLX Swift (iOS) y MLX Python como referencia del publicador; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 47 s para una canción de 30 s en iPhone19,4; 99 tokens/s a loop depth 1 sin drafter y 62-65 tokens/s a loop depth 2 con drafter.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única referencia directa es el modelo original del que deriva:

| Modelo | Precision | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| ACE-Music/ACE-Music-V1-Flash (original) | bf16 (LM, DiT, encoders), float32 (decoder) | no disponible | ace-music-v1-flash-community-license | Hugging Face |
| mochiexists528/ace-music-v1-flash-mlx-q8 (esta ficha) | MLX 4-bit LM/encoders, 8-bit DiT, fp16 decoder | ~3,8 GB (~4,0 GB con drafter) | ace-music-v1-flash-community-license | Hugging Face |

## Limitaciones y advertencias

- La licencia no es open source: es la ACE Music v1 Flash Community License, con obligaciones de atribución ("ACE Music" enlazado a acemusic.ai en la página "acerca de" y en la ficha de la tienda, §3).
- Ofrecer el modelo en una app centrada en generación musical, o como API o servicio de generación musical, requiere una licencia escrita separada de TimeDomain, Inc., con independencia de los ingresos (§4.3).
- El uso comercial con ingresos anuales superiores a 500.000 USD requiere licencia separada (§4.2).
- Obligación de vincular a los usuarios a la Acceptable Use Policy (§5.2) y prohibición de usar las salidas para entrenar otros modelos (§5.3).
- La cuantización de 4 bits del DiT produce deriva audible, por lo que el autor la descarta y mantiene el DiT en 8 bits; no debe rebajarse esa precisión sin validación auditiva.
- El drafter DSpark solo aporta ganancia a partir de loop depth 2; a loop depth 1 la ejecución sin drafter es más rápida (99 frente a 62-65 tokens/s).
- El modelo está pensado para un modelo residente a la vez en memoria; la concurrencia de varios componentes puede exceder el presupuesto de memoria del dispositivo.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingüe en prompts o letras.
- Longitud de contexto: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mochiexists528/ace-music-v1-flash-mlx-q8
- Modelo base: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Sitio del publicador: https://acemusic.ai
- MLX Swift: https://github.com/ml-explore/mlx-swift
