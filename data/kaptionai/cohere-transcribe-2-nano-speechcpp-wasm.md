# kaptionai/cohere-transcribe-2-nano-speechcpp-wasm

## Resumen

Cohere Transcribe 2 Nano es un modelo de reconocimiento automático del habla (ASR) desarrollado por Cohere, publicado bajo licencia Apache 2.0. El repositorio que nos ocupa, `kaptionai/cohere-transcribe-2-nano-speechcpp-wasm`, es una redistribución cuantizada de esos pesos en formato GGUF compatible con speech.cpp, preparada por Kaption para su ejecución en el navegador mediante WebAssembly y WebGPU. No se trata de un modelo nuevo, sino de un empaquetado orientado a inferencia en dispositivo (on-device) de un modelo de 455,9 millones de parámetros.

El modelo resuelve la transcripción de audio de 16 kHz mono en 14 idiomas, con un enfoque claro hacia mensajes de voz cortos y aplicaciones de cliente. Su relevancia actual radica en que demuestra que un ASR de calidad razonable puede ejecutarse íntegramente en el navegador: la versión Q8_0 ocupa unos 493 MB y la Q5_K unos 323 MB, con un heap en torno a 0,38-0,59 GB según la variante y el backend.

La arquitectura subyacente no se detalla en la información disponible; lo que sí se especifica es el proceso de cuantización, las mediciones de rendimiento en hardware concreto (Intel i5-8365U y Apple M4 Pro) y las limitaciones observadas en idiomas como el chino con cuantizaciones agresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; pesos redistribuidos en formato speech.cpp GGUF) |
| Parametros totales | 455.945.095 (455,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits) y Q5_K (5 bits, K-quant) |
| Idiomas soportados | en, fr, de, it, es, pt, nl, pl, el, ar, ja, zh, ko, vi (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (speech.cpp, revision 2ed21e9) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base `CohereLabs/cohere-transcribe-2.0-nano` (revision `5c711e69110b7a9759876fe2e1ad4d831ab7bdc8`). Lo que sí se documenta es el pipeline de conversión: los pesos originales fueron convertidos a GGUF por `sakasegawa/cohere-transcribe-2.0-nano-GGUF` (revision `4155e4a616703c5ca9c62e75b3fb73c12abaaecf`), generando los ficheros `cohere-transcribe-456M-v2.0-Q8_0.gguf` y `cohere-transcribe-456M-v2.0-Q5_K.gguf`, que este repositorio redistribuye sin cambios de contenido.

La innovación técnica relevante no está en el entrenamiento, sino en la optimización de inferencia: Kaption ha implementado kernels SIMD para WebAssembly (SIMD128 estándar y relaxed SIMD) que descomprimen una sola vez los bloques Q4_K/Q5_K, además de una build optimizada para WebGPU. Se indica que Q8_0 dispone de kernels SIMD rápidos en WebAssembly, mientras que los K-quants requieren el runtime más reciente. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio de 16 kHz mono.
- Transcripción en 14 idiomas: inglés, francés, alemán, italiano, español, portugués, neerlandés, polaco, griego, árabe, japonés, chino, coreano y vietnamita.
- Acepta la indicación del idioma de la conversación cuando la aplicación lo conoce, lo que mejora la precisión según la model card.
- Ejecución en dispositivo: WebAssembly (SIMD128 y relaxed SIMD) y WebGPU en el navegador.
- Orientado a mensajes de voz cortos (por ejemplo, notas de voz de WhatsApp).
- No se documentan capacidades de tool calling, agentes, visión, audio generation ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de notas de voz en extensiones de navegador: el modelo Q8_0 se carga en un runtime WebAssembly con unos 0,59 GB de heap y transcribe audio de 16 kHz directamente en el equipo del usuario, sin enviar datos a un servidor.
- Aplicaciones de mensajería con privacidad por diseño: al ejecutarse on-device, el audio no abandona el dispositivo, lo que encaja con el tratamiento de conversaciones personales.
- Transcripción multilingüe en atención al cliente: con 14 idiomas y la posibilidad de pasar el idioma de la conversación, puede cubrir interacciones en español, portugués, francés o alemán dentro de una misma herramienta.
- Despliegue en equipos de gama baja: con Q5_K se midieron 7,4x tiempo real en un Intel i5-8365U con 4 hilos y un heap de 0,38-0,46 GB, lo que permite funcionar en portátiles sin GPU dedicada.
- Aceleración por WebGPU en equipos Apple: en un M4 Pro se midieron 34x tiempo real con 4 hilos en CPU y 62x con WebGPU, adecuado para transcripción casi instantánea de mensajes cortos.
- Integración en应用 de escritorio: la model card menciona una app de escritorio de Kaption que usa el mismo modelo, lo que permite reutilizar los mismos pesos entre navegador y escritorio.
- Procesamiento por lotes de audio corto en local: para pipelines que necesiten transcribir muchos clips pequeños sin depender de API externas, la variante Q5_K reduce el tamaño a 323 MB.

## Benchmarks y rendimiento

Los datos publicados son mediciones de rendimiento y calidad de transcripción del autor del repositorio, no benchmarks estándar de la literatura:

| Metrica | Q8_0 | Q5_K |
|---|---|---|
| Tamano del fichero | 493.259.520 bytes (~493 MB) | 323.258.208 bytes (~323 MB) |
| RTF (Intel i5-8365U, 4 hilos) | 0,224 | 7,4x tiempo real |
| Heap en navegador | ~0,59 GB | ~0,38-0,46 GB |
| WER (conjunto EN/ES/PT de 61 clips) | 5,24 | 5,28 |
| WER (conjunto EN/ES/PT de 12 clips) | no disponible | 4,69 |
| Rendimiento en Apple M4 Pro | no disponible | 34x tiempo real (4 hilos CPU), 62x con WebGPU |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo ASR.

## Requisitos de hardware

- VRAM/RAM: no requiere GPU dedicada; el heap en navegador medido es de ~0,59 GB para Q8_0 y ~0,38-0,46 GB para Q5_K.
- CPU: se midió en un Intel i5-8365U de 8.ª generación con 4 hilos, lo que indica que funciona en portátiles convencionales.
- GPU: WebGPU acelera la inferencia (62x tiempo real en Apple M4 Pro); no se documentan requisitos mínimos de GPU.
- Cabe en GPU de consumo: sí, por tamaño (menos de 0,5 GB de pesos), aunque la información no detalla despliegues en CUDA.
- Opciones de despliegue: speech.cpp (revision 2ed21e9), runtime WebAssembly de Kaption, build WebGPU de Kaption y, por los ficheros GGUF, potencialmente otras herramientas compatibles con GGUF; no se confirma compatibilidad con llama.cpp, vLLM, TGI u Ollama.
- Latencia y throughput: RTF 0,224 en Q8_0 con 4 hilos en i5-8365U; 7,4x tiempo real en Q5_K en el mismo equipo; 34x y 62x en M4 Pro según backend.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia interna, el propio repositorio menciona la variante para CPU `kaptionai/cohere-transcribe-2-nano-speechcpp-cpu`, con un fichero Q5_K byte a byte idéntico, y el modelo base sin cuantizar `CohereLabs/cohere-transcribe-2.0-nano`. No se aportan datos de otros modelos ASR de la competencia (Whisper, etc.) en la información disponible.

## Limitaciones y advertencias

- Solo cubre 14 idiomas; otros idiomas producen texto incorrecto según la model card.
- En chino, los decodificadores de 4 bits medidos entraban en bucles sobre notas de voz reales (tasa de error de caracteres del 168 % frente al 57 % a 8 bits); los encoders de 3 bits pierden significado en chino y en notas muy cortas.
- Las builds de este repositorio mantienen el decodificador a 5 bits o más, pero aun así se esperan tasas de error en chino algo superiores a las del modelo a plena precisión.
- Se recomienda limitar la longitud de salida por segundo de audio y cortar bucles de n-gramas repetidos; Kaption aplica ambas medidas en su aplicación.
- No está pensado para transcripción crítica para la seguridad ni para identificación de hablantes.
- Riesgo de alucinación y de repeticiones en cuantizaciones bajas, especialmente en idiomas no latinos.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara no estar afiliado a Cohere; conviene revisar la model card del modelo base para restricciones adicionales.
- No se documentan sesgos específicos ni evaluación de equidad en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kaptionai/cohere-transcribe-2-nano-speechcpp-wasm
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversión GGUF de referencia: https://huggingface.co/sakasegawa/cohere-transcribe-2.0-nano-GGUF
- Variante para CPU de Kaption: https://huggingface.co/kaptionai/cohere-transcribe-2-nano-speechcpp-cpu
- speech.cpp: https://github.com/nyosegawa/speech.cpp
