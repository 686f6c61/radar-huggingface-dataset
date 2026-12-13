# loom-draft/unsloth-gemma-4-E4B-it-loom

## Resumen

`loom-draft/unsloth-gemma-4-E4B-it-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado desde cero. Contiene los programas `.loom` y la tarjeta `model.json` necesarios para servir el checkpoint GGUF sin modificar `unsloth/gemma-4-E4B-it-GGUF` (concretamente el fichero `gemma-4-E4B-it-Q4_K_M.gguf`) sobre GPUs AMD. El modelo subyacente es Gemma 4 E4B instruct, de Google DeepMind, distribuido por Unsloth en formato GGUF.

El paquete esta generado con la herramienta `loom-next` (solo el generador, sin LLM en el bucle) y esta orientado a tres clases de hardware: el APU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), la GPU AMD Radeon AI PRO R9700 (gfx1201, 32 GB) y las Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070). Incluye un preset especifico para el perfil de 16 GB que limita el pool de memoria a 15 GB y reduce el contexto servible a 73.728 tokens frente a los 131.072 nativos.

Su relevancia es doble: por un lado demuestra el soporte de decodificacion especulativa con un modelo asistente (`gemma-4-E4B-it-assistant`) en el ecosistema AMD Loom; por otro, publica mediciones comparativas frente a llama.cpp ROCm sobre el mismo GGUF y las mismas prompts, con mejoras de hasta el 69 % en prefill y del 16 % en decodificacion en Strix Halo. La licencia del paquete es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); pesos base Gemma 4 E4B, empaquetados como GGUF Q4_K_M |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens nativos; 73.728 tokens servibles en el preset de 16 GB |
| Tipos de cuantizacion | Q4_K_M (checkpoint principal); Q8_0 (modelo asistente de decodificacion especulativa) |
| Idiomas soportados | no disponible |
| Licencia | MIT (paquete Loom); licencia del modelo base no indicada en la informacion disponible |
| Formato de pesos | GGUF (Q4_K_M), empaquetado como programa `.loom` con tarjeta `model.json` |

## Arquitectura y entrenamiento

El paquete no define una arquitectura propia: envuelve el checkpoint GGUF de Gemma 4 E4B instruct, un modelo multimodal de tipo image-text-to-text, para ejecutarlo en el runtime Loom sobre GPUs AMD. La cuantizacion es Q4_K_M, lo que reduce el peso en memoria a costa de una perdida de precision no cuantificada en la informacion disponible. El paquete incorpora ademas un preset de decodificacion especulativa que utiliza como drafter el modelo `AtomicChat/gemma-4-E4B-it-assistant-GGUF` en cuantizacion Q8_0, con una profundidad de borrador de 3 tokens en Loom.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. La innovacion destacable del paquete es de infraestructura, no de modelado: el generador `loom-next`, los presets de memoria fija (`--pool_backing=fixed`), la precarga de parametros (`--parameter_mode=preload`) y la espera activa de completaciones GPU (`completion_spin_ns=4294967295`), que son los ajustes con los que se midieron las cifras de rendimiento.

## Capacidades

- Generacion de texto conversacional multi-turno a traves de un endpoint compatible con la API de chat completions (`/v1/chat/completions`).
- Entrada de imagen y texto (pipeline `image-text-to-text`), segun los tags del repositorio.
- Modo de razonamiento opcional, controlable mediante `chat_template_kwargs.enable_thinking`; en el ejemplo de la model card aparece desactivado.
- Decodificacion especulativa con modelo asistente, que acelera la generacion en modo de un solo stream.
- Servicio concurrente: el paquete se ha medido con 4 streams agregados.
- Soporte de contexto largo: hasta 131.072 tokens nativos, con un limite practico de 73.728 tokens en GPUs de 16 GB.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estacion de trabajo AMD: el paquete se sirve con `loom-serve` sobre Strix Halo o Radeon R9700 y expone una API compatible con OpenAI, lo que permite conectar clientes existentes sin adaptadores adicionales.
- Procesamiento de documentos largos en local: con 131.072 tokens de contexto nativo (73.728 en el perfil de 16 GB) se pueden ingerir informes extensos o bases de codigo en una sola peticion, con un prefill medido de 3.302 a 4.172 tok/s en Strix Halo.
- Analisis de imagenes con descripcion textual: al ser un modelo image-text-to-text, sirve para extraer texto o descripcion de capturas, diagramas o documentacion escaneada dentro de un flujo local.
- Despliegue en GPU de consumo de gama alta: el preset `chat-16gb` con `--memory_bytes=15000000000` permite ejecutar el modelo en RX 9070 XT y RX 9070 sin exceder la VRAM.
- Evaluacion comparativa de runtimes: las tablas de rendimiento frente a llama.cpp ROCm b1374 permiten decidir que motor usar para el mismo GGUF en hardware AMD, con datos de decodificacion, prefill y concurrencia.
- Servicio multiusuario ligero: con 4 streams el paquete alcanza 220,1 tok/s agregados en Strix Halo, adecuado para un equipo pequeno que comparta una unica GPU.
- Prototipado de decodificacion especulativa: el paquete incluye el drafter Q8_0 y una profundidad de borrador de 3, lo que sirve como referencia reproducible para medir el impacto de esta tecnica en AMD.

## Benchmarks y rendimiento

Rendimiento medido en Strix Halo (gfx1151) frente a llama.cpp ROCm `llamacpp-rocm/b1374`, mismo GGUF y mismas prompts, mediana de 3 sesiones:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp |
|---|---|---|---|
| Decode tok/s, prompt corto | 77,9 | 90,3 | +16 % |
| Decode tok/s, contexto 2k | 82,3 | 94,9 | +15 % |
| Decode tok/s, contexto 32k | 60,2 | 59,6 | -1 % |
| Prefill tok/s, documento 1k | 2.458,7 | 3.658,2 | +49 % |
| Prefill tok/s, documento 2k | 2.627,7 | 3.944,8 | +50 % |
| Prefill tok/s, documento 8k | 2.602,6 | 4.172,8 | +60 % |
| Prefill tok/s, documento 16k | 2.361,5 | 3.807,7 | +61 % |
| Prefill tok/s, documento 32k | 1.957,3 | 3.302,2 | +69 % |
| 4 streams, decode agregado tok/s | 167,5 | 220,1 | +31 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el preset de 16 GB fija un presupuesto de servicio de 15.000.000.000 bytes (`--memory_bytes=15000000000`), lo que da una cota superior practica.
- GPUs objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), AMD Radeon AI PRO R9700 (gfx1201, 32 GB), AMD Radeon RX 9070 XT y RX 9070 (gfx1201, 16 GB).
- GPU de consumo: si, el perfil `chat-16gb` esta pensado para RX 9070 XT y RX 9070.
- Despliegue: runtime Loom mediante `pipx install "hrx-loom[hf]==0.2.0"`, con `loom-fetch` para materializar el paquete y `loom-serve` para servirlo. No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones de despliegue de este paquete, aunque llama.cpp aparece como referencia comparativa.
- Ajustes de servicio relevantes: `--pool_backing=fixed`, `--parameter_mode=preload`, `--state_slab_bytes=4mib`, `--weight_slab_bytes=64mib` (estos dos ultimos solo en el perfil de 16 GB) y `completion_spin_ns=4294967295` para espera activa.
- Throughput estimado en Strix Halo: 90,3 tok/s en decodificacion con prompt corto, 94,9 tok/s con 2k de contexto, 59,6 tok/s con 32k y 220,1 tok/s agregados con 4 streams.
- Latencia: no disponible de forma directa; puede derivarse del throughput de prefill para el tiempo hasta el primer token en documentos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-gemma-4-E4B-it-loom` | no disponible | 131.072 (73.728 en 16 GB) | 90,3 tok/s decode y 4.172,8 tok/s prefill en Strix Halo | MIT | Hugging Face, runtime Loom |
| `unsloth/gemma-4-E4B-it-GGUF` (base) | no disponible | 131.072 | Mismo GGUF; sin preset Loom | no disponible | Hugging Face, GGUF generico |
| `AtomicChat/gemma-4-E4B-it-assistant-GGUF` (drafter) | no disponible | no disponible | Modelo asistente Q8_0 para decodificacion especulativa | no disponible | Hugging Face |

