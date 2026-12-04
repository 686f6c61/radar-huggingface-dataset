# 1bit-MONSTER/q35-upstream-loom

## Resumen

Qwen3.5-35B-A3B-MTP (UD-Q4_K_XL) para AMD Loom es un paquete de despliegue publicado por el usuario 1bit-MONSTER bajo el identificador `1bit-MONSTER/q35-upstream-loom`. No se trata de un modelo entrenado desde cero, sino de una distribucion empaquetada del checkpoint GGUF sin modificar `unsloth/Qwen3.5-35B-A3B-MTP-GGUF`, concretamente el fichero `Qwen3.5-35B-A3B-UD-Q4_K_XL.gguf`. El paquete incluye programas `.loom` y una tarjeta `model.json` generados con el flujo de trabajo loom-skills sobre una maquina AMD Ryzen AI Max+ 395 "Strix Halo".

El modelo base es un transformer de tipo mezcla de expertos (MoE) de la familia Qwen3.5, con 35B parametros totales y 3B parametros activos por token, segun se deduce de la nomenclatura "35B-A3B". Incorpora soporte multimodal de imagen a texto (pipeline `image-text-to-text`), modo de razonamiento activado por defecto y decodificacion especulativa mediante un drafter DFlash. El contexto maximo no se especifica en la informacion disponible.

