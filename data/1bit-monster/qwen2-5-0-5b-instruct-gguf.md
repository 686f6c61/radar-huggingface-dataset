# 1bit-MONSTER/Qwen2.5-0.5B-Instruct-GGUF

## Resumen

Qwen2.5-0.5B-Instruct-GGUF es un re-host del archivo cuantizado Q4_K_M publicado originalmente por el equipo Qwen para su modelo instruct de 0,5 mil millones de parametros, distribuido por el usuario 1bit-MONSTER. El modelo base, Qwen2.5-0.5B-Instruct, es un transformer denso de la familia Qwen2.5, disenado para generacion de texto conversacional, instrucciones y tareas ligeras de razonamiento en entornos con recursos muy limitados. El repositorio no modifica los bytes originales: se limita a redistribuir el GGUF de Qwen junto con mediciones de rendimiento en hardware Strix Halo.

La relevancia de esta ficha radica en su caracter de artefacto de cuantizacion de bajo coste: con unos 630 millones de parametros en pesos completos y un archivo de aproximadamente 0,5 GB, el modelo cabe en cualquier GPU de consumo, en CPU o en dispositivos embebidos. Es una opcion practica para prototipado rapido, clasificacion de texto, generacion asistida y despliegues en el borde, siempre que se asuma la perdida de calidad inherente a la cuantizacion Q4_K_M.

El propio autor advierte de que la cuantizacion Q4_K_M queda por debajo de su umbral de calidad habitual (95 % de coincidencia top-1), lo que conviene tener en cuenta antes de usarla en produccion. La licencia Apache 2.0 heredada del modelo base permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2.5) |
| Parametros totales | 630.167.424 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-0.5B-Instruct es un transformer denso de la familia Qwen2.5, desarrollada por Alibaba Cloud. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos corresponden a la model card original de Qwen y no estan incluidos en este repositorio. El archivo redistribuido es una cuantizacion Q4_K_M generada por Qwen, no por el autor del re-host, que declara explicitamente no haber cuantizado ni convertido los pesos.

La innovacion tecnica destacable de este repositorio no esta en el modelo sino en la medicion: el autor publica pruebas de divergencia KL frente al FP16 de referencia (92,3 % de coincidencia top-1, KLD media 0,0293 sobre 8 ventanas de 512 tokens de wikitext-2 en CPU) y benchmarks de inferencia en un AMD Ryzen AI Max+ 395 con GPU Radeon 8060S, usando el motor llama.cpp de su propio stack (1bit engine). Los resultados reportados son pp512 de 11.679 ± 52 tok/s y tg128 de 294 ± 1,7 tok/s con `--device HRX0 -ngl 99`.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones en un modelo instruct.
- Razonamiento basico y tareas de comprension de lenguaje natural de baja complejidad.
- Generacion de codigo sencillo y asistencia a la programacion, limitada por el tamano del modelo.
- Aritmetica y matematicas basicas.
- Soporte de conversaciones multi-turno mediante plantilla de chat instruct.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado rapido de chatbots: el modelo puede servir como base para validar flujos conversacionales y plantillas de prompt antes de migrar a modelos mayores, gracias a su bajo coste de inferencia y a su formato GGUF listo para llama.cpp.
- Clasificacion y etiquetado de texto: con 0,5 GB de pesos cabe en cualquier entorno y permite ejecutar tareas de clasificacion por lotes en CPU o GPU de gama baja sin coste de API.
- Generacion asistida en el borde: despliegue en dispositivos con poca memoria (Raspberry Pi, mini-PC, portatiles sin GPU dedicada) para resumenes, reescritura o respuestas cortas.
- Filtrado y enrutado previo en pipelines: uso como primer nivel para decidir si una consulta requiere un modelo mayor, reduciendo el coste total de inferencia.
- Educacion y experimentacion: modelo adecuado para aprender a desplegar GGUF con llama.cpp, Ollama o motores compatibles sin requerir hardware caro.
- Pruebas de cuantizacion y benchmarking: el repositorio incluye mediciones de KLD y throughput que lo convierten en un caso de estudio util para evaluar el impacto de Q4_K_M frente a FP16.
- Generacion de texto en entornos offline: al ser un archivo unico y pequeno, se puede distribuir con aplicaciones de escritorio o moviles que no dependen de red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de fidelidad de cuantizacion y de inferencia:

| Metrica | Valor | Contexto |
|---|---|---|
| Coincidencia top-1 vs FP16 | 92,3 % | 8 x 512 tokens wikitext-2, CPU |
| KLD media vs FP16 | 0,0293 | `llama-perplexity --kl-divergence` |
| pp512 (prompt processing) | 11.679 ± 52 tok/s | Strix Halo HRX, llama.cpp |
| tg128 (generacion) | 294 ± 1,7 tok/s | Strix Halo HRX, llama.cpp |
| pp512 (backend Vulkan, retirado) | 14.483 tok/s | Medicion previa 2026-09 |
| tg128 (backend Vulkan, retirado) | 348 tok/s | Medicion previa 2026-09 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para el archivo Q4_K_M, mas overhead de contexto (del orden de decenas de MB adicionales segun la longitud de contexto configurada).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor reporta mediciones en AMD Ryzen AI Max+ 395 con Radeon 8060S.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090, iGPU integradas).
- Opciones de despliegue: llama.cpp (ruta principal documentada por el autor), 1bit engine con `1bit serve -m qwen2.5-0.5b-instruct-q4_k_m.gguf --device hrx`, y en general cualquier runtime compatible con GGUF (Ollama, llama-cpp-python, LM Studio). Compatible con endpoints de inferencia segun los tags del Hub.
- Latencia y throughput estimados: 11.679 tok/s en prefill y 294 tok/s en generacion sobre Strix Halo segun el autor; el rendimiento variara segun hardware y backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct-GGUF (este repo) | 630 M | no disponible | Apache 2.0 | GGUF Q4_K_M | Re-host con mediciones; calidad Q4_K_M por debajo del umbral del autor |
| Qwen/Qwen2.5-0.5B-Instruct (original) | 630 M | no disponible | Apache 2.0 | safetensors | Version de referencia sin cuantizar |
| Qwen/Qwen2.5-0.5B-Instruct-GGUF (Qwen) | 630 M | no disponible | Apache 2.0 | GGUF (varias cuantizaciones) | Fuente original del archivo redistribuido |
| Llama 3.2 1B Instruct | ~1.200 M | no disponible | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamano cercano; licencia mas restrictiva |

La comparacion con Llama 3.2 1B se ofrece como referencia de categoria; los datos de contexto y rendimiento de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad de cuantizacion: el autor advierte que Q4_K_M queda por debajo de su umbral de calidad (95 % de coincidencia top-1) con un 92,3 % medido; recomienda usar Q8_0 o una cuantizacion mayor para aplicaciones sensibles a la calidad.
- Riesgo de alucinacion: al tratarse de un modelo de 0,5B, la probabilidad de fabricar informacion o razonar de forma incorrecta es alta en tareas complejas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada; conviene consultar la model card original de Qwen2.5-0.5B-Instruct.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; el autor indica que la licencia se hereda del modelo base.
- Caveat de produccion: el repositorio es un re-host no oficial de los bytes de Qwen; para produccion conviene fijar la revision exacta citada (`9217f5db79a29953eb74d5343926648285ec7e67`) y verificar la integridad del archivo.
- Las mediciones de rendimiento se realizaron en un unico equipo compartido y con un backend concreto; no deben extrapolarse sin validacion propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Qwen2.5-0.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- GGUF original de Qwen: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Perfil del autor: https://huggingface.co/1bit-MONSTER
