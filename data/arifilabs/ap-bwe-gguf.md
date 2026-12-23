# ArifiLabs/AP-BWE-GGUF

## Resumen

AP-BWE-GGUF es la conversion a formato GGUF del modelo AP-BWE (amplitude-phase bandwidth extension), desarrollado originalmente por Ye-Xin Lu et al. y empaquetado por ArifiLabs. Se trata de un extensor de ancho de banda de voz basado en una arquitectura dual-path ConvNeXt v2 que procesa amplitud y fase, capaz de restaurar audio de banda estrecha (8, 16 o 24 kHz) hasta 48 kHz sin el ruido tipico de los modelos de difusion generativos.

La aportacion clave de este repositorio es triple: los tres checkpoints ajustados por tasa de muestreo (`8k->48k`, `16k->48k`, `24k->48k`) estan disponibles como GGUFs `Q8_0` de solo 33,8 MiB cada uno, se ejecutan en C++20 puro con backend `ggml-vulkan` a velocidades verificadas de 26x a 34x tiempo real, y soportan tanto TTS mono como audio estereo de canales independientes. Esta validado en `llama-voice.cpp v0.7.3` con 30,35x tiempo real en GPU y 10,50x en CPU.

Es relevante ahora porque permite ampliar audio de voz de forma determinista (correlacion reportada de 0,9998) sin dependencias de Python ni de entornos de difusion, lo que facilita su integracion en pipelines de produccion ligeros y despliegue en servidores modestos o incluso en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-path ConvNeXt v2 (extension de ancho de banda de amplitud y fase) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; tamano de repo 0,1 GB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de audio-to-audio, no de texto) |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion publicada) |
| Idiomas soportados | No disponible (el procesamiento de voz es independiente del idioma) |
| Licencia | MIT (pesos); runtime y scripts de conversion bajo MITNC-1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

AP-BWE es un extensor de ancho de banda (bandwidth extension / super-resolucion de audio) que combina una arquitectura dual-path ConvNeXt v2 con modelado separado de amplitud y fase. El modelo recibe una senal de voz de banda estrecha (8, 16 o 24 kHz) y reconstruye la banda de alta frecuencia hasta los 48 kHz. El enfoque dual-path permite procesar las componentes de amplitud y fase de forma independiente, lo que evita las distorsiones de fase tipicas de los extensores convencionales.

No se han publicado en la informacion disponible los detalles del entrenamiento (numero de tokens, composicion del dataset, horas de audio, si hubo tecnicas de refinamiento como RLHF/DPO, que no aplican a un modelo de audio). La innovacion tecnica destacable es que los tres checkpoints estan ajustados por tasa de muestreo de entrada y se ofrecen en GGUFs de 33,8 MiB ejecutables en C++20 puro con `ggml-vulkan`, incluyendo soporte para audio estereo de canales independientes y correlacion reportada de 0,9998 frente a la referencia.

## Capacidades

- Extension de ancho de banda de voz de 8 kHz, 16 kHz o 24 kHz a 48 kHz segun el checkpoint seleccionado.
- Restauracion determinista de audio sin ruido de difusion, apta para pipelines de produccion.
- Procesamiento de audio mono y estereo (canales independientes).
- Integracion en runtime C++20 nativo sin dependencias de Python.
- Aceleracion por GPU mediante backend `ggml-vulkan` y ejecucion en CPU.
- Distribucion en GGUFs compactos (33,8 MiB cada uno) con checksums SHA-256 publicados.
- Soporte para audio-to-audio como tarea principal (`pipeline_tag: audio-to-audio`).
- No incluye capacidades de texto, vision, tool calling ni agentes (no aplican a este tipo de modelo).

## Casos de uso

- Mejora de locuciones TTS: usar `ap-bwe-24k-48k-q8_0.gguf` para convertir audio de TTS de 24 kHz (Kokoro, OmniVoice, Qwen3-TTS, Breeze-TTS-2, Reverb-TTS) a 48 kHz, obteniendo voz mas nitida sin artefactos de diffussion.
- Restauracion de grabaciones telefonicas: `ap-bwe-8k-48k-q8_0.gguf` permite recuperar audio de 8 kHz procedente de VoIP, radio o llamadas telefonicas y ampliarlo a 48 kHz para archivo o transcripcion de mayor calidad.
- Limpieza de microfonos de 16 kHz en videollamadas: `ap-bwe-16k-48k-q8_0.gguf` aplicado a capturas de mics 16 kHz (STT, conferencias, streaming) produce senal a 48 kHz compatible con cadenas de ingestas profesionales.
- Pipeline de podcasting o grabacion en produccion: procesado por lotes en C++20 o con `llama-voice-cli` para normalizar todos los ficheros a 48 kHz antes del mastering, con estereo de canales independientes.
- Procesado en tiempo real en el borde: gracias a 26-34x tiempo real en GPU y 10,50x en CPU, se puede usar en streaming de voz de baja latencia o en dispositivos sin GPU dedicada.
- Restauracion de archivos historicos: recuperacion de locuciones de radio o archivos digitalizados en 8 o 16 kHz para darles un ancho de banda de 48 kHz util en produccion audiovisual.
- Integracion en backend C++ de un asistente de voz: el runtime `llama-voice.cpp` permite embeber la extension de banda sin Python, adecuado para apps de escritorio o servicios ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en el formato habitual (MMLU, HumanEval, etc.), al no tratarse de un modelo de lenguaje. La model card reporta metricas de rendimiento propias de la inferencia:

