# litert-community/Nanbeige4.1-3B

## Resumen

Nanbeige4.1-3B en formato LiteRT-LM es la conversión del modelo base Nanbeige/Nanbeige4.1-3B (Apache-2.0) al formato `.litertlm` de Google, pensado para inferencia on-device en móviles, placas embebidas y navegadores mediante el runtime LiteRT-LM. El modelo original es un transformer denso de 3.000 millones de parámetros con arquitectura Llama, orientado a razonamiento: genera una cadena de pensamiento entre etiquetas think antes de emitir la respuesta final.

La relevancia de esta ficha radica en que demuestra que un modelo de razonamiento de 3B puede ejecutarse íntegramente en un teléfono o en una Raspberry Pi 5 con cuantización int4 por bloques (bloque 32) más clipping óptimo OCTAV y embeddings en INT8, manteniendo una ventana de contexto de 4096 tokens. El paquete `model.litertlm` ocupa 2,41 GB y lleva tokenizador y plantilla ChatML embebidos, lo que simplifica el despliegue en entornos sin GPU dedicada.

El repositorio pertenece a litert-community, la comunidad que publica conversiones de modelos open source al formato LiteRT-LM, y se actualiza con cierta frecuencia (última actualización en diciembre de 2026). Es una opción interesante para quien necesite razonamiento local sin conexión y con licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Llama |
| Parametros totales | 3B (aproximadamente 3.000 millones) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (cache KV) |
| Tipos de cuantizacion | int4 por bloques (bloque 32) con OCTAV optimal-clipping simétrico; embeddings en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base en safetensors en el repo original |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.1-3B emplea una arquitectura transformer densa convencional de tipo Llama, con 3.000 millones de parámetros y sin mezcla de expertos. La model card de la conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO; esa información corresponde al repositorio original de Nanbeige y no está incluida en la información disponible.

La innovación destacable de esta versión es la conversión a LiteRT-LM: el grafo de prefill y decode se reescribe para GPU (actualización del 16 de noviembre de 2026) manteniendo los pesos sin cambios, y los embeddings se externalizan para que cada sección del archivo quede por debajo del límite de 2 GiB por sección de iOS. El modelo funciona en modo razonamiento: emite una cadena de pensamiento entre etiquetas think y después la respuesta final, terminando en `<|im_end|>`.

## Capacidades

- Generación de texto con modo razonamiento explícito (cadena de pensamiento entre etiquetas think antes de la respuesta).
- Razonamiento multi-paso y resolución de problemas aritméticos y lógicos sencillos (por ejemplo, problemas verbales de varias operaciones).
- Generación de código y texto técnico (capacidad heredada del modelo base, no verificada en la model card de la conversión).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Capacidades de agente: no disponible.
- Ejecución on-device en CPU y GPU (Android, Raspberry Pi, macOS) y en navegador vía WebGPU con el archivo de la rama `web`.
- Plantilla de chat ChatML embebida en el bundle, sin necesidad de ficheros de tokenizador separados.

## Casos de uso

- Asistente de razonamiento offline en móvil: el modelo corre en CPU o GPU de un Galaxy S26 con 10,6 tok/s en CPU y 21,9 tok/s en GPU, lo que permite responder consultas de lógica o matemáticas sin conexión y sin enviar datos a la nube.
- Automatización en Raspberry Pi 5: con 2,5 tok/s en decode y 16 tok/s en prefill a 4 hilos, es viable para tareas de clasificación, resúmenes cortos o extracción de información en dispositivos de bajo consumo.
- Demostración web en navegador: la rama `web` del repositorio permite cargar `model.litertlm` (2,41 GB) y ejecutarlo con WebGPU en el chat demo de LiteRT-LM, útil para prototipos y pruebas sin instalación local.
- Tutor de problemas matemáticos paso a paso: el modo razonamiento con etiquetas think hace visible el proceso de resolución, adecuado para entornos educativos donde interesa mostrar el desarrollo y no solo la respuesta.
- Evaluación de modelos de razonamiento en edge: el repositorio incluye mediciones reproducibles (Galaxy S26, Pixel 11 Pro, Raspberry Pi 5) que sirven como referencia para comparar hardware y versiones del runtime.
- Integración en pipelines de CI para validación de conversiones: el CLI `litert-lm run --from-huggingface-repo` permite descargar y ejecutar el modelo en un Mac o Linux para comprobar que la conversión produce respuestas correctas antes de desplegarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye mediciones de rendimiento en dispositivo:

