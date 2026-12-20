# Jfish123/Muse-Glimmer-1.5-30B-16GB-GGUF

## Resumen

Muse Glimmer 1.5 30B es un modelo multimodal de tipo image-text-to-text desarrollado por Meta Superintelligence Labs, publicado en diciembre de 2026. Este repositorio concreto, `Jfish123/Muse-Glimmer-1.5-30B-16GB-GGUF`, no contiene pesos nuevos: es una receta probada para ejecutar el modelo en una GPU de 16 GB mediante cuantizacion GGUF de 4 bits (`UD-Q4_K_XL`) junto con el proyector de vision en `Q8_0`, ambos copiados byte a byte del repositorio de Unsloth.

El modelo cuenta con 27.854.794.240 parametros (aproximadamente 27,85 mil millones) y una ventana de contexto de 131.072 tokens segun las mediciones del autor del repositorio. La propuesta del repositorio es evitar las cuantizaciones de 2-3 bits que "caben" en 16 GB y usar en su lugar una conversion casi sin perdida derivada del checkpoint INT4 de Meta, aceptando descargar unas capas a RAM del sistema.

La relevancia practica reside en que documenta configuraciones de lanzamiento, mediciones reales de VRAM y throughput, y resultados de pruebas agenticas autonomas frente a un modelo comparable, lo que permite evaluar el modelo sin necesidad de disponer de hardware de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; no se detalla en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configuracion medida con cache KV q8_0) |
| Tipos de cuantizacion | GGUF `UD-Q4_K_XL` (pesos) y `Q8_0` (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. El pipeline declarado es `image-text-to-text`, lo que confirma que se trata de un modelo multimodal con capacidad de procesar imagenes y texto de forma conjunta. El modelo base es `meta-models/Muse-Glimmer-1.5-30B`, desarrollado por Meta Superintelligence Labs, y la cuantizacion de referencia procede de Unsloth.

Un detalle tecnico relevante es que el checkpoint original de Meta emplea cuantizacion aware durante el entrenamiento en INT4, y que la conversion `UD-Q4_K_XL` de Unsloth es una transformacion casi sin perdida de ese checkpoint. El repositorio incluye un proyector de vision separado (`mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf`) que debe cargarse junto al modelo principal para habilitar las capacidades visuales. No se han proporcionado datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de 131.072 tokens.
- Procesamiento de imagenes (image-text-to-text): el autor reporta funcionamiento correcto del proyector de vision, con un coste aproximado de 20 segundos por captura de pantalla.
- Modo de razonamiento configurable: el modelo usa etiquetas think y por defecto opera en nivel `xhigh`; admite ajustar el esfuerzo mediante `reasoning_effort` con valores `medium` y `high`.
- Uso como agente autonomo: el repositorio documenta su ejecucion como agente de codigo completamente autonomo con todas las herramientas habilitadas en un harness tipo Claude Code.
- Compatibilidad con API compatible con OpenAI en `/v1` y con API estilo Anthropic en `/v1/messages` mediante `llama-server`, lo que permite usarlo como backend de Claude Code.
- Soporte de plantilla de chat Jinja (`--jinja`).
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de codigo autonomo en local: el modelo puede ejecutarse como agente con acceso completo a herramientas sobre un harness tipo Claude Code, tal como documenta el autor en sus pruebas nocturnas. Es adecuado porque combina contexto largo (131k tokens) con razonamiento de multiples pasos y vision para inspeccionar sus propios resultados.
- Desarrollo frontend con verificacion visual: en las pruebas del repositorio genero una simulacion WebGL de agujero negro con lente gravitacional y un rediseno de sitio web, iterando tras inspeccionar capturas de pantalla en un navegador real. La vision integrada permite cerrar el bucle de retroalimentacion visual sin herramientas externas.
- Asistente de programacion integrado en IDE o CLI: mediante la API compatible con OpenAI o Anthropic que expone `llama-server`, puede conectarse a herramientas de desarrollo existentes sin adaptadores adicionales.
- Procesamiento de documentacion tecnica con imagenes: capturas de pantalla, diagramas o interfaces pueden enviarse junto con instrucciones de texto gracias al pipeline image-text-to-text.
- Despliegue en estaciones de trabajo con GPU de 16 GB: la configuracion documentada (43 de 52 capas en GPU, resto en RAM, cache KV q8_0 y flash attention) permite ejecutar un modelo de ~27,85B en 4 bits con contexto completo de 131k tokens consumiendo unos 12,8 GB de VRAM.
- Evaluacion comparativa de modelos agenticos: el repositorio incluye resultados de tareas identicas ejecutadas frente a Qwen4-35B-A3B, lo que sirve como referencia para decidir entre alternativas en flujos de trabajo autonomos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El repositorio si incluye mediciones de inferencia y resultados de pruebas agenticas:

| Metrica | Valor medido (RTX 5080 16 GB, llama.cpp b13526, CUDA 13.5, Windows 11) |
|---|---|
| Capas en GPU | 43 de 52 (resto en RAM del sistema) |
| Contexto | 131.072 tokens, cache KV q8_0, flash attention |
| VRAM utilizada | ~12,8 GB |
| Velocidad de generacion | ~15 tok/s (≈11 tok/s con 38 capas) |
| Procesamiento de prompt | ~1.500 tok/s |
| Vision | Funciona con el proyector en RAM (`--no-mmproj-offload`), ~20 s por captura |
| Peso de los pesos | 15,7 GB |
| Peso por capa en GPU | ~0,28 GB |

Resultados de pruebas agenticas (agente autonomo, mismo GPU, mismos prompts y rondas de retroalimentacion):

| Tarea | Muse Glimmer 1.5 (esta configuracion) | Qwen4-35B-A3B 256K |
|---|---|---|
| Simulacion WebGL de agujero negro (ray tracer con lente gravitacional) | Funcional tras una ronda de pruebas en navegador; arco de disco tipo "Interstellar" mas limpio. ~1 h 40 min en total | Funcional tras las mismas rondas; artefactos en escalera en el disco. ~2 h en total, incluyendo un bucle de 50k tokens |
| Rediseno conceptual del sitio web de Bambu Lab (buscador de impresoras, comparativa, carrito, FAQ, modo oscuro, movil) | 13 min + 13 min de reparacion, sin bugs conocidos | 7 min + 10 min de reparacion, un pequeno resto pendiente |

## Requisitos de hardware

- VRAM estimada: ~12,8 GB en la configuracion medida (43 de 52 capas en GPU con contexto de 131.072 tokens y cache KV q8_0). Los pesos completos ocupan 15,7 GB, por lo que un despliegue integramente en GPU de 4 bits no cabe en 16 GB.
- GPU recomendadas: el repositorio documenta una RTX 5080 de 16 GB. No se han publicado mediciones para A100, H100, RTX 4090 u otras GPU.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas, descargando parte de las capas a RAM del sistema. Cada capa movida a GPU ocupa aproximadamente 0,28 GB; con menos VRAM libre debe reducirse `GPU_LAYERS`.
- Opciones de despliegue: llama.cpp (requiere soporte de Muse Glimmer 1.5, build b13526 o posterior) mediante `llama-server`, con API compatible con OpenAI en `http://127.0.0.1:8080/v1` y API estilo Anthropic en `/v1/messages`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: ~15 tok/s de generacion con 43 capas en GPU (~11 tok/s con 38 capas) y ~1.500 tok/s de procesamiento de prompt. El proyector de vision en RAM anade unos 20 segundos por captura de pantalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento agentico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B (esta configuracion) | ~27,85B | 131.072 tokens | Funcional en ambas tareas; ~1 h 40 min y 26 min totales | Apache 2.0 | GGUF via Unsloth y este repositorio |
| Qwen4-35B-A3B (IQ2_XXS) | 35B (A3B, presumiblemente MoE) | 256k tokens | Funcional en ambas tareas; ~2 h y 17 min totales, con un resto pendiente | no disponible | no disponible |
| Alternativas adicionales | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es la anterior, ejecutada en la misma GPU, con los mismos prompts y rondas de retroalimentacion. En ambas tareas Muse Glimmer 1.5 obtuvo resultados funcionales con menos tiempo total en la simulacion WebGL y sin bugs conocidos en el rediseno web, mientras que Qwen4-35B-A3B fue mas rapido en la generacion inicial del rediseno pero dejo un defecto menor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; como modelo generativo de gran tamano, debe asumirse riesgo de alucinacion en tareas factuales.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados. La ventana de contexto de 131.072 tokens es la configuracion medida, no necesariamente el maximo del modelo.
- Restricciones de licencia: Apache 2.0 en el modelo original, pero el autor indica que debe seguirse la Usage Policy de Meta, que establece que las personas menores de 18 anos no deben usar el modelo.
- Caveat de rendimiento: el modelo usa por defecto razonamiento en nivel `xhigh` y "piensa mucho" incluso en preguntas pequenas; para velocidad debe pasarse `reasoning_effort` a `medium` (o `high` para codigo). Al usarlo como agente conviene limitar la longitud de salida por respuesta (por ejemplo, 32k tokens).
- Caveat de hardware: los pesos ocupan 15,7 GB, por lo que en una GPU de 16 GB no es posible mantener todas las capas en GPU; parte debe residir en RAM del sistema, lo que reduce el throughput.
- Caveat de vision: el proyector de vision se ejecuta en RAM (`--no-mmproj-offload`) y anade ~20 s por captura de pantalla.
- Caveat de reproducibilidad: las mediciones corresponden a una unica configuracion (RTX 5080, llama.cpp b13526, CUDA 13.5, Windows 11); no se han publicado resultados en otros entornos.
- Los pesos de este repositorio son copias byte a byte de los de Unsloth; el credito del modelo corresponde a Meta Superintelligence Labs y el de la cuantizacion a Unsloth.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/Jfish123/Muse-Glimmer-1.5-30B-16GB-GGUF
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizaciones de Unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Usage Policy de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/USAGE_POLICY.md