| Metrica | Valor |
|---|---|
| Velocidad tiempo real (GPU, llama-voice.cpp v0.7.3) | 30,35x RT |
| Velocidad tiempo real (CPU, llama-voice.cpp v0.7.3) | 10,50x RT |
| Rango de velocidad declarado | 26x-34x RT |
| Correlacion con la referencia | 0,9998 |
| Tamano por checkpoint (Q8_0) | 33,8 MiB |
| Consumo de VRAM en CPU | 0 MiB |

## Requisitos de hardware

- VRAM estimada: practicamente nula para los pesos (33,8 MiB por checkpoint); en GPU la carga es minima.
- GPU recomendadas: cualquier GPU con soporte Vulkan (backend `ggml-vulkan`); no se especifican modelos concretos, aunque por el tamano es adecuado para iGPUs y GPUs de consumo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con Vulkan; tambien funciona en CPU.
- Opciones de despliegue: `llama-voice-cli` (runtime oficial C++20 de ArifiLabs), librerias basadas en `ggml-vulkan`; no se indica soporte para vLLM, Ollama o TGI, que son runtimes para modelos de lenguaje.
- Latencia y throughput estimados: 30,35x tiempo real en GPU y 10,50x en CPU verificados en `llama-voice.cpp v0.7.3`.
- Almacenamiento: ~0,1 GB para los tres GGUFs.
- Memoria del sistema: despreciable en relacion con otros modelos de audio, al ser pesos muy compactos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AP-BWE-GGUF (ArifiLabs) | Extensor de ancho de banda determinista | 33,8 MiB Q8_0 | 26-34x RT (GPU), 10,50x RT (CPU) | MIT (pesos) | GGUF en Hugging Face |
| Overtone-GGUF (mismo autor) | Extensor generativo con "brillo" de estudio | No disponible | No disponible | No disponible | GGUF en Hugging Face (mencionado en model card) |
| AP-BWE original (yxlu-0102) | Extensor de ancho de banda en Python | No disponible | No disponible | MIT | Repositorio GitHub |
| Extensores generativos tipo difusion | Generativos | No disponible | No disponible | No disponible | No disponible |

El modelo de la comparativa con mas afinidad es Overtone-GGUF del mismo autor, orientado a un acabado mas calido y generativo sobre voces de cine; AP-BWE-GGUF prioriza fidelidad determinista sin ruido. No hay datos suficientes en la informacion disponible para una comparativa numerica completa con alternativas externas.

## Limitaciones y advertencias

- Es obligatorio emparejar el checkpoint con la tasa de muestreo de entrada: usar `16k` sobre audio de 24 kHz introduce aspereza en la banda 8-12 kHz, segun la propia model card.
- Al ser un extensor de banda estrecha, el modelo reconstruye informacion de alta frecuencia que no estaba presente en la senal original; puede introducir artefactos perceptuales en casos extremos.
- El recuento de parametros no esta verificado y no se han publicado detalles del entrenamiento, dataset ni composicion de datos; el rendimiento fuera de las condiciones de evaluacion puede variar.
- No se documentan sesgos por idioma, aunque el modelo no es dependiente del idioma de forma declarada; no hay datos sobre degradacion en idiomas no representados en el entrenamiento.
- Riesgo de alucinacion en el sentido perceptual: aunque el modelo esta disenado para no anadir ruido tipo difusion, la reconstruccion puede generar contenido de alta frecuencia ficticio en silencios o transiciones.
- El runtime y scripts de conversion estan bajo `MITNC-1.0`, distinta de la licencia MIT de los pesos; conviene revisar las restricciones comerciales de esa licencia antes de un uso en produccion.
- No esta soportado oficialmente por runtimes populares como vLLM, Ollama o TGI; el despliegue se limita a `llama-voice.cpp` o integraciones propias sobre `ggml-vulkan`.
- La validacion de rendimiento se ha realizado sobre `llama-voice.cpp v0.7.3`; los numeros de velocidad no pueden extrapolarse a otros backends sin medir.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/AP-BWE-GGUF
- Repositorio original AP-BWE: https://github.com/yxlu-0102/AP-BWE
- Runtime llama-voice.cpp (v0.7.3): https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador en vivo de audio: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space de showcase: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Coleccion de Voice GGUFs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
