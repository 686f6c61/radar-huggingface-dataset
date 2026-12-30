# empero-ai/OpenFrontier-4B-Spark2.6-GRPO-GGUF

## Resumen

OpenFrontier-4B-Spark2.6-GRPO-GGUF es la version cuantizada en formato GGUF del modelo empero-ai/OpenFrontier-4B-Spark2.6-GRPO, publicado por Empero (empero.org) el 26 de diciembre de 2026. Se trata de la variante de investigacion de Spark-X2.6-4B (XHToken) tras pasar por SFT, DPO y GRPO offline sobre el dataset OpenFrontier-10K (aimar00), con ablacion de rechazos (abliterated) y sin entrenamiento de seguridad adicional. El modelo tiene 4.112.079.360 parametros y genera texto en ingles con un modo de razonamiento que abre cada respuesta con etiquetas think.

El proposito declarado del lanzamiento es medir el efecto de un dataset viral sobre un modelo ya entrenado. El resultado medido en MATH-500 (128 problemas) es notablemente peor que el del modelo fuente: 78 aciertos frente a 101 (p < 0.001), y 85 frente a 106 con los ajustes de muestreo recomendados por el autor original. Los propios autores recomiendan usar el modelo fuente para matematicas.

La relevancia practica de este repositorio es doble: sirve como referencia reproducible de cuantizacion GGUF para llama.cpp (incluida una receta Q2_K personalizada que mantiene las seis primeras capas en 4 bits) y como caso de estudio sobre como un dataset puede degradar capacidades concretas. La licencia es Empero Research License v1.0, solo para investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo con modo de razonamiento (arquitectura interna de Spark-X2.6-4B, no detallada en la informacion disponible) |
| Parametros totales | 4.112.079.360 (4,11 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens en el ejemplo de uso (sin maximo publicado) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M, Q2_K (receta personalizada con 6 primeras capas a 4 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Empero Research License v1.0 (solo investigacion no comercial; uso comercial requiere licencia aparte de Empero) |
| Formato de pesos | GGUF (llama.cpp); repo de 17,1 GB con 4 archivos |

## Arquitectura y entrenamiento

El modelo deriva de Spark-X2.6-4B (XHToken), en concreto de la variante FrostWolfAI/Spark-X2.6-4B-abliterated, a la que Empero aplico SFT, DPO y GRPO offline sobre OpenFrontier-10K. El repositorio publica unicamente los pesos GGUF del checkpoint final, no los del checkpoint SFT. La model card no detalla el numero de tokens de entrenamiento ni la composicion interna del dataset, mas alla de su identificador y de que se usaron ejemplos del dataset, junto con texto de Wikipedia, para construir las matrices de importancia de Q4_K_M y Q2_K.

La parte tecnica mas destacable es la receta de cuantizacion: un Q2_K estandar dispara la perplejidad del checkpoint GRPO de 16,7 a 66,6, por lo que los autores mantienen las seis primeras capas en 4 bits, lo que deja la perplejidad en 26,5 con un archivo solo un 6 % mayor. Las mediciones de perplejidad se hicieron en una muestra corta de Wikipedia en llama.cpp (commit `358311e5`, 26 de diciembre de 2026) y solo son comparables entre si dentro de la fila BF16 de referencia:

| Archivo | Cuantizacion | Tamano | Perplejidad | Aciertos (4 preguntas) |
|---|---|---:|---:|---:|
| BF16 | BF16 | 8,230 GB | 16,69 | 4 de 4 |
| Q8_0 | Q8_0 | 4,375 GB | 16,85 | 4 de 4 |
| Q4_K_M | Q4_K_M | 2,600 GB | 18,60 | 3 de 4 |
| Q2_K | Q2_K (receta custom) | 1,890 GB | 26,53 | 4 de 4 |

Segun los autores, Q8_0 es practicamente identico a BF16 y es la opcion recomendada si cabe en memoria; Q4_K_M introduce una perdida medible; Q2_K es claramente peor y llega a emitir una etiqueta think de cierre suelta.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat embebida en el archivo GGUF.
- Modo de razonamiento: cada respuesta abre con un bloque think que conviene reservar en el presupuesto de contexto y eliminar antes de mostrarlo al usuario final.
- Particion de problemas matematicos y de razonamiento, aunque con un rendimiento sustancialmente inferior al del modelo fuente en MATH-500.
- Ajuste de comportamiento y formato mediante SFT, DPO y GRPO offline sobre OpenFrontier-10K.
- Modelo abliterated: los rechazos de seguridad del modelo fuente fueron eliminados.
- Compatibilidad con llama.cpp y runtimes construidos sobre el (el autor solo ha probado llama.cpp).
- No se documentan capacidades de vision, audio, tool calling ni function calling.
- No se documenta soporte multilingue: solo ingles.

## Casos de uso

- Investigacion sobre cuantizacion GGUF: sirve como caso controlado para estudiar la perdida de perplejidad por nivel de cuantizacion (BF16, Q8_0, Q4_K_M, Q2_K) y evaluar recetas personalizadas como la de Q2_K con capas iniciales en 4 bits.
- Estudio del efecto de datasets de entrenamiento: el repositorio documenta la caida de MATH-500 de 101 a 78 aciertos tras entrenar sobre OpenFrontier-10K, lo que permite replicar el experimento y analizar que tipo de datos degrada capacidades ya presentes.
- Experimentos de ablacion de rechazos (abliteration): permite comparar un checkpoint abliterated frente a su variante con alineamiento de seguridad en un entorno de laboratorio aislado.
- Evaluacion de pipelines de razonamiento: al emitir los pensamientos en etiquetas think, es util para probar parsers de trazas de razonamiento, contabilizacion de tokens de pensamiento y politicas de enrutamiento con presupuesto de contexto de 16.384 tokens en llama-server.
- Validacion de plantillas de chat y despliegues llama.cpp: la plantilla esta embebida en el GGUF y se puede servir con `llama-server --jinja -c 16384 --temp 0.6 --top-p 0.95 --top-k 50` para comprobar integraciones y latencias en hardware concreto.
- Formacion y auditoria de riesgos: es un caso real de modelo sin entrenamiento de seguridad adicional, idoneo para pruebas de red teaming con supervisores humanos y sin exposicion a usuarios finales.
- Referencia comparativa de estado de investigacion: util como linea base pequena (4,11 B) en estudios de cuantizacion frente a modelos del mismo orden de parametros.

## Benchmarks y rendimiento

Unicos datos publicados en la informacion disponible, medidos sobre el checkpoint bf16 (no sobre los GGUF): MATH-500 con 128 problemas.

| Configuracion | Ajustes de muestreo | Aciertos / 128 |
|---|---|---:|
| Este modelo (GRPO) | `temperature=1.0, top_p=0.95`, sin top-k | 78 |
| Modelo fuente | por defecto | 101 |
| Modelo fuente | `temperature=1.0, top_p=0.95`, sin top-k | 106 |
| Checkpoint SFT del propio entrenamiento | por defecto | 85 |
| Checkpoint SFT del propio entrenamiento | `temperature=1.0, top_p=0.95`, sin top-k | 72 |

La comparacion justa entre este modelo (85) y el fuente (106) con sus mejores ajustes da p < 0.001. No hay datos publicados de MMLU, HumanEval, GSM8K ni otros benchmarks. La tabla de perplejidad de la seccion anterior es una prueba rapida de funcionamiento de los archivos, no un benchmark.

## Requisitos de hardware

- VRAM estimada segun tamano de archivo y margen para KV cache: BF16 8,23 GB, Q8_0 4,375 GB, Q4_K_M 2,600 GB, Q2_K 1,890 GB, mas la cache del contexto configurado (el ejemplo usa 16.384 tokens).
- GPU de datacenter recomendadas: A100, H100 u H200 para BF16 y Q8_0 con contextos largos; L40S y A10G suficientes para Q4_K_M y Q2_K.
- GPU de consumo: Q4_K_M y Q2_K deben caber en tarjetas de 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RX 7900 XT, RTX 4080, RTX 4090); Q8_0 es mas comodo en 12-16 GB; BF16 requiere 12 GB o mas dejando margen para la cache.
- El autor solo ha validado llama.cpp (commit `358311e5`); se mencionan Ollama y LM Studio como runtimes compatibles con los mismos ajustes de muestreo, pero no estan probados.
- Latencia y throughput: no publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (128) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| OpenFrontier-4B-Spark2.6-GRPO-GGUF | 4,11 B | 16.384 tokens en el ejemplo | 78 (85 con mejores ajustes) | Empero Research License v1.0, solo investigacion | GGUF en Hugging Face |
| empero-ai/OpenFrontier-4B-Spark2.6-GRPO | 4,11 B | igual que el GGUF | no publicado en esta informacion | misma licencia | Hugging Face |
| XHToken/Spark-X2.6-4B (modelo fuente) | 4,11 B | no disponible | 101 / 106 (mejores ajustes) | no indicada para el modelo fuente | Hugging Face |
| FrostWolfAI/Spark-X2.6-4B-abliterated | 4,11 B | no disponible | no publicado en esta informacion | Apache-2.0 | Hugging Face |

Comparado con su linaje directo, el modelo cuantizado pierde 20-28 aciertos en MATH-500 respecto al modelo fuente; frente a su checkpoint abliterated base no hay cifras comparables publicadas. No se detallan otros modelos de 4 B de uso general en la informacion disponible.

## Limitaciones y advertencias

- Es una publicacion de investigacion: el modelo fuente pierde los rechazos de seguridad y no se ha anadido entrenamiento de seguridad; no debe desplegarse sin evaluacion y salvaguardas propias.
- Licencia Empero Research License v1.0: uso solo para investigacion no comercial; cualquier uso comercial exige licencia separada de Empero (hello@empero.org). Los terminos Apache-2.0 del modelo original FrostWolfAI no se alteran por esta licencia.
- Degradacion documentada en matematicas: MATH-500 cae de 101 a 78 y de 106 a 85 aun con los mejores ajustes; los propios autores recomiendan el modelo fuente para matematicas.
- Perdida de calidad grave en Q2_K frente a BF16 (perplejidad 16,69 frente a 26,53) y comportamiento inestable: en la prueba del autor llego a imprimir una etiqueta think de cierre suelta.
- Riesgo de alucinacion: es un modelo de 4 B sin datos de alineamiento ni evaluaciones de factualidad publicadas.
- Solo ingles: no se documenta soporte multilingue.
- Contexto: el ejemplo usa 16.384 tokens; no se especifica el maximo del modelo. Cada respuesta consume tokens en el bloque de razonamiento, por lo que el presupuesto util es menor.
- Plantilla de chat embebida y recomendacion de retirar el bloque think antes de exponer la salida a usuarios finales; un fallo en ese filtro filtra la traza de razonamiento.
- Solo probado en llama.cpp; otros runtimes (Ollama, LM Studio) son compatibles en teoria con los mismos ajustes de muestreo, pero no esta verificado.
- El ajuste de muestreo importa: en el propio linaje, cambiar `top_p` y `top_k` movio los aciertos de MATH-500 entre 78 y 85 y entre 101 y 106, por lo que los resultados no son comparables sin fijar los parametros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-GRPO-GGUF
- Modelo base (bf16): https://huggingface.co/empero-ai/OpenFrontier-4B-Spark2.6-GRPO
- Dataset: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Modelo original Sparks-X2.6-4B: https://huggingface.co/XHToken/Spark-X2.6-4B
- Variante abliterated del autor original: https://huggingface.co/FrostWolfAI/Spark-X2.6-4B-abliterated
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Empero: https://empero.org
