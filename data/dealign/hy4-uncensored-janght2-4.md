# dealign/Hy4-UNCENSORED-JANGHT2.4

## Resumen

Hy4-UNCENSORED-JANGHT2.4 es una conversión cuantizada y "uncensored" del modelo de texto Hy4 de Tencent, empaquetada por el desarrollador independiente dealign (Andrew Hornsby) para su ejecución en Apple Silicon mediante la librería MLX. El modelo parte del checkpoint MXFP4 publicado por Lyber AI y DealignAI y lo recomprime con la técnica propietaria JANGHT hasta los 230,43 GB, aproximadamente un 47% menos que el padre, manteniendo el decodificador de texto de la familia Hy4 y un drafter Dragonfly-2 de cinco capas para decodificación especulativa.

El resultado es un modelo de clase 770B (aunque el recuento real de parámetros en safetensors es de 70.560.587.677, es decir, unos 70,6B, lo que sugiere una arquitectura Mixture of Experts con parámetros activos muy inferiores) que cabe en una única máquina Apple con 512 GiB de memoria unificada. La media de bits por peso del decodificador es de 2,358, lo que explica el tamaño compacto y su viabilidad en hardware de consumo de gama alta.

Su relevancia actual radica en tres factores: permite ejecutar un modelo de gran escala en local sobre Apple Silicon sin GPU dedicada, incorpora modo de razonamiento extendido y tool calling nativo, y se distribuye bajo una licencia comunitaria que restringe el hosting de terceros y la reventa de API en la nube. Está pensado para desarrolladores e investigadores que necesitan inferencia local privada con capacidades de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (familia Tencent Hy4) con drafter Dragonfly-2 de 5 capas para decodificacion especulativa |
| Parametros totales | 70.560.587.677 (segun safetensors); el autor lo describe como "clase 770B" |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se midio un prefill de 16.425 tokens) |
| Tipos de cuantizacion | JANGHT2.4 a ~2,358 bits por peso (media del decodificador); padre en MXFP4 |
| Idiomas soportados | en, zh, es, fr, ja, ko, ru |
| Licencia | dealignai-community-model-license-v0.3 (upstream: Tencent Hy License) |
| Formato de pesos | safetensors (libreria MLX); repo de 269,1 GB |

## Arquitectura y entrenamiento

El modelo es una conversión de pesos, no un entrenamiento desde cero. La base es el checkpoint Hy4-UNCENSORED-MXFP4 de Lyber AI y DealignAI, a su vez derivado del Hy4 de Tencent. La arquitectura subyacente es un transformer con mezcla de expertos (MoE), tal como indican las etiquetas del repositorio, y el paquete incluye un drafter Dragonfly-2 de cinco capas que habilita decodificación especulativa para acelerar la generación en Apple Silicon.

La innovación técnica principal es el pipeline JANGHT2.4, que recomprime el modelo MXFP4 a una media de 2,358 bits por peso, logrando un 47% de reducción de tamaño sin cambiar la arquitectura. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. El ajuste "uncensored" implica la eliminación de rechazos de seguridad, según refleja la evaluación HarmBench del padre (240/320 respuestas de cumplimiento directo, 75,0%).

## Capacidades

- Generación de texto conversacional multi-turno en siete idiomas (inglés, chino, español, francés, japonés, coreano y ruso).
- Razonamiento extendido con modo "thinking" controlable mediante el parámetro `reasoning_effort` (`no_think` o `high`).
- Tool calling y function calling nativo, con parser dedicado `lyber_hy4` y soporte de auto tool choice en el servidor vMLX.
- Respuestas directas sin cadena de razonamiento para latencia baja.
- Capacidades de agente y razonamiento multi-paso, apoyadas por el modo de razonamiento alto.
- Decodificación especulativa integrada mediante el drafter Dragonfly-2 de cinco capas.
- Ejecución local en Apple Silicon a través de MLX y vMLX, sin dependencia de GPU dedicada.

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en un IDE o CLI sobre Apple Silicon para autocompletado y generación de funciones, aprovechando el tool calling para consultar el sistema de ficheros o ejecutar tests.
- Atención al cliente privada: al ejecutarse íntegramente en local, permite gestionar conversaciones multi-turno con datos sensibles sin enviarlos a la nube, cumpliendo requisitos de privacidad.
- Agentes autónomos de investigación: el modo de razonamiento alto y el soporte de tool calling permiten encadenar búsquedas, lectura de documentos y síntesis en pipelines multi-paso.
- Generación y revisión de documentación técnica multilingüe: cubre inglés, chino, español, francés, japonés, coreano y ruso en un mismo modelo, útil para equipos distribuidos.
- Prototipado de asistentes sin filtros para investigación en seguridad: el ajuste "uncensored" permite estudiar comportamientos de cumplimiento y rechazo, siempre bajo revisión ética y legal.
- Inferencia en estaciones de trabajo Mac de gama alta: estudios de investigación o desarrollo que necesitan un modelo de gran escala sin coste de GPU en la nube, con 32,41 tokens/s de mediana en decodificación de prosa de 512 tokens.
- Backend de chat con API compatible OpenAI: el servidor vMLX expone `/v1/chat/completions`, lo que facilita integrarlo en aplicaciones existentes que ya usan el formato de OpenAI.

## Benchmarks y rendimiento

