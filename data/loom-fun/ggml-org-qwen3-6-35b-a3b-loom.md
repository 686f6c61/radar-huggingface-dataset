# loom-fun/ggml-org-Qwen3.6-35B-A3B-loom

## Resumen

Qwen3.6-35B-A3B-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `ggml-org/Qwen3.6-35B-A3B-GGUF`, en su cuantizacion Q4_K_M. Lo publica el usuario `loom-fun` dentro del ecosistema Loom, un stack de inferencia para GPUs AMD (ROCm) orientado a los aceleradores Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB). No es un modelo nuevo ni un fine-tune: es un artefacto de empaquetado y configuracion optimizada para servir el modelo base sobre hardware AMD.

El modelo subyacente, Qwen3.6-35B-A3B, es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, con capacidades multimodales (pipeline image-text-to-text) y una ventana de contexto nativa de 262.144 tokens. La aportacion del paquete Loom es el preset de memoria, la decodificacion especulativa con el drafter DFlash y los ajustes de `loom-serve` que, segun la model card, superan a llama.cpp en decodificacion y prefill sobre el mismo GGUF y el mismo hardware.

Es relevante para quien quiera ejecutar un modelo MoE multimodal de 35B en GPUs AMD de consumo o de estacion de trabajo, sin GPU NVIDIA, con un rendimiento medido y reproducible frente a llama.cpp ROCm y Vulkan. La licencia es MIT y el paquete tiene un uso muy bajo (109 descargas, 0 likes) en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal (image-text-to-text) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (aproximadamente 3.000 millones por token, segun el sufijo A3B) |
| Longitud de contexto | 262.144 tokens nativos; el preset de R9700 sirve hasta 84.992 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF); drafter DFlash en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3.6-35B-A3B-Q4_K_M.gguf) empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base. Por la nomenclatura y la model card, Qwen3.6-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, con torre de vision y plantilla de chat que admite un modo de razonamiento opcional (se desactiva con `enable_thinking: false` en `chat_template_kwargs`). La model card del paquete Loom no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponderia a la model card original de Qwen, que no se incluye en la informacion proporcionada.

