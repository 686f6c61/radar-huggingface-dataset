# loom-fun/bartowski-Qwen3.8-27B-loom

## Resumen

Loom-fun/bartowski-Qwen3.8-27B-loom es un paquete de despliegue en formato `.loom` (programas y una tarjeta `model.json`) generado por el proyecto loom-fun a partir del checkpoint GGUF sin modificar `bartowski/Qwen3.8-27B-GGUF`, en su cuantizacion Q4_K_M. No se trata de un modelo nuevo ni de un fine-tuning: los pesos son los originales de Qwen3.8-27B publicados por bartowski, y lo que aporta este repositorio es una configuracion optimizada para ejecutarlos sobre las GPU integradas AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) y las GPU dedicadas AMD Radeon AI PRO R9700 (gfx1201, 32 GB) mediante el runtime `loom-serve` del ecosistema Loom (hrx-loom 0.3.0).

El interes practico del paquete es el rendimiento medido frente a llama.cpp ROCm y Vulkan sobre el mismo GGUF y los mismos prompts: en Strix Halo alcanza 28,2 tok/s de decodificacion con prompt corto (+30 % frente al mejor llama.cpp), 22,8 tok/s a 32k de contexto (+21 %) y entre 521 y 603 tok/s de prefill segun longitud del documento (+74 % a +78 %). Ademas incluye decodificacion especulativa basada en MTP (multi-token prediction) con una tasa de aceptacion de tokens redactados del 78 %, y presets separados para cada una de las dos GPU objetivo.

El modelo subyacente es un transformer multimodal de tipo image-text-to-text, con 27B parametros nominales y capacidad de vision, etiquetas think para razonamiento opcional y licencia MIT. La ficha siguiente describe tanto el modelo base Qwen3.8-27B como las particularidades del empaquetado Loom, senalando explicitamente los datos que no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos del modelo base no disponibles |
| Parametros totales | 27B (nominal, segun nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65 536 tokens en la configuracion de referencia de llama.cpp ROCm; 147 456 en la de Vulkan para 4 streams; limite nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (checkpoint empaquetado); el GGUF base de bartowski ofrece otras cuantizaciones no detalladas aqui |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen3.8-27B-Q4_K_M.gguf`) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no modifica los pesos: sirve el GGUF Q4_K_M de Qwen3.8-27B tal cual, con presets de ejecucion especificos por dispositivo. La innovacion tecnica del empaquetado Loom esta en el runtime: espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`), pool de memoria de respaldo fijo (`--pool_backing=fixed`) y decodificacion especulativa mediante MTP con profundidad de borrador 3 en Loom (llama.cpp usa su valor por defecto de `--spec-draft-n-max`). El modelo base incorpora vision (pipeline image-text-to-text) y un modo de razonamiento opcional controlado por `chat_template_kwargs.enable_thinking`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base Qwen3.8-27B uso RLHF, DPO u otras tecnicas de alineacion. Tampoco se detalla la arquitectura interna (atencion, capas, cabezas) mas alla de que es un transformer multimodal con capacidad de prediccion multi-token (MTP) explotable para decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat compatible con la API OpenAI (`/v1/chat/completions`).
- Razonamiento opcional mediante etiquetas think, activable o desactivable por peticion con `enable_thinking`.
- Vision: entrada de imagen y texto (pipeline image-text-to-text), adecuada para descripcion de imagenes y preguntas sobre documentos visuales.
- Decodificacion especulativa con MTP: 78 % de tokens redactados aceptados en la medicion registrada.
- Servicio concurrente: soporte de multiples streams (medicion con 4 streams y 46,3 tok/s agregados en Strix Halo).
- Contexto largo: rendimiento medido hasta 32k tokens de contexto y prefill de documentos de hasta 32k tokens.
- Compatibilidad con Lemonade (`lemonade pull loom-fun/bartowski-Qwen3.8-27B-loom`) y con `loom-serve` directo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con GPU AMD: el modelo se sirve con `loom-serve` sobre Strix Halo o R9700 y responde a traves de una API compatible con OpenAI, lo que permite sustituir servicios en la nube por inferencia en el puesto de trabajo con 26-28 tok/s de decodificacion.
- Procesamiento de documentos largos: con 521-603 tok/s de prefill hasta 32k tokens, es viable ingerir contratos, informes o expedientes completos y hacer preguntas sobre ellos en una sola pasada de contexto.
- Analisis de imagenes y documentos escaneados: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o formularios sin pipeline OCR separado.
- Razonamiento con coste controlado: el modo thinking se activa solo en consultas que lo requieren (`enable_thinking`), manteniendo baja latencia en el resto de interacciones.
- Servicio multiusuario ligero: con 4 streams concurrentes y 46,3 tok/s agregados en Strix Halo, un equipo pequeno puede compartir una unica instancia para tareas de soporte interno.
- Evaluacion y prototipado de modelos multimodales en hardware AMD: el paquete incluye presets reproducibles y comandos de referencia, util para comparar runtimes (Loom frente a llama.cpp ROCm/Vulkan) con el mismo checkpoint.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita la integracion en productos comerciales sin obligaciones de atribucion copyleft.

## Benchmarks y rendimiento

