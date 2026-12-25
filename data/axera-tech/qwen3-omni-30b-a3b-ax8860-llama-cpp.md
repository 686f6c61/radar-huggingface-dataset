# AXERA-TECH/Qwen3-Omni-30B-A3B-AX8860-llama.cpp

## Resumen

AXERA-TECH/Qwen3-Omni-30B-A3B-AX8860-llama.cpp es un paquete de pesos y runtime publicado por AXERA-TECH para ejecutar el modelo multimodal Qwen3-Omni-30B-A3B-Instruct (de Qwen/Alibaba) sobre el acelerador NPU AX8860/AX8860P en Linux AArch64. No es un modelo entrenado desde cero: se trata de una conversión cuantizada en GGUF acompañada de 42 grafos de cómputo para NPU, un runtime llama.cpp adaptado y el flujo completo de generación de voz (Talker, Code Predictor y Code2Wav).

El modelo acepta texto, audio e imagen (hasta una imagen y un audio por petición) y produce texto por defecto; con la bandera `--speech` genera además respuesta hablada a 24 kHz en mono. Según la model card, el Thinker soporta una ventana unificada de 4.096 a 32.768 posiciones (por defecto 4.096) y el servidor `llama-server` admite de 1 a 16 peticiones multimodales concurrentes.

Es relevante ahora porque demuestra la ejecución de inferencia multimodal y text-to-speech sobre silicona NPU de borde con 20–23 GiB de CMM, con tasas medidas de 65,08–69,75 tok/s en decodificación de texto de una sola secuencia y un primer token de 486,3–1374,8 ms en caliente. El repositorio, de 27,5 GB y creado el 22 de diciembre de 2026, acumula 4.800 descargas y 2 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de tipo Thinking/Omni (Thinker + Talker + Code Predictor + Code2Wav), ejecutada como GGUF en llama.cpp con grafos de cálculo NPU |
| Parametros totales | 30.532.665.537 (según metadatos del Hub; el nombre indica 30B-A3B, pero los parámetros activos no están detallados) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, aunque la model card no lo confirma) |
| Longitud de contexto | 4.096–32.768 posiciones (KV pool BF16 unificado, por defecto 4.096; múltiplos de 256); Talker con capacidad de 2.048 filas |
| Tipos de cuantizacion | no disponible (el autor solo indica pesos GGUF convertidos; no detalla el esquema de cuantización) |
| Idiomas soportados | no disponible (los ejemplos de la model card están en chino; los metadatos del Hub no declaran idiomas) |
| Licencia | other (license_name: apache-2.0, heredada de Qwen/Qwen3-Omni-30B-A3B-Instruct) |
| Formato de pesos | GGUF / llama.cpp, con 42 grafos de cómputo NPU y runtime Linux AArch64 |

## Arquitectura y entrenamiento

La arquitectura sigue el diseño Omni de Qwen3: un módulo Thinker que comparte contexto unificado BF16 y se encarga del razonamiento y la salida de texto, módulos de proyección conjunta de audio y visión para integrar las entradas multimodales, y una cadena de generación de voz formada por Talker (modelo autorregresivo de unidades discretas), Code Predictor y Code2Wav (vocoder que produce PCM de 24 kHz, mono, 16 bits con signo en little-endian). La model card explica que texto y voz comparten el Thinker y los proyectores de audio y visión.

No se publican datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF, DPO o preferencias) en la información disponible. Tampoco se documentan innovaciones de entrenamiento propietarias del paquete AXERA-TECH, que se limita a la conversión de pesos, los 42 grafos NPU y el runtime. Sí se describen dos modos de ejecución de la parte de voz: el modo por defecto, que ejecuta Talker y Code Predictor en NPU y Code2Wav en CPU, y un modo `--accelerated` en vista previa que ejecuta también el vocoder en NPU y procesa el prompt de Talker por lotes; la model card advierte de que la comparación estricta de rutado FP32 en ese modo no está completada.

## Capacidades

