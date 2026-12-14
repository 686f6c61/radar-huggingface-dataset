# ggufvault/Lumine2-GGUF

## Resumen

Lumine2 es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por LumineResearch, orientado a tareas de agente generalista y, de forma destacada, a la interaccion en tiempo real con entornos de videojuego mediante control de teclado y raton. Esta ficha cubre la version cuantizada en GGUF publicada por ggufvault, que permite ejecutar el modelo en local con llama.cpp, Ollama, LM Studio, Jan o KoboldCpp sin necesidad de GPU de datacenter.

El modelo base cuenta con 9.650 millones de parametros segun la model card del cuantizador (los metadatos del Hub indican 9.197.093.888 pesos), y deriva de la arquitectura Qwen3.5-9B de Alibaba, concretamente de la clase `Qwen3_5ForConditionalGeneration`. Esa herencia implica un transformer denso con modulo de vision integrado y soporte nativo de tool calling mediante formato ChatML con etiquetas `tool_call`.

La relevancia actual del modelo radica en su orientacion a agentes que operan en tiempo real sobre interfaces graficas: no solo procesa texto e imagenes, sino que esta disenado para emitir acciones de teclado y raton, lo que lo situa en la categoria de modelos para automatizacion de escritorio y agentes de juego. La licencia Apache 2.0 y la disponibilidad de cuantizaciones K-quant ligeras (desde 6,59 GB en Q4_K_M) facilitan su adopcion tanto en investigacion como en prototipos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer denso multimodal, linaje Qwen3.5-9B) |
| Parametros totales | 9,65B (model card); 9.197.093.888 pesos segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos de ejecucion usan `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos via llama.cpp) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers como libreria declarada; pesos originales en safetensors en el repo base) |

## Arquitectura y entrenamiento

Lumine2 se construye sobre la arquitectura Qwen3.5, un transformer denso con encoder de vision acoplado para entrada imagen-texto. La clase declarada, `Qwen3_5ForConditionalGeneration`, confirma que el modelo acepta imagenes y texto como entrada y genera texto, lo que habilita su uso como agente visual que interpreta capturas de pantalla y emite acciones. El modelo incorpora un formato de prompt ChatML con soporte explicito de herramientas mediante el bloque `<tools>` y respuestas estructuradas en `<tool_call>`, lo que indica un entrenamiento orientado a function calling y a la emision de acciones estructuradas.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) en la informacion proporcionada. El dataset asociado es `LumineResearch/Lumine2-data`, y las etiquetas del repositorio (`game-agent`, `generalist-agent`, `keyboard-and-mouse`, `real-time`) sugieren un entrenamiento centrado en trayectorias de interaccion con entornos de juego y tareas de agente generalista. La innovacion tecnica mas destacable es precisamente esa orientacion a la accion en tiempo real sobre interfaces de teclado y raton, combinada con perception multimodal.

## Capacidades

- Generacion de texto conversacional multi-turno con formato ChatML.
- Razonamiento y respuesta a instrucciones generales (hereda las capacidades del linaje Qwen3.5-9B).
- Comprension de imagenes (image-text-to-text): interpretacion de capturas de pantalla y entradas visuales.
- Emision de acciones de teclado y raton para control de entornos de juego y aplicaciones de escritorio.
- Tool calling / function calling nativo con bloques `<tools>` y `<tool_call>`.
- Comportamiento como agente generalista y razonamiento multi-paso orientado a tareas.
- Capacidades multilingues limitadas a ingles y chino.
- Operacion en tiempo real (etiqueta `real-time`), adecuada para bucles de decision de baja latencia.

## Casos de uso

- Agentes de juego automatizados: el modelo interpreta el estado visual del juego y emite secuencias de teclado y raton, lo que permite construir bots de investigacion o entornos de evaluacion de agentes sin intervencion humana.
- Automatizacion de escritorio guiada por vision: dado que procesa capturas de pantalla y emite acciones de raton y teclado, puede pilotar aplicaciones legacy sin API para tareas repetitivas de RPA.
- Testing de interfaces de usuario: un agente que navega por la UI, detecta estados visuales y verifica flujos de interaccion de forma autonoma en pipelines de QA.
- Asistente multimodal local: despliegue en Ollama o LM Studio para responder preguntas sobre imagenes y documentos en un equipo de sobremesa, con Q4_K_M en GPUs de 8-12 GB.
- Prototipado de agentes con tool calling: uso del formato `<tool_call>` para orquestar funciones externas en entornos de investigacion con llama-server y `--jinja`.
- Evaluacion comparativa de agentes visuales: al ser Apache 2.0 y ejecutable en local, sirve como baseline reproducible en experimentos de agentes multimodal.
- Chat multilingue en ingles y chino: atencion o asistencia en esos dos idiomas con despliegue on-premise y sin dependencia de API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima estimada segun cuantizacion (datos de la model card del cuantizador):
  - Q8_0: 9,79 GB de archivo, ~12,0 GB de VRAM/RAM.
  - Q6_K: 8,05 GB de archivo, ~9,9 GB de VRAM/RAM.
  - Q5_K_M: 7,30 GB de archivo, ~8,9 GB de VRAM/RAM.
  - Q4_K_M: 6,59 GB de archivo, ~8,0 GB de VRAM/RAM (recomendado como equilibrio).
- GPU recomendadas: no especificadas en la informacion; por tamano, una RTX 4090 (24 GB) permite Q8_0 con offload completo, y GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080, A4000) cubren Q6_K y Q5_K_M con margen para KV-cache.
- Cabe en GPU de consumo: si, con Q4_K_M en GPUs de 8 GB o superiores (con offload parcial si el margen es ajustado) y con Q5_K_M/Q6_K en GPUs de 10-12 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI mediante endpoint compatible con OpenAI (`--jinja` para tool calling nativo).
- Latencia y throughput: no disponibles en la informacion proporcionada. Los ejemplos de la model card usan contexto de 8192 tokens (`-c 8192`), lo que sugiere un uso previsto con ventanas moderadas en local.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2 (esta ficha) | 9,65B | no disponible (ejemplos con 8192) | imagen-texto + acciones teclado/raton | Apache 2.0 | HF (base + GGUF) |
| Qwen3.5-9B (linaje) | ~9B | no disponible | texto (segun linaje declarado) | no disponible en esta ficha | HF |
| Alternativas de agente visual de ~7-10B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada; la comparativa se limita al linaje declarado por el autor.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Alucinacion: como todo modelo generativo, puede emitir acciones o afirmaciones incorrectas; en agentes de juego o escritorio esto puede provocar secuencias de control erroneas, por lo que se recomienda validacion y limites de accion.
- Contexto: la longitud de contexto no esta confirmada en la informacion; los ejemplos usan 8192 tokens, asi que no conviene asumir ventanas mayores sin verificacion.
- Sesgos: no documentados en la informacion proporcionada; al entrenarse con datos de juego y agente, puede presentar sesgos hacia esos dominios y menor robustez en tareas genericas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset `LumineResearch/Lumine2-data` antes de produccion.
- Cuantizacion: las K-quants introducen perdida de precision; Q4_K_M (~4,85 bpw) es el minimo recomendado y Q8_0 es practicamente indistinguible de BF16.
- Tool calling: requiere `--jinja` en llama-server para el formato nativo; sin esa bandera el parseo de `<tool_call>` puede fallar.
- Madurez: el repositorio GGUF tiene 0 descargas y 0 likes en el momento de la consulta; validar la integridad de los pesos antes de usarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Lumine2-GGUF
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Linaje declarado: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset: https://huggingface.co/datasets/LumineResearch/Lumine2-data
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
