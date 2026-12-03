# 1bit-MONSTER/qwen3.5-9b-loom

## Resumen

Qwen3.5-9b-loom es un paquete de despliegue optimizado para AMD Loom, publicado por el usuario 1bit-MONSTER, que empaqueta el checkpoint GGUF sin modificar `Qwen3.5-9B-UD-Q4_K_XL.gguf` del repositorio `unsloth/Qwen3.5-9B-GGUF`. No se trata de un modelo nuevo entrenado desde cero, sino de una distribución que incluye programas `.loom` y una tarjeta `model.json` generada con el flujo de trabajo loom-skills sobre una APU AMD Ryzen AI Max+ 395 "Strix Halo". El objetivo es ofrecer un servidor de inferencia con API compatible con OpenAI que supere el rendimiento de llama.cpp ROCm en el mismo hardware.

El modelo subyacente es Qwen3.5-9B, un transformer denso de aproximadamente 9.000 millones de parámetros con capacidades multimodales (entrada de imagen y texto) y una ventana de contexto de 262.144 tokens por petición. La distribución añade decodificación especulativa mediante un drafter DFlash de profundidad 3, activada por defecto, y soporte de tool calling y modo de razonamiento opcional. La licencia del paquete es MIT.

La relevancia de esta ficha radica en que documenta una alternativa de serving específica para hardware AMD integrado (gfx1151), un nicho poco cubierto por las pilas de inferencia habituales. Los datos de rendimiento publicados por el autor muestran mejoras de entre el 21 % y el 61 % frente a llama.cpp ROCm en distintas métricas, aunque deben interpretarse con cautela por la metodología empleada y por la ausencia de validación independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (base Qwen3.5-9B), servido mediante Loom |
| Parámetros totales | ~9.000 millones (modelo base Qwen3.5-9B; cifra no desglosada en la información disponible) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens por petición |
| Tipos de cuantización | GGUF UD-Q4_K_XL (checkpoint empaquetado); proyector multimodal mmproj-F16.gguf; drafter DFlash Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (programas `.loom` y `model.json` como artefactos de despliegue) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B, un transformer denso con capacidades de imagen-texto a texto, según la etiqueta `image-text-to-text` del repositorio. El paquete no modifica los pesos: distribuye el GGUF original de Unsloth junto con artefactos de despliegue propios de Loom (programas `.loom` y una tarjeta `model.json`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base dentro de la información proporcionada.

La innovación técnica del paquete reside en la pila de serving: decodificación especulativa DFlash con profundidad 3 y drafter `magnitudedev/Qwen3.5-9B-DFlash-GGUF`, activa por defecto; espera activa de finalizaciones de GPU mediante `completion_spin_ns=4294967295`; y un pool de memoria de respaldo fijo (`--pool_backing=fixed`) que reserva la memoria por adelantado en lugar de crecer de forma elástica. El servidor expone una API estilo OpenAI en `/v1/chat/completions` y admite cuatro peticiones concurrentes.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento opcional, desactivado por defecto y activable mediante `chat_template_kwargs: {"enable_thinking": true}`.
- Entrada de imágenes junto con texto, con partes `image_url` al estilo OpenAI y proyector `mmproj-F16.gguf`.
- Tool calling y function calling con formato OpenAI (`tools` y `tool_calls`).
- Decodificación especulativa DFlash (profundidad 3) para acelerar la generación.
- Servicio concurrente de hasta 4 peticiones simultáneas.
- Límite de salida de 4.096 tokens por respuesta según el preset `max_tokens`.
- No soporta entrada ni salida de audio.
- No define niveles de esfuerzo de razonamiento (reasoning effort no aplicable).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con APU Strix Halo: el servidor Loom expone una API compatible con OpenAI, de modo que se puede conectar cualquier cliente existente sin adaptadores y aprovechar la ventana de 262.144 tokens para conversaciones largas.
- Procesamiento de documentos extensos con imágenes intercaladas: la combinación de contexto largo y entrada multimodal permite resumir informes, extraer datos de tablas escaneadas o responder preguntas sobre manuales técnicos en una sola petición.
- Automatización de atención al cliente con tool calling: el modelo puede invocar funciones para consultar pedidos, crear tickets o escalar incidencias, integrándose en un backend existente mediante el formato `tools` de OpenAI.
- Generación y revisión de código en pipelines internos: con tool calling y modo de pensamiento activable, encaja en flujos de revisión automática o generación de parches donde se requiere razonamiento paso a paso antes de emitir la respuesta.
- Prototipado de agentes multi-paso en hardware de sobremesa: la concurrencia de 4 peticiones y la decodificación especulativa permiten ejecutar varios subagentes en paralelo sobre una única máquina sin GPU dedicada.
- Inferencia de bajo consumo en entornos con restricciones energéticas: el autor reporta mediciones a 85 W sostenidos, lo que hace viable desplegar el modelo en equipos compactos o en el borde de la red.
- Evaluación comparativa de motores de inferencia: el paquete incluye una metodología reproducible frente a llama.cpp ROCm, útil para equipos que necesiten justificar la elección de motor en hardware AMD.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y comparan Loom frente a llama.cpp ROCm `llamacpp-rocm/b1395` en el mismo equipo (AMD Ryzen AI Max+ 395 con Radeon 8060S, gfx1151, Puppy 26.04), con el mismo GGUF y las mismas peticiones. Son medianas de una sola sesión.

| Métrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 36,1 | 58,3 | +61 % | 42,4 | 138 % ‡ |
| Decode tok/s, contexto 2k | 34,2 | 53,2 | +56 % | 41,8 | 127 % ‡ |
| Decode tok/s, contexto 32k | 29,9 | 43,2 | +44 % | 35,5 | 122 % ‡ |
| Prefill tok/s, documento 1k | 998,3 | 1494,5 | +50 % | 3150,1 | 47 % |
| Prefill tok/s, documento 2k | 1020,2 | 1490,7 | +46 % | 3135,4 | 48 % |
| Prefill tok/s, documento 8k | 989,6 | 1516,5 | +53 % | 3049,5 | 50 % |
| Prefill tok/s, documento 16k | 906,0 | 1458,7 | +61 % | 2942,1 | 50 % |
| Prefill tok/s, documento 32k | 811,5 | 1309,5 | +61 % | 2748,5 | 48 % |
| 4 flujos, decode agregado tok/s | 111,3 | 134,9 | +21 % | 168,5 | 80 % |
| Decodificación especulativa, tokens aceptados | — | — | — | n/a | n/a |

Notas metodológicas relevantes: las filas de un solo flujo usan DFlash profundidad 3 en Loom, mientras que llama.cpp ROCm no aplica drafting porque su build b1395 no puede cargar el drafter (error de tipo en `dflash.attention.causal`); por tanto, la comparación no es equivalente en ese aspecto. Los valores marcados con ‡ superan el techo modelado, lo que el propio autor atribuye a una estimación de roofline basada en 228 GB/s de ancho de banda efectivo y 44 TFLOP/s sostenidos a 85 W. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint es UD-Q4_K_XL, por lo que se sitúa en el rango de los 5-6 GB de pesos, a lo que hay que sumar el proyector `mmproj-F16.gguf` y el drafter DFlash Q8_0, además del pool de memoria fijo que reserva Loom por adelantado.
- GPU recomendadas: el paquete está generado y medido en AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151); no se documenta soporte para otras GPU en la información disponible.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM, aunque la configuración validada es la APU Strix Halo con memoria unificada.
- Opciones de despliegue: `hrx-loom[hf]==0.3.0` mediante `loom-fetch` y `loom-serve`, con backend `amdgpu://`; llama.cpp ROCm se usa únicamente como referencia comparativa.
- Latencia y throughput: 58,3 tok/s en decode con prompt corto y 1494,5 tok/s en prefill de 1k según las mediciones del autor; 134,9 tok/s agregados con 4 flujos concurrentes.
- Consumo de referencia: 85 W sostenidos según la especificación del roofline empleado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9b-loom (este paquete) | ~9B denso | 262.144 tokens | 58,3 tok/s decode en Strix Halo (medición del autor) | MIT | Hugging Face, vía Loom |
| Qwen3.5-9B (GGUF de Unsloth) | ~9B denso | 262.144 tokens (según preset) | Depende del motor; en llama.cpp ROCm 36,1 tok/s decode en el mismo equipo | No disponible en la información | Hugging Face |
| llama.cpp ROCm b1395 (motor, no modelo) | No aplica | Configurado a 35.024 tokens en la comparación | 36,1 tok/s decode, 998,3 tok/s prefill 1k | No disponible en la información | Repositorio llama.cpp |

