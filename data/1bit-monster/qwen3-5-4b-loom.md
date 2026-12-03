# 1bit-MONSTER/qwen3.5-4b-loom

## Resumen

Qwen3.5-4B Loom es un paquete de despliegue en formato `.loom` (programas Loom y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `Qwen3.5-4B-UD-Q4_K_XL.gguf`, derivado de `unsloth/Qwen3.5-4B-GGUF`. Lo genera el usuario 1bit-MONSTER mediante el flujo de trabajo loom-skills sobre una máquina AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), y su propósito no es reentrenar el modelo sino ofrecer una vía de inferencia optimizada para GPU AMD integrada a través del runtime Loom (hrx-loom), con decodificación especulativa DFlash y soporte de visión.

El modelo subyacente es Qwen3.5-4B, un transformer denso de 4 mil millones de parámetros con ventana de contexto de 262.144 tokens y capacidad multimodal de entrada de imagen (image-text-to-text). El paquete añade tool calling estilo OpenAI, modo de razonamiento opcional (desactivado por defecto) y un proyector `mmproj-F16.gguf` para el codificador visual.

Su relevancia actual radica en que demuestra que un runtime alternativo (Loom) supera a llama.cpp ROCm en la misma máquina y con el mismo GGUF: entre un 37 % y un 63 % más de velocidad de decodificación y hasta un 69 % más de prefill, según las mediciones del autor. Es, por tanto, un artefacto de interés para quienes despliegan modelos en hardware AMD Strix Halo y quieren evaluar Loom frente a llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5), multimodal image-text-to-text |
| Parámetros totales | 4 mil millones (aproximado, según nombre del modelo) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens por petición |
| Tipos de cuantización | GGUF UD-Q4_K_XL (checkpoint base); proyector mmproj-F16.gguf; drafter Qwen3.5-4B-DFlash-Q8_0.gguf |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como `.loom` + `model.json`) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Qwen3.5 con 4 mil millones de parámetros, cuantizado en GGUF con el esquema UD-Q4_K_XL de Unsloth. Incorpora un codificador visual servido mediante el proyector `mmproj-F16.gguf`, lo que habilita la entrada de imágenes en formato `image_url` estilo OpenAI. El contexto máximo declarado es de 262.144 tokens por petición, con un límite de 4.096 tokens de salida por preset.

El paquete Loom no modifica los pesos: añade kernels generados, un preset de memoria fija (`--pool_backing=fixed`) y decodificación especulativa DFlash de profundidad 3 activada por defecto, usando el drafter `magnitudedev/Qwen3.5-4B-DFlash-GGUF` en Q8_0. El autor no documenta en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF o DPO), por lo que esos detalles deben consultarse en la model card de Qwen3.5-4B o de Unsloth.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 262.144 tokens.
- Razonamiento opcional mediante etiquetas think, desactivado por defecto y activable con `chat_template_kwargs: {"enable_thinking": true}`.
- Tool calling estilo OpenAI (`tools` y `tool_calls`), apto para integración en agentes.
- Entrada de imágenes mediante partes `image_url` estilo OpenAI, con proyector F16.
- Decodificación especulativa DFlash (profundidad 3) activada por defecto para acelerar la generación.
- Servidor compatible con la API `/v1/chat/completions` de OpenAI.
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `seed`.
- Concurrencia de hasta 4 peticiones simultáneas.
- Sin soporte de audio (entrada ni salida); sin control de "reasoning effort".

## Casos de uso

- Despliegue local en hardware AMD Strix Halo: el paquete está medido y optimizado para el Ryzen AI Max+ 395 con Radeon 8060S, por lo que sirve para montar un servidor de inferencia local con Loom y obtener entre un 37 % y un 63 % más de tokens por segundo en decodificación que llama.cpp ROCm.
- Asistente conversacional con contexto largo: con 262.144 tokens de ventana se pueden procesar documentos extensos, historiales de conversación o bases de conocimiento en una sola petición sin fragmentar.
- Procesamiento de documentos con imagen: la entrada multimodal permite extraer información de capturas, formularios escaneados o gráficos combinándolos con texto en la misma petición.
- Agentes con tool calling: la API estilo OpenAI con `tools` y `tool_calls` facilita integrar el modelo en orquestadores de agentes que ya hablan el protocolo de OpenAI, sin adaptadores adicionales.
- Evaluación comparativa de runtimes: útil para reproducir las mediciones del autor y comparar Loom frente a llama.cpp ROCm en la misma máquina con el mismo GGUF.
- Prototipado de razonamiento con modo think: activando `enable_thinking` se puede comparar la calidad de respuestas con y sin cadena de razonamiento en tareas de matemáticas o lógica.
- Servicio multiusuario ligero: con 4 peticiones concurrentes y un agregado de 216,3 tok/s en decodificación, sirve para equipos pequeños o entornos de desarrollo internos.