- Generación de texto con modo de razonamiento: el servicio OpenAI-compatible desactiva el modo de pensamiento al cargar `chat_template.jinja`, y la model card menciona etiquetas think.
- Entrada multimodal: texto, un audio, una imagen o cualquier combinación de los tres por petición. La model card documenta las 7 combinaciones no vacías de entrada (texto, audio, imagen y las combinaciones con dos o tres modalidades).
- Resumen y comprensión de audio: cuantificación y resumen de grabaciones, p. ej. el ejemplo de un audio de 30 s.
- Comprensión de imagen: descripción de escenas sobre frames de 1080p; las posiciones de imagen se limitan a 384 tras el merge.
- Generación de voz (text-to-speech) a 24 kHz con la voz "Chelsie", en los modos `--speech` y `--speech --accelerated`.
- Servicio multiusuario: `llama-server` expone una API compatible con OpenAI con 1–16 peticiones concurrentes (`NP=1..16`), sin autenticación.
- Ejecución incremental con KV cache unificado y control de contexto vía variable `CTX` (4.096–32.768).
- Generación limitada de tokens (2–512 en el flujo de voz; 512 por defecto en texto) y límite de fotogramas de audio (`--frames` 1–600, por defecto 600).

## Casos de uso

- Asistente de voz en dispositivo de borde: con `--speech` el modelo transcribe el audio de entrada, redacta la respuesta y sintetiza WAV de 24 kHz en el propio NPU; útil en kioscos, recepción o terminales con privacidad de datos.
- Descripción de escenas para accesibilidad: recibir un frame de 1080p con `-i` y generar texto o voz descriptiva, aprovechando que el modelo integra visión y TTS en un mismo Thinker.
- Resumen de reuniones o notas de voz: el ejemplo de la model card resume un audio de 30 s con un petición de texto; se pueden encadenar múltiples audios mediante el servidor.
- Atención al cliente multiusuario: `llama-server` con `NP=8` o `NP=16` y `CTX=32768` permite atender hasta 16 conversaciones concurrentes con 108,7–235,8 tok/s agregados a 8 hilos y 142,7–186,7 tok/s a 16.
- Análisis combinado audio+imagen: casos como "describe el audio y la imagen" (`dialog`) permiten revisar grabaciones con soporte visual, por ejemplo una demostración grabada junto a una diapositiva.
- Integración con backend OpenAI: al ser `endpoints_compatible`, se puede conectar a clientes que hablan el protocolo OpenAI (SDKs de Python, LangChain, etc.) sustituyendo la URL base por el servicio local en `127.0.0.1:8080`.
- Prototipado offline sin placa: la model card incluye una página de escucha offline con cuatro respuestas pregeneradas (`short`, `voice`, `vision`, `dialog`) y los WAV correspondientes para evaluar calidad antes de desplegar.

## Benchmarks y rendimiento

La model card publica resultados medidos en una única AX8860P de 4 núcleos NPU, Linux AArch64, SDK `V0.13.1_20261218190822` y driver `2.0.0-rearch`. Corresponden a esta ejecución concreta de llama.cpp sobre NPU, no a evaluaciones académicas del modelo base.