Su relevancia radica en que demuestra un stack de inferencia alternativo (Loom sobre IREE/ROCm) que supera a llama.cpp ROCm en las mediciones del autor sobre hardware Strix Halo: hasta +44 % en decodificacion con contexto de 2k tokens y hasta +112 % en prefill de documentos de 16k tokens. La licencia MIT facilita su uso comercial, aunque las cifras de rendimiento proceden de una unica sesion de medicion y deben tomarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal imagen-texto |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (segun nomenclatura "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); otras cuantizaciones del base no confirmadas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` y `model.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de la familia Qwen3.5 con 35B parametros totales y 3B activos, lo que reduce el coste computacional por token al enrutar cada token solo a un subconjunto de expertos. El checkpoint distribuido aqui es una cuantizacion UD-Q4_K_XL en formato GGUF, sin modificaciones respecto al original de unsloth. La model card no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable no esta en el modelo sino en el stack de despliegue: Loom, construido sobre IREE y ROCm, con decodificacion especulativa DFlash de profundidad 3 activada por defecto y un drafter separado (`Anbeeld/Qwen3.5-35B-A3B-DFlash-GGUF`). El paquete incluye ajustes de memoria (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns`), y en hosts con memlock de 8 MiB requiere ejecutarse bajo `systemd-run` con `io_uring_setup` deshabilitado para que IREE use su proactor POSIX.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" activado por defecto; se desactiva con `chat_template_kwargs: {"enable_thinking": false}`.
- Entrada de imagenes y generacion de texto a partir de ellas (pipeline `image-text-to-text`).
- Tool calling y function calling en formato OpenAI (`tools` y `tool_calls`).
- API compatible con OpenAI en `/v1/chat/completions`.
- Decodificacion especulativa DFlash con profundidad 3 y drafter dedicado.
- Servicio multistream: la model card reporta mediciones con 4 peticiones paralelas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Razonamiento multi-paso y uso como agente: no confirmado explicitamente en la model card.

## Casos de uso

- Asistente conversacional local en hardware Strix Halo: el paquete esta optimizado para AMD Ryzen AI Max+ 395 con Radeon 8060S, de modo que se puede servir un modelo de 35B en una maquina de escritorio con API compatible con OpenAI.
- Procesamiento de documentos largos: con un prefill medido de 2.089 tok/s a 32k tokens, resulta adecuado para resumir o extraer informacion de documentos extensos en local.
- Analisis de imagenes en flujos internos: al aceptar entrada de imagen, puede describir capturas, diagramas o documentos escaneados sin enviar datos a la nube.
- Automatizacion con herramientas: el soporte de `tools` y `tool_calls` permite integrarlo en agentes que consultan APIs, bases de datos o sistemas internos.
- Razonamiento asistido con modo thinking: para tareas de analisis que se benefician de cadenas de razonamiento, activando el modo por defecto y desactivandolo cuando se prioriza latencia.
- Servicio multiusuario ligero: con 4 streams agregados de 164,8 tok/s en las mediciones del autor, puede atender varias sesiones concurrentes en una sola GPU integrada.
- Evaluacion de stacks de inferencia alternativos: util para equipos que comparan Loom/IREE frente a llama.cpp ROCm en el mismo hardware y cuantizacion.

## Benchmarks y rendimiento

Mediciones del autor en AMD Ryzen AI Max+ 395 (Radeon 8060S), GGUF UD-Q4_K_XL, comparando Loom frente a llama.cpp ROCm. Valores medianos de una unica sesion; carga del sistema entre 3,84 y 5,26 de media en 32 nucleos.

| Metrica | llama.cpp | Loom | Margen |
|---|---|---|---|
| Decode tok/s, prompt corto | 62,5 | 86,0 | +38 % |
| Decode tok/s, contexto 2k | 52,8 | 75,8 | +44 % |
| Decode tok/s, contexto 32k | 41,1 | 43,2 | +5 % |
| Prefill tok/s, documento 1k | 1.321,1 | 2.268,0 | +72 % |
| Prefill tok/s, documento 2k | 1.281,2 | 2.443,8 | +91 % |
| Prefill tok/s, documento 8k | 1.298,3 | 2.680,0 | +106 % |
| Prefill tok/s, documento 16k | 1.159,3 | 2.462,5 | +112 % |
| Prefill tok/s, documento 32k | 988,3 | 2.089,2 | +111 % |
| 4 streams, decode agregado tok/s | 136,8 | 164,8 | +20 % |
| Tokens draft aceptados | — | no medido | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware de referencia: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), memoria unificada; el paquete esta pensado para esta plataforma.
- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_XL de 35B MoE requiere del orden de 20 GB de pesos, aunque la cifra exacta no aparece en la model card.
- GPU recomendadas: Radeon 8060S (integrada en Strix Halo) es el objetivo declarado; otras GPU AMD con ROCm no estan validadas en la informacion disponible.
- GPU de consumo: no hay datos sobre compatibilidad con RTX 4090 u otras GPU NVIDIA; el stack Loom descrito se apoya en ROCm.
- Despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve`; en hosts con memlock de 8 MiB, lanzar bajo `systemd-run` con `SystemCallFilter=~io_uring_setup`.
- Rendimiento medido: 86 tok/s en decodificacion de prompt corto, 43,2 tok/s a 32k de contexto y 164,8 tok/s agregados con 4 streams.
- Techo roofline estimado por el autor: 228 GB/s de ancho de banda efectivo y 44 TFLOP/s sostenidos a 85 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B-MTP (este paquete) | 35B totales / 3B activos | no disponible | MIT | Hugging Face, formato Loom/GGUF | Optimizado para Loom en Strix Halo |
| Qwen3.5-35B-A3B-MTP-GGUF (unsloth) | 35B totales / 3B activos | no disponible | no disponible en la informacion | Hugging Face, GGUF | Checkpoint base sin empaquetar |
| llama.cpp ROCm (motor, no modelo) | n/a | n/a | MIT | Repositorio publico | Referencia de rendimiento en la misma maquina |

No se dispone de datos de benchmarks de calidad para comparar con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las cifras de rendimiento proceden de una unica sesion de medicion, con carga del sistema elevada (media de 3,84 a 5,26 en 32 nucleos); el propio autor las describe como un suelo, no como una medicion en maquina en reposo.
- La comparacion con llama.cpp no equilibra las opciones: Loom usa decodificacion especulativa DFlash y llama.cpp no, y los argumentos del servidor llama.cpp no se registraron.
- La fila de decode a prompt corto supera el techo roofline modelado (106 %), lo que indica que la estimacion del techo es aproximada.
- No se han publicado resultados de benchmarks de calidad; no hay evidencia en la informacion disponible sobre MMLU, HumanEval u otras metricas.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- Longitud de contexto no disponible; las mediciones llegan a 32k tokens, pero no se confirma el maximo del modelo.
- Sesgos y riesgo de alucinacion: no documentados en la model card; aplican los riesgos habituales de un modelo de lenguaje sin evaluacion publicada.
- La licencia MIT del paquete no necesariamente cubre el modelo base si este tuviera terminos adicionales; conviene verificar la licencia del checkpoint original de Qwen.
- El despliegue requiere un stack poco comun (Loom sobre IREE/ROCm) y ajustes especificos de memlock e io_uring; no es un despliegue estandar de vLLM u Ollama.
- Solo hay 31 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1bit-MONSTER/q35-upstream-loom
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-35B-A3B-MTP-GGUF
- Drafter DFlash: https://huggingface.co/Anbeeld/Qwen3.5-35B-A3B-DFlash-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