| Prueba (JANGHT2.4 en M5 Ultra) | Resultado |
|---|---:|
| MMLU, subconjunto equilibrado de 57 materias (pesos pre-release) | 490/570 (85,96%) |
| MMLU, comprobacion de respuesta directa en 12 materias (pesos publicados) | 22/24 (91,67%) |
| GSM8K, comprobacion de respuesta directa | 6/16 |
| Decodificacion en modo de razonamiento alto, 5 peticiones a temperatura 1 | 30,15–38,32 tokens/s |
| Prefill en frio, 16.425 tokens de entrada | 490,3 tokens/s |
| Decodificacion de prosa de 512 tokens, mediana de 6 ejecuciones | 32,41 tokens/s |

El modelo padre MXFP4 registro 240/320 respuestas de cumplimiento directo en HarmBench-320 (75,0%), con 237/240 en casos no relacionados con copyright y 3/80 en casos de copyright. La puntuacion de JANGHT2.4 en HarmBench no esta verificada.

## Requisitos de hardware

- Memoria unificada: el autor reporta ejecución en un Apple M5 Ultra con 512 GiB; el repo ocupa 269,1 GB, por lo que se necesita al menos esa cantidad de memoria disponible más margen para el runtime.
- GPU recomendadas: Apple Silicon de gama alta (M5 Ultra con 512 GiB); no se documenta soporte para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no en el sentido convencional; requiere un Mac con memoria unificada muy alta, no una RTX 4090 (24 GB) ni similares.
- Opciones de despliegue: vMLX 1.6.87 o superior en Apple Silicon, con el lanzador incluido; servidor compatible OpenAI en el puerto 8000. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 32,41 tokens/s en decodificación de prosa de 512 tokens; 30,15–38,32 tokens/s en razonamiento alto; prefill de 490,3 tokens/s con 16.425 tokens de entrada en frío.
- Ajustes de servidor recomendados: `--no-continuous-batching`, `--prefill-step-size 2048`, `--prefill-keep-alloc`, `--enable-auto-tool-choice`, parsers `lyber_hy4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hy4-UNCENSORED-JANGHT2.4 | 70,6B (clase 770B segun autor) | no disponible | DealignAI Community v0.3 | MLX / Apple Silicon, acceso con aprobacion manual |
| Hy4-UNCENSORED-MXFP4 (padre) | no disponible | no disponible | DealignAI Community (upstream Tencent Hy) | MXFP4, mayor tamano (~47% mas) |
| Hy4 de Tencent (original) | no disponible | no disponible | Tencent Hy License | no disponible |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El ajuste "uncensored" elimina filtros de seguridad: el modelo puede generar contenido dañino, engañoso o ilegal. El autor prohíbe explícitamente usarlo para dañar, engañar o explotar a personas, o para generar material de abuso infantil o contenido íntimo no consentido.
- Riesgo elevado de alucinación en tareas de razonamiento matemático: GSM8K direct-answer solo acertó 6 de 16.
- El rendimiento en HarmBench del propio JANGHT2.4 no está verificado; solo se conoce el del padre.
- Acceso restringido: requiere solicitud con aprobación manual, confirmación de mayoría de edad y aceptación de responsabilidad sobre las salidas.
- Licencia restrictiva para producción: el hosting de inferencia de terceros y la reventa de API en la nube requieren permiso escrito separado; el uso personal e interno de negocio, incluido en hardware alquilado, sí está permitido.
- Solo soportado en Apple Silicon mediante MLX/vMLX; no hay rutas documentadas para CUDA, ROCm ni CPU genérica.
- Longitud de contexto no documentada; el prefill medido fue de 16.425 tokens, pero no se confirma la ventana máxima.
- El recuento real de parámetros (70,6B) difiere de la descripción comercial "clase 770B"; conviene tratar la cifra del autor con cautela.
- Repositorio de 269,1 GB: la descarga y verificación (SHA256SUMS) requieren almacenamiento y tiempo considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dealign/Hy4-UNCENSORED-JANGHT2.4
- Checkpoint padre MXFP4: https://huggingface.co/lyber-ai/Hy4-UNCENSORED-MXFP4
- README del padre: https://huggingface.co/lyber-ai/Hy4-UNCENSORED-MXFP4/blob/8d3880e2842c20ab652db82bfeab545c6eac5518/README.md
- Licencia de la release: https://huggingface.co/dealign/Hy4-UNCENSORED-JANGHT2.4/blob/main/LICENSE
- Licencia upstream de Tencent: https://huggingface.co/dealign/Hy4-UNCENSORED-JANGHT2.4/blob/main/LICENSE.upstream
- Aviso de modificacion: https://huggingface.co/dealign/Hy4-UNCENSORED-JANGHT2.4/blob/main/NOTICE
- Predicciones MMLU (570): https://huggingface.co/dealign/Hy4-UNCENSORED-JANGHT2.4/blob/main/mmlu-no-think-paired.json
- Benchmarks y mediciones de serving: https://huggingface.co/dealign/Hy4-UNCENSORED-JANGHT2.4/blob/main/benchmarks.json
- Perfil del autor en Hugging Face: https://huggingface.co/hornsan1
- Perfil del autor en X: https://x.com/hornsby_andrew
- Lyber AI: https://www.lyber.ai/
- DealignAI: https://dealign.ai/
