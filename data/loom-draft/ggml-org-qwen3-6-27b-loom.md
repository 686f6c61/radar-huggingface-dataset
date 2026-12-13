# loom-draft/ggml-org-Qwen3.6-27B-loom

## Resumen

El modelo identificado como `loom-draft/ggml-org-Qwen3.6-27B-loom` no es un modelo de lenguaje entrenado desde cero, sino un paquete de despliegue en formato Loom para el checkpoint GGUF `ggml-org/Qwen3.6-27B-GGUF`, en su cuantizacion Q4_K_M. Lo publica el usuario `loom-draft` y esta pensado para ejecutarse sobre GPUs AMD concretas: la APU Ryzen AI Max+ 395 con grafica integrada "Strix Halo" (gfx1151) y la Radeon AI PRO R9700 (gfx1201, 32 GB). El paquete lo genera la herramienta `loom-next`, que produce programas `.loom` y una tarjeta `model.json` a partir del GGUF original sin modificarlo.

El interes tecnico del artefacto esta en el runtime: incluye presets de memoria, configuracion de decodificacion especulativa con un modelo borrador DFlash (Qwen3.6-27B-DFlash-Q4_K_M) y mediciones de rendimiento frente a llama.cpp ROCm sobre el mismo hardware. El modelo subyacente, Qwen3.6-27B, es un transformer multimodal de 27 000 millones de parametros con capacidad de vision (pipeline image-text-to-text) y modo de razonamiento opcional mediante etiquetas think.

