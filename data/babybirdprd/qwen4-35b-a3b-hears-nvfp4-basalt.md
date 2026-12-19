# babybirdprd/Qwen4-35B-A3B-Hears-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Hears-NVFP4-Basalt es un paquete de inferencia en un único archivo (formato Basalt) que combina el modelo de lenguaje Qwen4-35B-A3B (MoE, cuantizado en NVFP4) con un "oído" de audio en streaming, de modo que el modelo responde directamente al habla sin un sistema de speech-to-text intermedio. Lo publica el usuario babybirdprd como proyecto independiente, no oficial de Qwen, y está pensado para ejecutarse en tarjetas NVIDIA RTX 50-series (16 GB de VRAM son suficientes).

El componente de audio se construye a partir del codificador de audio y las cinco primeras capas "thinker" de Qwen3-Omni-30B-A3B-Instruct, más un adaptador (235 MB) entrenado específicamente y un detector de pausa (8 KB). El paquete conserva además el borrador de decodificación especulativa DFlash 2, el vision tower y el tokenizador del modelo base. Es relevante porque demuestra una vía práctica de añadir capacidades de audio en streaming a un LLM MoE cuantizado en un único archivo portable, con latencia declarada de 139 ms (mediana) entre el final del habla y la primera palabra de la respuesta.

La licencia es Apache 2.0 en todos los componentes y el modelo está orientado exclusivamente a inglés. La información disponible no incluye número de parámetros activos ni longitud de contexto del Qwen4 base más allá del valor usado en el ejemplo de arranque (32768 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4-35B-A3B) + codificador de audio de Qwen3-Omni-30B-A3B-Instruct + adaptador de audio + detector de pausa |
| Parametros totales | 35B (Qwen4-35B-A3B, segun el nombre del modelo); el paquete completo ocupa 39.151.739.068 bytes |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens en el ejemplo de arranque (`--max-context 32768`); maximo real no disponible |
| Tipos de cuantizacion | NVFP4 (pesos del LLM); expertos del codificador de audio en FP8; KV cache en int8 (`--kv int8`) |
| Idiomas soportados | ingles (en); el autor indica que no se entreno ni probo ningun otro idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | archivo `.basalt` (formato propietario de Basalt); el "oido" tambien se distribuye por separado para PyTorch |

## Arquitectura y entrenamiento

El LLM es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) cuantizado en NVFP4, con decodificacion especulativa mediante el borrador DFlash 2 de RadixArk, vision tower y tokenizador. El "oido" añade el codificador de audio y las cinco primeras capas thinker de Qwen3-Omni-30B-A3B-Instruct (expertos en FP8), y un adaptador de 235 MB que se inserta tras la cuarta capa del LLM para traducir la representacion de audio a algo que Qwen4 pueda leer. Un detector de pausa de 8 KB estima la probabilidad de que el hablante haya terminado.

El adaptador se entreno con LibriSpeech (CC BY 4.0); el detector de pausa, con habla sintetica, VoxPopuli (CC0) y YODAS (CC BY 4.0). No se detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO en el Qwen4 base. La innovacion principal es la integracion streaming: el modelo puede escuchar mientras se habla, emitir una probabilidad de fin de turno y transcribir, todo dentro de un unico archivo Basalt. No obstante, el autor indica que el detector de pausa toma un tercio o mas de las pausas internas de un comando como fin de turno, por lo que es solo una sugerencia.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas heredadas de Qwen4-35B-A3B (no se detallan resultados especificos).
- Comprension de audio en streaming: responde directamente al habla sin pipeline de speech-to-text intermedio.
- Transcripcion de audio (0 errores de palabra en 317 palabras segun la prueba del autor).
- Deteccion de fin de turno mediante probabilidad de pausa.
- Entrada multimodal de texto, imagenes y video (el vision tower se conserva del paquete base).
- Soporte de API compatible con OpenAI (`/v1/chat/completions`) con mensajes de tipo `input_audio`.
- Capacidad de descargar y recargar el "oido" en caliente (`POST /v1/audio/unload`), liberando unos 5 GB de VRAM.
- No se documentan tool calling, function calling ni comportamiento de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo escucha mientras el usuario habla y responde con 139 ms de mediana entre el fin del habla y la primera palabra, lo que permite conversaciones fluidas sin pipeline STT+LLM separado.
- Dictado y transcripcion: con 0 errores de palabra en 317 palabras en la prueba del autor, es adecuado para transcribir comandos o notas de voz de hasta 5 minutos en WAV.
- Automatizacion por voz en escritorio: comandos hablados que el modelo interpreta directamente (abrir aplicaciones, ejecutar acciones), siempre que no se confie en el detector de pausa para acciones irreversibles.
- Atencion al cliente telefonica o por voz: conversaciones multi-turno en ingles con contexto de hasta 32768 tokens (segun el ejemplo de arranque), aunque el autor advierte que los nombres propios son el punto debil.
- Prototipado de interfaces multimodales: al combinar audio, texto, imagen y video en un solo archivo, sirve para demos locales en una RTX 5060 Ti de 16 GB sin infraestructura adicional.
- Evaluacion de tecnicas de cuantizacion NVFP4 y decodificacion especulativa: el paquete incluye el borrador DFlash 2 y permite medir el impacto del "oido" en el throughput de texto (12-17 % mas lento con el oido cargado en una tarjeta de 16 GB).
- Investigacion sobre adaptadores de audio en LLM MoE: el "oido" se distribuye por separado (Qwen4-35B-A3B-Streaming-Ear) para PyTorch o para otro paquete Qwen4, lo que facilita experimentar con el adaptador.

