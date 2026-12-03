# Antony-X/unroll-flower-painter

## Resumen

Unroll flower painter es un adaptador LoRA de rango 32 construido sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por el equipo de Unroll. Su proposito es muy concreto: dado un nombre de flor, genera un sketch de codigo p5.js que utiliza la libreria p5.brush para renderizar una acuarela suelta sobre un lienzo de 600 x 600 pixeles. No es un modelo de proposito general, sino un adaptador especializado en generacion de codigo creativo con una unica tarea bien delimitada.

El adaptador pesa aproximadamente 0,3 GB y se distribuye en formato safetensors con la libreria PEFT, lo que permite cargarlo sobre el modelo base sin duplicar los pesos completos. La licencia es Apache 2.0 y el repositorio incluye el prompt de sistema, un script de generacion (`paint.py`), un renderizador HTML con las dependencias vendorizadas (p5 2.2.0 y p5.brush 2.2.3) y una galeria de muestras.

Es relevante como ejemplo de adaptacion eficiente de un LLM de 9B a un dominio artistico muy especifico mediante LoRA, con un flujo de trabajo reproducible de extremo a extremo: prompt, generacion de codigo, render en navegador. La informacion publicada no detalla el dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32) sobre transformer decoder Qwen/Qwen3.5-9B |
| Parametros totales | no disponible (el adaptador ocupa ~0,3 GB; el modelo base es de 9B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible (el autor indica bfloat16 para inferencia) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado sobre Qwen/Qwen3.5-9B, un transformer decoder de 9.000 millones de parametros. El repositorio solo contiene los pesos del adaptador (`adapter_model.safetensors`, `adapter_config.json`), no los del modelo base, que debe descargarse por separado. La tarea aprendida es generar codigo p5.brush valido y esteticamente coherente a partir de una instruccion corta del tipo "Paint <flower> in loose watercolour."

No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales. El autor especifica la configuracion de inferencia recomendada: prompt de sistema contenido en `system_prompt.md`, mensaje de usuario con la flor, modo thinking desactivado, temperatura 0,8, top_p 0,95, top_k 20 y hasta 3.600 tokens nuevos. El renderizado se realiza en el navegador con p5 2.2.0 (LGPL-2.1) y p5.brush 2.2.3 (MIT), ambas dependencias vendorizadas en el repositorio.

## Capacidades

- Generacion de codigo p5.js con la libreria p5.brush para pintar acuarelas de flores sobre un lienzo de 600 x 600.
- Traduccion de una descripcion textual breve de una flor (nombre y color) a un sketch ejecutable.
- Produccion de composiciones "sueltas" de acuarela con variacion controlada por semilla (`seed` en `paintSketch`).
- Generacion de codigo creativo dentro de un dominio estilistico acotado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el prompt de ejemplo esta en ingles.
- No se documentan modos especiales (vision, audio, thinking) mas alla del modelo base; el autor recomienda thinking desactivado.

## Casos de uso

- Generacion de ilustraciones procedurales para web: el adaptador produce un `sketch.js` que se carga en `render.html` y se renderiza en el navegador, adecuado para fondos, cabeceras o elementos decorativos generativos.
- Prototipado artistico rapido: un disenador pide variantes de una flor con distintas semillas y obtiene multiples acuarelas sin escribir codigo p5.brush manualmente.
- Educacion en creative coding: sirve como ejemplo practico de como un LLM genera codigo para una libreria grafica concreta, util en talleres de p5.js.
- Generacion de assets para demos y presentaciones: el flujo `paint.py` + servidor HTTP local permite producir imagenes de flores de forma reproducible y por lotes.
- Pruebas de integracion de LoRA en pipelines PEFT: el repositorio es un caso minimo y reproducible para validar carga de adaptadores, prompts de sistema y renderizado.
- Experimentacion con estilos visuales: al estar el estilo acuarela codificado en el adaptador, sirve de base para estudiar como el ajuste fino desplaza la distribucion de salida hacia un dominio estetico concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20 GB en bfloat16 para cargar el modelo base de 9B junto con el adaptador, segun indica el autor.
- GPU recomendadas: A100 40 GB, H100, L40S o cualquier GPU con 24 GB o mas (RTX 3090, RTX 4090) para inferencia en bfloat16; con cuantizacion del modelo base cabria en GPUs de 12-16 GB, aunque el autor no documenta esta ruta.
- Cabe en GPU de consumo: si, en RTX 3090/4090 con 24 GB en bfloat16; en GPUs de 12-16 GB requeriria cuantizar el modelo base (no documentado).
- Despliegue: el repositorio usa `torch`, `transformers` y `peft` mediante `paint.py`; el renderizado se hace en navegador con `render.html` y las dependencias en `vendor/`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la generacion permite hasta 3.600 tokens nuevos por sketch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unroll flower painter (este) | LoRA r32 sobre 9B | no disponible | Codigo p5.brush para acuarelas de flores | Apache 2.0 | Hugging Face, 23 descargas |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Proposito general | no disponible en la informacion | Hugging Face |
| Adaptadores LoRA de generacion de codigo creativo | variable | variable | Codigo generativo | variable | no disponible |

No se dispone de datos de benchmarks ni de modelos directamente comparables en la informacion proporcionada; la comparativa se limita al modelo base y a la categoria generica de adaptadores LoRA especializados.

## Limitaciones y advertencias

- Dominio extremadamente estrecho: el adaptador esta entrenado para pintar flores en acuarela con p5.brush; fuera de esa tarea su comportamiento no esta documentado y probablemente degrade hacia el modelo base.
- No se publican datos de sesgos, dataset de entrenamiento ni evaluacion de calidad; el riesgo de alucinacion en el codigo generado (llamadas invalidas a la API de p5.brush) no esta cuantificado.
- Dependencia del prompt de sistema exacto (`system_prompt.md`) y de la configuracion de muestreo indicada; desviarse de ella puede producir sketches no renderizables.
- Requiere el modelo base Qwen/Qwen3.5-9B y aproximadamente 20 GB de VRAM en bfloat16, lo que excluye GPUs de gama media sin cuantizacion.
- Idiomas soportados no documentados; los ejemplos y el prompt estan en ingles.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base y las dependencias vendorizadas (p5 2.2.0, LGPL-2.1) tienen sus propias condiciones que deben revisarse por separado.
- Repositorio con muy poca traccion (23 descargas, 1 like) y sin mantenimiento documentado; no apto como dependencia critica en produccion sin validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Antony-X/unroll-flower-painter
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Libreria p5.brush: https://github.com/acamposuribe/p5.brush
- Equipo Unroll: https://landing.unroll-pitch.workers.dev
