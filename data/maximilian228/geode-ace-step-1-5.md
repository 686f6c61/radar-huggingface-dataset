# Maximilian228/Geode-ACE-Step-1.5

## Resumen

Geode-ACE-Step-1.5 es una conversión del modelo de generación musical ACE-Step 1.5 (desarrollado por ACE Studio y StepFun) para Geode, una aplicación Android que ejecuta modelos de forma totalmente local en el teléfono. El modelo convierte texto (letra, estilo y metadatos musicales) en audio estéreo a 48 kHz, ejecutando en el dispositivo tanto la planificación de la canción como el proceso de difusión y la decodificación de audio, sin enviar datos a ningún servidor.

La arquitectura es un pipeline compuesto por un planificador LM de 1,7B a 5 Hz (con decodificación restringida), el codificador de caption Qwen3-Embedding-0.6B, una pila de condiciones (codificadores de letra y timbre, proyección de texto, detokenizador 5 Hz y FSQ), un DiT de difusión y un decodificador de audio VAE de latent 25 Hz a estéreo 48 kHz. El autor publica los pesos cuantizados (planificador Q4X/Q8, DiT int8 r8, codificadores en 16 bits) en una serie de paquetes descargables desde el hub de modelos de la app.

Su relevancia radica en que demuestra generación musical de calidad en hardware de consumo móvil: en un Snapdragon 8 Elite se generan canciones de 30 segundos en 50-78 segundos, con licencia MIT que permite uso comercial de las canciones. El repo ocupa 23 GB por incluir variantes CPU, GPU y NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multimodal: LM planificador 5 Hz (1,7B) + codificador de texto Qwen3-Embedding-0.6B + DiT de difusion + decodificador VAE (latent 25 Hz a audio 48 kHz estereo) |
| Parametros totales | No disponible de forma agregada (planificador 1,7B; Qwen3-Embedding-0.6B; tamano de DiT no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Planificador: Q4X (GPTQ secuencial, 4 bits con 2 bits extra en algunas matrices) y Q8 opcional; DiT: int8 r8 con escalas por bloque y bf16/fp16 opcional; codificador de caption y decodificador de audio: 16 bits |
| Idiomas soportados | No disponible (la calibracion del planificador incluye canciones en ingles, ucraniano y 9 idiomas mas, ademas de instrumentales) |
| Licencia | MIT (las canciones generadas pueden usarse comercialmente); Qwen3-Embedding-0.6B bajo Apache 2.0 |
| Formato de pesos | Binarios propietarios de Geode (`*.bin`) con manifiesto `geode.json` (tamanos y SHA-256); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune/conversión de ACE-Step 1.5 y su variante SFT (`ACE-Step/Ace-Step1.5`, `ACE-Step/acestep-v15-sft`, `ACE-Step/acestep-5Hz-lm-1.7B`, `Qwen/Qwen3-Embedding-0.6B`). El pipeline consta de: (1) un codificador de caption basado en Qwen3-Embedding-0.6B en bf16; (2) una pila de condición con codificadores de letra y timbre, proyección de texto, detokenizador 5 Hz y FSQ; (3) un LM planificador de 1,7B que genera el plan de la canción y códigos de audio a 5 Hz con decodificación restringida (tablas FSM) y muestreo a temperatura 0,85, CFG 2 y top-p 0,9; (4) un DiT de difusión ejecutado con 50 pasos y CFG 7 con APG (shift 3) en la variante SFT, o 8 pasos sin CFG en la variante turbo; y (5) un VAE decodificador de latents a 25 Hz a audio estéreo de 48 kHz en fp16.

El autor no ha entrenado el modelo desde cero: ha convertido y cuantizado los checkpoints originales para el motor de Geode. La cuantización del planificador se realizó con GPTQ secuencial (2026-11-23, 30 canciones de calibración), lo que reduce la divergencia KL frente a los pesos de 16 bits de 0,2391 a 0,1944 y aumenta la coincidencia del top token de 82,5% a 83,8%. Los datos de entrenamiento originales (número de tokens, composición, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de música completa a partir de texto, con letra, estilo e indicaciones musicales.
- Planificación automática de la estructura de la canción mediante el LM de 5 Hz con decodificación restringida.
- Generación de instrumentales (contempladas en la calibración del planificador).
- Salida de audio estéreo a 48 kHz mediante el decodificador VAE.
- Integración en chat: desde Geode 0.10.9 el modelo de chat de la app puede escribir la letra y el estilo, y el agente puede generar una canción a petición en una conversación.
- Ejecución en CPU, GPU o NPU del dispositivo (selección automática en Geode), incluyendo aceleración NPU en Snapdragon desde Geode 0.10.39.
- Modos de precisión configurables: difusión por defecto int8 r8, o fp16 "más exacta", y planificador Q4X o Q8.
- No se documentan capacidades de visión, tool calling ni agentes autónomos más allá de la integración en el chat de Geode.

## Casos de uso

- Creación musical en el móvil sin conexión: un usuario describe una idea y obtiene una canción completa generada localmente en su teléfono; es adecuado porque todo el pipeline (planificador, DiT y decodificador) corre en el dispositivo, sin enviar datos a la nube.
- Prototipado rápido de canciones para músicos y productores: en un Snapdragon 8 Elite se produce una pista de 30 segundos en 50-78 s y una de 150 segundos en 150-283 s, suficiente para iterar sobre letras y estilos.
- Generación de bandas sonoras para vídeo o contenido corto con fines comerciales: la licencia MIT permite usar las canciones generadas comercialmente, algo relevante frente a modelos de música con licencias restrictivas.
- Aplicaciones de karaoke o entretenimiento: el modelo acepta letra y estilo como entrada y produce audio vocal completo; puede integrarse en apps donde el usuario escribe su propia letra.
- Generación de música personalizada en dispositivos sin conectividad, como entornos rurales, transporte o zonas con restricciones de red, gracias a la inferencia 100% on-device.
- Integración en asistentes conversacionales de Android: mediante el chat de Geode y su agente, un usuario puede pedir una canción dentro del flujo de conversación, combinando el modelo de chat con la generación musical local.
- Experimentación en investigación sobre TTS y audio generativo en móvil: los packs NPU y la cuantización Q4X/int8 con tablas publicadas permiten estudiar el equilibrio entre precisión ylatencia en un Snapdragon 8 Elite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor sí reporta mediciones de rendimiento en dispositivo real (RedMagic 10 Pro, Snapdragon 8 Elite, presupuesto de memoria de 7 GB, modo Auto, 2026-11-21): 30 segundos de canción en unos 50 s con la variante turbo y 78 s con ACE-Step 1.5 (sft); 150 segundos de canción en 150 s y 283 s respectivamente. En NPU (Snapdragon 8 Elite, Geode 0.10.39 en adelante) la variante sft de 30 s tarda 34-37 s frente a 55 s anteriores; el pack NPU completo tarda 35 s en una ejecución.

## Requisitos de hardware

- Inferencia pensada para dispositivos Android con Snapdragon (medido en Snapdragon 8 Elite con presupuesto de memoria de 7 GB); no se documentan requisitos de VRAM de escritorio.
- Descargas por paquete (hub de modelos de Geode): `acestep-1.5/` 4,99 GiB (más extra opcional Q8 de 1,84 GiB); `acestep-1.5-sft/` 1,71 GiB (más extra fp16 de 2,62 GiB); `acestep-1.5-npu/` 2,08 GiB; `acestep-1.5-sft-npu/` 1,96 GiB; `acestep-1.5-sft-npu-whole/` 6,02 GiB.
- Compatibilidad de NPU: solo en versiones de Snapdragon soportadas por el motor de Geode 0.10.39 o posteriores; el autor indica que las mediciones NPU se hicieron únicamente en Snapdragon 8 Elite.
- Aceleración seleccionable por etapa: cada etapa (planificador, codificadores, DiT y decodificador) puede ejecutarse en CPU, GPU o NPU.
- Compatibilidad con GPU de escritorio (A100, H100, RTX 4090) o frameworks estándar (vLLM, llama.cpp, Ollama, TGI): no disponible; los pesos están en formato propietario de Geode.
- Actualizaciones incrementales en Geode 0.10.13+ (solo archivos cambiados) y actualización in-place desde 0.10.15 cuando falta espacio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Geode-ACE-Step-1.5 | Planificador 1,7B + DiT + VAE (total no disponible) | No disponible | On-device Android (CPU/GPU/NPU) | MIT (Apache 2.0 en Qwen3-Embedding) | HF + app Geode |
| ACE-Step 1.5 (original, ACE Studio/StepFun) | No disponible | No disponible | Servidor/escritorio (no verificado) | MIT segun el autor | GitHub / HF |
| Geode-ACE-Step-1.5-turbo (mismo autor) | Mismo pipeline, DiT turbo (8 pasos) | No disponible | On-device Android | MIT | HF |
| Modelos de musica propietarios (Suno, Udio, etc.) | No disponible | No disponible | Nube | Propietaria/restrictiva | Servicios comerciales |

No hay datos de rendimiento publicados que permitan comparar los tres modelos open source entre sí más allá de los tiempos de generación medidos en el dispositivo.

## Limitaciones y advertencias

- Los pesos están en formato propietario de Geode (`*.bin` + `geode.json`), por lo que no son utilizables directamente con runtimes estándar como transformers, llama.cpp o vLLM.
- La cuantización (Q4X en el planificador, int8 r8 en el DiT) introduce pérdida de fidelidad respecto a los pesos originales; el autor reporta una KL de 0,1944 y 83,8% de coincidencia del top token en el planificador, por lo que no es equivalente bit a bit al modelo original.
- El rendimiento NPU está medido solo en Snapdragon 8 Elite y requiere Geode 0.10.39 o superior; otros chips pueden degradar a CPU/GPU con latencias muy superiores.
- El presupuesto de memoria del dispositivo (7 GB en la medición) condiciona la longitud máxima de canción y la viabilidad de los paquetes más grandes (6,02 GiB el pack NPU completo).
- Los idiomas soportados no están documentados explícitamente; la calibración menciona inglés, ucraniano y 9 idiomas más, pero no se garantiza cobertura para castellano u otros idiomas en letras y estilos.
- No se han publicado benchmarks objetivos, por lo que la calidad musical solo puede evaluarse mediante escucha subjetiva.
- El modelo base ACE-Step 1.5 se cita con arXiv 2602.00744; los detalles de entrenamiento, datos y sesgos del modelo original no están disponibles en esta información.
- Uso comercial permitido por la licencia MIT, pero el codificador de caption Qwen3-Embedding-0.6B está bajo Apache 2.0; debe revisarse el archivo NOTICE del repositorio.
- Autor con 0 descargas y 0 likes en el momento de la ficha: el modelo no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Maximilian228/Geode-ACE-Step-1.5
- Variante turbo: https://huggingface.co/Maximilian228/Geode-ACE-Step-1.5-turbo
- Modelo base ACE-Step 1.5 (GitHub): https://github.com/ace-step/ACE-Step-1.5
- Organización ACE-Step en Hugging Face: https://huggingface.co/ACE-Step
- Geode en Google Play: https://play.google.com/store/apps/details?id=xyz.tifu.geode
- Sitio web de Geode: https://geode.tifu.xyz
- Paper de ACE-Step 1.5: arXiv 2602.00744 (referenciado en la model card)
