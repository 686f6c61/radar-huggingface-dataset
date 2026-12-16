# 1bit-MONSTER/qwen3.5-9b-loom

## Resumen

`1bit-MONSTER/qwen3.5-9b-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) para el checkpoint GGUF `Qwen3.5-9B-UD-Q4_K_XL.gguf` de Unsloth, derivado del modelo Qwen3.5-9B. No es un modelo entrenado desde cero ni un fine-tune de pesos: el autor empaqueta el GGUF sin modificar para el runtime Loom, orientado a GPUs AMD, y lo valida en un Ryzen AI Max+ 395 "Strix Halo" (Radeon 8060S, gfx1151). El paquete incluye decodificación especulativa con un drafter DFlash, soporte de entrada de imagen mediante un proyector `mmproj-F16.gguf` y un servidor compatible con la API de chat de OpenAI.

Su relevancia es práctica: demuestra una alternativa de inferencia para hardware AMD integrado con ganancias medidas frente a llama.cpp ROCm b1395 sobre el mismo GGUF y la misma máquina, con +61 % en decodificación de prompt corto (58,3 frente a 36,1 tok/s) y +44 % a 32k de contexto (43,2 frente a 29,9 tok/s). Es un artefacto de despliegue, no una nueva arquitectura, y su interés está en el rendimiento del runtime y en la integración de visión y tool calling sobre un modelo de 9B cuantizado a Q4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no describe la arquitectura interna del modelo base) |
| Parametros totales | ~9B (según el nombre del checkpoint Qwen3.5-9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens por petición |
| Tipos de cuantizacion | Q4_K_XL (UD-Q4_K_XL); proyector de visión en F16; drafter DFlash en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (empaquetado como programa `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el modelo: envuelve el GGUF `Qwen3.5-9B-UD-Q4_K_XL.gguf` de `unsloth/Qwen3.5-9B-GGUF` en un formato de despliegue propio de Loom, generado con el flujo `loom-skills` sobre un Ryzen AI Max+ 395. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación técnica está en el runtime: decodificación especulativa DFlash con profundidad 3 activada por defecto y un drafter separado (`magnitudedev/Qwen3.5-9B-DFlash-GGUF`, Q8_0), que llama.cpp ROCm b1395 no puede cargar por un error de tipo en la clave `dflash.attention.causal`. El servidor expone 4 peticiones concurrentes, un máximo de 4.096 tokens de salida por preset y un modo de razonamiento opcional desactivado por defecto, activable con `chat_template_kwargs: {"enable_thinking": true}`.

## Capacidades

- Generación de texto y razonamiento con modo thinking opcional (desactivado por defecto).
- Entrada de imagen en formato OpenAI `image_url`, con proyector `mmproj-F16.gguf`; pipeline `image-text-to-text`.
- Tool calling y function calling con esquema OpenAI (`tools` y `tool_calls`).
- Servidor compatible con `/v1/chat/completions`.
- Contexto de 262.144 tokens por petición.
- Concurrencia de 4 peticiones simultáneas.
- Decodificación especulativa DFlash integrada.
- No soporta audio ni salida de audio.
- No se documenta "reasoning effort" (no aplicable en este paquete).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente local con visión en estación de trabajo AMD: el paquete permite servir un modelo de 9B con entrada de imagen y 262k de contexto en una GPU integrada Strix Halo, útil para prototipos de análisis de documentos escaneados o capturas sin depender de la nube.
- Atención al cliente multi-turno: con 262.144 tokens de ventana y 4 peticiones concurrentes, el modelo mantiene historiales largos de conversación y atiende varios usuarios en paralelo en un único equipo.
- Automatización de agentes con tool calling: el soporte de `tools` y `tool_calls` en formato OpenAI facilita integrar el modelo en orquestadores existentes para tareas de varios pasos, como consultas a APIs internas o ejecución de acciones sobre sistemas.
- Procesamiento de documentos extensos: los 262k de contexto permiten resumir o extraer información de contratos, informes o expedientes completos en una sola petición, con prefill medido de 1.309,5 tok/s a 32k.
- Generación de código asistida en local: el modelo puede servir como backend de autocompletado o chat de código en un IDE mediante la API OpenAI-compatible, sin salida a servicios externos.
- Evaluación comparativa de runtimes: el paquete sirve como banco de pruebas reproducible para medir Loom frente a llama.cpp ROCm sobre el mismo GGUF y la misma máquina, con metodología y cifras publicadas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir de la organización.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), Puppy 26.04, comparando Loom con llama.cpp ROCm b1395 sobre el mismo GGUF y las mismas peticiones. Loom con DFlash profundidad 3; llama.cpp sin drafting.

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 36,1 | 58,3 | +61 % | 42,4 | 138 % |
| Decode tok/s, contexto 2k | 34,2 | 53,2 | +56 % | 41,8 | 127 % |
| Decode tok/s, contexto 32k | 29,9 | 43,2 | +44 % | 35,5 | 122 % |
| Prefill tok/s, documento 1k | 998,3 | 1.494,5 | +50 % | 3.150,1 | 47 % |
| Prefill tok/s, documento 2k | 1.020,2 | 1.490,7 | +46 % | 3.135,4 | 48 % |
| Prefill tok/s, documento 8k | 989,6 | 1.516,5 | +53 % | 3.049,5 | 50 % |
| Prefill tok/s, documento 16k | 906,0 | 1.458,7 | +61 % | 2.942,1 | 50 % |
| Prefill tok/s, documento 32k | 811,5 | 1.309,5 | +61 % | 2.748,5 | 48 % |
| 4 streams, decode agregado tok/s | 111,3 | 134,9 | +21 % | 168,5 | 80 % |
| Tokens draft aceptados | — | — | n/a | n/a | n/a |

