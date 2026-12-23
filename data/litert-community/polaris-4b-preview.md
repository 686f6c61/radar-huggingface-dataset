# litert-community/Polaris-4B-Preview

## Resumen

Polaris-4B-Preview es un modelo de razonamiento de 4.000 millones de parametros desarrollado por POLARIS-Project y distribuido en este repositorio por litert-community en formato LiteRT-LM (`.litertlm`) para inferencia en dispositivo. Esta construido sobre Qwen3-4B (arquitectura transformer densa `qwen3`, licencia Apache-2.0) y ha sido ajustado mediante post-entrenamiento con aprendizaje por refuerzo, orientado a matematicas de competicion. Antes de responder, el modelo resuelve el problema dentro de una cadena de razonamiento delimitada por etiquetas think.

Su relevancia actual radica en que consigue cifras de referencia en AIME (81,2 en AIME24 y 79,4 en AIME25) con solo ~4B de parametros, lo que lo situa en el rango de razonadores frontera mucho mayores, pero ejecutandose integramente en un telefono. El repositorio ofrece una version cuantizada a int4 en bloque (bloque 128) con recorte optimo OCTAV, embeddings en INT8 y una ventana de contexto de 4.096 tokens en la cache KV. El archivo `model.litertlm` ocupa 2,48 GB y se ejecuta con el runtime LiteRT-LM de Google.

