# marinarosa/pasqualina-b2-230m-ONNX

## Resumen

Pasqualina B2 230M ONNX es la exportacion en formato ONNX Runtime GenAI del modelo `marinarosa/pasqualina-b2-230m`, un modelo de 230 millones de parametros derivado de `LiquidAI/LFM2.5-230M` y ajustado por Marina Rosa para correccion gramatical de errores (GEC) en ingles americano con edicion minima, orientada a hablantes nativos de portugues brasileno. La tarea objetivo es reescribir texto con el menor numero de cambios posible para que suene natural en ingles americano, incluyendo la correccion de calcos del portugues al ingles y la restriccion de no tocar texto ya correcto.

La relevancia de esta publicacion es practica: ofrece artefactos ONNX listos para `onnxruntime-genai` en varias precisiones (fp16, q8, q4 y q4f32) con resultados de regresion medidos sobre un conjunto de 2.702 frases en una GPU T4. El export por defecto es `onnx/model_q8.onnx` (284,8 MiB) con decodificacion determinista (`do_sample: false`), y el autor documenta explicitamente que `q4f32` degrada la precision en calcos y en la restriccion sobre texto limpio.

El modelo es de investigacion: la licencia es research-only porque el entrenamiento utilizo los corpus W&I+LOCNESS y FCE, mientras que el modelo base LFM2.5-230M se distribuye bajo LFM Open License v1.0. Existe una version posterior, `marinarosa/pasqualina-1.2`, con exportaciones GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia LiquidAI/LFM2.5-230M, transformer) |
| Parametros totales | 230M |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8 (por defecto), q4, q4f32; BF16 en el modelo base |
| Idiomas soportados | en, pt |
| Licencia | research-only (licencia del modelo base: LFM Open License v1.0) |
| Formato de pesos | ONNX (`onnxruntime-genai`); el modelo base en safetensors BF16 y exportaciones GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de `LiquidAI/LFM2.5-230M`, un modelo de 230 millones de parametros de la familia LFM2 de Liquid AI, y ha sido ajustado para una tarea concreta: correccion gramatical con edicion minima sobre texto en ingles americano producido por escritores L1 de portugues brasileno. La exportacion ONNX se genero con el exportador oficial `Liquid4All/onnx-export` para `onnxruntime-genai`, con un `genai_config.json` que fija por defecto `onnx/model_q8.onnx`, `do_sample: false` y `repetition_penalty: 1.0`.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se indica que el entrenamiento incluyo los corpus W&I+LOCNESS y FCE, motivo por el cual la licencia resultante es research-only. La version posterior `pasqualina-1.2` menciona tecnicas adicionales (Pedagogical RL, Surprisal-Gated SFT y Off-Policy Weight Grafting) que no aparecen descritas para esta version `b2`.

## Capacidades

- Generacion de texto condicionada a instrucciones de edicion, con un prompt de sistema que especifica el estilo de correccion.
- Correccion gramatical y de idioma en ingles americano con edicion minima (minimal editing).
- Correccion de calcos del portugues al ingles (PT-EN calques), evaluada especificamente en los resultados publicados.
- Restriccion sobre texto limpio: el modelo esta entrenado para devolver el texto sin cambios cuando no hay errores, con una tasa de falsos positivos documentada del 4,17% sobre 1.200 frases limpias.
- Formato conversacional (plantilla de chat con roles system/user y token de fin `<|im_end|>`), aunque el literal de etiquetas de chat no se detalla.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada.
- Capacidad multilingue limitada a los idiomas declarados: ingles y portugues.

## Casos de uso