Notas de metodología: valores medianos de 1 sesión; Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; los 4 streams se ejecutaron sin drafting en ambos. El roofline se estima con 228 GB/s de ancho de banda efectivo y 44 TFLOP/s sostenidos a 85 W. Las cifras de decode por encima del 100 % del roofline se marcan en la model card como medidas por encima del techo modelado, ya que el roofline es una estimación. La fila de tokens draft aceptados no se midió.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con un GGUF Q4_K_XL de un modelo de 9B y contexto de hasta 262k, el consumo depende del tamaño de la caché KV y del pool configurado, que el preset reserva por adelantado con `--pool_backing=fixed`.
- GPU de referencia: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), memoria unificada, 228 GB/s de ancho de banda efectivo y 44 TFLOP/s a 85 W según el roofline del autor.
- Otras GPU: no se documentan mediciones en A100, H100 ni RTX 4090; el paquete está orientado a AMD y depende de `amdgpu://` en `loom-serve`.
- Cabe en GPU de consumo: sí, al menos en la APU Strix Halo citada; no hay datos para GPU de consumo NVIDIA.
- Opciones de despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve`; se compara con llama.cpp ROCm b1395 (que no carga el drafter DFlash). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 58,3 tok/s de decode con prompt corto, 53,2 tok/s a 2k, 43,2 tok/s a 32k; prefill entre 1.309,5 y 1.516,5 tok/s según longitud; 134,9 tok/s agregados con 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/qwen3.5-9b-loom | ~9B (Q4_K_XL) | 262.144 | 58,3 tok/s decode corto en Strix Halo; +61 % vs llama.cpp ROCm | Apache 2.0 | Paquete Loom en Hugging Face |
| unsloth/Qwen3.5-9B-GGUF (base) | ~9B | no disponible | Mismo GGUF sin el runtime Loom; en llama.cpp ROCm b1395, 36,1 tok/s decode corto | Apache 2.0 | GGUF en Hugging Face |
| magnitudedev/Qwen3.5-9B-DFlash-GGUF | no disponible (drafter) | n/a | No es un modelo completo: es el drafter de decodificación especulativa | no disponible | GGUF en Hugging Face |

La comparación relevante no es de calidad de modelo, sino de empaquetado y runtime: el paquete Loom y el GGUF base contienen los mismos pesos, y la diferencia medida procede del motor de inferencia y del drafting.

## Limitaciones y advertencias

- Es un artefacto de despliegue, no un modelo nuevo: la calidad de las respuestas depende íntegramente de Qwen3.5-9B y de su cuantización Q4_K_XL, con la pérdida de precisión que implica frente a pesos de mayor precisión.
- Las mediciones proceden de una única sesión (mediana de 1) en una máquina concreta; no hay intervalos de confianza ni repeticiones publicadas.
- El roofline es una estimación (228 GB/s, 44 TFLOP/s a 85 W) y varias cifras de decode superan el 100 % del techo modelado, lo que el autor atribuye a la naturaleza estimada del cálculo.
- La comparación con llama.cpp no es simétrica: Loom usa drafting DFlash y llama.cpp no puede cargarlo por un error de tipo en la clave `dflash.attention.causal`; parte de la ventaja refleja esa asimetría.
- Los 4 streams se midieron sin drafting en ambos motores, por lo que el margen de +21 % no incorpora la decodificación especulativa.
- No hay evidencias de tests de kernels (`kernel_tests`: sin evidencia) ni de otras puertas de corrección más allá de lo indicado en la model card.
- El muestreo figura como "no determinado" en la tabla de características.
- No se documentan sesgos, comportamiento multilingüe ni riesgos de alucinación específicos en la información disponible; aplican los del modelo base Qwen3.5-9B.
- Restricciones de uso: licencia Apache 2.0, permisiva para uso comercial, pero el paquete depende de `hrx-loom` y de hardware AMD; el soporte en otras GPU no está verificado.
- En producción, el preset limita la salida a 4.096 tokens y la concurrencia a 4 peticiones; el modo thinking está desactivado por defecto y debe activarse explícitamente.

## Enlaces

- Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.5-9b-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Drafter DFlash: https://huggingface.co/magnitudedev/Qwen3.5-9B-DFlash-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