| Dispositivo | Backend | Decode | Prefill | TTFT | Notas |
|---|---|---|---|---|---|
| Galaxy S26 | CPU | 10,6 tok/s | 39 tok/s | 5,77 s | LiteRT-LM 0.16.0, 2026-09-05 |
| Galaxy S26 | GPU | 21,9 tok/s | 242 tok/s (1024 tokens) | no disponible | LiteRT-LM v0.19.0, mediana de iteraciones 2-3 |
| Raspberry Pi 5 | CPU, 4 hilos | 2,5 tok/s | 16 tok/s | 18,14 s | LiteRT-LM 0.16.1, 2026-09-02 |
| Pixel 11 Pro | GPU | no disponible | no disponible | no disponible | mejora de ×1,655 y ×1,221 en decode frente al archivo anterior |

El archivo actual (16-11-2026) frente al anterior en Galaxy S26 GPU decodifica ×1,246 y ×1,249 más rápido y hace prefill ×1,459 y ×1,477 más rápido. En Pixel 11 Pro GPU las mejoras son ×1,655 y ×1,221 en decode y ×1,955 y ×1,514 en prefill. En Galaxy S26 CPU el pico de memoria (`VmHWM`) es de 3,90 GB frente a 3,22 GB del archivo anterior.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo `model.litertlm` ocupa 2,41 GB; en Galaxy S26 CPU el pico de memoria medido es de 3,90 GB.
- GPU recomendadas: el modelo está pensado para GPUs móviles (Galaxy S26, Pixel 11 Pro) y para WebGPU en navegador; no se documentan requisitos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, por tamaño (2,41 GB en int4), aunque la model card solo reporta ejecuciones en móviles, Raspberry Pi y Mac.
- Opciones de despliegue: LiteRT-LM CLI (`litert-lm run`), `litert_lm_main` con `--backend gpu` o CPU, y el chat demo web con WebGPU.
- Latencia y throughput: TTFT de 5,77 s en Galaxy S26 CPU y 18,14 s en Raspberry Pi 5; decode de 2,5 a 21,9 tok/s según dispositivo y backend.
- Restricción conocida: en GPU y con prompts de más de unos 2.048 tokens puede copiar mal números largos o entrar en repeticiones sin dar error; la model card recomienda usar CPU para prompts largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.1-3B (LiteRT-LM) | 3B | 4096 | `.litertlm` | Apache-2.0 | Razonamiento on-device, cuantización int4 por bloques |
| Nanbeige4.1-3B (original) | 3B | no disponible | safetensors | Apache-2.0 | Modelo base sin cuantizar; requiere runtime estándar |
| Otros modelos 3B on-device | no disponible | no disponible | no disponible | no disponible | No hay datos comparables en la información proporcionada |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que la comparativa se limita a la relación entre el modelo base y su conversión.

## Limitaciones y advertencias

- El modo razonamiento no se puede desactivar: con litert-lm 0.19.2, `--thinking false` no tuvo efecto, por lo que conviene asignar un límite de tokens generoso.
- En Android, la ruta GPU requiere LiteRT-LM 0.19.0 o posterior.
- El CLI de litert-lm (0.14.0 a 0.19.2) reutiliza un `model.litertlm` descargado previamente sin comprobarlo contra el repositorio; copias antiguas o descargas incompletas siguen en uso hasta borrarlas manualmente.
- Posible problema en GPU con prompts de más de unos 2.048 tokens: copia incorrecta de números largos o repeticiones sin error; se recomienda CPU en esos casos.
- El archivo actual solo se ha probado con LiteRT-LM 0.19.0 (móviles y Mac) y 0.19.1-0.19.2 (Mac); runtimes anteriores no se probaron.
- El archivo no se ha ejecutado en iOS, aunque se externalizaron los embeddings para respetar el límite de 2 GiB por sección.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo de 3B, la fiabilidad en tareas complejas es limitada.
- Idiomas soportados: no disponibles; no se garantiza un buen rendimiento en castellano.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia en el repo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Nanbeige4.1-3B
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.1-3B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de chat: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Nanbeige4.1-3B
- Ficha de mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/nanbeige4.1-3b/CARD.md
