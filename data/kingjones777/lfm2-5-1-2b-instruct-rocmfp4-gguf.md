# kingjones777/LFM2.5-1.2B-Instruct-ROCmFP4-GGUF

## Resumen
`kingjones777/LFM2.5-1.2B-Instruct-ROCmFP4-GGUF` es una cuantización en formato ROCmFP4 del modelo instruct `LiquidAI/LFM2.5-1.2B-Instruct`, publicada por el usuario `kingjones777` para su uso en GPUs AMD con arquitectura gfx1151 (Ryzen AI Max+ 395, Radeon 8060S, familia Strix Halo). El archivo principal es un GGUF de 695.755.456 bytes (0,65 GiB) con 148 tensores y tipo `Q4_0_ROCMFP4_COHERENT` (ftype 102), distribuido en 92 tensores ROCmFP4, 55 F32 y 1 Q6_K correspondiente al embedding de tokens compartido con la proyección de salida.

La relevancia de este artefacto es doble: por un lado, es la primera cuantización ROCmFP4 publicada de un checkpoint LFM2.5, un formato de tensor en tiempo de ejecución que solo existe en el fork ROCmFPX de llama.cpp; por otro, incluye mediciones reproducibles de rendimiento en hardware Strix Halo (hasta 227,1 tok/s de generación y 6.992,6 tok/s de procesamiento de prompt en una máquina con 128 GB de memoria unificada). El modelo base pertenece a la familia LFM2 de Liquid AI, orientada a inferencia local en dispositivos con recursos limitados, con una ventana de contexto declarada de 128.000 tokens.

