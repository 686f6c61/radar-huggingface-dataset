# loom-draft/mradermacher-Qwen3.5-122B-A10B-abliterated-i1-loom

## Resumen

Este repositorio no contiene un modelo nuevo, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado con la herramienta `loom-port` a partir del checkpoint GGUF cuantizado `Qwen3.5-122B-A10B-abliterated.i1-IQ2_S.gguf` de `mradermacher/Qwen3.5-122B-A10B-abliterated-i1-GGUF`. El modelo subyacente es una variante "abliterated" (sin rechazos aprendidos) de Qwen3.5-122B-A10B, un modelo de mezcla de expertos con 122.000 millones de parámetros totales y 10.000 millones activos por token, según la nomenclatura del identificador.

El paquete está orientado a GPUs AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) y se sirve mediante `loom-serve` o Lemonade con una API compatible con OpenAI (`/v1/chat/completions`). Su relevancia es de nicho: permite ejecutar un MoE de 122B en hardware AMD integrado con 40.960 tokens de contexto por petición, pero es un borrador de runtime con medidas de rendimiento y puertas de corrección aún sin re-medir, y con una única petición concurrente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) del modelo base Qwen3.5-122B-A10B; el paquete Loom contiene kernels generados para inferencia |
| Parametros totales | 122.000 millones (según el identificador del modelo base) |
| Parametros activos | 10.000 millones (según el identificador del modelo base) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | IQ2_S (GGUF de origen, `Qwen3.5-122B-A10B-abliterated.i1-IQ2_S.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`program/*.loom`, `weights.loom`, `model.json`, `tokenizer.json`, `llm_config.json`), derivado de GGUF IQ2_S |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 122B de parámetros totales y 10B activos. La variante "abliterated" es un ajuste que elimina direcciones de rechazo del modelo original; el autor del paquete no documenta el proceso de entrenamiento, los datos utilizados ni si hubo RLHF o DPO. No hay información sobre el número de tokens de entrenamiento ni sobre la composición del dataset.

El paquete Loom no modifica los pesos: genera programas `.loom` y kernels a partir del GGUF `i1-IQ2_S` mediante `loom-port` (commit `85a695125d`), compilado contra `ROCm/hrx-system` (`cffb8e5e85`) con backports de runtime. La generación se hizo sin LLM en el bucle. El runtime expone `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). No se documentan técnicas como decodificación especulativa (marcada como "not applicable") ni atención lineal.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición y hasta 4.096 tokens de salida (límite del preset `max_tokens`).
- Concurrencia de 1 petición simultánea.
- Tool calling: no determinado ("not determined").
- Razonamiento / modo thinking: no determinado; el paquete no aplica "reasoning effort".
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo base sí la admite.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed): no determinado.
- Capacidades multilingües: no disponibles en la información del repositorio.

## Casos de uso

- Asistente conversacional local en un Ryzen AI Max+ 395: el paquete permite servir un MoE de 122B en una GPU integrada Strix Halo con 40.960 tokens de contexto, adecuado para prototipos de chat privado sin GPU dedicada.
- Evaluación de la pila Loom frente a llama.cpp: el paquete incluye puertas de corrección (`golden`, `compare`, `kl`, `sampling`, `agent`) pensadas para comparar token a token la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF.
- Desarrollo de kernels y runtime para AMD: sirve como caso de prueba de `loom-port` y `loom-serve` sobre gfx1151, con instrucciones de compilación desde el commit concreto.
- Procesamiento de documentos largos de hasta 40k tokens: el contexto por petición permite resumir o analizar documentos extensos en una sola pasada, siempre con una única petición concurrente.
- Investigación sobre modelos "abliterated": permite estudiar el comportamiento de una variante sin rechazos aprendidos en un MoE grande, con la advertencia de que no hay medidas de calidad publicadas.
- Integración en Lemonade: el paquete se descarga con `lemonade pull` y se consume a través de la API local, útil para entornos de escritorio con hardware AMD.
- No es adecuado para producción con múltiples usuarios simultáneos: la concurrencia está limitada a 1 petición y las puertas de corrección no tienen ejecuciones registradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han re-medido todavía" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured".

## Requisitos de hardware

- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).
- VRAM estimada: no disponible; el checkpoint de origen es IQ2_S, pero el paquete no publica el tamaño en disco (el repositorio figura con 0,0 GB) ni el consumo de memoria del pool.
- GPU recomendadas: Strix Halo (gfx1151) es el único hardware documentado; no hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en el APU Strix Halo según el diseño del paquete; no hay confirmación para otras GPU de consumo.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o compilado desde el commit `85a695125d` de loom-port) y Lemonade. Las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas.
- Latencia y throughput: no disponibles; no se han re-medido.
- Opciones de despliegue adicionales: llama.cpp se menciona únicamente como referencia de corrección, no como runtime del paquete.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Paquete Loom de Qwen3.5-122B-A10B-abliterated (IQ2_S) | 122B totales / 10B activos | 40.960 tokens | MIT | Borrador de runtime, 47 descargas | Medidas de rendimiento y corrección sin re-medir |
| mradermacher/Qwen3.5-122B-A10B-abliterated-i1-GGUF | 122B totales / 10B activos | no disponible en esta ficha | no disponible en esta ficha | GGUF de origen | Checkpoint del que deriva este paquete |
| Qwen3.5-122B-A10B (modelo base original) | 122B totales / 10B activos | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Incluye entrada de imagen, que Loom no soporta |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un borrador de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Ninguna puerta de corrección tiene ejecuciones registradas; no hay evidencia de que la salida coincida con llama.cpp.
- No hay medidas de rendimiento publicadas en Strix Halo.
- Concurrencia limitada a 1 petición simultánea y salida máxima de 4.096 tokens.
- Tool calling, modo thinking y muestreo están sin determinar.
- La entrada de imagen del modelo base no está soportada por Loom.
- Al ser una variante "abliterated", el modelo elimina rechazos aprendidos; no hay evaluación publicada de sesgos, seguridad ni riesgo de alucinación.
- La cuantización IQ2_S es de muy baja precisión, con posible degradación de calidad frente al modelo en precisión completa; no se publican métricas que lo cuantifiquen.
- Idiomas soportados no disponibles.
- Licencia MIT en el paquete; las condiciones del modelo base y del checkpoint de origen no se detallan en esta información.
- El repositorio figura con tamaño 0,0 GB, por lo que no se puede estimar el espacio en disco necesario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3.5-122B-A10B-abliterated-i1-loom
- Checkpoint GGUF de origen: https://huggingface.co/mradermacher/Qwen3.5-122B-A10B-abliterated-i1-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