## Benchmarks y rendimiento

Mediciones del autor en AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), Puppy 26.04, mismo GGUF y mismas peticiones, comparando Loom con llama.cpp ROCm b1395:

| Métrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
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
| Decodificación especulativa, tokens aceptados | — | — | — | n/a | n/a |

Notas metodológicas del autor: valores medidos el 2026-12-02, mediana de 1 sesión; Loom con espera activa (`completion_spin_ns=4294967295`) y DFlash profundidad 3 en las filas de un solo stream; llama.cpp ROCm sin drafting porque b1395 no puede cargar el drafter (error de tipo en `dflash.attention.causal`); los 4 streams se midieron sin drafting en ambos motores; el roofline se estima con 228 GB/s de ancho de banda efectivo y 44 TFLOP/s a 85 W. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un GGUF de 4B en Q4_K_XL ronda los 2,5-3 GB de pesos, más el proyector F16 y el drafter Q8_0, pero el autor no publica la cifra exacta.
- GPU recomendada: AMD Radeon 8060S integrada en el Ryzen AI Max+ 395 "Strix Halo" (gfx1151), que es el hardware de referencia de las mediciones.
- Compatibilidad con GPU de consumo: no confirmada; el paquete está orientado a AMD ROCm/Loom y no se documenta soporte en NVIDIA ni en GPU de escritorio.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch huggingface:1bit-MONSTER/qwen3.5-4b-loom:chat --output=Qwen3.5-4B` y `loom-serve --model=Qwen3.5-4B '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`.
- Throughput medido: 92,8 tok/s de decodificación con prompt corto, 61,9 tok/s a 32k de contexto y 216,3 tok/s agregados con 4 streams; prefill de 2.144 a 2.845 tok/s según longitud del documento.
- Latencia: no publicada de forma desagregada (solo tok/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B Loom (este) | 4B denso | 262.144 | MIT | GGUF + `.loom` | Runtime Loom, DFlash, visión, medido en Strix Halo |
| Qwen3.5-4B (unsloth GGUF) | 4B denso | 262.144 | MIT | GGUF | Checkpoint base sin empaquetar; sirve en llama.cpp, vLLM, etc. |
| llama.cpp ROCm b1395 con el mismo GGUF | 4B denso | 262.144 | MIT | GGUF | Referencia de rendimiento del autor: 61,1 tok/s decode, sin drafter cargable |

No se dispone en la información proporcionada de comparativas con otros modelos de 4B (p. ej. Llama 3.2 3B, Phi-4-mini, Gemma 3 4B) en términos de benchmarks de calidad, por lo que esa comparación queda como no disponible.

## Limitaciones y advertencias

- El paquete es específico de Loom y de AMD ROCm; no es un checkpoint portable a otros runtimes sin usar el GGUF base.
- El autor reporta que la puerta `kernel_tests` falló (❌), lo que indica que los kernels generados no superaron las pruebas unitarias contra implementaciones de referencia; conviene validar la corrección antes de usar en producción.
- Las mediciones son mediana de 1 sesión y sin barrido de ajustes en ninguno de los dos motores, por lo que la varianza y la reproducibilidad están limitadas.
- Los márgenes de decodificación superan el roofline modelado (107-118 %), lo que el propio autor atribuye a una estimación del techo de hardware; no deben interpretarse como rendimiento absoluto garantizado.
- llama.cpp ROCm no pudo cargar el drafter, de modo que la comparación no es equivalente en drafting entre motores.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; son los heredados del modelo base Qwen3.5-4B.
- Idiomas soportados: no disponibles; no se confirma cobertura multilingüe.
- Límite de 4.096 tokens de salida por preset y 4 peticiones concurrentes, lo que restringe casos de generación larga o alta concurrencia.
- Sin soporte de audio ni de control de esfuerzo de razonamiento.
- Licencia MIT, que permite uso comercial, pero el aviso de kernels no validados y la falta de benchmarks de calidad aconsejan pruebas propias antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/1bit-MONSTER/qwen3.5-4b-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Drafter DFlash: https://huggingface.co/magnitudedev/Qwen3.5-4B-DFlash-GGUF
- Runtime Loom: https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