Conviene señalar que esta ficha describe el artefacto cuantizado y su ecosistema de ejecución, no el modelo base original: la cuantización ROCmFP4 está ligada a hardware AMD gfx1151 y a un runtime concreto (Super Roc o el fork ROCmFPX de llama.cpp), por lo que su portabilidad fuera de ese entorno es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `lfm2` (según metadatos del GGUF; arquitectura interna del modelo base no detallada en la información disponible) |
| Parametros totales | 1,2B (según el nombre del checkpoint base; recuento de parámetros del repo sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens (declarada en la model card; también se cita 32.768 en un ejemplo de lanzamiento) |
| Tipos de cuantizacion | ROCmFP4 (92 tensores), F32 (55 tensores), Q6_K (1 tensor, embedding de tokens); ftype 102 `Q4_0_ROCMFP4_COHERENT` y ftype 101 `Q4_0_ROCMFP4_LEAN` (idénticos en este checkpoint) |
| Idiomas soportados | no disponible |
| Licencia | `lfm1.0` (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp / ROCmFPX / Super Roc) |

## Arquitectura y entrenamiento
El artefacto es una cuantización de un modelo de la familia LFM2 de Liquid AI con arquitectura identificada en el GGUF como `lfm2`. La información disponible no detalla la arquitectura interna del modelo base (tipo de atención, capas, mecanismos de estado recurrente o híbridos), ni el volumen o composición de los datos de entrenamiento, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documenta el proceso de cuantización más allá de la distribución de tipos de tensor resultante.

El detalle técnico relevante de este repositorio es el formato ROCmFP4, un formato de tensor en tiempo de ejecución implementado en el fork ROCmFPX de llama.cpp y soportado por el motor Super Roc. El checkpoint enlaza la proyección de salida con el embedding de tokens (`token_embd.weight`), de modo que no existe un tensor `output.weight` independiente; por esa razón las recetas LEAN (ftype 101) y COHERENT (ftype 102) producen tipado y tamaño idénticos en este modelo, y solo se publica un archivo. La model card documenta además una comprobación negativa relevante: el especulador DSpark publicado por LiquidAI para este modelo degrada el rendimiento en este hardware (de 222,5 tok/s sin drafter a 159,3 tok/s con `--spec-type draft-dspark --spec-draft-n-max 8`, un −28,4 %), con longitud media aceptada de 2,34 y bloque de 9; el efecto fue negativo también en los tamaños 2.6B (−19,1 %) y 8B-A1B (−38,0 %).

## Capacidades
- Generación de texto conversacional en formato instruct (pipeline `text-generation`, etiqueta `conversational`).
- Modo de razonamiento opcional: la model card indica que el pensamiento se controla con `chat_template_kwargs.enable_thinking` por petición, o con `--think off` al lanzar el servidor. La model card menciona etiquetas think para este mecanismo.
- Soporte de tool calling / function calling: medido en 7/7 llamadas correctas con `tool_choice` en modo `required` y `auto` en la medición de Super Roc 0.20.0, y 7/8 en el benchmark de release candidate.
- Caché de prompt: se reporta reutilización de 4.833 de 4.853 tokens en el segundo turno.
- Contexto largo: carga declarada de 128.000 tokens en el servidor Super Roc.
- Generación de código: medida específica de generación de código con 6 prompts (223,3 tok/s de media, rango 222,6-223,9).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Asistente conversacional local en un Ryzen AI Max+ 395: el modelo puede servir chat multi-turno con caché de prompt (4.833/4.853 tokens reutilizados en el segundo turno) y un contexto declarado de 128.000 tokens, lo que permite mantener historiales largos sin salir del equipo.
- Automatización de agentes con tool calling: los 7/7 aciertos en llamadas a herramientas con `tool_choice` required y auto lo hacen apto para flujos de agente de un solo paso o encadenados donde el modelo debe elegir función y argumentos.
- Generación de código asistida en el editor: con 223,3 tok/s de media en generación de código sobre seis prompts, es viable como autocompletado o generación de bloques en un IDE local sin depender de la nube.
- Enrutado y clasificación de peticiones en pipelines locales: un modelo de 1,2B con 0,65 GiB de pesos puede actuar como primer eslabón (detección de intención, extracción de entidades, decisión de escalado) antes de invocar modelos mayores.
- Servidor compatible con API de OpenAI en red local: la etiqueta `endpoints_compatible` y el lanzamiento con `superroc serve --served-model-name lfm25-1.2b` permiten sustituir un endpoint remoto en herramientas que hablen ese protocolo.
- Evaluación de cuantizaciones ROCmFP4 en Strix Halo: el repositorio sirve como referencia reproducible para comparar throughput de prompt (5.303,6 tok/s a p1k; 3.344,4 tok/s a p8k) y de generación (198,69 tok/s a p1k; 158,39 tok/s a p8k) frente a k-quants estándar.
- Integración con Lemonade: la model card documenta `lemonade pull LFM2.5-1.2B-Instruct` y `lemonade chat`, lo que facilita desplegar el modelo en el stack de inferencia local de AMD sin configurar llama.cpp a mano.

## Benchmarks y rendimiento

Mediciones de rendimiento publicadas en la model card (AMD Ryzen AI Max+ 395, Radeon 8060S gfx1151, ROCm 7.13.0, 128 GB, una petición a la vez):

| Metrica | Valor |
|---|---|
| Tamano del archivo | 695.755.456 bytes (0,65 GiB) |
| Tiempo de carga | 1 s |
| Prompt tok/s (p1k) | 5.303,6 |
| Prompt tok/s (p8k) | 3.344,4 |
| Generacion tok/s (p1k) | 198,69 |
| Generacion tok/s (p8k) | 158,39 |
| Generacion de codigo tok/s | 202,2 (media de 2 prompts) |
| Tool calls correctas (required / auto) | 7/8 / 7/8 |
| Prompt cache turno 2 (cacheado / prompt) | 4.833 / 4.853 |
| Contexto cargado | 128.000 tokens |
| Drafter | off |

Mediciones adicionales del archivo LEAN (Super Roc, ROCm 7.13.0, temperatura 0, caché fría):

| Metrica | Valor |
|---|---|
| Procesamiento de prompt (1.585 tokens) | 6.992,6 tok/s |
| Generacion tras ese prompt (hasta 256 tokens) | 210,7 tok/s |
| Generacion de codigo, 6 prompts, hasta 256 tokens | 223,3 tok/s (222,6-223,9) |
| Tool calls correctas (required / auto) | 7/7 / 7/7 |
| Calidad | sin medicion registrada |

Medición con `llama-cli -ngl 999 -fa on -c 512 -n 64 --temp 0 --seed 1234`:

| Configuracion | Generacion |
|---|---|
| Este archivo | 227,1 tok/s |
| Sin drafter, benchmark de 3 repeticiones a `-c 2048 -n 512` | 222,5 tok/s |
| Con `--spec-type draft-dspark --spec-draft-n-max 8` | 159,3 tok/s (−28,4 %) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible; la propia model card indica que no hay medición de calidad registrada para el archivo LEAN.

## Requisitos de hardware
- VRAM/memoria: el archivo pesa 0,65 GiB, por lo que cabe holgadamente en memoria unificada o dedicada; en el entorno medido se usaron 125 GB de memoria unificada compartida con el sistema.
- Hardware objetivo: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, Strix Halo). El formato ROCmFP4 está atado a esta familia de GPU.
- GPU consumer: no hay datos de ejecución en GPUs NVIDIA o en Radeon de escritorio; el formato ROCmFP4 no es portable a runtimes estándar de llama.cpp.
- Despliegue: Super Roc (`superroc serve ... llm --model ... --context 128000 --think off`), fork ROCmFPX de llama.cpp, y Lemonade configurando `llamacpp.rocm_bin=/opt/superroc/lemonade`. vLLM, Ollama y TGI no están documentados para este archivo.
- Latencia y throughput: 227,1 tok/s de generación en `llama-cli` a contexto 512; 198,69 tok/s a p1k y 158,39 tok/s a p8k en Super Roc; 5.303,6 tok/s de prompt a p1k y 6.992,6 tok/s con un prompt de 1.585 tokens.
- Nota de rendimiento: no usar decodificación especulativa DSpark con este checkpoint en este hardware; el resultado medido es una pérdida neta de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (LFM2.5-1.2B-Instruct ROCmFP4) | 1,2B (nombre del checkpoint) | 128.000 | GGUF ROCmFP4 (0,65 GiB) | lfm1.0 | Hugging Face, 204 descargas, 0 likes |
| LiquidAI/LFM2.5-1.2B-Instruct (original) | 1,2B | 128.000 (declarado) | Pesos originales del modelo base | lfm1.0 | Hugging Face, oficial |
| Builds GGUF estándar de LFM2.5-1.2B-Instruct (LiquidAI, unsloth y otros) | 1,2B | 128.000 (declarado) | GGUF con k-quants estándar | lfm1.0 | Hugging Face |
| LFM2.5-2.6B-Instruct | 2,6B | no disponible | no disponible | lfm1.0 | Hugging Face |
| LFM2.5-8B-A1B | 8B totales, A1B activos | no disponible | no disponible | lfm1.0 | Hugging Face |

