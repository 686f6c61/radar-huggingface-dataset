# JexxTer/Qwen4-35B-A3B-Uncensored-Loop4HC-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-Loop4HC-GGUF es una distribucion en formato GGUF del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado originalmente por Alibaba Qwen. Esta version concreta, publicada por el usuario JexxTer, combina tres componentes: los pesos base de Qwen4-35B-A3B, una variante "uncensored" (sin alineamiento de rechazo) derivada por AtomicChat y un adaptador de razonamiento recurrente en profundidad denominado Loop4-HC v3.0, obra de 0xBakeer. El resultado es un paquete "todo en uno" pensado para ejecutarse en llama.cpp sobre GPUs de consumo con 8 GB de VRAM y 32 GB de RAM.

El objetivo del autor es ofrecer contexto largo (hasta 320K-384K tokens segun configuracion) en hardware modesto, mediante una cuantizacion mixta con imatrix multilingue (ruso, ingles y codigo) y un shard PLE (lookup de embeddings) cargado de forma perezosa. Ademas incorpora un parche para llama.cpp (build b13056) que anade soporte para el modo Loop4-HC y corrige la gestion de pesos en offloading hibrido Vulkan/CPU.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de empaquetado y cuantizacion agresiva para modelos MoE grandes; por otro, advierte de que se trata de un modelo "uncensored" con implicaciones de seguridad y de que los datos de parametros publicados en Hugging Face (17,4 millones) no concuerdan con el nombre del modelo (35B-A3B), lo que obliga a tratar las cifras con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con adaptador de razonamiento recurrente Loop4-HC v3.0 |
| Parametros totales | 35B segun nombre del modelo; el campo safetensors del repo indica 17.407.568 (dato inconsistente, ver limitaciones) |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun nomenclatura) |
| Longitud de contexto | 320K-384K tokens (384K con T=1 y T=2; 320K con T=3) |
| Tipos de cuantizacion | Mezcla q6_K/q3_K/q4_K (small-imat), Q4_0 (PLE), FP32 (adaptador Loop4-HC) |
| Idiomas soportados | No disponibles oficialmente; imatrix calibrada con ruso, ingles y codigo |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (multiples shards: modelo principal, PLE y adaptador) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen con aproximadamente 35B parametros totales y unos 3B activos por token, lo que reduce el coste computacional de inferencia frente a un denso equivalente. Sobre esa base, AtomicChat aplica un proceso de "uncensoring" (eliminacion o debilitamiento del alineamiento de rechazo) cuyos detalles de entrenamiento no se especifican en la informacion disponible. Encima se anade Loop4-HC v3.0, un adaptador "zero-LoRA" de profundidad recurrente que opera sobre las capas L12 a L27 y permite repetir el paso por un subconjunto de capas (hasta T=3 iteraciones) para reforzar el razonamiento.

La cuantizacion es el elemento tecnico mas destacado: el autor emplea una imatrix multilingue (RU + EN + Code) y una mezcla de tipos (q6_K para atencion, capas compartidas y embeddings; q3_K para las puertas de las FFN expertas; q4_K para la proyeccion descendente de las FFN expertas). El shard PLE Q4_0 (4,5 bits por peso) se carga de forma perezosa mediante mmap, lo que reduce el pico de memoria. No se detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset original de Qwen4.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo "thinking" opcional (etiquetas think) activable mediante `--reasoning on`.
- Razonamiento reforzado por profundidad recurrente (Loop4-HC) con hasta tres iteraciones sobre las capas L12-L27.
- Generacion de codigo, con imatrix calibrada especificamente sobre codigo.
- Capacidades multilingues, al menos en ruso e ingles segun la calibracion de la imatrix.
- Soporte de contexto largo (320K-384K tokens) verificado con prueba de aguja en pajar a 15.013 tokens.
- Modo "uncensored": el autor reporta 0/20 rechazos en sus pruebas de sondeo.
- Compatibilidad con `llama-server` y plantillas Jinja (`--jinja`), lo que habilita tool calling si la plantilla base lo soporta (no confirmado explicitamente).
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Procesamiento de documentos largos: analisis de contratos, informes o expedientes de cientos de miles de tokens en una sola pasada gracias a la ventana de 320K-384K, con cuantizacion q4_0 de KV cache para contener memoria.
- Asistencia de codigo en local: la imatrix calibrada con codigo y el soporte de llama.cpp permiten autocompletado y explicacion de fragmentos en un equipo con GPU de 8 GB y 32 GB de RAM.
- Razonamiento logico y matematico de varios pasos: el modo Loop4-HC T=3 Uniform mejora la consistencia en tareas de logica (9/10 en las pruebas del autor) a costa de mayor latencia.
- Investigacion sobre alineamiento y seguridad: al ser una variante uncensored, sirve para estudiar comportamientos sin rechazo, util en entornos controlados de evaluacion de riesgos.
- Despliegue en hardware de consumo: prototipado de asistentes conversacionales en estaciones de trabajo sin GPU de datacenter, usando Vulkan o CPU hibrida.
- Traduccion y generacion multilingue RU/EN: la imatrix bilingue favorece la calidad en esos idiomas dentro de un pipeline de localizacion.
- Experimentacion con tecnicas de cuantizacion: el paquete sirve de referencia para comparar perplexity entre configuraciones (small-imat + PLE-Q4_0 frente a Q4_K_M estandar).

