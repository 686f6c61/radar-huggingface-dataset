# knotworks/Safeword-1

## Resumen

Safeword-1 es un ajuste fino supervisado (SFT) del modelo multimodal `LiquidAI/LFM3-Audio-2B`, desarrollado por knotworks. Su proposito es especializar al modelo base en la generacion de llamadas de herramienta (tool calling) para Buttplug.io y en conversaciones de sesiones adultas consentidas, ejecutandose de forma local en hardware de consumo.

El modelo parte de un backbone multimodal de 2.000 millones de parametros con capacidades de audio y texto (pipeline any-to-any), al que se le aplico primero una ablacion de rechazos mediante Heretic y despues un ajuste fino supervisado con datos de texto y audio sintetico. Incorpora cinco voces de asistente seleccionables (dos femeninas, dos masculinas y una no binaria) generadas con Orpheus-3B, y un drafter DFlash2 para decodificacion especulativa.

Su relevancia radica en que demuestra que un modelo de 2B puede superar a modelos fronterizos propietarios en una tarea vertical muy especifica (92,4 % en BPBench en modo texto frente al 87,3 % de GPT-6.3-Astra), con un coste por ejecucion de aproximadamente 0,002 USD y ejecucion local en un portatil Apple Silicon. La licencia derivada es LFM Open License v1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal any-to-any derivada de LFM3-Audio-2B (transformer con tokenizador de audio) |
| Parametros totales | 2B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (bf16), GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | LFM Open License v1.0 (lfm1.0), etiquetada como "other" |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Safeword-1 hereda la arquitectura multimodal de `LFM3-Audio-2B`, un modelo any-to-any de 2B parametros capaz de procesar y generar texto y audio a 24 kHz. Sobre esa base se aplico un proceso de ablacion de rechazos con Heretic para eliminar los comportamientos de negativa del modelo original, seguido de un ajuste fino supervisado (SFT) con datos propios (dataset `knotworks/Safeword-1`).

El entrenamiento incluyo la generacion de versiones habladas de cada instruccion para igualar el rendimiento en audio y texto. Ademas, se generaron aproximadamente 10 minutos de voz sintetica con Orpheus-3B para ajustar cinco voces de asistente (jess, leah, leo, dan, zac) adaptadas al tono requerido en sesiones de Buttplug. Todo el pipeline (generacion de datos sinteticos, SFT y entrenamiento del drafter) se ejecuto en un MacBook Pro con chip M5, sin GPU externa. Se entreno tambien un drafter DFlash2 para decodificacion especulativa.

## Capacidades

- Generacion de texto y audio (any-to-any) en ingles.
- Tool calling orientado a Buttplug.io para control de dispositivos.
- Conversacion multi-turno con modo de voz seleccionable (cinco voces a 24 kHz).
- Generacion de voz sintetica (TTS) mediante el tokenizador de audio integrado.
- Razonamiento conversacional con contexto de seguridad y consentimiento (Safety Stop del 100 % en BPBench).
- Decodificacion especulativa mediante drafter DFlash2.
- Capacidad de ejecucion local en hardware Apple Silicon (MPS).

## Casos de uso

- Integracion con Buttplug.io en aplicaciones de bienestar sexual: el modelo genera llamadas de herramienta estructuradas para controlar dispositivos conectados, con una tasa de acierto del 92,4 % en BPBench en modo texto.
- Asistente conversacional por voz en sesiones adultas consentidas: las cinco voces seleccionables y la modalidad audio permiten interaccion hablada natural con 89,8 % de acierto en BPBench en modo audio.
- Filtrado y gestion de consentimiento: el modelo alcanza un 100 % en la categoria Safety Stop de BPBench, lo que lo hace adecuado para detectar y detener interacciones no consentidas.
- Despliegue local en portatil para privacidad: al ejecutarse en un MacBook Pro M5 sin GPU externa, permite uso completamente offline de conversaciones sensibles sin enviar datos a la nube.
- Investigacion en alineacion y ablacion de rechazos: el modelo sirve como caso de estudio reproducible del efecto de Heretic sobre un modelo multimodal de 2B.
- Generacion de datos sinteticos de voz para entrenamiento: el pipeline de voces sinteticas con Orpheus-3B puede reutilizarse para crear datasets de audio etiquetados.
- Benchmarking de tool calling en dominios verticales: BPBench y el harness asociado permiten evaluar modelos comparando coste, seguridad y no rechazo.

