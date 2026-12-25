# 977895k/Muse-Glimmer-1.5-30B-Fable-Pi-DFlash2-Tiiny-256K

## Resumen

Muse-Glimmer-1.5-30B-Fable-Pi-DFlash2-Tiiny-256K es un paquete de vision-lenguaje derivado de `meta-models/Muse-Glimmer-1.5-30B` (52 capas de lenguaje y 50 de vision) mediante el fine-tuning `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` y la fusion de dos LoRA: una orientada a codigo y otra orientada a agentes. El autor, `977895k`, lo publica como importable en TiinyOS para el acelerador XH2 NPU de 48 GB del dispositivo Tiiny Pocket, con licencia Apache 2.0 y un peso total en el repositorio de 22,8 GB.

Su rasgo tecnico principal es integrar decodificacion especulativa DFlash-2 (`s8_argmax`) con un drafter de bloques de 8 tokens que aprovecha taps de las capas [1, 13, 25, 37, 49] del modelo objetivo, junto con un encoder de vision dinamico W8 de 4096 parches (hasta 896x896 o 1176x672) y una ventana de contexto de 262.144 tokens. Segun las mediciones del autor en `Tiiny/Speed-Bench`, el modelo alcanza 39,7 tok/s de decodificacion con contexto de 4K y 30,1 tok/s con 128K en prompts de codigo, con un pico de 30.026 MiB de RAM en la NPU.

