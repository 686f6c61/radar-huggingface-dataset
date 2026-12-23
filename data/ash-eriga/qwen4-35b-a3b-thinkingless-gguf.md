# Ash-Eriga/Qwen4-35B-A3B-Thinkingless-GGUF

## Resumen

Qwen4-35B-A3B-Thinkingless-GGUF es la distribucion en formato GGUF del modelo Qwen4-35B-A3B-Thinkingless, una variante derivada de Qwen/Qwen4-35B-A3B obtenida mediante Weight-Space Programming (fusion de pesos sin entrenamiento adicional) y publicada por el usuario Ash-Eriga. El modelo conserva la arquitectura Mixture of Experts (MoE) del original, con 55.518.065.792 parametros totales en los metadatos del Hub y una designacion "35B-A3B" que indica aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. La variante "Thinkingless" elimina el modo de razonamiento explicito, de modo que el modelo responde directamente sin generar etiquetas think.

El paquete incluye cuantizaciones listas para llama.cpp (Q4_K_M a 5,12 BPW y IQ4_XS) junto con un proyector multimodal BF16 (`mmproj`), lo que confirma que el modelo acepta entradas de imagen y texto (pipeline `image-text-to-text`). Esta publicacion es relevante porque permite ejecutar localmente un MoE multimodal de gran tamano en hardware de consumo o estaciones de trabajo con GPUs de 24-48 GB, sin necesidad de infraestructura de servidor, y con una licencia Apache 2.0 permisiva.

El modelo esta pensado para desarrolladores que quieren inferencia local de un modelo MoE de ~35B con vision integrada y sin sobrecarga de tokens de razonamiento, usando el ecosistema llama.cpp (llama-server, llama.cpp CLI, bindings compatibles). No dispone de descargas ni likes en el momento de la consulta, por lo que es una publicacion reciente y poco validada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 55.518.065.792 (segun metadatos del Hub) |
| Parametros activos | Aproximadamente 3B (inferido de la nomenclatura "A3B"; no confirmado en la informacion) |
| Longitud de contexto | No disponible (la model card menciona GPQA-Diamond a 64k en el modelo base, sin especificar contexto maximo) |
| Tipos de cuantizacion | Q4_K_M (5,12 BPW), IQ4_XS (~4 bits); proyector multimodal en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 36,4 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts heredada de Qwen4-35B-A3B, con aproximadamente 55.500 millones de parametros totales y unos 3.000 millones activos por token segun la designacion A3B. La variante Thinkingless se obtuvo mediante Weight-Space Programming, una tecnica de fusion de pesos que modifica el comportamiento del modelo sin entrenamiento adicional (zero-training), eliminando el modo de razonamiento explicito del modelo original. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; esos datos corresponderian al modelo Qwen4-35B-A3B original, no publicados en esta ficha.

La publicacion GGUF se genero directamente desde BF16 con llama.cpp, e incluye un proyector multimodal (`mmproj-Qwen4-35B-A3B-Thinkingless-BF16.gguf`, 0,9 GiB) que habilita la entrada de imagenes. El comando de referencia en la model card usa `--reasoning-format deepseek`, lo que indica que el servidor llama.cpp puede gestionar el formato de razonamiento aunque el modelo no emita cadenas de pensamiento por defecto. Los parametros de muestreo recomendados son temperatura 1.0, top-p 0.95 y top-k 20.

## Capacidades

