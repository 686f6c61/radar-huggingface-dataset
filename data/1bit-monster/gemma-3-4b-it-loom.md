# 1bit-MONSTER/gemma-3-4b-it-loom

## Resumen

gemma-3-4b-it-loom es un paquete de despliegue para el checkpoint oficial Gemma 3 4B Instruct de Google, empaquetado en formato Loom (programas `.loom` y una tarjeta `model.json`) por el usuario 1bit-MONSTER. No se trata de un modelo nuevo ni de un fine-tune: el autor indica explícitamente que parte del GGUF sin modificar `ggml-org/gemma-3-4b-it-GGUF`, en concreto la cuantización Q4_K_M, y lo envuelve para servirlo con el runtime Loom sobre GPUs AMD.

El interés del paquete es de infraestructura, no de modelado. Loom es un stack de inferencia orientado a hardware AMD (en este caso un Ryzen AI Max+ 395 "Strix Halo" con gráficos Radeon 8060S) que genera kernels específicos para el dispositivo y expone una API compatible con OpenAI. El autor publica comparativas de rendimiento frente a llama.cpp ROCm sobre el mismo GGUF, la misma máquina y los mismos prompts, lo que lo convierte en una referencia útil para quien evalúe alternativas de serving en AMD.

El modelo subyacente es un transformer de 4 mil millones de parámetros con ventana de contexto de 128K tokens, capacidades multimodales (imagen de entrada) y licencia MIT en este empaquetado. Conviene señalar que la relevancia actual del paquete es limitada: cuenta con 36 descargas, el repositorio pesa 0,0 GB y varias de las puertas de corrección del autor no se han vuelto a ejecutar sobre esta build.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), empaquetado para el runtime Loom |
| Parametros totales | 4 mil millones (modelo base Gemma 3 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens por peticion (segun la model card del paquete) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el paquete no publica otras variantes |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | MIT (empaquetado); el modelo base Gemma 3 se rige por los terminos de Google |
| Formato de pesos | GGUF (Q4_K_M) envuelto en paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

El paquete no entrena nada: reutiliza el checkpoint `gemma-3-4b-it-Q4_K_M.gguf` de `ggml-org/gemma-3-4b-it-GGUF` sin modificaciones. Por tanto, la arquitectura efectiva es la de Gemma 3 4B Instruct (transformer decoder-only con atención y capas propias de la familia Gemma 3), y los datos de entrenamiento, composición del dataset y fases de alineamiento (RLHF/DPO) son los del modelo original de Google, no los de este repositorio. La model card no aporta detalles sobre tokens de entrenamiento ni sobre el corpus.

La innovación técnica relevante está en la capa de serving. Loom genera kernels específicos para el dispositivo (en este caso gfx1151, Strix Halo) y los ejecuta con un pool de memoria de respaldo fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). El autor reporta que esa espera activa es la configuración usada en sus mediciones de rendimiento. No hay decodificación especulativa: la model card indica que no existe cabecera MTP en el GGUF ni drafter para este modelo exacto, y que ambas comparativas se hicieron con drafting desactivado.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Gemma 3 4B Instruct.
- Ventana de contexto de 131.072 tokens por petición, según la tabla de features del paquete.
- Concurrencia de hasta 4 peticiones simultáneas.
- Límite de salida de 4.096 tokens (preset `max_tokens`).
- API compatible con OpenAI en `/v1/chat/completions`.
- Tool calling: no aplicable según la model card.
- Razonamiento o modo thinking: no aplicable según la model card.
- Decodificación especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo original sí la admite.
- Entrada y salida de audio: no determinado.
- Muestreo: solo decodificación greedy.

## Casos de uso

- Serving local en hardware AMD Strix Halo: el paquete está pensado para ejecutarse en un Ryzen AI Max+ 395 con Radeon 8060S mediante `loom-serve`, lo que permite levantar un endpoint compatible con OpenAI sin depender de CUDA.
- Comparativa de motores de inferencia en AMD: sirve como referencia reproducible para medir Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas peticiones, tal como hace el autor en su tabla de rendimiento.
- Chat conversacional de contexto largo: con 131.072 tokens por petición, encaja en tareas de resumen o pregunta-respuesta sobre documentos extensos, siempre que se acepte la decodificación greedy.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede apuntar un cliente existente a `http://127.0.0.1:8080` y validar flujos sin cambiar código.
- Evaluación de cuantización Q4_K_M en producción: útil para medir la pérdida de calidad frente al checkpoint en precisión completa en un entorno controlado.
- Despliegue por lotes con concurrencia moderada: los 4 streams concurrentes y los 271,3 tok/s agregados reportados permiten atender varias sesiones simultáneas en una sola máquina.
- Laboratorio de kernels y serving: el paquete incluye pruebas de corrección (`kernel_tests`, `golden`, `compare`, `consistency`) que pueden servir de base para validar builds propias del runtime.

