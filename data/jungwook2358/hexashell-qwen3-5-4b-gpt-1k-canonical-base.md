# jungwook2358/HexaShell-Qwen3.5-4B-GPT-1K-Canonical-Base

## Resumen

HexaShell-Qwen3.5-4B-GPT-1K-Canonical-Base es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario jungwook2358 en Hugging Face. Su proposito concreto es generar codigo en el lenguaje canonico GPT de HexaShell a partir de observaciones del entorno de robotica LIBERO-PRO, es decir, traduce observaciones visuales y textuales en comandos de control para tareas de manipulacion robotica.

El modelo parte de los 4.539.265.536 parametros de Qwen3.5-4B y se ha entrenado sobre un conjunto de 1.000 demostraciones exitosas de LIBERO-PRO que dieron lugar a 9.830 ejemplos de entrenamiento. Durante el ajuste se congelaron el codificador de vision y el merger, actualizando unicamente los parametros de lenguaje. La licencia es Apache 2.0 y el repositorio ocupa 9,1 GB en formato safetensors.

Es relevante porque ilustra un patron habitual en robotica con modelos de lenguaje: especializar un VLM generalista de ~4B en un dominio estrecho (codigo de control) mediante SFT de bajo coste (308 pasos de optimizador, una epoca), manteniendo la licencia permisiva del modelo base. No obstante, se trata de un modelo de nicho con muy poca traccion (20 descargas, 0 likes) y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basado en Qwen3.5-4B; codificador de vision y merger congelados durante el SFT |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un modelo de lenguaje multimodal con codificador de vision y modulo merger que proyecta las representaciones visuales al espacio del transformer de lenguaje. En el ajuste fino solo se actualizaron los parametros de lenguaje; el codificador de vision y el merger permanecieron congelados. El pipeline declarado en el Hub es `image-text-to-text`.

El entrenamiento consistio en un SFT con perdida de entropia cruzada sobre la respuesta actual y su token de fin, con el objetivo de aprender el codigo canonico GPT de HexaShell. Los hiperparametros documentados son: una epoca, 308 pasos de optimizador, batch global de 32, optimizador AdamW, learning rate pico de 1e-5, 5% de warmup, decaimiento coseno y semilla 42. El conjunto de datos (jungwook2358/hexashell-gpt-1k-canonical-sft) contiene 1.000 demostraciones exitosas de LIBERO-PRO y 9.830 ejemplos de entrenamiento. No se documenta el numero total de tokens vistos ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de codigo de control en el lenguaje canonico GPT de HexaShell a partir de observaciones del entorno.
- Procesamiento multimodal de entrada (imagen + texto) heredado de Qwen3.5-4B, con el pipeline `image-text-to-text`.
- Aprendizaje especifico de tareas de manipulacion robotica del benchmark LIBERO-PRO.
- Modo conversacional (`conversational` en los tags del Hub).
- El autor indica que debe desactivarse el modo de razonamiento (thinking) durante la inferencia.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso ni cobertura multilingue especifica para este ajuste.

## Casos de uso

- Generacion de trayectorias de manipulacion en simulacion: el modelo recibe observaciones de LIBERO-PRO y emite codigo GPT que un simulador ejecuta para reproducir tareas de agarre y colocacion; es adecuado porque se entreno exactamente sobre demostraciones exitosas de ese benchmark.
- Prototipado de politicas de robotica en laboratorio: investigadores pueden usarlo como politica de referencia para comparar contra metodos de imitation learning clasicos antes de pasar a hardware real.
- Evaluacion de formatos de representacion de acciones: al estar especializado en un lenguaje canonico concreto, sirve para medir la facilidad de aprendizaje de distintos esquemas de codificacion de acciones por parte de un VLM de ~4B.
- Generacion de datos sinteticos de entrenamiento: las salidas del modelo pueden filtrarse en simulacion para ampliar el conjunto de demostraciones disponibles para otros modelos.
- Estudio de SFT de bajo coste en robotica: con solo 308 pasos de optimizador y vision congelada, es un caso de referencia para analizar cuanto rendimiento se obtiene especializando un VLM generalista sin reentrenar el codificador visual.
- Base para ajustes posteriores de dominio: al mantener la licencia Apache 2.0 y los pesos en safetensors, puede servir como punto de partida para SFT adicional en otros entornos de robotica o para cuantizacion y despliegue en equipos modestos.
- Analisis de seguridad en robotica: util para estudiar la necesidad de validar en simulacion el codigo generado antes de aplicarlo a hardware, tal como advierte el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9-10 GB solo para pesos (4.539.265.536 parametros a 2 bytes por parametro), mas overhead de activaciones, cache KV y procesador multimodal; en la practica se recomienda al menos 16 GB para inferencia comoda.
- En cuantizacion de 8 bits el peso baja a unos 4,5 GB y en 4 bits a unos 2,3 GB, aunque el autor no publica versiones cuantizadas y habria que generarlas con herramientas como llama.cpp o bitsandbytes.
- GPU recomendadas: A100 o H100 para entrenamiento o inferencia por lotes; RTX 4090 (24 GB) para inferencia en BF16 sin problemas; GPUs consumer de 16 GB como RTX 4080 o 4060 Ti 16 GB son suficientes en BF16 con margen ajustado.
- Cabe en GPU consumer de gama alta (RTX 3090, 4090, 4080) y, con cuantizacion, en GPUs de 8-12 GB.
- Opciones de despliegue: Transformers 5.4.0 (version indicada por el autor), vLLM y TGI para servidores; llama.cpp u Ollama solo si se convierten los pesos a GGUF, ya que el repositorio solo ofrece safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-GPT-1K-Canonical-Base | 4,54B | no disponible | VLM ajustado para codigo de robotica (LIBERO-PRO) | Apache 2.0 | Hugging Face, 20 descargas |
| Qwen/Qwen3.5-4B (base) | 4,54B | no disponible | VLM generalista | Apache 2.0 | Hugging Face |
| Otros VLM de ~4B para robotica | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa mas directa es con su propio modelo base Qwen3.5-4B: mismo tamano y licencia, pero el ajuste de HexaShell sacrifica generalidad a cambio de especializacion en el lenguaje GPT de HexaShell y en el benchmark LIBERO-PRO. No se dispone de datos de rendimiento para cuantificar la ganancia frente al base.

## Limitaciones y advertencias

- Modelo de nicho: solo genera codigo en el formato canonico GPT de HexaShell y esta entrenado exclusivamente con demostraciones de LIBERO-PRO; fuera de ese dominio su utilidad es dudosa.
- Riesgo de alucinacion en el codigo generado: el propio autor advierte de que el codigo debe validarse en simulacion antes de usarlo para controlar hardware real.
- Sesgos conocidos: no documentados, pero al derivar de Qwen3.5-4B y entrenarse sobre un unico benchmark, hereda los sesgos del modelo base y los del dataset de demostraciones.
- Idiomas soportados: no disponibles; el ajuste se centra en un lenguaje de codigo de control, no en conversacion multilingue.
- Longitud de contexto: no disponible; no se especifica si el SFT modifica la ventana del modelo base.
- Requiere desactivar el modo thinking durante la inferencia, segun indicaciones del autor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no hay garantias ni soporte del autor.
- Version de dependencias: el autor exige Transformers 5.4.0 y cargar pesos BF16 y procesador multimodal de la misma revision; mezclar revisiones puede provocar errores.
- Traccion minima (20 descargas, 0 likes) y sin benchmarks publicados: no hay evidencia independiente de su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-GPT-1K-Canonical-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/jungwook2358/hexashell-gpt-1k-canonical-sft
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Revision del modelo base citada: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