Rendimiento medido en AMD Strix Halo (gfx1151) el 2026-12-02 con hrx-loom 0.3.0, mediana de 3 sesiones, mismo GGUF y mismos prompts que llama.cpp ROCm b1374 y Vulkan b12211:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline | Margen vs Gufo (UD-Q4_K_XL) |
|---|---|---|---|---|
| Decode tok/s, prompt corto | 28,2 | +30 % | 83 % | +11 % |
| Decode tok/s, contexto 2k | 26,2 | +25 % | 79 % | +15 % |
| Decode tok/s, contexto 32k | 22,8 | +21 % | 75 % | +32 % |
| Prefill tok/s, documento 1k | 583,6 | +76 % | 66 % | +30 % |
| Prefill tok/s, documento 2k | 592,7 | +74 % | 68 % | +27 % |
| Prefill tok/s, documento 8k | 602,9 | +76 % | 70 % | +22 % |
| Prefill tok/s, documento 16k | 573,9 | +77 % | 69 % | +17 % |
| Prefill tok/s, documento 32k | 521,4 | +78 % | 66 % | +13 % |
| 4 streams, decode agregado | 46,3 | +19 % | 85 % | +10 % |
| Decodificacion especulativa, tokens aceptados | 78 % | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores son exclusivamente de throughput. No hay mediciones publicadas para la Radeon AI PRO R9700 en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el checkpoint Q4_K_M de un modelo de 27B ocupa aproximadamente 16-17 GB en pesos; con cache KV para 64k de contexto y margen de trabajo conviene reservar del orden de 20-24 GB. Cifra exacta no disponible en la informacion proporcionada.
- GPU objetivo declaradas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM).
- GPU NVIDIA: el paquete esta pensado para `loom-serve` sobre AMD; no se documenta soporte para A100, H100 ni RTX 4090 en esta ficha.
- GPU de consumo: cabe en GPUs con 24 GB o mas de VRAM en Q4_K_M, pero el empaquetado Loom solo declara presets para las dos GPU AMD citadas.
- Despliegue: `loom-serve` (hrx-loom 0.3.0, instalable con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-fun/bartowski-Qwen3.8-27B-loom`). El GGUF subyacente es compatible con llama.cpp, y por extension con Ollama y otros runners GGUF, aunque sin las optimizaciones del preset.
- Latencia y throughput: 28,2 tok/s de decode y 583-603 tok/s de prefill en Strix Halo con un stream; 46,3 tok/s agregados con 4 streams. Para R9700 no hay cifras publicadas.
- Nota de configuracion: `completion_spin_ns=4294967295` consume CPU mientras hay trabajo en GPU; `--pool_backing=fixed` reserva el pool de memoria por adelantado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Strix Halo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B via Loom (este paquete) | 27B | 64k (config. de referencia) | 28,2 tok/s decode; 583-603 tok/s prefill | MIT | Hugging Face, Lemonade, loom-serve |
| Qwen3.8-27B via llama.cpp ROCm/Vulkan | 27B | 64k / 147k segun backend | Hasta un 30 % menor en decode y un 78 % menor en prefill | MIT (modelo base) | llama.cpp |
| Qwen3.8-27B via Gufo (UD-Q4_K_XL) | 27B | no disponible | Hasta un 32 % menor en decode; hasta un 30 % menor en prefill | MIT (modelo base) | Gufo 0.35.0 |
| Otros modelos de ~27B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita, por falta de datos, a los tres runtimes medidos sobre el mismo checkpoint; no se dispone de cifras de calidad ni de alternativas de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier limitacion del Qwen3.8-27B base (sesgos, alucinacion, cobertura idiomatica) se hereda sin cambios.
- No hay datos publicados de evaluacion de calidad; el rendimiento demostrado es solo de velocidad.
- El paquete esta optimizado exclusivamente para Strix Halo y Radeon AI PRO R9700; en otras GPU se pierden las ventajas de los presets y hay que recurrir al GGUF con llama.cpp.
- La configuracion de espera activa (`completion_spin_ns=4294967295`) incrementa el uso de CPU durante la inferencia y puede penalizar en equipos con CPU limitada.
- Las cifras de rendimiento provienen de runners de DevLab que difieren entre sesiones; los margenes dentro de +-3 % se consideran empate.
- La medicion del 78 % de aceptacion especulativa no registro el dispositivo utilizado, lo que reduce su reproducibilidad.
- Licencia MIT declarada en el paquete; conviene verificar las condiciones del checkpoint base de bartowski y del modelo original de Qwen antes de uso comercial.
- Idiomas soportados no documentados; no se puede garantizar calidad en castellano mas alla de lo que ofrezca el modelo base.
- El contexto maximo fiable no esta verificado mas alla de 32k tokens en las mediciones; configuraciones de 64k-147k no implican calidad equivalente en el extremo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun/bartowski-Qwen3.8-27B-loom
- Checkpoint base GGUF: https://huggingface.co/bartowski/Qwen3.8-27B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de generacion loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion DevLab (rendimiento Strix Halo): https://github.com/loom-fun/loom-skills/actions/runs/46961473301/job/143750521113
- Ejecucion DevLab (llama.cpp Vulkan): https://github.com/loom-fun/loom-skills/actions/runs/46961473301/job/143750521099
- Ejecucion DevLab (aceptacion especulativa): https://github.com/loom-fun/loom-skills/actions/runs/46583473945
