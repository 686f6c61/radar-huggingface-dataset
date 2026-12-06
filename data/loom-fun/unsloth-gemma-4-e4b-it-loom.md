# loom-fun/unsloth-gemma-4-E4B-it-loom

## Resumen
El modelo `loom-fun/unsloth-gemma-4-E4B-it-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) construido sobre el checkpoint GGUF sin modificar `unsloth/gemma-4-E4B-it-GGUF`, en su cuantizacion Q4_K_M. Lo publica el equipo de loom-fun y esta pensado especificamente para las GPU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB), generado con el flujo de trabajo loom-skills. No es un modelo entrenado desde cero ni un fine-tune: es un artefacto de empaquetado y optimizacion para el runtime `loom-serve` sobre ROCm.

El modelo subyacente es Gemma 4 E4B instruct, un modelo multimodal de Google con capacidad de entrada imagen-texto y salida de texto, con modo de razonamiento opcional (etiquetas think) que puede desactivarse mediante `enable_thinking`. El paquete incorpora decodificacion especulativa con un modelo asistente (`AtomicChat/gemma-4-E4B-it-assistant-GGUF`) y ajustes de memoria (`pool_backing=fixed`, espera activa de finalizaciones de GPU) orientados a maximizar el throughput de decodificacion en hardware AMD de consumo y estaciones de trabajo.

Su relevancia actual radica en que ofrece una via de despliegue de Gemma 4 en GPU AMD con mediciones publicas frente a llama.cpp ROCm y Vulkan: en Strix Halo alcanza 89,3 tok/s de decodificacion en prompt corto (+17 % frente al mejor llama.cpp) y 2.493,9 tok/s de prefill con documentos de 1k tokens. La licencia del paquete es MIT, aunque el uso del modelo base queda sujeto a los terminos de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E4B instruct), pesos en GGUF Q4_K_M |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens en la configuracion de llama.cpp ROCm del paquete (contexto nativo del modelo base: no disponible) |
| Tipos de cuantizacion | Q4_K_M (checkpoint servido); el drafter especulativo usa Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT (paquete Loom); modelo base Gemma sujeto a sus propios terminos |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento
El paquete no define arquitectura propia: sirve el checkpoint `gemma-4-E4B-it-Q4_K_M.gguf` de Unsloth, derivado de Gemma 4 E4B instruct de Google. Se trata de un transformer multimodal con torre de vision que acepta entradas de imagen y texto y genera texto, con pipeline `image-text-to-text`. El modelo incorpora un modo de razonamiento opcional controlado por la plantilla de chat (`enable_thinking`), que por defecto aparece desactivado en los ejemplos del autor.

La innovacion tecnica del paquete esta en el runtime y en la configuracion, no en los pesos. `loom-serve` se ejecuta sobre ROCm con `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva por adelantado el pool de memoria del preset en lugar de crecimiento elastico). Ademas se activa decodificacion especulativa con un drafter Q8_0 de la misma familia y profundidad de borrador 3, lo que en las mediciones acepta el 58 % de los tokens propuestos. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni etapas de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades
- Generacion de texto conversacional multi-turno en formato chat compatible con la API OpenAI (`/v1/chat/completions`).
- Entrada multimodal imagen-texto: el pipeline declarado es `image-text-to-text`, con torre de vision.
- Modo de razonamiento opcional (etiquetas think) activable o desactivable por peticion mediante `chat_template_kwargs`.
- Decodificacion especulativa integrada con modelo asistente para acelerar la generacion.
- Servicio concurrente: soporta multiples streams (medido con 4 peticiones paralelas).
- Contexto largo: las mediciones cubren prompts de hasta 32k tokens y la configuracion de referencia usa 65.536 tokens de contexto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso
- Asistente conversacional local en estacion de trabajo AMD: desplegar `loom-serve` en una Radeon AI PRO R9700 de 32 GB y servir un endpoint compatible con OpenAI para un chatbot interno, aprovechando los 89 tok/s de decodificacion en prompt corto.
- Procesamiento de documentos largos: ingerir contratos o informes de hasta 32k tokens con un prefill de 2.035 tok/s y contexto configurado a 65.536 tokens, adecuado para resumen y extraccion de datos.
- Analisis de imagenes en flujo continuo: al ser un modelo image-text-to-text, sirve para clasificar capturas, describir diagramas o extraer texto de imagenes en pipelines internos.
- Evaluacion de hardware AMD para IA: usar el paquete como referencia reproducible para comparar ROCm frente a Vulkan y llama.cpp con las mismas prompts y el mismo GGUF.
- Servicio multiusuario ligero: con 4 streams agregados a 214,2 tok/s en Strix Halo, puede atender un pequeno equipo de desarrollo sin GPU dedicada.
- Prototipado de razonamiento con modo think: activar `enable_thinking` para tareas de analisis paso a paso y desactivarlo en produccion para reducir latencia.
- Inferencia en equipos con GPU integrada: Strix Halo permite ejecutar el modelo en un mini-PC sin tarjeta grafica discreta, util para demos y entornos de campo.

