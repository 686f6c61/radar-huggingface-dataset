# 1bit-MONSTER/qwen3.5-4b-loom

## Resumen

Qwen3.5-4B Loom es un paquete de despliegue (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `unsloth/Qwen3.5-4B-GGUF` en su variante `UD-Q4_K_XL`, publicado por el usuario 1bit-MONSTER. No se trata de un modelo entrenado desde cero ni de un fine-tune: es una distribución empaquetada del modelo base Qwen3.5-4B de 4.000 millones de parámetros, orientada al runtime Loom sobre hardware AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151). El paquete se generó con el flujo de trabajo loom-skills.

Su relevancia está en el apartado de rendimiento: el autor publica mediciones frente a llama.cpp ROCm (build `llamacpp-rocm/b1395`) sobre la misma máquina y los mismos prompts, con mejoras de entre el 27 % y el 69 % según la métrica, además de soporte de decodificación especulativa mediante un drafter DFlash de profundidad 3 que llama.cpp no puede cargar en esa build. El paquete expone una API compatible con OpenAI, soporte de tool calling, entrada de imagen y una ventana de contexto de 262.144 tokens por petición.

La licencia es Apache 2.0 y el pipeline declarado es `image-text-to-text`, por lo que cubre tanto generación de texto como comprensión de imágenes mediante el proyector `mmproj-F16.gguf`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 4.000 millones (4B, según el nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens por petición |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (checkpoint servido); drafter DFlash en `Q8_0`; proyector de visión `mmproj-F16.gguf` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no aporta información sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento: no se detallan número de tokens, composición del dataset, ni si hubo RLHF o DPO. Lo que sí se documenta es la capa de despliegue: un conjunto de kernels generados para el runtime Loom, verificados mediante una puerta de tests unitarios (`kernel_tests`) contra implementaciones de referencia, y una configuración de servicio con pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`).

La innovación técnica destacable es la decodificación especulativa con DFlash a profundidad 3, activada por defecto, usando el drafter `magnitudedev/Qwen3.5-4B-DFlash-GGUF`. Según la model card, llama.cpp ROCm b1395 no puede cargar ese drafter por un error de tipo en la clave `dflash.attention.causal`, de modo que la comparativa enfrenta un motor con drafting (Loom) contra uno sin drafting (llama.cpp). El autor lo declara explícitamente en la metodología. También se documenta que el modelo soporta modo de razonamiento opcional, desactivado por defecto y activable con `chat_template_kwargs: {"enable_thinking": true}`.

## Capacidades

- Generación de texto y conversación multi-turno con hasta 262.144 tokens de contexto por petición.
- Modo de razonamiento ("thinking") opcional, desactivado por defecto; no existe control de esfuerzo de razonamiento (`reasoning effort` no aplicable).
- Tool calling y function calling con formato compatible con OpenAI (`tools` y `tool_calls`).
- Entrada de imagen mediante partes `image_url` al estilo OpenAI, con proyector `mmproj-F16.gguf` (pipeline `image-text-to-text`).
- Decodificación especulativa DFlash con profundidad 3, activa por defecto.
- Concurrencia de hasta 4 peticiones simultáneas.
- Límite de 4.096 tokens de salida por petición (valor `max_tokens` del preset).
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `seed`.
- API HTTP compatible con OpenAI en `/v1/chat/completions`.
- Sin soporte de audio ni de salida de audio (no aplicable).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en estación de trabajo AMD Strix Halo: el paquete se sirve con `loom-serve` y expone `/v1/chat/completions`, por lo que cualquier cliente compatible con OpenAI puede conectarse sin adaptadores. Es adecuado porque todo el stack (kernels, preset, drafter) está preconfigurado para esa GPU.
- Procesamiento de documentos largos: con 262.144 tokens de contexto por petición y un prefill medido de 2.144,5 tok/s sobre un documento de 32k tokens, el modelo puede ingerir contratos, informes o expedientes completos en una sola pasada sin troceado.
- Análisis de imágenes con texto asociado: el soporte de partes `image_url` permite enviar capturas, diagramas o páginas escaneadas junto a una pregunta; útil para extracción de información de documentación técnica o revisión de interfaces.
- Agentes con herramientas: el soporte de `tools` y `tool_calls` en formato OpenAI permite integrar el modelo en bucles de agente que consultan APIs, bases de datos o sistemas de ficheros, con el modo de razonamiento activable cuando la tarea lo requiera.
- Servicio multiusuario de baja concurrencia: con 4 peticiones concurrentes y un rendimiento agregado medido de 216,3 tok/s en decodificación, encaja en equipos de desarrollo pequeños o entornos de laboratorio con varias sesiones simultáneas.
- Evaluación comparativa de runtimes: el paquete incluye una metodología reproducible frente a llama.cpp ROCm, por lo que sirve como banco de pruebas para medir el efecto de la decodificación especulativa y de los kernels generados en hardware AMD.
- Generación de código asistida en local: el modelo base Qwen3.5-4B y el soporte de tool calling permiten integrarlo en editores o pipelines de CI/CD; no obstante, no se publican resultados de benchmarks de código en la información disponible.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 con Radeon 8060S (Puppy 26.04), Loom frente a llama.cpp ROCm b1395, mismo GGUF y mismos prompts. Loom con drafting DFlash profundidad 3; llama.cpp sin drafting. Mediana de 1 sesión.

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 61,1 | 92,8 | +52 % | 78,6 | 118 % |
| Decode tok/s, contexto 2k | 54,6 | 89,2 | +63 % | 76,9 | 116 % |
| Decode tok/s, contexto 32k | 45,2 | 61,9 | +37 % | 57,7 | 107 % |
| Prefill tok/s, documento 1k | 1764,1 | 2750,3 | +56 % | 6078,9 | 45 % |
| Prefill tok/s, documento 2k | 1713,3 | 2845,5 | +66 % | 6024,1 | 47 % |
| Prefill tok/s, documento 8k | 1628,7 | 2751,9 | +69 % | 5715,0 | 48 % |
| Prefill tok/s, documento 16k | 1497,7 | 2516,6 | +68 % | 5349,1 | 47 % |
| Prefill tok/s, documento 32k | 1269,9 | 2144,5 | +69 % | 4741,8 | 45 % |
| 4 streams, decode agregado tok/s | 170,7 | 216,3 | +27 % | 311,1 | 70 % |

Notas de la metodología publicada: los valores de Loom se cronometran en el cliente y los de llama.cpp en su servidor; no hubo barrido de ajuste en ninguno de los dos motores; llama.cpp se ejecutó con `-ngl 99 -cram 0 -c 35024 -kvu -np 4`; el roofline se estima con 228 GB/s de ancho de banda efectivo y 44 TFLOP/s sostenidos a 85 W. Los valores marcados en la model card por encima del techo modelado se explican por ser el roofline una estimación. No se midió la tasa de aceptación de tokens del drafter ("drafted tokens accepted" figura como no medido). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El checkpoint es un GGUF `UD-Q4_K_XL` de un modelo de 4B, más el proyector de visión `mmproj-F16.gguf` y el drafter `Q8_0`; el autor no publica cifras de memoria.
- GPU de referencia: AMD Radeon 8060S integrada en Ryzen AI Max+ 395 ("Strix Halo", gfx1151), con memoria unificada y 228 GB/s de ancho de banda efectivo estimado.
- GPU recomendadas: no disponible. El paquete está orientado a AMD ROCm/Loom y no se documentan pruebas en A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: el hardware de referencia es un APU de consumo profesional (Ryzen AI Max+ 395); no hay datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: `loom-serve` con `hrx-loom[hf]==0.3.0` (instalación vía `pipx`), descarga con `loom-fetch`. El autor compara contra llama.cpp ROCm, pero el paquete Loom no es directamente cargable por llama.cpp.
- Latencia y throughput: ver tabla de benchmarks (92,8 tok/s de decodificación en prompt corto, 2.750,3 tok/s de prefill en documento de 1k, 216,3 tok/s agregados con 4 streams).
- Ajustes de despliegue relevantes: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B Loom (este paquete) | 4B | 262.144 | 92,8 tok/s decode (Strix Halo, con DFlash); 2.750,3 tok/s prefill 1k | Apache 2.0 | Paquete Loom en Hugging Face; runtime `hrx-loom` |
| Qwen3.5-4B (unsloth GGUF, base) | 4B | no disponible | Mismo checkpoint; sin kernels Loom ni preset | Apache 2.0 (heredada) | GGUF en Hugging Face |
| Qwen3.5-4B en llama.cpp ROCm b1395 | 4B | 35.024 (configuración medida) | 61,1 tok/s decode; 1.764,1 tok/s prefill 1k; sin drafting | Apache 2.0 | Runtime llama.cpp |

La comparativa significativa es de motor de inferencia más que de modelo: Loom y llama.cpp sirven el mismo GGUF. La diferencia de rendimiento medida (entre +27 % y +69 %) mezcla dos factores declarados por el autor: los kernels/preset de Loom y la decodificación especulativa DFlash que llama.cpp no puede cargar en esa build. No se dispone de datos frente a otros modelos de 4B de la misma categoría (por ejemplo, alternativas de otros fabricantes) en la información proporcionada.

## Limitaciones y advertencias

- La comparativa de rendimiento no es homogénea: Loom usa drafting DFlash y llama.cpp no, por una incompatibilidad de carga del drafter en b1395. El margen publicado no aísla el efecto de los kernels.
- Los valores de decodificación de Loom superan el techo del roofline estimado (118 %, 116 % y 107 %); el propio autor atribuye la discrepancia a que el roofline es una estimación con 228 GB/s efectivos.
- Las mediciones son la mediana de una única sesión, sin barrido de ajuste en ninguno de los dos motores, y con cronometraje distinto (cliente para Loom, servidor para llama.cpp).
- La tasa de aceptación de tokens del drafter no se midió, por lo que no hay dato de calidad de la decodificación especulativa.
- El paquete está fuertemente orientado a un único hardware (Ryzen AI Max+ 395 / Radeon 8060S, gfx1151) y a un runtime concreto (`hrx-loom` 0.3.0); no hay evidencia de funcionamiento en otras GPUs.
- El modo de espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; es una decisión de rendimiento con coste energético y de CPU.
- Límite de 4.096 tokens de salida por petición y de 4 peticiones concurrentes según el preset; pueden requerir ajuste para cargas mayores.
- No se publican idiomas soportados ni datos de sesgo, alucinación o evaluación de calidad; el modelo base es Qwen3.5-4B y sus limitaciones heredadas no se documentan en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint base y del drafter `magnitudedev/Qwen3.5-4B-DFlash-GGUF`, cuya licencia no se detalla en la información proporcionada.
- La model card no documenta la puerta `kernel_tests` con un resultado explícito más allá de su descripción; el resto de puertas de corrección no aparecen en la información disponible.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.5-4b-loom
- Checkpoint base GGUF: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Drafter DFlash: https://huggingface.co/magnitudedev/Qwen3.5-4B-DFlash-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