## Benchmarks y rendimiento

La model card incluye una comparativa de rendimiento del runtime (no del modelo) frente a llama.cpp ROCm sobre el mismo GGUF y la misma máquina:

| Metrica | llama.cpp | Loom | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 71,7 | 74,7 | +4 % | 91,8 | 81 % |
| Decode tok/s, contexto 2k | 52,8 | 70,0 | +33 % | 86,2 | 81 % |
| Decode tok/s, contexto 32k | 47,2 | 60,0 | +27 % | 69,9 | 86 % |
| Prefill tok/s, documento 1k | 1910,1 | 2124,1 | +11 % | 6680,3 | 32 % |
| Prefill tok/s, documento 2k | 1786,0 | 2096,5 | +17 % | 6541,4 | 32 % |
| Prefill tok/s, documento 8k | 1784,1 | 1723,7 | -3 % | 6418,2 | 27 % |
| Prefill tok/s, documento 16k | 1693,7 | 1418,9 | -16 % | 6267,7 | 23 % |
| Prefill tok/s, documento 32k | 1632,4 | 1001,2 | -39 % | 5986,9 | 17 % |
| 4 streams, decode agregado tok/s | 196,0 | 271,3 | +38 % | 349,2 | 78 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden throughput del motor de inferencia, no capacidad del modelo, y corresponden a una única sesión (mediana de 1 ejecución).

## Requisitos de hardware

- Hardware de referencia: AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151), 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W según el roofline del autor.
- VRAM estimada: no disponible de forma explícita; el GGUF Q4_K_M de un modelo de 4B suele ocupar del orden de 2,5-3 GB, pero el paquete no publica la cifra.
- GPU recomendadas: el paquete está orientado a AMD con soporte ROCm/Loom; no se documentan GPU NVIDIA ni consumer equivalentes.
- Cabe en GPU consumer: no confirmado para este paquete; el autor solo valida sobre Strix Halo.
- Opciones de despliegue: `loom-serve` mediante `hrx-loom[hf]==0.3.0` (instalación con pipx) y `loom-fetch`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Throughput estimado: 74,7 tok/s en decode con prompt corto, 60,0 tok/s a 32k de contexto y 271,3 tok/s agregados con 4 streams, según las mediciones del autor.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-4b-it-loom | 4B | 131.072 | 74,7 tok/s decode (Strix Halo, Loom) | MIT (empaquetado) | Hugging Face, 36 descargas |
| ggml-org/gemma-3-4b-it-GGUF | 4B | 128K (modelo base) | 71,7 tok/s decode (misma máquina, llama.cpp ROCm) | terminos de Gemma | Hugging Face, ampliamente usado |
| Gemma 3 4B Instruct original (Google) | 4B | 128K | no disponible en esta informacion | terminos de Gemma | Hugging Face y Vertex AI |

La comparación relevante es de motor, no de modelo: Loom y llama.cpp ejecutan exactamente el mismo GGUF. Loom gana en decode (+4 % a +33 %) y en concurrencia (+38 %), pero pierde en prefill a partir de 8k de contexto (-3 % a -39 %). No se dispone de datos para comparar con otras familias de modelos del mismo tamaño.

## Limitaciones y advertencias

- El paquete no modifica el modelo: cualquier limitación de Gemma 3 4B Instruct (sesgos, alucinación, cobertura idiomática) se hereda sin cambios.
- Decodificación únicamente greedy: no hay muestreo, lo que reduce la diversidad de respuestas y limita casos que requieran temperatura o top-p.
- Sin tool calling ni modo de razonamiento: descarta su uso en pipelines de agentes que dependan de function calling.
- Entrada de imagen no soportada por Loom aunque el modelo base la admita.
- Prefill degradado a contextos largos: -39 % frente a llama.cpp a 32k, lo que penaliza cargas con documentos extensos.
- Estado de corrección incompleto: la puerta `compare` falló en una build anterior (sha256 `0c1635c`) y no se ha vuelto a ejecutar sobre este paquete; `kernel_tests` no tiene evidencia y `golden`/`consistency` están sin re-ejecutar.
- Licencia: el empaquetado se declara MIT, pero el modelo base Gemma 3 se rige por los términos de uso de Google; conviene verificar la compatibilidad para uso comercial antes de desplegar.
- Madurez baja: 36 descargas, 0 likes, repositorio de 0,0 GB y creado en diciembre de 2026; no hay comunidad ni soporte documentado más allá de la model card.
- Dependencia de un runtime poco extendido (`hrx-loom` 0.3.0) y de hardware AMD específico, lo que dificulta la portabilidad.
- Las mediciones provienen de una única sesión (mediana de 1), sin barrido de ajustes en ninguno de los dos motores, y los argumentos del servidor llama.cpp ROCm no se registraron.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/gemma-3-4b-it-loom
- Modelo base GGUF: https://huggingface.co/ggml-org/gemma-3-4b-it-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