## Benchmarks y rendimiento

Resultados medidos por el autor con este archivo a traves de la API, en una RTX 5060 Ti (16 GB), con thinking desactivado:

| Prueba | Resultado |
|---|---|
| 40 preguntas habladas (voces sinteticas), grabacion completa | 40/40 correctas |
| Las mismas, en streaming mientras se habla | 40/40 correctas |
| Fin del habla a primera palabra de la respuesta | 139 ms (mediana) |
| Errores de palabra al pedir transcripcion | 0 en 317 palabras |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: 16 GB suficientes en una RTX 50-series; el "oido" consume unos 5 GB de VRAM y, con el cargado en una tarjeta de 16 GB, las respuestas de texto son un 12-17 % mas lentas. Se puede descargar en caliente (`POST /v1/audio/unload`, ~1 segundo) y se recarga automaticamente con el siguiente audio.
- GPU recomendadas: NVIDIA RTX 50-series (el autor confirma RTX 5060 Ti de 16 GB). No se mencionan A100, H100 ni RTX 4090; NVFP4 requiere hardware compatible con esa cuantizacion.
- RAM del sistema: 32 GB o mas (el modelo usa unos 20 GB).
- Almacenamiento: SSD con 40 GB libres (el archivo pesa 39,15 GB).
- Despliegue: servidor Basalt (`bin/basalt serve --model ... --kv int8 --max-context 32768`), con chat en http://127.0.0.1:8080 y API OpenAI-compatible en http://127.0.0.1:8080/v1. Requiere la rama `qwen4-lora-speech` del fork stepupgaming/basalt (Basalt 0.9.0); otras builds de Basalt 0.9.0 abren el archivo pero solo para texto.
- Requisitos de software: build `v0.9.0-audio` (Windows o Linux; solo probado en Windows), Python gestionado con uv, cuBLAS del CUDA 13 toolkit y drivers NVIDIA; `bin/basalt doctor` comprueba el entorno.
- Latencia y throughput: 139 ms de mediana del fin del habla a la primera palabra; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hears-NVFP4-Basalt | 35B (MoE) | 32768 en el ejemplo de arranque | Si, streaming | Apache 2.0 | Hugging Face (babybirdprd) |
| Qwen/Qwen3-Omni-30B-A3B-Instruct | 30B (MoE) | no disponible | Si (modelo Omni) | no disponible en esta ficha | Hugging Face (Qwen) |
| jesdga/Qwen4-35B-A3B-Basalt | 35B (MoE) | no disponible | No | no disponible en esta ficha | Hugging Face (jesdga) |
| babybirdprd/Qwen4-35B-A3B-Streaming-Ear | solo el oido | no aplica | Si | no disponible en esta ficha | Hugging Face (babybirdprd) |

La comparativa se limita a los modelos citados en la model card; no hay datos de benchmarks comparativos publicados en la informacion disponible.

## Limitaciones y advertencias

- Solo ingles: el autor indica que no se entreno ni probo ningun otro idioma.
- Nombres propios debiles: nombres de aplicaciones, productos y personas suelen transcribirse como palabras de sonido similar.
- Correcciones dentro de una frase ("abre Steam, no, espera, Epic Games") se pierden a menudo si se pide una accion directamente; pedir primero una transcripcion y actuar sobre ella funciona mejor.
- El detector de pausa es solo una sugerencia: toma un tercio o mas de las pausas internas de un comando como fin de turno, por lo que no debe disparar acciones irreversibles.
- Solo habla: no se probaron musica, eventos sonoros, emocion ni identificacion del hablante.
- Limite de audio: un sonido puede durar hasta 5 minutos y solo se admiten archivos WAV.
- Rendimiento: con el oido cargado en una tarjeta de 16 GB, las respuestas de texto son un 12-17 % mas lentas.
- Dependencia de software: requiere la rama `qwen4-lora-speech` del fork stepupgaming/basalt; otras builds de Basalt 0.9.0 solo abren el archivo para texto. El build de Linux arranca pero solo se ha probado en Windows.
- Requiere hardware NVIDIA RTX 50-series por la cuantizacion NVFP4.
- Proyecto independiente: no esta hecho ni respaldado por el equipo Qwen, RadixArk, jesdga ni el autor de Basalt.
- Riesgo de alucinacion: no se documenta de forma especifica; al ser un LLM cuantizado en NVFP4, cabe esperar el comportamiento tipico de Qwen4, pero no hay datos publicados en la informacion disponible.
- Sin datos sobre tool calling, agentes o sesgos conocidos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/babybirdprd/Qwen4-35B-A3B-Hears-NVFP4-Basalt
- Oido en streaming (componente separado): https://huggingface.co/babybirdprd/Qwen4-35B-A3B-Streaming-Ear
- Paquete Qwen4 base en Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Borrador DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Qwen3-Omni-30B-A3B-Instruct: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Fork de Basalt con soporte de audio: https://github.com/stepupgaming/basalt/tree/qwen4-lora-speech
- Basalt original: https://github.com/jesdga95/basalt
- Releases del build `v0.9.0-audio`: https://github.com/stepupgaming/basalt/releases
- Documentacion de audio: https://github.com/stepupgaming/basalt/blob/qwen4-lora-speech/docs/sound.md
- Instalacion de uv: https://docs.astral.sh/uv/getting-started/installation/
- LibriSpeech: https://www.openslr.org/12
- VoxPopuli: https://github.com/facebookresearch/voxpopuli
- YODAS: https://huggingface.co/datasets/espnet/yodas1.1