- Asistencia a la escritura academica de estudiantes brasileiros: el modelo reescribe frases con calcos del portugues y errores gramaticales manteniendo la estructura original, gracias a su politica de edicion minima.
- Revisión automatica de correos y mensajes profesionales en ingles: se integra como paso previo al envio, con un prompt de sistema que exige cambios minimos y salida verbatim si el texto ya es correcto.
- Pipeline de correccion por lotes en servidores con GPU modesta: los artefactos q8 y fp16 permiten procesar textos en una T4 con latencias de 77,3 ms (P50) en fp16 y 199,4 ms (P50) en q8.
- Herramientas de feedback educativo para profesores de ingles como L2: el modelo puede usarse para señalar ediciones minimas en composiciones de estudiantes L1 portugues, evaluandose con las metricas CoNLL-14 sobre W&I+LOCNESS.
- Filtrado de texto limpio en sistemas editoriales: la tasa de falsos positivos del 4,17% sobre 1.200 frases limpias permite calibrar cuando aplicar o descartar la correccion.
- Despliegue local en aplicaciones de escritorio con `onnxruntime-genai`: el peso q8 de 284,8 MiB y el fp16 de 453,8 MiB son adecuados para integracion sin GPU dedicada de gran porte.
- Investigacion en GEC: los repositorios `pasqualina-b2`, `pasqualina-1` y las suites de evaluacion permiten reproducir experimentos sobre correccion minima y calcos PT-EN.

## Benchmarks y rendimiento

Resultados de regresion verificados con `onnxruntime-genai-cuda 0.20.0` en GPU T4 sobre las 2.702 frases completas:

| Precision | Archivo | Tamano | CoNLL-14 AmE F0.5 (P / R) | CoNLL-14 Full | PT-EN Calque F0.5 | Clean FPR (1.200) | T4 P50 / P95 |
|---|---|---:|---:|---:|---:|---:|---:|
| fp16 | `onnx/model_fp16.onnx` | 453,8 MiB | 52,66 (65,4 / 29,6) | 52,46 | 88,86 | 4,17% (50) | 77,3 / 133,1 ms |
| q8 (por defecto) | `onnx/model_q8.onnx` | 284,8 MiB | 52,64 (65,3 / 29,6) | 52,55 | 88,86 | 4,17% (50) | 199,4 / 376,4 ms |
| q4 | `onnx/model_q4.onnx` | 214,7 MiB | 52,16 (62,9 / 31,0) | 51,87 | 86,57 | 5,33% (64) | 199,8 / 379,7 ms |
| q4f32 | `onnx/model_q4f32.onnx` | 384,5 MiB | 50,68 (59,2 / 32,2) | 50,38 | 84,92 | 5,42% (65) | 215,0 / 398,6 ms |
| BF16 vLLM (referencia, L4) | safetensors | 439,0 MiB | 52,36 (64,1 / 30,2) | 52,14 | 89,34 | 4,83% (58) | 83,3 / 136,7 ms |

La comparativa interna muestra que `q8` practicamente iguala al export BF16 de referencia en CoNLL-14 AmE (52,64 frente a 52,36) y al fp16 (52,64 frente a 52,66), mientras que `q4f32` es la opcion con peor equilibrio: menor F0.5 en calcos (84,92), mayor tasa de falsos positivos (5,42%) y mayor latencia. El export fp16 es el mas rapido en T4 (77,3 ms de mediana) pese a ser mas pesado que q8.

## Requisitos de hardware

