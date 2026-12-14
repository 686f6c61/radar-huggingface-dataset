# loom-fun/Inkling-2-Mini-Loom-gfx1150

## Resumen

Inkling-2-Mini-Loom-gfx1150 es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) publicado por loom-fun para el checkpoint GGUF `Inkling-2-Mini-UD-Q4_K_XL.gguf` de unsloth/Inkling-2-Mini-GGUF. No se trata de un modelo nuevo entrenado desde cero, sino de una empaquetación optimizada para el runtime Loom (`loom-serve`) sobre GPUs AMD con arquitectura gfx1150, en concreto la Radeon 890M integrada en el Ryzen AI 9 HX 375.

El modelo subyacente es multimodal (pipeline `image-text-to-text`) con una ventana de contexto nativa de 1.048.576 tokens, según indica la model card. El paquete incorpora decodificación especulativa mediante un borrador DSpark (`dspark-Inkling-2-Mini-Q8_0.gguf`) y está pensado para servir el modelo en equipos con memoria unificada (GTT) en lugar de VRAM dedicada.

Su relevancia radica en que demuestra una ruta de inferencia alternativa a llama.cpp sobre hardware AMD integrado, con ganancias medidas de throughput frente a llama.cpp ROCm en el mismo GGUF y la misma máquina, y con un preset de contexto reducido (65.536 tokens) ajustado al presupuesto de memoria de 25 GB del equipo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens nativos; preset servido en Radeon 890M: 65.536 tokens por peticion |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (checkpoint base); borrador DSpark Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en programas `.loom` + `model.json`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, capas, cabezas ni datos de entrenamiento). Lo que si se documenta es el pipeline multimodal `image-text-to-text` y una ventana de contexto nativa de 1.048.576 tokens, lo que sugiere un modelo de contexto largo con capacidad de vision.

El componente diferencial de este repositorio es el sistema de inferencia: el paquete Loom incluye programas precompilados para gfx1150 y una tarjeta `model.json` con presets (`chat-gfx1150`) que fijan `context_capacity` a 65.536 y `prefill_capacity` a 2.048 para el presupuesto de memoria de 25 GB. Se emplea decodificacion especulativa con un modelo borrador DSpark Q8_0 y profundidad de borrador 7 en Loom (frente a `--spec-draft-n-max 3` en llama.cpp), con una tasa de aceptacion medida del 78 % en un flujo y del 58 % en cuatro flujos concurrentes. El paquete tambien expone un parametro `enable_thinking` en el template de chat para activar o desactivar el modo de razonamiento extendido.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con `/v1/chat/completions`.
- Procesamiento de imagen y texto (`image-text-to-text`), segun el pipeline declarado.
- Modo de razonamiento opcional controlable con `enable_thinking` en `chat_template_kwargs`.
- Contexto largo: hasta 1.048.576 tokens nativos, limitado a 65.536 por peticion en el preset de Radeon 890M.
- Decodificacion especulativa integrada con borrador DSpark para acelerar la generacion.
- Servicio concurrente: el benchmark reporta 4 flujos en paralelo con decodificacion agregada de 41,8 tok/s.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local en portatiles AMD: el paquete se sirve con `loom-serve` sobre la Radeon 890M usando memoria GTT, lo que permite ejecutar un modelo multimodal de contexto largo sin GPU dedicada, con 27,2 tok/s en decodificacion de prompt corto.
- Analisis de documentos extensos: el preset de 65.536 tokens por peticion permite procesar informes o contratos largos en una sola pasada, con prefill medido de 705,5 tok/s para un documento de 32k tokens.
- Procesamiento de imagenes con descripcion textual: al ser un modelo `image-text-to-text`, se puede usar para generar descripciones, extraer informacion de capturas o clasificar imagenes acompanadas de instrucciones en texto.
- Servicio de chat concurrente de baja escala: con 4 flujos en paralelo y 41,8 tok/s agregados, es adecuado para equipos pequenos o entornos de desarrollo compartido donde no se requiere un servidor GPU dedicado.
- Evaluacion y prototipado de inferencia en AMD: el paquete sirve como referencia reproducible para comparar Loom frente a llama.cpp ROCm sobre el mismo GGUF, con metodologia y cifras publicadas en la model card.
- Razonamiento opcional bajo demanda: el flag `enable_thinking` permite desactivar el modo de razonamiento en cargas sensibles a latencia (chat simple) y activarlo en tareas que requieran pasos intermedios.
- Integracion en pipelines locales de CI o pruebas: al exponer una API compatible con OpenAI en `127.0.0.1:8080`, se puede conectar a clientes existentes sin adaptadores adicionales.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI 9 HX 375 con Radeon 890M (gfx1150), 32 GB LPDDR5X-7500, Ubuntu 26.04.1 LTS, comparando Loom 0.3.0 frente a llama.cpp ROCm b1394 con el mismo GGUF y prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 27,2 | +172 % | 36 % |
| Decode tok/s, contexto 2k | 22,7 | +53 % | 32 % |
| Decode tok/s, contexto 32k | 19,8 | +89 % | 32 % |
| Prefill tok/s, documento 1k | 807,1 | +349 % | 15 % |
| Prefill tok/s, documento 2k | 813,6 | +332 % | 16 % |
| Prefill tok/s, documento 8k | 811,7 | +341 % | 17 % |
| Prefill tok/s, documento 16k | 788,6 | +394 % | 17 % |
| Prefill tok/s, documento 32k | 705,5 | +564 % | 16 % |
| 4 flujos, decode agregado tok/s | 41,8 | +84 % | 5 % |
| Tokens borrador aceptados (especulativa) | 78 % | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son exclusivamente de throughput de inferencia.

