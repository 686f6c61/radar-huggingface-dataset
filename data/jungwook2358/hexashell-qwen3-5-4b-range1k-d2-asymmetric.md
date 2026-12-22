# jungwook2358/HexaShell-Qwen3.5-4B-Range1K-D2-Asymmetric

## Resumen

HexaShell-Qwen3.5-4B-Range1K-D2-Asymmetric es un modelo multimodal de tipo imagen-texto-a-texto obtenido por ajuste fino supervisado (SFT) sobre Qwen/Qwen3.5-4B. Lo desarrolla el usuario jungwook2358 y su proposito es generar codigo a partir de observaciones en el formato HexaShell, orientado a tareas de robotica y evaluado sobre el conjunto de referencia LIBERO-PRO.

El ajuste se realizo sobre 1.000 demostraciones exitosas de LIBERO-PRO convertidas en 10.527 ejemplos de entrenamiento, congelando el codificador visual y el merger y entrenando todos los parametros de lenguaje del modelo base. El modelo tiene 4.539.265.536 parametros, se distribuye en formato safetensors con licencia Apache 2.0 y su repositorio ocupa 9,1 GB.

Su relevancia es acotada: es un modelo especializado de nicho, con 28 descargas y 0 likes en el momento de la consulta, pensado para generar codigo de control en simulacion antes de llevarlo a hardware real. No es un modelo de proposito general y no sustituye al modelo base para tareas abiertas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto-a-texto) derivado de Qwen3.5-4B; codificador visual y merger congelados |
| Parametros totales | 4.539.265.536 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal con pipeline image-text-to-text. Durante el ajuste fino se congelaron el codificador visual y el merger, y se entrenaron todos los parametros de lenguaje. La objective D2 emplea anchuras dependientes de la direccion para las candidatas de movimiento cuando estan disponibles, y anchuras estandar en caso contrario.

El entrenamiento uso un epoch, 329 pasos de optimizador, batch global de 32, optimizador AdamW, learning rate pico de 1e-5, 5% de warmup, decaimiento coseno y semilla 42. El conjunto de datos es jungwook2358/hexashell-range1k-d2-qstudy, con 1.000 demostraciones exitosas de LIBERO-PRO y 10.527 ejemplos de entrenamiento. No se documenta el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de codigo a partir de observaciones en el formato HexaShell.
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento multimodal orientado a robotica y simulacion LIBERO-PRO.
- Ajuste supervisado especifico para el dominio de control robotico.
- Soporte de conversacion (etiqueta conversational en los metadatos).
- Modo de pensamiento desactivado por indicacion de la model card (etiquetas think desactivadas).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de codigo de control robotico en simulacion: el modelo recibe observaciones HexaShell y produce codigo que se valida en LIBERO-PRO antes de ejecutarse en hardware. Es su proposito principal y el unico escenario documentado por el autor.
- Evaluacion de politicas en entornos LIBERO-PRO: sirve como linea base para comparar estrategias de generacion de codigo en tareas de manipulacion.
- Investigacion en ajuste fino multimodal: el repositorio documenta hiperparametros completos (329 pasos, batch 32, lr 1e-5, semilla 42) y permite reproducir el SFT sobre Qwen3.5-4B.
- Prototipado de pipelines imagen-a-codigo: al ser un modelo de 4,5B en BF16, cabe en una GPU de 24 GB y permite iterar rapidamente en entornos de desarrollo.
- Estudio de la objective D2: el modelo permite analizar el efecto de anchuras dependientes de la direccion frente a anchuras estandar en la generacion de candidatas de movimiento.
- Generacion de datos sinteticos de entrenamiento: puede producir trayectorias de codigo a partir de observaciones para ampliar datasets de robotica, siempre con validacion posterior en simulacion.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su integracion en proyectos comerciales e internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9-10 GB solo para pesos, mas overhead de activaciones y del codificador visual; se recomienda un minimo de 16-24 GB.
- GPU recomendadas: A100 40GB, H100 80GB, L40S o RTX 4090 (24 GB) para BF16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y en GPUs de 16 GB con cuantizacion (no se publican pesos cuantizados, habria que generarlos).
- Opciones de despliegue: Transformers 5.4.0 (requisito explicito de la model card), vLLM y TGI si soportan la arquitectura Qwen3.5; llama.cpp y Ollama requeririan conversion a GGUF no disponible en el repositorio.
- Latencia y throughput estimados: no disponible.
- Nota: cargar los pesos BF16 y el procesador multimodal de la misma revision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Range1K-D2-Asymmetric | 4,54B | No disponible | Apache 2.0 | Generacion de codigo robotico (LIBERO-PRO) |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | No disponible en la informacion | Modelo multimodal general |
| Alternativas de robotica VLA | No disponible | No disponible | No disponible | No se dispone de datos comparables |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: entrenado exclusivamente con 10.527 ejemplos de LIBERO-PRO; su rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion: al generar codigo, puede producir instrucciones sintacticamente validas pero semanticamente incorrectas; la model card exige validar el codigo en simulacion antes de usarlo en hardware.
- El codigo generado no debe enviarse directamente a robots fisicos sin validacion previa en simulacion.
- Requiere el formato de observacion HexaShell; otras entradas pueden degradar la calidad.
- Se debe desactivar el modo de pensamiento (etiquetas think) segun la model card.
- Dependencia de version: requiere Transformers 5.4.0 y cargar pesos y procesador de la misma revision.
- Idiomas soportados no documentados; no se garantiza calidad multilingue.
- Longitud de contexto no documentada; no se recomienda para conversaciones largas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales no detalladas en la informacion disponible.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Repositorio con muy baja adopcion (28 descargas, 0 likes): sin comunidad ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Range1K-D2-Asymmetric
- Dataset de entrenamiento: https://huggingface.co/datasets/jungwook2358/hexashell-range1k-d2-qstudy/tree/3ba50d9bbe790a84231801de87d660422789a9e3
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