La innovacion tecnica del paquete es de despliegue, no de modelo: decodificacion especulativa con el drafter DFlash (`magnitudedev/Qwen3.6-35B-A3B-DFlash-GGUF`, Q8_0) con profundidad de borrador 3 en Loom (frente a `--spec-draft-n-max 7` en llama.cpp), un pool de memoria de tamano fijo (`--pool_backing=fixed`) comprometido por adelantado, y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). Segun la model card, la decodificacion especulativa acepta el 74 % de los tokens propuestos.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento opcional (etiquetas think en la plantilla de chat).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Generacion de codigo y matematicas (capacidad esperada del modelo base Qwen; no se aportan benchmarks en el paquete).
- Servicio mediante API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve`.
- Decodificacion especulativa integrada con drafter DFlash para reducir latencia.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y uso como agente multi-paso: no confirmado en la model card del paquete.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: con 262.144 tokens de contexto nativo y un preset que sirve hasta 84.992 tokens por peticion en la R9700, permite conversaciones multi-turno con documentos largos sin salir del hardware local.
- Procesamiento de documentos extensos: el alto throughput de prefill medido (hasta 2.781 tok/s en documentos de 8k en Strix Halo) lo hace adecuado para resumir o extraer informacion de contratos, informes o expedientes de decenas de miles de tokens.
- Analisis de imagenes con texto: al ser un modelo image-text-to-text, sirve para describir capturas, extraer datos de formularios escaneados o responder preguntas sobre diagramas en un flujo local.
- Generacion de codigo en entornos con GPU AMD: el modelo puede integrarse en un servidor compatible con OpenAI y consumirse desde IDE o pipelines internos sin depender de CUDA.
- Despliegue en hardware de consumo de gama alta: en un Ryzen AI Max+ 395 con memoria unificada, el paquete ofrece 89,9 tok/s de decodificacion en contexto corto, suficiente para uso interactivo individual.
- Servicio multiusuario ligero: con 4 streams paralelos agrega 166,6 tok/s de decodificacion en Strix Halo, apto para un equipo pequeno con cargas moderadas.
- Evaluacion comparativa de motores de inferencia AMD: el paquete incluye metodologia reproducible frente a llama.cpp ROCm y Vulkan, util para decidir el stack de serving en hardware Radeon.

## Benchmarks y rendimiento

Rendimiento medido en Strix Halo (gfx1151) frente al mejor llama.cpp (ROCm b1374 o Vulkan b12211), mismo GGUF y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % de roofline |
|---|---|---|---|
| Decodificacion tok/s, prompt corto | 89,9 | +57 % | 69 % |
| Decodificacion tok/s, contexto 2k | 69,3 | +38 % | 60 % |
| Decodificacion tok/s, contexto 32k | 50,1 | +11 % | 48 % |
| Prefill tok/s, documento 1k | 2.327,3 | +90 % | 26 % |
| Prefill tok/s, documento 2k | 2.482,6 | +89 % | 29 % |
| Prefill tok/s, documento 8k | 2.781,3 | +109 % | 35 % |
| Prefill tok/s, documento 16k | 2.459,4 | +100 % | 35 % |
| Prefill tok/s, documento 32k | 2.131,5 | +103 % | 36 % |
| 4 streams, decodificacion agregada tok/s | 166,6 | +31 % | 50 % |
| Decodificacion especulativa, tokens aceptados | 74 % | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores son de rendimiento de inferencia, no de capacidad del modelo.

## Requisitos de hardware

- GPUs soportadas de forma explicita: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151, memoria unificada) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM).
- VRAM estimada: no disponible de forma explicita; el checkpoint Q4_K_M de un MoE de 35B ronda los 20-22 GB, y el preset de la R9700 de 32 GB sirve hasta 84.992 tokens por peticion.
- GPU de consumo: cabe en las dos plataformas AMD citadas; no se menciona compatibilidad con GPUs NVIDIA ni con Radeon de menos memoria.
- Despliegue: `loom-serve` (paquete `hrx-loom[hf]==0.3.0`) o Lemonade (`lemonade pull loom-fun/ggml-org-Qwen3.6-35B-A3B-loom`); no se documenta soporte de vLLM, TGI, Ollama o llama.cpp para este paquete concreto, aunque el GGUF base si es compatible con llama.cpp.
- Throughput y latencia: ver tabla de benchmarks; 89,9 tok/s de decodificacion en contexto corto y 2.327-2.781 tok/s de prefill en Strix Halo con espera activa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.6-35B-A3B-loom (este paquete) | 35B totales / 3B activos | 262.144 nativos; 84.992 por peticion en R9700 | MIT | Paquete Loom para AMD; decodificacion especulativa DFlash |
| ggml-org/Qwen3.6-35B-A3B-GGUF (base) | 35B totales / 3B activos | 262.144 | MIT | Mismo checkpoint sin preset Loom; ejecutable con llama.cpp |
| llama.cpp ROCm/Vulkan (motor) | n/a | Configurable | MIT | Referencia de comparacion: Loom lo supera entre un 11 % y un 109 % segun metrica |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta atado a hardware AMD concreto (Strix Halo y R9700); no hay garantia de funcionamiento en otras GPUs.
- La model card no documenta sesgos, tasas de alucinacion ni evaluaciones de calidad del modelo base.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento en castellano.
- Tool calling, uso como agente y capacidades multilingues no estan confirmados en la documentacion del paquete.
- El preset de la R9700 limita el contexto servido a 84.992 tokens aunque el modelo soporte 262.144.
- La licencia MIT aplica al paquete; conviene verificar la licencia del checkpoint base y del drafter DFlash antes de uso comercial.
- Adopcion muy baja (109 descargas, 0 likes) y creado en noviembre de 2026: ecosistema joven, con posible falta de soporte de la comunidad.
- Las mediciones comparativas son de sesiones distintas (llama.cpp el 2026-11-13, Loom el 2026-12-01) y con ruido de +-3 %; no es una comparacion en la misma ejecucion.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun/ggml-org-Qwen3.6-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/Qwen3.6-35B-A3B-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Workflow loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Drafter DFlash: https://huggingface.co/magnitudedev/Qwen3.6-35B-A3B-DFlash-GGUF
- Ejecucion de referencia llama.cpp (DevLab): https://github.com/loom-fun/loom-skills/actions/runs/43400168275/job/131800803291
- Ejecucion de referencia Loom (DevLab): https://github.com/loom-fun/loom-skills/actions/runs/46729651048