## Requisitos de hardware

- Memoria: el preset de referencia usa `--memory_bytes=25000000000` (25 GB) sobre memoria GTT; requiere un GTT de al menos 24 GiB, lo que en la practica implica un equipo con 32 GB de RAM y configuracion `sudo amd-ttm --set 24`.
- GPU objetivo: AMD Radeon 890M (gfx1150) integrada en Ryzen AI 9 HX 375; los ficheros del paquete son los mismos en cualquier GPU, pero el preset `chat-gfx1150` esta ajustado a ese hardware.
- VRAM dedicada: no aplica en el equipo de referencia, ya que la Radeon 890M usa RAM del sistema a traves de GTT.
- Cabe en GPU consumer: si, en iGPU AMD con arquitectura gfx1150 y al menos 24 GiB de GTT; no hay datos para GPUs NVIDIA ni para GPUs AMD dedicadas.
- Opciones de despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve`; el modelo base tambien es ejecutable con llama.cpp ROCm (b1394) segun la comparativa publicada.
- Latencia y throughput: 27,2 tok/s en decode con prompt corto, 19,8 tok/s con contexto de 32k, y 705,5-813,6 tok/s en prefill segun longitud del documento, medidos con espera activa (`completion_spin_ns=4294967295`).

## Comparativa con modelos similares

| Aspecto | Inkling-2-Mini-Loom-gfx1150 | unsloth/Inkling-2-Mini-GGUF (base) | llama.cpp ROCm b1394 sobre el mismo GGUF |
|---|---|---|---|
| Naturaleza | Paquete Loom para gfx1150 | Checkpoint GGUF cuantizado UD-Q4_K_XL | Runtime de inferencia |
| Contexto | 65.536 tokens por peticion en el preset de 890M (1.048.576 nativos) | 1.048.576 tokens nativos | Configurado con `-c 65536` en la comparativa |
| Decode prompt corto | 27,2 tok/s | no disponible | Inferior en +172 % respecto a Loom |
| Prefill 32k | 705,5 tok/s | no disponible | Inferior en +564 % respecto a Loom |
| Decodificacion especulativa | DSpark, profundidad 7, 78 % de aceptacion | No aplica | DSpark, `--spec-draft-n-max 3` |
| Licencia | MIT | MIT (heredada) | No aplica |
| Disponibilidad | Hugging Face, 0 descargas | Hugging Face (repositorio base) | Repositorio llama.cpp |

No se dispone de datos de otros modelos de la misma categoria (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y un tamano de repo de 0,0 GB en la metadata de Hugging Face; conviene verificar la integridad de los ficheros antes de usarlo en produccion.
- El preset servido limita el contexto a 65.536 tokens por peticion en la Radeon 890M, muy por debajo de los 1.048.576 tokens nativos, por restricciones del presupuesto de memoria de 25 GB.
- El rendimiento publicado corresponde a una unica maquina (HP OmniBook Ultra 14, Ryzen AI 9 HX 375, Radeon 890M) y no a un runner de DevLab; no hay garantia de que se reproduzca en otro hardware.
- La comparativa frente a llama.cpp no re-midio llama.cpp para este paquete y uso los valores por defecto de cada motor, sin barrido de ajuste en ninguno de los dos.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; las cifras de rendimiento dependen de esa configuracion.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni calidad del modelo base en tareas de razonamiento o codigo.
- La licencia MIT permite uso comercial, pero se hereda del checkpoint base y del paquete; no se documentan restricciones adicionales.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse su disponibilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun/Inkling-2-Mini-Loom-gfx1150
- Modelo base GGUF: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