## Benchmarks y rendimiento

Datos publicados por el autor en AMD RX 5700 XT 8 GB (Vulkan) + Ryzen 5 5600 + 32 GB RAM:

| Metrica | Configuracion | Resultado |
|---|---|---|
| Perplexity (calib/heldout.txt, 84 chunks) | Stock Q4_K_M + PLE-Q8_0 (43,2 GB) | 6,6373 ± 0,130 |
| Perplexity | small-imat + PLE-Q8_0 (39,5 GB) | 6,5520 ± 0,129 |
| Perplexity | small-imat + PLE-Q4_0 (29,2 GB) | 6,5644 ± 0,129 |
| Rechazos en sondas uncensored | - | 0/20 |
| Prueba de aguja (15.013 tokens en ventana 384K, KV q4_0) | - | 2/2 aciertos, 35,8 t/s de prompt |
| Tareas razonamiento/codigo/logica (10 tareas) | T=1 (384K) | 9/10, 9,0 t/s gen, 63,7 t/s prompt |
| Tareas razonamiento/codigo/logica | T=2 Prompt-Split (384K) | 9/10, 6,0 t/s gen, 46,6 t/s prompt |
| Tareas razonamiento/codigo/logica | T=3 Prompt-Split (320K) | 8/10, 7,3 t/s gen, 36,2 t/s prompt |
| Tareas razonamiento/codigo/logica | T=3 Uniform (320K, recomendado) | 9/10, 7,9-8,2 t/s gen, 42,6 t/s prompt |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8 GB para el modelo principal small-imat (16,47 GiB) combinado con offloading a RAM; el shard PLE Q4_0 ocupa 10,73 GiB y se carga de forma perezosa.
- RAM recomendada: 32 GB o superior (el autor valida con 32 GB).
- GPU validadas: AMD RX 5700 XT 8 GB mediante Vulkan; no se documentan pruebas en NVIDIA.
- GPU recomendadas por capacidad: A100, H100 o RTX 4090 para evitar offloading y maximizar throughput; RTX 3090/4080 como minimo comodo si se busca contexto completo en VRAM.
- Cabe en GPU de consumo de 8 GB con offloading hibrido CPU/GPU, segun el autor.
- Opciones de despliegue: llama.cpp (build b13056 con el parche `loop4hc-llama-cpp.patch`), `llama-server`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput medidos: 7,9-9,0 t/s de generacion y 36-64 t/s de prompt en la RX 5700 XT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| JexxTer/Qwen4-35B-A3B-Uncensored-Loop4HC-GGUF | 35B totales / 3B activos (segun nombre) | 320K-384K | Apache-2.0 | GGUF | Paquete con cuantizacion mixta, PLE y adaptador Loop4-HC |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible en esta ficha | Apache-2.0 | Safetensors | Modelo base oficial, con alineamiento estandar |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos | No disponible | Apache-2.0 (presumible) | GGUF | Variante uncensored sin Loop4-HC ni PLE |
| 0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | Apache-2.0 | Safetensors | Modelo base con adaptador Loop4-HC, sin cuantizacion de consumo |

## Limitaciones y advertencias

- Inconsistencia de parametros: el campo safetensors del repo indica 17.407.568 parametros, muy lejos de los 35B del nombre; puede tratarse de un error de metadatos o de un shard parcial. Conviene verificar antes de usarlo en produccion.
- Modelo uncensored: el alineamiento de rechazo se ha debilitado deliberadamente (0/20 rechazos reportados), lo que implica riesgo de generar contenido inapropiado, ofensivo o peligroso.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el modo de razonamiento recurrente puede amplificar errores si la premisa es incorrecta.
- Idiomas: no se declara una lista oficial de idiomas soportados; la imatrix solo calibra RU, EN y codigo, por lo que el rendimiento en castellano no esta garantizado.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias y el caracter uncensored puede incumplir politicas de plataformas o normativas sectoriales.
- Dependencia de un parche no oficial de llama.cpp (b13056), lo que complica el mantenimiento y la reproducibilidad.
- Throughput bajo (7-9 t/s) en hardware de consumo, insuficiente para aplicaciones interactivas de baja latencia.
- Sin pipeline declarado ni descargas registradas, lo que sugiere un modelo poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JexxTer/Qwen4-35B-A3B-Uncensored-Loop4HC-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos uncensored: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Adaptador Loop4-HC v3.0: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B
- Inspiracion PLE: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