La comparativa de rendimiento entre este artefacto y los builds k-quant estándar no está disponible: la model card afirma que todos los builds públicos existentes de este modelo usan k-quants estándar, pero declara explícitamente que la comparación se hizo solo sobre el contenido del repositorio y que ningún build de terceros fue ejecutado ni medido.

## Limitaciones y advertencias
- Portabilidad muy restringida: ROCmFP4 solo existe en el fork ROCmFPX de llama.cpp y en Super Roc; no funcionará en llama.cpp upstream, Ollama, vLLM ni en GPUs NVIDIA.
- Hardware objetivo concreto: gfx1151 (Ryzen AI Max+ 395, Radeon 8060S). No hay datos de funcionamiento en otras GPUs AMD.
- Sin medición de calidad publicada para el archivo LEAN: la model card indica explícitamente que no hay medición de calidad registrada, por lo que la degradación introducida por la cuantización de 4 bits no está cuantificada.
- Licencia `lfm1.0` (etiquetada como `other` en Hugging Face): es necesario revisar el texto de la licencia antes de cualquier uso comercial; no se detallan aquí sus restricciones.
- Idiomas soportados no disponibles: no se puede asumir buen rendimiento fuera del inglés sin evaluación propia.
- Riesgo de alucinación: no hay datos de evaluación de fiabilidad; en un modelo de 1,2B es esperable un riesgo elevado en tareas de conocimiento factual.
- Decodificación especulativa DSpark: medida como pérdida neta en este hardware (−28,4 % en 1.2B, −19,1 % en 2.6B, −38,0 % en 8B-A1B); no debe activarse.
- Tool calling no perfecto: las mediciones reportan 7/8 en el release candidate de Super Roc 0.20.0 y 7/7 en la medición posterior, por lo que conviene validar en producción.
- Recuento de parámetros sin verificar en el repositorio: el tamaño de 1,2B proviene del nombre del checkpoint base, no de un recuento confirmado.
- Repositorio de terceros: no es una publicación oficial de Liquid AI; el mantenimiento y la trazabilidad dependen del autor `kingjones777`.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/kingjones777/LFM2.5-1.2B-Instruct-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Licencia: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/blob/main/LICENSE
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentación de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- Perfil de Carlo Pasquale: https://github.com/charlie12345
- Perfil de Donato Capitella: https://github.com/kyuz0