La comparacion relevante en rendimiento es frente a llama.cpp ROCm b1374 sirviendo el mismo GGUF, con los resultados de la tabla anterior. No se dispone de datos para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0.0 GB: el paquete puede no estar completamente materializado o ser de creacion muy reciente, lo que desaconseja usarlo en produccion sin verificacion previa.
- El paquete esta atado al runtime Loom y a hardware AMD concretos (gfx1151 y gfx1201); no es portable a CUDA ni a otros motores sin conversion.
- En el perfil de 16 GB el contexto servible baja a 73.728 tokens, un 44 % menos que los 131.072 nativos; las prompts que excedan ese limite no se podran servir.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al checkpoint original; no se han publicado evaluaciones de calidad que la cuantifiquen.
- En contexto de 32k la decodificacion queda un 1 % por debajo de llama.cpp, por lo que la ventaja de Loom no se mantiene en ese regimen.
- No hay informacion sobre sesgos, tasa de alucinacion ni comportamiento multilingue del modelo base en la documentacion proporcionada.
- La licencia MIT del paquete no cubre necesariamente los pesos del modelo base; la licencia de `unsloth/gemma-4-E4B-it-GGUF` no se indica en la informacion disponible y debe verificarse antes de un uso comercial.
- Los resultados de rendimiento se midieron con espera activa de completaciones GPU, que consume CPU mientras hay trabajo en vuelo; en entornos con CPU limitada las cifras pueden no reproducirse.
- El modelo asistente de decodificacion especulativa se carga en Q8_0 y anade consumo de memoria no cuantificado en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-4-E4B-it-loom
- Modelo base GGUF: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Modelo asistente de decodificacion especulativa: https://huggingface.co/AtomicChat/gemma-4-E4B-it-assistant-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Generador `loom-next`: https://github.com/loom-fun/loom-next
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