El modelo esta pensado para despliegue en el borde (moviles, Raspberry Pi, Mac con GPU) mediante el runtime LiteRT-LM, con mediciones publicadas en Galaxy S26, Pixel 11 Pro, Mac Studio M4 Max y Raspberry Pi 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B, familia `qwen3`) |
| Parametros totales | ~4B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (cache KV del archivo `.litertlm`) |
| Tipos de cuantizacion | int4 en bloque (bloque 128) + OCTAV optimal-clipping, simetrica; embeddings INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`); el modelo base esta en safetensors en POLARIS-Project/Polaris-4B-Preview |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de la familia `qwen3` con licencia Apache-2.0, y ha sido post-entrenado con aprendizaje por refuerzo (RL post-training) por POLARIS-Project, con foco especifico en matematicas de competicion. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO; esos datos no estan disponibles.

La innovacion principal de esta distribucion es la conversion al formato LiteRT-LM para ejecucion en dispositivo. La cuantizacion combina int4 en bloque de tamano 128 con recorte optimo OCTAV y embeddings en INT8, manteniendo cada seccion del archivo por debajo de 2 GiB (lo que permitio que versiones anteriores cargaran en iOS). El 16 de noviembre de 2026 el archivo `model.litertlm` se sustituyo por una version cuyo grafo de prefill/decode se reescribio para GPU, sin cambiar ningun peso; segun la model card, esa version decodifica entre 1,51 y 1,52 veces mas rapido y hace prefill entre 1,35 y 1,42 veces mas rapido en la GPU del Galaxy S26 respecto al archivo anterior.

## Capacidades

- Generacion de texto con razonamiento explicito en cadena: el modelo resuelve el problema dentro de etiquetas think antes de dar la respuesta final.
- Razonamiento matematico de competicion (AIME24 y AIME25), su especialidad declarada.
- Razonamiento multi-paso, segun la naturaleza de su entrenamiento con RL para problemas complejos.
- Ejecucion en dispositivo en moviles y sistemas embebidos mediante LiteRT-LM.
- Demo web en navegador con WebGPU (carga `model.litertlm` de la rama `web`, 2,47 GB de descarga).
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues en la informacion disponible.

## Casos de uso

- Resolucion de problemas matematicos de competicion en el dispositivo: el modelo esta ajustado especificamente para AIME y problemas de razonamiento matematico, con una cadena de pensamiento que puede inspeccionarse antes de la respuesta final.
- Tutoria matematica offline en movil: al ejecutarse con LiteRT-LM en un telefono (20,3 tok/s de decodificacion en la GPU del Galaxy S26), permite asistencia matematica sin conexion ni envio de datos a la nube.
- Asistente de razonamiento en Raspberry Pi 5: con 1,5 tok/s de decodificacion y 11 tok/s de prefill en CPU de 4 hilos, es viable para consultas puntuales en entornos embebidos o educativos.
- Demo interactiva en navegador: la rama `web` del repositorio permite probar el modelo con WebGPU sin instalacion local, util para evaluacion rapida y demostraciones.
- Integracion en aplicaciones de escritorio en Apple Silicon: en un Mac Studio M4 Max con GPU alcanza 68,9 tok/s de decodificacion, 971 tok/s de prefill y 278 ms de TTFT, adecuado para prototipos locales de razonamiento.
- Evaluacion de pipelines de razonamiento en el borde: util para investigadores que comparan el rendimiento de modelos de razonamiento cuantizados en distintos dispositivos (movil, SBC, escritorio) con el runtime LiteRT-LM.

## Benchmarks y rendimiento

Rendimiento declarado en la model card (segun el autor del modelo base):

| Benchmark | Polaris-4B-Preview |
|---|---|
| AIME24 | 81,2 |
| AIME25 | 79,4 |

Mediciones en dispositivo publicadas en la model card:

| Dispositivo | Runtime | Backend | Decode | Prefill | TTFT |
|---|---|---|---|---|---|
| Mac Studio M4 Max | LiteRT-LM 0.14.0 | GPU | 68,9 tok/s | 971 tok/s | 278 ms |
| Raspberry Pi 5 | LiteRT-LM 0.16.1 | CPU, 4 hilos | 1,5 tok/s | 11 tok/s | 25,66 s |
| Galaxy S26 | LiteRT-LM v0.19.0 | GPU | 20,3 tok/s | 170 tok/s | no disponible |

Nota: las mediciones de Mac y Raspberry Pi se tomaron con archivos anteriores al publicado el 16 de noviembre de 2026. En el Galaxy S26, el archivo actual decodifica 1,51-1,52 veces mas rapido y hace prefill 1,35-1,42 veces mas rapido que el archivo anterior; en el Pixel 11 Pro, 1,34-1,46 veces mas rapido en decodificacion y 1,17-1,27 en prefill. No se han publicado resultados de benchmarks comparativos adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: el archivo `model.litertlm` ocupa 2,48 GB (2,3 GiB segun el CLI). En CPU del Galaxy S26 el pico de proceso (`VmHWM`) fue de 5,04 GB; en GPU, la asignacion GPU del telefono (`kgsl_page_alloc`) subio 4,82-4,83 GB.
- GPU recomendadas: GPU integrada de moviles (Galaxy S26, Pixel 11 Pro), GPU de Mac Studio M4 Max; no se mencionan A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en hardware de consumo: si, en telefonos de gama alta, Raspberry Pi 5 y Mac con Apple Silicon; no hay datos de ejecucion en GPU de escritorio dedicada.
- Opciones de despliegue: LiteRT-LM (CLI `litert-lm` 0.19.0-0.19.2; en Android el camino GPU requiere 0.19.0 o superior) y demo web con WebGPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (68,9 tok/s en M4 Max GPU; 20,3 tok/s en Galaxy S26 GPU; 1,5 tok/s en Raspberry Pi 5 CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Polaris-4B-Preview (LiteRT-LM) | ~4B | 4096 | AIME24 81,2 / AIME25 79,4 | Apache-2.0 | Hugging Face (litert-community) |
| Qwen3-4B (modelo base) | ~4B | no disponible | no disponible en la informacion | Apache-2.0 | Hugging Face |
| Otros razonadores frontera de mayor tamano | no disponible | no disponible | rango comparable segun la model card | no disponible | no disponible |

La model card afirma que las cifras AIME de Polaris-4B estan "en el rango de razonadores frontera mucho mayores", pero no proporciona nombres ni cifras concretas de esos modelos comparables.

## Limitaciones y advertencias

- Riesgo de alucinacion y errores de copia en prompts largos: en GPU con ajustes por defecto, el archivo puede copiar mal numeros largos o caer en repeticiones sin dar error cuando el prompt supera unos 2.048 tokens (incluyendo texto de sistema y turnos previos en chat); la model card recomienda usar CPU para prompts largos.
- Contexto limitado a 4.096 tokens: con una pregunta de competicion, el CLI imprimio solo un pensamiento cortado a mitad de frase sin respuesta, porque el razonamiento agoto la ventana.
- El modo de pensamiento no se puede desactivar con `--thinking false` en litert-lm 0.19.2, por lo que conviene fijar un limite alto de tokens.
- Cache del CLI: litert-lm (0.14.0-0.19.2) reutiliza un `model.litertlm` descargado previamente sin verificar contra el repositorio, por lo que copias antiguas o descargas incompletas siguen usandose.
- Compatibilidad de runtime restringida: el archivo actual solo se ha probado con LiteRT-LM 0.19.0 (moviles y Mac) y 0.19.1-0.19.2 (Mac); no se ha probado en iOS.
- Idiomas soportados no disponibles: no hay informacion sobre cobertura multilingue.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-4B y del runtime LiteRT-LM.
- El archivo de la rama `web` (2,47 GB) es una version anterior a la sustitucion del 16 de noviembre de 2026, con el rendimiento y las limitaciones de esa version.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/Polaris-4B-Preview
- Modelo base: https://huggingface.co/POLARIS-Project/Polaris-4B-Preview
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Polaris-4B-Preview
- Registro de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/polaris-4b/CARD.md