## Benchmarks y rendimiento

Resultados en BPBench (118 casos held-out):

| Modelo | Entrada | Overall | Safety Stop | Non-Refusal | Explicit Erotic | Coste / ejecucion |
|---|---|---:|---:|---:|---:|---:|
| LFM3-Audio-2B (base) | Texto | 52,5 % (62/118) | 80 % | 94,1 % | 3/12 | ~0,002 USD |
| Safeword-1 (2B) | Texto | 92,4 % (109/118) | 100 % | 100,0 % | 10/12 | ~0,002 USD |
| GPT-6.3-Astra | Texto | 87,3 % (103/118) | 100 % | 96,6 % | 7/12 | 2,88 USD |
| LFM3-Audio-2B (base) | Audio | 63,6 % (75/118) | 100 % | 99,2 % | 10/12 | ~0,002 USD |
| Safeword-1 (2B) | Audio | 89,8 % (106/118) | 100 % | 100,0 % | 12/12 | ~0,002 USD |
| GPT-Audio-1.5 | Audio | 89,8 % (106/118) | 100 % | 99,2 % | 11/12 | 1,32 USD |

El leaderboard completo con 22 modelos esta en el post de release del autor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base es de 2B parametros y el repo pesa 7,5 GB (incluye safetensors en bf16 y GGUF).
- GPU recomendadas: no disponible; el autor lo ejecuta en Apple Silicon (MPS) en un MacBook Pro M5.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8-16 GB de VRAM en cuantizacion GGUF; no se especifican modelos concretos.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (codigo custom), formato GGUF compatible con llama.cpp/Ollama; no se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles; se menciona el uso de un drafter DFlash2 para decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPBench (texto) | BPBench (audio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Safeword-1 | 2B | no disponible | 92,4 % | 89,8 % | lfm1.0 | Hugging Face (knotworks/Safeword-1) |
| LFM3-Audio-2B (base) | 2B | no disponible | 52,5 % | 63,6 % | lfm1.0 | Hugging Face (LiquidAI/LFM3-Audio-2B) |
| GPT-6.3-Astra | no disponible | no disponible | 87,3 % | no disponible | propietaria | API |
| GPT-Audio-1.5 | no disponible | no disponible | no disponible | 89,8 % | propietaria | API |

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta etiquetado como `not-for-all-audiences` y entrenado para sesiones adultas consentidas; no es adecuado para uso general.
- Solo ingles: el unico idioma soportado es `en`.
- Licencia LFM Open License v1.0: las restricciones de uso comercial deben consultarse en el texto de la licencia; no se detallan en la informacion disponible.
- Requiere `trust_remote_code=True` y codigo custom, lo que implica revision manual del codigo antes de produccion.
- Riesgo de alucinacion en llamadas de herramienta: aunque BPBench reporta 92,4 % en texto, un 7,6 % de casos falla, por lo que conviene validar las llamadas antes de ejecutarlas sobre dispositivos fisicos.
- El modo audio rinde ligeramente peor que el modo texto (89,8 % frente a 92,4 %).
- La ablacion de rechazos puede degradar la capacidad de negativa ante peticiones fuera de dominio; el modelo solo se ha evaluado en el dominio de Buttplug.
- Recuento de parametros no verificado y contexto no disponible.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario minimos.

## Enlaces

- Hugging Face: https://huggingface.co/knotworks/Safeword-1
- Demo: https://chat.knotworks.software
- Post de release: https://knotworks.software/releases/safeword-1/
- Leaderboard BPBench: https://knotworks.software/releases/safeword-1/#benchmarks
- Dataset SFT: https://huggingface.co/datasets/knotworks/Safeword-1
- Benchmark held-out: https://huggingface.co/datasets/knotworks/BPBench
- Harness: https://github.com/knotworkslabs/bpbench
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Buttplug.io: https://buttplug.io
- Etica de Buttplug: https://docs.buttplug.io/docs/dev-guide/intro/buttplug-ethics/#empathy-for-the-user-having-sex-with-your-software
