# ksmithdev/unsloth-flint-v1.1-q8_0-loom

## Resumen

Flint-v1.1 es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo de Flint y redistribuido por Unsloth en formato GGUF. Esta ficha concreta, publicada por ksmithdev, no contiene pesos nuevos: es un paquete de despliegue para el runtime Loom de AMD, generado a partir del checkpoint `flint-v1.1-Q8_0.gguf` sin modificar. El paquete incluye programas `.loom` y una tarjeta `model.json` que permiten servir el modelo mediante `loom-serve` sobre GPUs AMD (en concreto, un Ryzen AI Max+ 395 "Strix Halo" con gráficos Radeon 8060S).

El interés de esta publicación es fundamentalmente de infraestructura: demuestra cómo ejecutar un modelo MoE de contexto largo en hardware AMD integrado, con decodificación especulativa activada por defecto (DFlash, profundidad 3) y una API compatible con OpenAI. Los datos de rendimiento comparan Loom frente a llama.cpp ROCm sobre la misma máquina y el mismo GGUF, con mejoras notables en prefill (hasta +117 %) y paridad o ligera ventaja en decodificación.

La información disponible no detalla la arquitectura interna del modelo base (número de parámetros, composición del dataset o proceso de alineamiento), por lo que varios campos de esta ficha se marcan como "no disponible". Lo que sí está documentado con precisión son las capacidades de servicio: contexto de 262.144 tokens por petición, tool calling estilo OpenAI, modo de razonamiento siempre activo y hasta 4 peticiones concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), según la model card; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo es MoE según la sección de roofline) |
| Longitud de contexto | 262.144 tokens por petición |
| Tipos de cuantizacion | Q8_0 (GGUF); el paquete sirve el checkpoint Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programa Loom (`.loom` + `model.json`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 4 peticiones simultaneas |
| Decodificacion especulativa | DFlash, profundidad 3, activada por defecto; drafter `incoai/Flint-DFlash2-GGUF` (Q4_K_M) |
| API | Compatible con OpenAI (`/v1/chat/completions`) |
| Plataforma | AMD GPU via Loom (`amdgpu://`); probado en Ryzen AI Max+ 395 / Radeon 8060S (gfx1151) |

## Arquitectura y entrenamiento

La model card describe el modelo como una mezcla de expertos (MoE), tal y como se deduce de la nota sobre el techo de roofline para 4 streams ("this mixture-of-experts model assumes the four streams route to the same experts"). No se especifica el número de expertos, la dimensión oculta, el número de capas ni el total de parámetros. Tampoco se documentan los datos de entrenamiento: número de tokens, composición del corpus, ni si hubo RLHF, DPO u otra fase de alineamiento. Toda esa información corresponde al modelo base `unsloth/flint-v1.1-GGUF` y no se reproduce en esta publicación.

La innovación técnica destacable de este paquete no está en el modelo sino en el runtime: Loom sirve el GGUF con decodificación especulativa DFlash integrada (un modelo borrador Q4_K_M propone tokens y el modelo principal los verifica), espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de tamaño fijo (`--pool_backing=fixed`). El modo de razonamiento está siempre activo y no admite ajuste de esfuerzo. La comparación de rendimiento se realizó con llama.cpp ROCm build b12927 como referencia, usando los mismos prompts y la misma máquina.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 262.144 tokens por petición.
- Razonamiento explícito siempre activo (modo thinking permanente, sin control de esfuerzo).
- Tool calling y function calling con esquema estilo OpenAI (`tools` y `tool_calls`).
- Decodificación especulativa DFlash con profundidad 3 para acelerar la generación.
- Muestreo configurable: `temperature`, `top_p`, `top_k` y `seed`.
- Servicio concurrente de hasta 4 peticiones simultáneas.
- API HTTP compatible con OpenAI, lo que facilita la integración con clientes existentes.
- Sin entrada de imagen ni de audio (marcadas como no aplicables en la model card).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo: con 262.144 tokens por petición, el modelo puede mantener conversaciones o analizar documentos extensos (manuales, expedientes, bases de código) sin truncar el contexto, sirviendo la API en local sobre hardware AMD.
- Automatización de agentes con tool calling: la API estilo OpenAI permite conectar el modelo a herramientas externas (APIs REST, bases de datos, sistemas de tickets) en flujos multi-paso, usando `tool_calls` para orquestar acciones.
- Procesamiento de documentación técnica en local: el alto rendimiento de prefill (2.187 tok/s con 32k de contexto) lo hace adecuado para resumir o extraer información de documentos largos en una máquina de sobremesa con GPU integrada AMD.
- Prototipado y evaluación de modelos en hardware AMD: investigadores que trabajan con Strix Halo o GPUs ROCm pueden usar este paquete para comparar Loom frente a llama.cpp con el mismo GGUF y los mismos prompts.
- Servicio de inferencia de baja concurrencia: con 4 peticiones concurrentes y 141,2 tok/s agregados en decodificación, encaja en entornos de equipo pequeño, demos internas o laboratorios, no en producción de alta carga.
- Razonamiento asistido en pipelines de datos: el modo thinking permanente y el soporte de tool calling permiten usarlo como paso de análisis (clasificación, extracción estructurada, resolución de problemas) dentro de un pipeline por lotes.
- Chat de soporte técnico especializado: la ventana de contexto permite adjuntar logs, configuraciones y documentación del producto en la misma petición, manteniendo coherencia a lo largo de la conversación.

## Benchmarks y rendimiento

Los datos publicados comparan Loom frente a llama.cpp ROCm (build b12927) en un Ryzen AI Max+ 395 con Radeon 8060S, a 123 W, con el mismo GGUF y los mismos prompts. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros).

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode, prompt corto | 73,9 | +2 % | 89 % |
| Decode, contexto 2k | 58,3 | +14 % | 73 % |
| Decode, contexto 32k | 46,0 | +3 % | 75 % |
| Prefill, documento 1k | 1.932,8 | +54 % | 19 % |
| Prefill, documento 2k | 2.584,6 | +96 % | 26 % |
| Prefill, documento 8k | 2.777,1 | +115 % | 32 % |
| Prefill, documento 16k | 2.604,4 | +117 % | 35 % |
| Prefill, documento 32k | 2.187,0 | +112 % | 38 % |
| 4 streams, decode agregado | 141,2 | +6 % | 44 % |
| Decodificación especulativa, tokens aceptados | no medido | n/a | n/a |

