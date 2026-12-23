# litert-community/OLMo-2-1B-Instruct

## Resumen

OLMo-2-1B-Instruct en formato LiteRT-LM es una conversión del modelo allenai/OLMo-2-0425-1B-Instruct al formato `.litertlm` de Google, realizada por la comunidad litert-community mediante la herramienta oficial litert-torch. El objetivo es ejecutar generación de texto en dispositivos (on-device), desde móviles Android hasta portátiles, sin depender de la nube.

El archivo principal, `OLMo-2-1B-Instruct_q4_block32_ekv4096.litertlm` (0,93 GB), aplica cuantización int4 por bloques de 32 con recorte óptimo OCTAV y embeddings en int8, con una ventana de contexto de 4096 tokens en la caché KV. El paquete incluye el tokenizador y la plantilla de prompt nativa de Tülu de OLMo-2, de modo que no requiere ficheros auxiliares.

Su relevancia radica en que OLMo-2 es una familia totalmente abierta (pesos, datos y código de entrenamiento bajo Apache-2.0) y esta conversión demuestra que un modelo de 1B puede ejecutarse en un teléfono de 8 GB con velocidades de decodificación de decenas de tokens por segundo, habilitando aplicaciones de IA local con privacidad y sin latencia de red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (OLMo-2 de AllenAI; detalles finos no disponibles en la información proporcionada) |
| Parametros totales | 1B (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (caché KV, `ekv4096`) |
| Tipos de cuantizacion | int4 por bloques (block 32) + OCTAV optimal-clipping, simétrico; embeddings int8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); fichero de 0,93 GB |
| Modelo base | allenai/OLMo-2-0425-1B-Instruct |
| Tamaño del repositorio | 4,7 GB |
| Librería | litert-lm |

## Arquitectura y entrenamiento

El modelo subyacente es OLMo-2-0425-1B-Instruct de AllenAI, un transformer decoder-only de aproximadamente 1.000 millones de parámetros, afinado para instrucciones. La model card de esta conversión no detalla la composición del dataset de entrenamiento, el número de tokens ni si se emplearon técnicas de RLHF o DPO; esa información corresponde a la model card del modelo base, no incluida aquí.

La innovación técnica de esta ficha es la conversión a LiteRT-LM, el runtime on-device de Google (nuevo nombre de TensorFlow Lite). La conversión se realizó con litert-torch (antiguo ai-edge-torch) sin parches: la model card cita que un modelo PyTorch convertido sin modificar con `litert_torch.convert` coincidió con el original con un error de 4e-7 en un Galaxy S26. La cuantización int4 blockwise con OCTAV reduce el peso a 0,93 GB manteniendo precisión razonable, y el bundle integra tokenizador y plantilla de prompt Tülu (`<|user|>` / `<|assistant|>`, token de parada `<|endoftext|>`).

## Capacidades