## Benchmarks y rendimiento
Mediciones publicadas por el autor en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), frente a llama.cpp ROCm b1374 y llama.cpp Vulkan b12211 con el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 89,3 | +17 % | 63 % |
| Decode tok/s, contexto 2k | 94,4 | +18 % | 61 % |
| Decode tok/s, contexto 32k | 56,5 | +2 % | 52 % |
| Prefill tok/s, documento 1k | 2.493,9 | +4 % | 27 % |
| Prefill tok/s, documento 2k | 2.707,2 | +6 % | 30 % |
| Prefill tok/s, documento 8k | 2.660,5 | +5 % | 30 % |
| Prefill tok/s, documento 16k | 2.407,7 | +5 % | 29 % |
| Prefill tok/s, documento 32k | 2.035,4 | +6 % | 27 % |
| 4 streams, decode agregado | 214,2 | +23 % | 73 % |
| Tokens borrador aceptados (especulativa) | 58 % | n/a | n/a |

Metodologia: mediana de 3 sesiones (2 en el caso de 4 streams), mismas prompts y mismo tipo de runner DevLab, sin barrido de tuning en ninguno de los dos motores. llama.cpp medido el 2026-11-13 y Loom el 2026-12-02, en jobs distintos del mismo tipo de runner. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M y el contexto de referencia en ROCm es de 65.536 tokens, lo que condiciona el consumo. La R9700 dispone de 32 GB.
- GPU consumer: si, en el caso de Strix Halo (GPU integrada en APU); en tarjetas discretas no se documentan otras opciones AMD o NVIDIA.
- Despliegue: `loom-serve` sobre ROCm mediante `pipx install "hrx-loom[hf]==0.3.0"`, o a traves de Lemonade con `lemonade pull loom-fun/unsloth-gemma-4-E4B-it-loom`.
- Configuracion recomendada: `--pool_backing=fixed` y `completion_spin_ns=4294967295` para reproducir las mediciones del autor.
- Throughput: 89,3 tok/s de decodificacion en prompt corto y 2.493,9 tok/s de prefill en Strix Halo; 214,2 tok/s agregados con 4 streams.
- Decodificacion especulativa: requiere cargar el drafter `gemma-4-E4B-it-assistant.Q8_0.gguf` en Q8_0, con coste adicional de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Strix Halo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-fun/unsloth-gemma-4-E4B-it-loom | no disponible (GGUF Q4_K_M) | 65.536 (config. ROCm) | 89,3 tok/s decode; 2.493,9 tok/s prefill 1k | MIT (paquete) | Hugging Face, 88 descargas |
| unsloth/gemma-4-E4B-it-GGUF | no disponible | no disponible | linea base del mismo GGUF en llama.cpp | segun Gemma | Hugging Face (modelo base) |
| llama.cpp ROCm b1374 con el mismo GGUF | no disponible | 65.536 | hasta un 18 % inferior en decode | MIT (runtime) | GitHub |
| llama.cpp Vulkan b12211 con el mismo GGUF | no disponible | 36.864 | hasta un 18 % inferior en decode | MIT (runtime) | GitHub |

La comparativa se limita a motores de inferencia sobre el mismo checkpoint, ya que no se dispone de datos de otros modelos de tamano o categoria comparables en la informacion proporcionada.

## Limitaciones y advertencias
- El paquete no incluye pesos propios: depende del checkpoint `unsloth/gemma-4-E4B-it-GGUF` y de la politica de uso de Gemma, que puede restringir el uso comercial aunque la licencia del empaquetado sea MIT.
- Las mediciones proceden de un unico tipo de hardware AMD (Strix Halo) y de jobs distintos para cada motor; el autor advierte que los runners cambian entre sesiones y que un margen dentro de +-3 % es empate.
- No hay datos publicados de benchmarks academicos ni de calidad del modelo; las cifras disponibles son solo de throughput.
- El rendimiento en contexto de 32k cae a 56,5 tok/s de decodificacion, un 37 % menos que en prompt corto.
- La decodificacion especulativa exige cargar un segundo modelo (drafter Q8_0), lo que incrementa el uso de memoria y anade complejidad operativa.
- El modo de razonamiento (etiquetas think) debe desactivarse explicitamente si se busca baja latencia; el ejemplo del autor lo hace con `enable_thinking: false`.
- Idiomas soportados, sesgos y tasa de alucinacion del modelo base: no disponible en la informacion proporcionada.
- El repo figura con 0,0 GB de tamano, por lo que el contenido real del paquete debe verificarse al descargarlo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/loom-fun/unsloth-gemma-4-E4B-it-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Repositorio del runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de medicion Loom (DevLab Dispatch 46934830735): https://github.com/loom-fun/loom-skills/actions/runs/46934830735
- Run de medicion llama.cpp (DevLab Dispatch 43376548212): https://github.com/loom-fun/loom-skills/actions/runs/43376548212/job/131724300426