Metodología: mediana de 2 sesiones (4 streams: mediana de 2), Loom cronometrado por el cliente y llama.cpp por su servidor, sin barrido de ajustes en ninguno de los dos motores. En las filas de un solo stream se usa DFlash en ambos motores con profundidad 3. Los 4 streams se ejecutan sin decodificación especulativa. El margen dentro de ±3 % se considera empate. Consumo medido: Loom 88 W / 2,88 GHz; llama.cpp ROCm 111 W / 2,89 GHz. El roofline se calcula con 228 GB/s y 48 TFLOP/s sostenidos a 123 W.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es Q8_0 y el paquete se probó en un Ryzen AI Max+ 395 con memoria unificada (Radeon 8060S), no en una GPU dedicada.
- GPU probada: AMD Ryzen AI Max+ 395 "Strix Halo" con Radeon 8060S (gfx1151), Ubuntu 26.04, modo de rendimiento BIOS a 123 W (los runners DevLab usan 85 W).
- GPU dedicadas: no se documentan pruebas en A100, H100 ni RTX 4090; el runtime Loom está orientado a AMD (`amdgpu://`).
- Cabe en GPU de consumo: sí, al menos en el caso probado de gráficos integrados AMD con memoria unificada; no se documenta en GPUs de consumo NVIDIA.
- Despliegue: `hrx-loom` 0.3.0 (`pipx install "hrx-loom[hf]==0.3.0"`), `loom-fetch` para descargar el paquete y `loom-serve` para servirlo; API compatible con OpenAI en el puerto 8080. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete concreto (llama.cpp se usa solo como referencia de rendimiento con el GGUF original).
- Latencia y throughput: 73,9 tok/s en decodificación de prompt corto, 46,0 tok/s con 32k de contexto, 141,2 tok/s agregados con 4 streams y prefill de hasta 2.777,1 tok/s (8k). Consumo de 88 W en carga.
- Memoria de pool: se recomienda `--pool_backing=fixed` para reservar el pool de memoria por adelantado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flint-v1.1 Q8_0 (Loom) | no disponible (MoE) | 262.144 | 73,9 tok/s decode corto; 2.777,1 tok/s prefill 8k en Strix Halo | MIT | Paquete Loom en Hugging Face |
| flint-v1.1 Q8_0 (llama.cpp ROCm) | no disponible (MoE) | 65.536 en la configuracion medida (`-c 65536`) | Base de comparacion; hasta un 117 % mas lento en prefill | MIT | GGUF en `unsloth/flint-v1.1-GGUF` |
| Flint-DFlash2 (Q4_K_M) | no disponible | no disponible | Modelo borrador para decodificacion especulativa, no comparable en calidad | no disponible | `incoai/Flint-DFlash2-GGUF` |

No se dispone de datos de benchmarks de calidad ni de especificaciones del modelo base que permitan una comparación justa con otras familias (Llama, Qwen, Mistral, etc.). La comparativa disponible es exclusivamente de rendimiento de inferencia entre motores sobre el mismo modelo.

## Limitaciones y advertencias

- La información sobre el modelo base es muy escasa: no se conocen parámetros, composición del entrenamiento ni idiomas soportados, lo que dificulta evaluar sesgos y calidad.
- No se han publicado benchmarks de calidad (razonamiento, código, matemáticas); no hay evidencia documentada de su precisión más allá de las pruebas de corrección del runtime.
- Riesgo de alucinación: inherente a los modelos generativos y no cuantificado en esta publicación.
- El modo de razonamiento está siempre activo y no se puede desactivar ni ajustar su esfuerzo, lo que incrementa los tokens generados y la latencia en tareas simples.
- Límite de 4.096 tokens de salida por petición y de 4 peticiones concurrentes: no apto para cargas de producción de alta concurrencia.
- El paquete está atado al runtime Loom (`hrx-loom` 0.3.0) y a hardware AMD; no se documenta funcionamiento en CUDA ni en otros motores con este formato.
- La licencia MIT del paquete no exime de verificar la licencia del modelo base (`unsloth/flint-v1.1-GGUF`) antes de un uso comercial.
- Las cifras de rendimiento se midieron en una única máquina (Strix Halo a 123 W) y no son extrapolables a otras GPUs o modos de energía.
- El paquete tiene 16 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/ksmithdev/unsloth-flint-v1.1-q8_0-loom
- Modelo base GGUF: https://huggingface.co/unsloth/flint-v1.1-GGUF
- Modelo borrador DFlash: https://huggingface.co/incoai/Flint-DFlash2-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Datos brutos de rendimiento: `info.json` dentro del repositorio del paquete
