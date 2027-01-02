# AXERA-TECH/Qwen3-TTS-1.7B-AX8860-llama.cpp

## Resumen

Qwen3-TTS-1.7B-AX8860-llama.cpp es un paquete de pesos y binarios para ejecutar el modelo de síntesis de voz Qwen3-TTS-12Hz-1.7B-Base (de Qwen) en la NPU de cuatro núcleos del SoC Axera AX8860, utilizando llama.cpp con el backend ggml-axera. Lo publica AXERA-TECH y su valor reside en llevar un modelo TTS de 1.700 millones de parámetros, con capacidad de clonación de voz, a hardware de borde (edge) sin GPU.

El modelo resuelve la generación de voz a partir de texto y la clonación de hablante mediante dos modos: solo con una grabación de referencia (vector x-vector) o con grabación más su transcripción (modo ICL oficial). El repositorio se actualizó el 1 de enero de 2027 e incluye kernels NPU, un binario `llama-tts` estático, scripts de ejecución y pesos en GGUF BF16.

La relevancia actual es práctica: demuestra inferencia TTS de calidad en un SoC con NPU de cuatro núcleos a RTF 0,40-0,53, con soporte para diez idiomas y un consumo de memoria reducido frente a despliegues en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-TTS-12Hz-1.7B-Base; backend llama.cpp + ggml-axera) |
| Parametros totales | 1.733.157.888 (~1,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 |
| Tipos de cuantizacion | Pesos GGUF BF16; conversion en carga a MXFP8 (talker y code predictor) y BF16 (vocodificador) |
| Idiomas soportados | zh, en, de, it, pt, es, ja, ko, fr, ru |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

No se dispone de detalles de la arquitectura interna del modelo base Qwen3-TTS-12Hz-1.7B-Base en la información proporcionada. El empaquetado de AXERA-TECH separa las piezas en dos ficheros GGUF BF16: `qwen3-tts-1.7b-bf16.gguf` (3,2 GB) con los pesos del talker, y `mmproj-qwen3-tts-1.7b-bf16.gguf` (849 MB) con el code predictor, el decodificador de códec (vocodificador), el codificador de hablante y el codificador de tokens de voz para clonación con texto de referencia.

La ejecución se apoya en cuatro kernels NPU (talker prefill, talker decode con cabeza de códec, code predictor por trama con top-k en tiempo de ejecución y vocodificador a 72 tramas por llamada) descritos en `manifest.json`. Los kernels no contienen pesos: se cargan desde los GGUF y se convierten en el momento de la carga. La decodificación usa muestreo con temperatura 0,9 y top-k 50 por defecto, con un máximo de 2000 tramas (aproximadamente 160 segundos de audio). No se dispone de información sobre datos de entrenamiento, número de tokens ni procesos de RLHF o DPO.

## Capacidades

- Síntesis de voz (texto a habla) en chino, inglés, alemán, italiano, portugués, español, japonés, coreano, francés y ruso.
- Clonación de voz en dos modos: vector de hablante (x-vector) a partir de una grabación, o modo ICL oficial con grabación y transcripción para mayor fidelidad de timbre y entonación.
- Generación de audio en tramas de 80 ms con un límite de 2000 tramas (~160 s) por petición.
- Integración con llama.cpp mediante el backend ggml-axera y binario estático `llama-tts`.
- Codificación de la grabación de referencia en CPU (no en NPU).
- No se documenta tool calling, soporte de agentes, visión, matematicas ni capacidades multimodal más allá de la voz.

## Casos de uso

- Sistemas de megafonía y avisos en dispositivos de borde: el modelo se ejecuta íntegramente en la NPU del AX8860 con RTF 0,40-0,53, por lo que se puede generar un aviso de 27,2 s en 14,41 s sin conexión a la nube, apto para paneles, ascensores o terminales de transporte.
- Clonación de voz para accesibilidad: con una grabación breve de la persona usuaria se generan mensajes en su propia voz en uno de los diez idiomas listados, útil en comunicadores aumentativos o dispositivos lectores.
- Locuciones multilingües en kioscos y terminales de información: la opción de seleccionar idioma por argumento (`zh en de it pt es ja ko fr ru`) permite ofrecer avisos en la lengua del visitante sin modelos separados.
- Generación de pistas de audio para contenido formativo: con el modo ICL (grabación más transcripción) se produce una voz más próxima a la referencia para narraciones de vídeo cortas limitadas a unos 160 s por petición.
- Pruebas de audio sintético para investigación en TTS en dispositivos empotrados: reproduce en un SoC sin GPU una configuración comparable a la de Qwen3-TTS-1.7B ejecutada en escritorio con llama.cpp, útil para validar cuantizaciones MXFP8 en NPU.
- Audioguías y guías turísticas en local: con la grabación de referencia incluida en el dispositivo y la conversión de pesos en carga (una sola vez por proceso), se pueden sintetizar locuciones largas encadenando peticiones de hasta 2000 tramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Rendimiento de inferencia medido por el autor (AX8860, SDK V0.5.1, NPU de 4 cores):

| Item | Resultado |
|---|---|
| Sintesis de 27,2 s de audio en chino | 14,41 s (RTF 0,53) |
| Sin contar la primera conversion del vocodificador | RTF 0,40; 32 ms por trama de 80 ms |
| NPU: code predictor / talker decode por trama | 7,8 ms / 8,1 ms |
| Carga y conversion de pesos (una vez por proceso) | ~25 s para 1,7B (~14 s para 0,6B) |
| Codificacion de referencia en CPU | ~10 s para 22 s de referencia |
| Primera sintesis (conversion del vocodificador) | ~3 s adicionales |

## Requisitos de hardware

- Hardware objetivo: SoC Axera AX8860 con NPU de cuatro núcleos y SDK V0.5.0 o superior (`cat /proc/ax_proc/version`).
- VRAM: no procede; la ejecución usa memoria del SoC. El repositorio ocupa 5,2 GB, con pesos GGUF de 3,2 GB y 849 MB.
- GPU: no se requiere. El binario `llama-tts` es estático y solo depende de `/opt/lib` y libc; se lanza con `-ngl 99 -c 4096`.
- No cabe en GPU de consumo como despliegue directo de este repositorio; los kernels son específicos para la NPU del AX8860.
- Opciones de despliegue: script `run.sh` y binario `llama-tts` con `LD_LIBRARY_PATH=/opt/lib` y `GGML_AXERA_KERNEL_DIR=<repo>/kernels`. vLLM, Ollama y TGI no están soportados en esta integración.
- Latencia y throughput estimados: 32 ms por trama de 80 ms (RTF 0,40) en estado estable; RTF 0,53 incluyendo la conversión inicial del vocodificador.

## Comparativa con modelos similares

No se han encontrado en la información proporcionada modelos comparables con datos verificables; no disponible. El único modelo emparentado citado en la documentación es Qwen3-TTS-12Hz-1.7B-Base, del que AXERA-TECH deriva estos pesos. El propio autor menciona además una variante de 0,6B en los tiempos de carga (~14 s frente a ~25 s), sin más especificaciones.

## Limitaciones y advertencias

- Requiere exclusividad sobre los cuatro núcleos NPU del AX8860; no debe ejecutarse junto a otros programas que usen la NPU.
- Contexto limitado a 4096 y top-k máximo de 50.
- La decodificación voraz (`--temp 0`) produce locuciones más largas y con más pausas; el autor recomienda el muestreo por defecto.
- La entrada de clonación ICL exige que la transcripción coincida exactamente con el audio de referencia.
- La codificación de la grabación de referencia se hace en CPU y escala con su duración (~10 s por 22 s), lo que condiciona el tiempo de respuesta total.
- El repositorio no incluye audio de referencia: la persona usuaria debe aportar una grabación wav o mp3.
- La licencia no figura en la información proporcionada; antes de uso comercial debe verificarse la licencia de Qwen3-TTS-12Hz-1.7B-Base y la del backend llama.cpp de ZHEQIUSHUI.
- No se documentan sesgos ni tasas de alucinación del sistema; la verificación de correctitud citada es mediante transcripción con Qwen3-ASR de frases de prueba en chino e inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3-TTS-1.7B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Código llama.cpp del autor (backend ggml-axera): https://github.com/ZHEQIUSHUI/llama.cpp (rama `axera-dev`, commit `6613735ce`)