El modelo es relevante porque demuestra el uso de decodificacion especulativa compilada y cuantizacion W4/W8 especifica para hardware de inferencia dedicado, con soporte de function calling en formato ATEM XML y un servidor FastAPI compatible con OpenAI, cubriendo un caso de despliegue local de un modelo de 30.000 millones de parametros con entrada multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (52 capas de lenguaje + 50 capas de vision) |
| Parametros totales | 30B (segun denominacion del modelo; recuento exacto no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (256K) compartidos entre prompt, razonamiento y respuesta |
| Tipos de cuantizacion | W4 SSFP (pesos de lenguaje), FP16 (embeddings de tokens), W8 SSFP (encoder de vision dinamico) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; runtime empaquetado en `image.tar.zst` (347 MiB, Linux ARM64) |

## Arquitectura y entrenamiento

El paquete parte de `meta-models/Muse-Glimmer-1.5-30B` y se construye combinando el fine-tuning sin censura `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` con la fusion previa a la cuantizacion de dos LoRAs: `Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA` (destilacion orientada a codigo) y `Muse-Glimmer-1.5-30B-Pi-Agent-LoRA` (comportamiento de agente). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La inferencia se acelera mediante DFlash-2, un drafter del modelo `Muse-Glimmer-1.5-30B-assistant` con `block_size=8` y `ctx_window=256`, que toma activaciones de las capas 1, 13, 25, 37 y 49 del modelo objetivo y propone hasta 8 tokens por pasada de verificacion `s8_argmax`. El encoder de vision es una ViT dinamica cuantizada a W8 SSFP con `patch_capacity=4096` y `max_image_tokens=1024`, con redimensionado por area que preserva la relacion de aspecto; el autor la describe como 4 veces mas detallada que las exportaciones estandar de 448x448. El runtime fusionado (`_xh2_direct.so` y grafos de verificacion/argmax) se distribuye como contenedor importable en TiinyOS con servidor FastAPI compatible con OpenAI en el puerto 8080.

## Capacidades

- Generacion de texto y razonamiento en modo pensamiento activable o desactivable mediante `chat_template_kwargs.enable_thinking` (etiquetas think), con separacion del campo `reasoning_content`.
- Generacion de codigo; el autor reporta ejecucion correcta de tests unitarios en una prueba de `merge_intervals` en Python.
- Entrada multimodal imagen-texto: OCR de capturas de interfaz densas y descripcion de detalle fino (caso de prueba de un SVG de pelicano).
- Function calling en el formato `tools` de OpenAI (XML ATEM), con llamadas transmitidas en streaming o sin streaming y resultados multi-turno con `role: "tool"`.
- Uso en agentes y razonamiento de varios pasos, reforzado por el LoRA `Pi-Agent`.
- Ventana de contexto larga con cache KV de prefijo; prueba de needle-in-a-haystack superada con 31,6K tokens.
- Capacidad declarada como "uncensored" por la variante base empleada.
- Idiomas concretos: no disponible.

## Casos de uso

- Asistencia de codigo en local: la decodificacion especulativa DFlash-2 alcanza 39,7 tok/s a 4K y 34 tok/s a 64K con prompts de codigo (aceptacion media de 7,16/8), lo que hace viable un asistente de autocompletado y correccion dentro de la propia maquina sin depender de la nube.
- Analisis de repositorios grandes: con 262K tokens de contexto y cache KV de prefijo (en la prueba del autor, 0,63 s de prefill y 1,23 s totales tras cachear 31.582 tokens), se pueden procesar documentos o codebases extensos y realizar preguntas repetidas sobre ellos.
- Automatizacion con function calling: el soporte de `tools` en formato OpenAI permite conectar el modelo a APIs externas; el autor verifico el ciclo `finish_reason: "tool_calls"` con una funcion `get_weather` y respuesta posterior en lenguaje natural.
- Agentes multi-paso: el LoRA de agente permite encadenar llamadas a herramientas y resultados `role: "tool"` en conversaciones de varios turnos, adecuado para orquestacion de tareas locales.
- Procesamiento de documentos escaneados y capturas: el encoder W8 de 4096 parches logro un 8/8 literal en OCR de una captura de interfaz densa con `vis = 2,04 s`, util para extraccion de datos de facturas, formularios o pantallas.
- Despliegue en dispositivo dedicado: el paquete se importa directamente en TiinyOS sobre XH2 NPU de 48 GB, con arranque en frio de 22 s y 30.026 MiB de pico de memoria, lo que simplifica el despliegue on-device sin GPU de sobremesa.
- Interfaz compatible con clientes OpenAI: el servidor FastAPI en el puerto 8080 expone `/v1/chat/completions`, de modo que aplicaciones existentes pueden apuntar a la IP del dispositivo sin cambiar de cliente.

## Benchmarks y rendimiento

Mediciones del autor en `Tiiny/Speed-Bench` dentro del contenedor TiinyOS, con pensamiento desactivado, `temperature=0`, `max_tokens=512` y streaming SSE:

| Dataset | Contexto | Tokens entrada | Tokens salida | Prefill (tok/s) | TTFT (s) | Decode (tok/s) | Aceptacion media | Latencia E2E (s) | Memoria NPU |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `code` | 4K (n=3) | 3.930,0 | 131,3 | 529,5 | 7,6 | 39,7 | 7,16 | 10,8 | 61,25% |
| `code` | 64K (n=1) | 61.390,0 | 81,0 | 419,4 | 147,8 | 34,0 | 6,83 | 150,1 | 61,25% |
| `code` | 128K (n=1) | 104.353,0 | 85,0 | 354,8 | 308,5 | 30,1 | 6,62 | 311,3 | 61,25% |
| `general_qa` | 4K (n=3) | 4.101,3 | 133,0 | 538,3 | 12,6 | 10,9 | 2,13 | 24,5 | 61,25% |
| `general_qa` | 64K (n=1) | 62.185,0 | 136,0 | 418,4 | 150,0 | 10,7 | 2,36 | 162,7 | 61,25% |
| `general_qa` | 128K (n=1) | 111.099,0 | 125,0 | 346,6 | 337,2 | 9,5 | 2,27 | 350,3 | 61,25% |

Pruebas funcionales adicionales reportadas:

| Prueba | Resultado medido |
|---|---|
| Carga en frio | 22 s |
| Pico de RAM NPU | 30.026,0 / 49.024,0 MiB (61,25%); reserva configurada al 62% (30.720 MiB) |
| Prosa en ingles (3 prompts, pensamiento OFF) | Mediana 11,37 tok/s (rango 8,87-14,14) |
| Codigo Python (`merge_intervals`) | 37,11 tok/s (aceptacion 7,29), tests unitarios superados |
| Pensamiento ON | Superado, `reasoning_content` separado |
| Vision OCR 4K (captura UI densa) | 8/8 entradas literales, `vis = 2,04 s`, 22,33 tok/s (aceptacion 4,31) |
| Vision detalle 4K (SVG de pelicano) | `vis = 1,65 s`, 19,24 tok/s |
| Function calling OpenAI | Superado: `tool_calls` a `get_weather`, respuesta `14°C with light rain` |
| Needle-in-a-haystack 31,6K | Superado (`AMBER-7429-KESTREL`), prefill 66,0 s (477,5 tok/s), decode 21,01 tok/s |
| Cache KV de prefijo sobre el mismo documento | 31.582 tokens cacheados, prefill 0,63 s, total 1,23 s (54x mas rapido) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos estandar en la informacion disponible.

## Requisitos de hardware

- Inferencia prevista para XH2 NPU de 48 GB (Tiiny Pocket): pico medido de 30.026 MiB con reserva de 30.720 MiB (62%).
- Descarga total de ~22,86 GB (21,29 GiB); runtime empaquetado de 347 MiB para Linux ARM64.
- Tiempo de carga en frio de 22 s en el dispositivo objetivo.
- No se indica soporte para GPU NVIDIA (A100, H100, RTX 4090) ni para GPUs de consumo; la cuantizacion W4/W8 SSFP y el runtime `_xh2_direct.so` son especificos de esta plataforma.
- Opciones de despliegue documentadas: importacion en contenedor TiinyOS con servidor FastAPI compatible con OpenAI en el puerto 8080. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento de decodificacion dependiente del tipo de contenido: 30-40 tok/s en codigo frente a 9,5-11,4 tok/s en prosa abierta, segun la aceptacion del drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Fable-Pi-DFlash2-Tiiny-256K | 30B | 262.144 tokens | 39,7 tok/s decode (code 4K); 10,9 tok/s (QA 4K) en XH2 NPU | Apache 2.0 | Hugging Face, importable en TiinyOS |
| `meta-models/Muse-Glimmer-1.5-30B` (base) | 30B | no disponible | no disponible en esta informacion | no disponible | Hugging Face |
| `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` | 30B | no disponible | no disponible en esta informacion | no disponible | Hugging Face |
| `meta-models/Muse-Glimmer-1.5-30B-assistant` (drafter) | no disponible | `ctx_window=256` (ventana del drafter) | Se usa como drafter DFlash-2 | no disponible | Hugging Face |

Los tres referenciados pertenecen a la misma familia y forman parte de la construccion de este paquete; no se dispone de datos de rendimiento de modelos alternativos para una comparacion cuantitativa.

## Limitaciones y advertencias

- El rendimiento de decodificacion cae a menos de la tercera parte en prosa abierta: aceptacion media de 2,1-2,4/8 en `general_qa` frente a 6,6-7,2/8 en codigo, con 9,5-11,4 tok/s frente a 30-40 tok/s.
- Las mediciones de 64K y 128K se basaron en una unica muestra con prefill en frio (`cached_tokens=0`), por lo que carecen de intervalo de confianza robusto.
- Todo el rendimiento reportado corresponde exclusivamente a la XH2 NPU de 48 GB y a TiinyOS; no hay datos para otras plataformas y el runtime es Linux ARM64.
- El modelo declara ser "uncensored", lo que implica una menor aplicacion de filtros de seguridad; antes de un uso en produccion conviene evaluar el riesgo de contenido inapropiado.
- Riesgo de alucinacion inherente a un modelo de 30B cuantizado a W4; no se han publicado evaluaciones de veracidad al respecto.
- Idiomas soportados no documentados; las pruebas del autor son en ingles.
- La licencia Apache 2.0 permite uso comercial, pero el paquete depende de artefactos derivados (dos LoRA y la variante sin censura) cuyas licencias no se detallan en la informacion disponible y podrian imponer condiciones adicionales.
- El uso de la etiqueta `uncensored` procede de un fine-tuning de terceros; la procedencia de los datos de entrenamiento no esta documentada.
- Los pesos cuantizados W4/W8 SSFP no son portables a otros runtimes, lo que dificulta migrar el modelo a infraestructura alternativa.

## Enlaces

- Pagina del modelo: https://huggingface.co/977895k/Muse-Glimmer-1.5-30B-Fable-Pi-DFlash2-Tiiny-256K
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante sin censura: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- LoRA Coder Distill: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA
- LoRA Pi Agent: https://huggingface.co/jamesarslan/Muse-Glimmer-1.5-30B-Pi-Agent-LoRA
- Modelo assistant (drafter): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Dataset de benchmarks: https://huggingface.co/datasets/Tiiny/Speed-Bench