La relevancia es acotada pero clara: demuestra que un modelo de 27B en Q4_K_M puede servirse en hardware AMD de consumo y estaciones de trabajo con una API compatible con OpenAI, y aporta cifras reproducibles de decode y prefill en Strix Halo. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB, lo que sugiere que los pesos no estan alojados en el propio repositorio sino que se materializan al hacer `loom-fetch`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) del modelo base Qwen3.6-27B; el paquete Loom no redefine la arquitectura |
| Parametros totales | 27 000 millones (27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65 536 tokens en la configuracion de llama.cpp de referencia (`-c 65536`); el preset Loom no explicita el valor |
| Tipos de cuantizacion | Q4_K_M (GGUF) para el modelo principal; Q4_K_M para el borrador DFlash |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3.6-27B-Q4_K_M.gguf`) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base: no se detallan el numero de tokens, la composicion del dataset ni si hubo RLHF, DPO o cualquier otra fase de alineamiento. Lo unico confirmado es que se parte del checkpoint GGUF publicado por `ggml-org`, sin modificaciones, y que la variante es multimodal con entrada de imagen y texto.

La innovacion del artefacto esta en el runtime Loom y en su preset. El paquete define un pool de memoria fijo (`--pool_backing=fixed`), precarga de parametros en host (`--parameter_mode=preload`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). Incorpora decodificacion especulativa con un modelo borrador DFlash de Qwen3.6-27B con profundidad de borrador 3, frente a `--spec-draft-n-max 15` en llama.cpp. Se ofrecen dos presets, `chat` y `chat-r9700`, segun la GPU objetivo.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat propia y parametro `enable_thinking` para activar o desactivar el razonamiento.
- Razonamiento opcional mediante etiquetas think, desactivado por defecto en el ejemplo de la model card.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que habilita tareas de descripcion, extraccion de informacion y VQA.
- Servicio mediante API compatible con OpenAI (`/v1/chat/completions`).
- Decodificacion especulativa con modelo borrador DFlash para acelerar la generacion.
- Soporte de multiples flujos concurrentes: el benchmark reporta 4 streams agregados.
- Tool calling, function calling y comportamiento agentico: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: servir el paquete con `loom-serve` expone un endpoint compatible con OpenAI, lo que permite conectar clientes existentes sin adaptadores y mantener los datos en la maquina.
- Procesamiento de documentos largos: con contexto de hasta 65 536 tokens y prefill de 449,5 tok/s a 32k en Strix Halo, resulta viable resumir o extraer datos de contratos, informes o expedientes extensos en una sola pasada.
- Analisis de imagenes en local: al ser image-text-to-text, admite clasificacion, descripcion o extraccion de campos de capturas, facturas o fotografias sin enviar el contenido a un servicio externo.
- Prototipado de agentes con razonamiento controlado: el flag `enable_thinking` permite alternar entre respuestas rapidas y cadenas de razonamiento segun la etapa del pipeline, ajustando coste y latencia.
- Evaluacion de hardware AMD para inferencia: las mediciones incluidas (decode 20,3-22,6 tok/s, prefill 449,5-520,0 tok/s) sirven como referencia para dimensionar despliegues en Strix Halo o R9700.
- Servicio multiusuario ligero: con 4 streams agregando 42,6 tok/s de decode en Strix Halo, es adecuado para un equipo pequeno con carga moderada y sin requisitos de baja latencia estrictos.
- Entorno de desarrollo sin GPU NVIDIA: el paquete evita depender de CUDA y permite integrar el modelo en flujos de CI o demos sobre hardware AMD.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Strix Halo (gfx1151), comparadas con llama.cpp ROCm b1374, misma cuantizacion y mismos prompts, mediana de 3 sesiones:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp |
|---|---|---|---|
| Decode tok/s, prompt corto | no medido | 22,6 | no disponible |
| Decode tok/s, contexto 2k | no medido | 20,3 | no disponible |
| Decode tok/s, contexto 32k | no medido | 20,6 | no disponible |
| Prefill tok/s, documento 1k | no medido | 509,8 | no disponible |
| Prefill tok/s, documento 2k | no medido | 514,7 | no disponible |
| Prefill tok/s, documento 8k | no medido | 520,0 | no disponible |
| Prefill tok/s, documento 16k | no medido | 495,5 | no disponible |
| Prefill tok/s, documento 32k | no medido | 449,5 | no disponible |
| 4 streams, decode agregado | no medido | 42,6 | no disponible |
| Tokens borrador aceptados | no disponible | no disponible | n/a |

La tabla de la Radeon AI PRO R9700 aparece truncada en la informacion disponible, por lo que no se pueden reproducir sus cifras. Tampoco se incluyen resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) para el modelo base.

## Requisitos de hardware

- VRAM estimada: un modelo de 27B en Q4_K_M ocupa del orden de 16-17 GB de pesos; con cache KV para 65 536 tokens y el borrador DFlash, el consumo se situa por encima de los 20 GB. La cifra exacta del preset no esta publicada.
- GPUs soportadas explicitamente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU de consumo: no se confirma compatibilidad con Radeon RX de gama consumer; el paquete solo declara los dos destinos anteriores.
- Despliegue: runtime Loom mediante `pipx install "hrx-loom[hf]==0.2.0"`, `loom-fetch` para materializar el paquete y `loom-serve` para servir la API. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con este paquete; llama.cpp solo aparece como referencia de comparacion.
- Throughput medido en Strix Halo: 20,3-22,6 tok/s de decode en un flujo, 42,6 tok/s agregados con 4 flujos y 449,5-520,0 tok/s de prefill.
- Latencia: no se publican valores de time-to-first-token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.6-27B (este paquete Loom) | 27B | 65 536 en la config de referencia | MIT | Paquete Loom para Strix Halo y R9700 | Multimodal, decodificacion especulativa DFlash |
| ggml-org/Qwen3.6-27B-GGUF | 27B | no disponible | no disponible | GGUF generico | Checkpoint de origen, sin preset de hardware |
| Anbeeld/Qwen3.6-27B-DFlash-GGUF | no disponible | no disponible | no disponible | GGUF | Modelo borrador usado para decodificacion especulativa |

No se dispone de datos de benchmarks del modelo base que permitan comparar calidad frente a otras familias de tamano similar.

## Limitaciones y advertencias

- El repositorio no contiene los pesos: el tamano declarado es 0.0 GB y los ficheros se materializan con `loom-fetch`, por lo que la disponibilidad depende de ese paso y de la conexion al Hub.
- Dependencia fuerte de hardware: solo se declaran dos GPUs AMD concretas; no hay garantia de funcionamiento en otras Radeon, en NVIDIA ni en CPU.
- El runtime Loom (`hrx-loom 0.2.0`) es joven y la propia model card indica que el commit de `hrx-system` es desconocido y se recupero a posteriori, lo que complica la reproducibilidad exacta.
- Las mediciones se hicieron en runners de DevLab que varian entre sesiones, y los margenes frente a llama.cpp no estan calculados en la tabla publicada.
- No hay informacion sobre sesgos, tasas de alucinacion ni calidad multilingue del modelo base en la documentacion proporcionada.
- La licencia MIT se aplica al paquete, pero no se confirma la licencia del checkpoint Qwen3.6-27B subyacente; conviene verificarla antes de un uso comercial.
- El modo de razonamiento esta desactivado por defecto en el ejemplo; activarlo incrementa el consumo de tokens y la latencia.
- Ausencia total de adopcion (0 descargas, 0 likes) implica que el paquete no ha sido validado por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ggml-org-Qwen3.6-27B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen3.6-27B-GGUF
- Modelo borrador DFlash: https://huggingface.co/Anbeeld/Qwen3.6-27B-DFlash-GGUF
- Runtime Loom (hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-next: https://github.com/loom-fun/loom-next
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecucion de referencia en DevLab: https://github.com/loom-fun/loom-next/actions/runs/46034834934