- VRAM estimada: no se proporcionan requisitos de VRAM explicitos; los tamanos de los artefactos ONNX son de 214,7 MiB (q4), 284,8 MiB (q8), 384,5 MiB (q4f32) y 453,8 MiB (fp16), lo que sugiere un consumo en el orden de los cientos de MiB a menos de 1 GiB de memoria de modelo.
- GPU recomendadas: los propios resultados del autor se obtuvieron en una NVIDIA T4 para los exports ONNX y en una NVIDIA L4 para la referencia BF16 con vLLM. Dado el tamano del modelo, cabe tambien en GPUs de consumo como RTX 4090 o RTX 3060, aunque no hay mediciones publicadas de esas tarjetas.
- Opciones de despliegue: `onnxruntime-genai` (incluida la variante CUDA, version 0.20.0 usada en las pruebas), vLLM con los pesos BF16 safetensors del modelo base y exportaciones GGUF publicadas en `marinarosa/pasqualina-b2-230m-GGUF` (compatible con runners tipo llama.cpp/Ollama).
- Latencia y throughput: los unicos datos publicados son la latencia por frase en T4 (P50/P95) recogidos en la tabla de benchmarks: 77,3/133,1 ms con fp16, 199,4/376,4 ms con q8, 199,8/379,7 ms con q4 y 215,0/398,6 ms con q4f32. No se publica throughput agregado.
- Nota de configuracion: para pasar a fp16 en GPU, el autor propone sobrescribir el `genai_config.json` con `{"model": {"decoder": {"filename": "onnx/model_fp16.onnx"}}}`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasqualina B2 230M (ONNX) | 230M | no disponible | GEC AmE con edicion minima, calcos PT-EN | research-only | ONNX, GGUF y safetensors |
| Pasqualina 1.2 / 1.2-GGUF | no disponible | no disponible | version posterior de la misma familia | no disponible | safetensors y GGUF |
| LiquidAI/LFM2.5-230M | 230M | no disponible | modelo generativo base | LFM Open License v1.0 | safetensors |
| Otros correctores gramaticales (GECToR, modelos de la suite CoNLL-14) | no disponible | no disponible | GEC | no disponible | no disponible |

La informacion proporcionada solo permite comparar directamente el modelo con su base `LiquidAI/LFM2.5-230M` y con la version posterior `pasqualina-1.2`. No se aportan datos de otros sistemas GEC comparables.

## Limitaciones y advertencias

- La licencia es research-only: el uso comercial directo del modelo esta restringido porque el entrenamiento incluio W&I+LOCNESS y FCE; cualquier uso en produccion exige revisar los terminos de `LICENSE` y, en su caso, obtener permiso.
- El modelo base LFM2.5-230M se distribuye bajo LFM Open License v1.0, gratuita para investigacion y para uso comercial en empresas con ingresos anuales inferiores a 10 millones de USD; por encima de ese umbral hay que negociar licencia con Liquid AI.
- El alcance de idiomas es limitado: ingles y portugues. La salida esta calibrada para ingles americano y no se documenta soporte para otras variantes o idiomas.
- El prompt de sistema es parte critica del comportamiento: sin la instruccion de edicion minima y de salida verbatim en texto limpio, la tasa de falsos positivos y el estilo de correccion pueden variar.
- El export `q4f32` degrada la precision en calcos (84,92 frente a 88,86 en q8/fp16) y eleva la tasa de falsos positivos (5,42%); el autor recomienda no usarlo si importan la precisión en calcos y la restriccion sobre texto limpio.
- Riesgo de alucinacion: no se pubblican evaluaciones de fidelidad fuera del conjunto de regresion; en tareas distintas a la correccion gramatical minimamente editada, el comportamiento no esta documentado.
- Los datos de rendimiento son limitados a una unica GPU T4 y a un unico lote/configuracion; no hay throughput multiusuario ni mediciones en otras arquitecturas.
- El numero de descargas (42) y de "likes" (0) es bajo; el proyecto es de investigacion temprana y existe una version posterior (`pasqualina-1.2`) que recomienda el propio autor.
- Sesgos: no se documentan analisis de sesgos por genero, origen o variedad dialectal en la model card.

## Enlaces

- Repositorio ONNX: https://huggingface.co/marinarosa/pasqualina-b2-230m-ONNX
- Modelo base BF16: https://huggingface.co/marinarosa/pasqualina-b2-230m
- Exportaciones GGUF: https://huggingface.co/marinarosa/pasqualina-b2-230m-GGUF
- Codigo y reportes: https://github.com/amphetamarina/pasqualina-b2
- Version posterior: https://huggingface.co/marinarosa/pasqualina-1.2
- Exportador: https://github.com/Liquid4All/onnx-export
- Repositorio Pasqualina 1: https://github.com/amphetamarina/pasqualina-1
- Modelo base LFM2.5-230M: https://huggingface.co/LiquidAI/LFM2.5-230M