- Generación de texto en inglés (idiomas soportados no disponibles; la plantilla Tülu sugiere entrenamiento principal en inglés).
- Instrucciones conversacionales multi-turno mediante la plantilla Tülu incluida en el bundle.
- Ejecución on-device en Android (Google AI Edge Gallery, API Kotlin `com.google.ai.edge.litertlm:litertlm-android`), macOS, Linux y Windows.
- Inferencia en navegador mediante WebGPU (demo web oficial con descarga de 931 MB).
- Servidor local compatible con OpenAI API (`litert-lm serve`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente conversacional offline en móvil Android: el bundle de 0,93 GB cabe en un teléfono de 8 GB y se importa directamente desde Google AI Edge Gallery sin ordenador ni `adb`; adecuado para chats privados sin conexión.
- Chat en navegador con WebGPU: la demo oficial carga el modelo desde la rama `web` y permite probar generación de texto en el cliente sin instalación, útil para demos y prototipos.
- Servidor local compatible con OpenAI API: `litert-lm serve` expone un endpoint local, lo que permite integrar el modelo en aplicaciones de escritorio o scripts que ya hablan el protocolo OpenAI.
- Aplicaciones Android embebidas: mediante la API Kotlin `litertlm-android` se puede incrustar el modelo en apps nativas para funciones como resumen de notas o respuestas sugeridas, con latencia local.
- Prototipado de pipelines de IA en el borde: al ejecutarse en macOS, Linux y Windows con el mismo bundle, sirve para validar lógica de prompting y plantillas antes de desplegar en dispositivos.
- Evaluación de cuantización int4 en producción: útil para investigadores que quieran medir el impacto de la cuantización block 32 + OCTAV frente al modelo base en tareas concretas.
- Educación y experimentación: al ser Apache-2.0 y totalmente abierto (modelo base OLMo-2), es adecuado para cursos y estudios sobre modelos pequeños en dispositivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye mediciones de rendimiento de inferencia:

| Metrica | Valor | Entorno |
|---|---|---|
| Decodificacion | 48,8 tokens/s | Galaxy S26 GPU, LiteRT-LM v0.19.0, fichero previo a 2026-12-14 |
| Prefill | 690 tokens/s (1024 tokens) | Galaxy S26 GPU, LiteRT-LM v0.19.0 |
| Error de conversion | 4e-7 | Galaxy S26, LiteRT 2.2.0, Android 16, 2026-09-05 |

La model card menciona además mediciones en Apple M4 Max con `litert-lm benchmark` (`-p 256 -d 256 --runs 3`, max-num-tokens 4096) y `--backend gpu` con Metal, pero los valores concretos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero pesa 0,93 GB; con caché KV de 4096 tokens y overhead del runtime, se estima un uso de memoria en torno a 1,5-2 GB, aunque no se da una cifra oficial.
- Cabe en un teléfono Android de 8 GB (la model card lo indica explícitamente).
- GPU recomendadas: Galaxy S26 GPU (medido); Apple M4 Max con Metal/WebGPU (medido); no se especifican otras GPU.
- En macOS, `--backend gpu` usa el acelerador WebGPU de LiteRT (litert-lm 0.20.0).
- Opciones de despliegue: CLI `litert-lm` (run, import, serve, benchmark), Google AI Edge Gallery en Android, API Kotlin `litertlm-android`, demo web con WebGPU.
- Requisito de Python: 3.10 o superior para el paquete `litert-lm`.
- Latencia/throughput: 48,8 tokens/s de decodificación y 690 tokens/s de prefill en Galaxy S26 GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, el modelo base allenai/OLMo-2-0425-1B-Instruct (Apache-2.0, 1B parámetros) es la alternativa directa en formato safetensors/PyTorch, mientras que esta conversión aporta el formato `.litertlm` para ejecución on-device. Otras alternativas de modelos de ~1B (por ejemplo, familias Qwen o Llama de tamaño similar) no aparecen en la información disponible, por lo que no se comparan cifras.

## Limitaciones y advertencias

- Problema conocido en GPU: con la configuración por defecto, en prompts de más de ~2048 tokens (incluyendo system prompt y turnos previos), el fichero puede copiar mal números largos o caer en repeticiones sin lanzar error; la model card recomienda usar CPU para prompts largos.
- Riesgo de alucinación: inherente a un modelo de 1B parámetros; no hay datos de evaluación en la información disponible.
- Idiomas: no disponibles; la plantilla Tülu y el modelo base sugieren un rendimiento principal en inglés.
- Contexto limitado a 4096 tokens en la caché KV.
- Caché de descargas: versiones de litert-lm (0.14.0 a 0.19.2) pueden reutilizar ficheros incompletos o antiguos en `~/.litert-lm/cache/huggingface/litert-community/OLMo-2-1B-Instruct/` sin verificar tamaño; si el fichero se reemplazó el 2026-12-14, hay que borrarlo manualmente antes de volver a ejecutar.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base (también Apache-2.0) y las dependencias del runtime LiteRT-LM.
- La model card advierte de que el problema de prompts largos en GPU no se ha probado específicamente para este fichero, sino que se observó en otros ficheros construidos de la misma forma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/OLMo-2-1B-Instruct
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Demo web de chat: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/OLMo-2-1B-Instruct
- Google AI Edge Gallery: https://github.com/google-ai-edge/gallery
- Benchmark de referencia (LiteRT vs otros runtimes en Android): https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