- Generacion de texto y razonamiento directo sin cadenas de pensamiento explicitas (modo thinkingless).
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`), con proyector vision BF16 incluido.
- Razonamiento y resolucion de problemas: la model card referencia resultados de GPQA-Diamond a 64k y LiveCodeBench v6 en el modelo base.
- Generacion de codigo, evaluada mediante LiveCodeBench v6 segun la model card.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente; el formato `--reasoning-format deepseek` sugiere compatibilidad con flujos de razonamiento en llama-server.
- Capacidades multilingues: no disponibles (idiomas no listados).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue en llama.cpp.

## Casos de uso

- Asistente local de codigo en estacion de trabajo: con cuantizacion Q4_K_M (33,9 GiB) y un MoE de ~3B activos, el modelo puede ejecutarse en una GPU de 48 GB o en configuracion CPU+GPU, ofreciendo generacion de codigo y evaluacion de LiveCodeBench v6 sin depender de la nube.
- Analisis de imagenes y documentos tecnicos: el proyector multimodal BF16 permite pasar capturas de pantalla, diagramas o figuras a traves de llama-server con `--mmproj`, util para extraer informacion de documentacion tecnica o interfaces de usuario.
- Razonamiento cientifico de dominio: los datos de GPQA-Diamond a 64k del modelo base lo hacen adecuado para preguntas de nivel doctoral en fisica, quimica y biologia, con la ventaja de no consumir tokens en cadenas de pensamiento.
- Despliegue en entornos con requisitos de privacidad: al ser un GGUF ejecutable en local con licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir de la organizacion (sanidad, legal, defensa).
- Integracion en pipelines de CI/CD para revision de codigo: el modelo puede recibir fragmentos de codigo y contexto de repositorio, y su modo thinkingless reduce la latencia y el coste de tokens frente a variantes con razonamiento explicito.
- Prototipado rapido de aplicaciones multimodales: gracias a `endpoints_compatible` y a llama-server, se puede exponer una API compatible con OpenAI para pruebas de concepto de asistentes que combinan texto e imagen.
- Evaluacion comparativa de tecnicas de fusion de pesos: investigadores interesados en Weight-Space Programming pueden usar esta variante como referencia frente al Qwen4-35B-A3B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta variante GGUF. La model card remite al modelo base (`Ash-Eriga/Qwen4-35B-A3B-Thinkingless`) para los resultados completos de GPQA-Diamond (64k) y LiveCodeBench v6, pero no incluye las cifras en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ocupa 33,9 GiB en disco; en ejecucion se requiere aproximadamente esa cantidad mas overhead de contexto KV (variable segun longitud de contexto). IQ4_XS ocupa ~32 GiB, ligeramente menos.
- El proyector multimodal BF16 anade 0,9 GiB.
- GPU recomendadas: A100 80GB, H100 80GB, RTX A6000 48GB, RTX 6000 Ada 48GB o dos RTX 4090 24GB en configuracion multi-GPU.
- En GPU de consumo: no cabe en una unica RTX 4090 24GB con Q4_K_M; es posible con IQ4_XS en configuracion multi-GPU (2x24GB) o mediante offload parcial a CPU (llama.cpp soporta split GPU/CPU).
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), bindings compatibles con llama.cpp; vLLM, TGI y Ollama no estan confirmados en la informacion disponible para este GGUF.
- Latencia y throughput: no disponibles. Con ~3B parametros activos por token, se espera un throughput superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Thinkingless-GGUF (este) | ~55,5B totales / ~3B activos | No disponible | Apache 2.0 | GGUF | Variante thinkingless, multimodal |
| Qwen4-35B-A3B-Thinkingless (BF16) | ~55,5B totales / ~3B activos | No disponible | Apache 2.0 | safetensors (BF16) | Modelo base del GGUF; requiere mas VRAM |
| Qwen4-35B-A3B (original) | ~55,5B totales / ~3B activos | No disponible | No disponible | No disponible | Modelo original de Qwen con modo razonamiento |
| Alternativas MoE de ~30-40B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de Qwen4-35B-A3B, hereda los sesgos del modelo original, no documentados aqui.
- Riesgo de alucinacion: presente como en cualquier LLM; la ausencia de cadena de pensamiento explicita puede reducir la capacidad de autocorreccion en tareas complejas.
- Limitaciones de contexto o idioma: la longitud maxima de contexto no esta especificada; los idiomas soportados no estan listados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales documentadas.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad; la cuantizacion IQ4_XS figuraba como "uploading" en la model card, por lo que puede no estar completa.
- La tecnica de Weight-Space Programming (fusion sin entrenamiento) puede introducir degradaciones no documentadas frente al modelo original; no hay benchmarks publicados de esta variante que lo confirmen.
- El uso de `--reasoning-format deepseek` en llama-server esta recomendado en la model card, pero el modelo es thinkingless; conviene verificar el comportamiento real del servidor con esta combinacion.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/Ash-Eriga/Qwen4-35B-A3B-Thinkingless-GGUF
- Modelo base BF16: https://huggingface.co/Ash-Eriga/Qwen4-35B-A3B-Thinkingless
- Modelo original referenciado: Qwen/Qwen4-35B-A3B (no se proporciona URL directa en la informacion disponible)
- llama.cpp: no se proporciona URL en la informacion disponible