La comparación con alternativas de la misma categoría (otros modelos de ~9B con contexto largo y capacidades multimodales) no está disponible en la información proporcionada. La única comparación documentada es frente al mismo checkpoint servido con llama.cpp ROCm.

## Limitaciones y advertencias

- El paquete no es un modelo nuevo: cualquier limitación de calidad, sesgo o alucinación del Qwen3.5-9B subyacente se hereda sin cambios.
- La puerta `kernel_tests` figura como "sin evidencia" en la tabla de corrección de la model card; no hay validación publicada de los kernels generados frente a implementaciones de referencia.
- La comparación de rendimiento no es equivalente entre motores: Loom usa decodificación especulativa y llama.cpp ROCm no puede cargar el drafter en la build b1395, lo que infla el margen reportado.
- Varias métricas de decode superan el techo de roofline modelado (hasta un 138 %), lo que indica que la estimación del techo es conservadora o que la medición tiene sesgos; conviene tratar esos porcentajes con cautela.
- Las mediciones provienen de una única sesión y de una única máquina, sin repetición ni validación independiente.
- El soporte de hardware documentado se limita a AMD Ryzen AI Max+ 395 (gfx1151); no se indica compatibilidad con GPU NVIDIA u otras arquitecturas.
- El límite de salida del preset es de 4.096 tokens, muy inferior a la ventana de contexto de 262.144 tokens, lo que puede requerir ajuste para tareas de generación larga.
- El modo de razonamiento está desactivado por defecto; los usuarios que esperen cadenas de pensamiento deben activarlo explícitamente.
- La lista de idiomas soportados no está disponible, por lo que no se puede garantizar un rendimiento adecuado en castellano sin evaluación previa.
- La licencia MIT del paquete no exime de verificar las condiciones del modelo base Qwen3.5-9B y del checkpoint de Unsloth para uso comercial.

## Enlaces

- Repositorio del paquete: https://huggingface.co/1bit-MONSTER/qwen3.5-9b-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
- Drafter de decodificación especulativa: https://huggingface.co/magnitudedev/Qwen3.5-9B-DFlash-GGUF
- Repositorio de Loom: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