| Métrica | Resultado |
|---|---|
| Decodificación de texto, una secuencia | 65,08–69,75 tok/s (servidor en caliente); 56,01–60,38 tok/s en el benchmark fijo Text R1 |
| TTFT de texto, una secuencia | 486,3–1374,8 ms (servidor en caliente); 439,33–1811,88 ms en Text R1 |
| Throughput concurrente, 4 vías | 99,2–159,7 tok/s |
| Throughput concurrente, 8 vías | 108,7–235,8 tok/s |
| Throughput concurrente, 16 vías | 142,7–186,7 tok/s (128 tokens por vía) |
| Pico de CMM | 20,39 GiB (1 vía); 21,29–21,44 GiB (4); 22,94–23,14 GiB (8); 22,91–23,26 GiB (16) |
| Latencia del primer paquete de voz en `joint` | 25,24 s por defecto; 5,55 s en modo acelerado (mediana de 3 peticiones en caliente) |
| Duración de audio generado en ejemplos | 2,38 s (`short`), 6,14 s (`voice`), 6,06 s (`vision`), 10,06 s (`dialog`) |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: una única placa con NPU AX8860P de cuatro núcleos, con los cuatro núcleos exclusivos para el proceso; requisito de 32 GiB de CMM libre y al menos 4 GiB de RAM Linux disponible.
- Sistema: Linux AArch64 con SDK `V0.13.1_20261218190822`, driver `2.0.0-rearch`, librerías AX en `/opt/lib`, Python 3.10 o superior, GNU coreutils, `fuser` y `ldd`.
- Memoria: pico medido de 20,39 GiB en una vía y hasta 23,26 GiB con 16 vías. No se indica VRAM, pues el despliegue es en NPU, no en GPU.
- GPU de consumo: no procede ni se documenta soporte para A100, H100 ni RTX; el paquete solo incluye grafos NPU para AX8860/AX8860P y un runtime llama.cpp concretos.
- Despliegue: scripts `run.sh` (CLI, modo interactivo `-c` y servidor `-s` en `llama-server`) y `bench_warm.sh` para medición; no se indican recetas para Ollama, vLLM ni TGI. Para usar el checkpoint original con Transformers hay que descargar el modelo base por separado.
- Rendimiento esperado: 65–70 tok/s en texto de una vía; la generación de voz añade latencia y memoria y la model card advierte de que no garantiza reproducción continua en tiempo real; el primer paquete de voz de `joint` tarda 25,24 s por defecto.
- Almacenamiento: el repositorio ocupa 27,5 GB; hay que verificar que los ficheros grandes se descargaron de verdad y no como punteros.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AXERA-TECH/Qwen3-Omni-30B-A3B-AX8860-llama.cpp | 30,53B (activos no disponibles) | 4.096–32.768 | Texto, audio, imagen, voz | other (apache-2.0 heredada) | GGUF + gráficos NPU AX8860/AX8860P |
| Qwen/Qwen3-Omni-30B-A3B-Instruct (base) | 30,53B | no disponible en la información dada | Texto, audio, imagen, voz | apache-2.0 | Checkpoint original para Transformers |
| Alternativas de tamaño comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acoplamiento a hardware: el paquete solo funciona con AX8860/AX8860P y el BSP, SDK y driver citados; no es portable a GPU ni a CPU de uso general.
- Licencia: el campo de Hugging Face es "other" con `license_name: apache-2.0` enlazada al modelo base; conviene revisar `NOTICES.md` antes de uso comercial, por los términos de terceros y del runtime incluido.
- Riesgo de alucinación: la propia model card advierte de que las respuestas pueden contener errores factuales.
- Estado del modo `--accelerated`: es una vista previa; solo se probaron los casos `short`, `voice` y `joint` y no se completó la verificación estricta de rutado FP32.
- Concurrencia y estado: `llama-server` no tiene autenticación y solo debe escuchar en localhost; en una misma placa hay que detener el servidor antes de lanzar el CLI. La generación de voz procesa una sola secuencia a la vez.
- Límites del flujo de voz: máximo 2.048 filas de contexto en Talker, 512 tokens de texto y 1–600 fotogramas de audio; los casos que solo aportan media pueden agotar el límite de generación y truncar la respuesta.
- Límites de entrada: una imagen y un audio por petición; el problema de imagen se limita a 384 posiciones.
- Idiomas y sesgos: no se publican datos de evaluación multilingüe ni análisis de sesgo; los ejemplos disponibles están en chino, sin garantía de comportamiento equivalente en castellano.
- Reproducción de audio: el CLI no reproduce automáticamente y no se garantiza continuidad en tiempo real; la latencia de síntesis puede ser muy superior a la duración del audio.
- Descarga: los ficheros pueden llegar sin permisos de ejecución y el repositorio incluye punteros; hay que usar `sh` y comprobar con `check.sh`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3-Omni-30B-A3B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Licencia enlazada: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Página de escucha offline: `examples/speech/index.html`
- Benchmarks de texto: `benchmarks/index.html`
- Resumen CSV de benchmarks: `benchmarks/summary.csv`
- CSV por petición: `benchmarks/requests.csv`
- Información de build: `BUILD_INFO`
- Licencias y avisos: `NOTICES.md`
- Casos de voz: `speech/cases.json`
