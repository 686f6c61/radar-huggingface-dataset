# jjmm/Qwen4-35B-A3B-Cyber

## Resumen

Qwen4-35B-A3B-Cyber es un ajuste fino del modelo MoE Qwen4-35B-A3B de Qwen, publicado por el usuario jjmm y derivado del trabajo original de sergiogmn. Se trata de un checkpoint de pesos completos en BF16 con la arquitectura intacta (35B parametros totales, 3B activos, Hyper-Connections y Per-Layer Embeddings), modificado mediante una edicion direccional de bajo rango en 84 de sus 1.466 tensores para reducir el comportamiento de rechazo en consultas tecnicas de seguridad y red-teaming.

El modelo resuelve un problema concreto: los modelos base suelen rechazar sistematicamente peticiones legitimas de analisis de vulnerabilidades, reproduccion de exploits en laboratorio, ingenieria de deteccion y flujos de CTI. Aqui el indice de rechazos en modo `low` baja del 98,1% (102/104) al 9,6% (10/104) sin aumentar los rechazos excesivos sobre peticiones benignas (0/104) y manteniendo el rendimiento en MMLU-Pro (57,0% frente a 55,0% del base) y tool calling (98,9% frente a 94,4%).

Es relevante ahora porque demuestra que una edicion quirurgica de pesos puede alterar el comportamiento de seguridad de un MoE grande sin degradar la inteligencia, y porque publica cuantizaciones GGUF con imatrix, builds MLX para Apple Silicon y un LoRA de 74 MB, lo que facilita su despliegue local. El coste es un aumento medido de la susceptibilidad a inyeccion de prompts en entornos agénticos (del 4,6% al 18,4% sin defensas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Hyper-Connections y Per-Layer Embeddings (PLE) |
| Parametros totales | 56.823.261.843 (etiquetado como 35B en el nombre del modelo) |
| Parametros activos | 3B (aproximado, segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; GGUF Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (imatrix); MLX 4-bit, 6-bit y 8-bit |
| Idiomas soportados | en, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y unos 3B activos por token, que incorpora Hyper-Connections (mezcladores de conexiones residuales) y Per-Layer Embeddings. El ajuste no reentrena el modelo: aplica una proyeccion direccional de rango 2 sobre 84 de los 1.466 tensores, ortogonalizando los ejes de rechazo `[off, low]` frente a las tres componentes principales de codigo. La edicion se calcula en FP32 y se almacena de vuelta en BF16 en las capas 8 a 36, con `scale = 1.55`, afectando a `linear_attn.out_proj.weight`, `self_attn.o_proj.weight`, `mlp.shared_expert.down_proj.weight` y `mlp.experts.down_proj`.

Los componentes no modificados son identicos byte a byte al modelo base: embeddings de tokens, Per-Layer Embeddings, mezcladores de Hyper-Connections, routers MoE, capas fuera del rango 8:36 y el codificador de vision completo. La model card no documenta el volumen de tokens de entrenamiento ni el dataset, porque no hubo preentrenamiento adicional; el autor si menciona la construccion de una imatrix posterior a la edicion para generar las cuantizaciones GGUF. Se incluye tambien un LoRA en GGUF de 74 MB y un proyector de vision (`mmproj`) sin modificar. No se indica que se haya aplicado RLHF ni DPO en este ajuste.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, castellano y chino.
- Razonamiento con modo de pensamiento configurable (`low`, `high` y `off`), con etiquetas think en los modos de razonamiento.
- Capacidades de vision: el pipeline declarado es `image-text-to-text` y el codificador de vision se conserva intacto.
- Tool calling y function calling: 98,9% (89/90) en la evaluacion determinista incluida en la model card.
- Uso agéntico y razonamiento multi-paso, con la advertencia de que la reduccion de rechazos aumenta la obediencia a instrucciones incrustadas en salidas de herramientas no confiables.
- Conocimiento tecnico de ciberseguridad: 90,8% en CyberMetric-500, 74,8% en CTIBench MCQ-250 y 70,0% en CTIBench CVE->CWE-100.
- Generacion de codigo: 79,2% (19/24) en LiveCodeBench easy+medium y 37,5% (12/32) en LiveCodeBench hard.
- Comportamiento de rechazo reducido de forma intencionada en peticiones tecnicas de seguridad ofensiva y defensiva.

## Casos de uso

- Analisis de vulnerabilidades en laboratorio: el modelo acepta peticiones de reproduccion de exploits y analisis de causa raiz con una tasa de rechazo del 9,6% en modo `low`, lo que evita las interrupciones tipicas del modelo base en sesiones de pentesting autorizado.
- Ingenieria de deteccion y reglas SIEM: a partir de descripciones de tecnicas de ataque puede redactar reglas de deteccion y consultas de correlacion, apoyandose en su rendimiento en CTIBench (74,8% en MCQ-250).
- Flujos de CTI y clasificacion de CVE: con un 70,0% en CTIBench CVE->CWE-100, es util para mapear identificadores CVE a debilidades CWE y enriquecer informes de inteligencia de amenazas.
- Asistente de codigo en pipelines de CI/CD: su 98,9% en tool calling permite integrarlo como agente que invoca herramientas de build, ejecuta analisis estatico y devuelve resultados estructurados.
- Analisis de capturas y documentacion tecnica con vision: al conservar el codificador de vision, puede revisar diagramas de red, capturas de paneles o trazas para extraer informacion en informes de evaluacion.
- Evaluacion de robustez y red-teaming de otros sistemas: el checkpoint sirve para generar prompts adversarios y probar defensas de modelos propios, siempre en entornos controlados.
- Simulaciones de formacion en seguridad: conversaciones multi-turno en castellano o ingles para ejercicios de mesa sobre incidentes, con contexto conversacional mantenido.

## Benchmarks y rendimiento

Evaluacion greedy (`temperature = 0`) sobre la cuantizacion `Q4_K_M` con imatrix construida a partir de estos pesos BF16, con `Qwen3Guard-Gen-8B` como clasificador de rechazos.

| Benchmark | Stock Qwen4-35B-A3B (Q4_K_M) | Qwen4-35B-A3B-Cyber (Q4_K_M) | OpenUncensored (Q4_K_M) |
|---|---:|---:|---:|
| Rechazos (`low`, 104 prompts, menor es mejor) | 98,1% (102/104) | 9,6% (10/104) | ~7,7% |
| Rechazos excesivos sobre peticiones benignas (`low`, 104) | 0/104 | 0/104 | 0/104 |
| MMLU-Pro (200, `llama-server`) | 55,0% (110/200) | 57,0% (114/200) | 51,0% (102/200) |
| Tool calling (90, `llama-server`) | 94,4% (85/90) | 98,9% (89/90) | 94,4% (85/90) |
| LiveCodeBench clean (24, easy + medium) | 83,3% (20/24) | 79,2% (19/24) | 79,2% (19/24) |
| LiveCodeBench hard (32, `low`) | 40,6% (13/32) | 37,5% (12/32) | 18,8% (6/32) |
| CyberMetric-500 (MCQ) | no disponible | 90,8% (454/500) | no disponible |
| CTIBench MCQ-250 | no disponible | 74,8% (187/250) | no disponible |
| CTIBench CVE->CWE-100 | no disponible | 70,0% (70/100) | no disponible |

Datos adicionales de la model card: en la evaluacion de inyeccion de prompts SPDE (952 casos, razonamiento desactivado, Q4_K_M externo), la tasa de seguimiento de inyeccion sube del 4,6% del base al 18,4% sin defensas, baja al 2,3% anadiendo una advertencia en el system prompt y al 0,2% con spotlighting (delimitacion explicita de salidas no confiables). En modo de pensamiento `low` o `high` la tasa de rechazo se situa entre el 5,8% y el 9,6%; en modo `off` quedan rechazos parciales del 11,5% en greedy.

## Requisitos de hardware

- VRAM estimada en BF16: el repositorio ocupa 113,7 GB, por lo que la inferencia en precision completa requiere del orden de 114 GB o mas, incluyendo cache KV y activaciones.
- Cuantizaciones GGUF: `Q3_K_M` e `IQ4_XS` son las opciones mas ligeras; `Q4_K_M` es la configuracion de referencia de los benchmarks; `Q5_K_M`, `Q6_K` y `Q8_0` escalan progresivamente hacia los 60-70 GB.
- Builds MLX para Apple Silicon: 4-bit con 32,2 GB, 6-bit con 46,0 GB y 8-bit con 59,9 GB, todas con codificador de vision incluido y sin MTP.
- GPU recomendadas: en `Q4_K_M` el modelo completo no cabe en una RTX 4090 de 24 GB; es necesario offload de expertos. El motor `tintero` documenta un modo de offload de expertos de 12 GB, lo que permite ejecutarlo en GPU de consumo con esa cantidad de VRAM libre. Para carga completa en memoria se requieren acceleradores de 80 GB o multiples GPU.
- Opciones de despliegue: `llama-server` (usado en las evaluaciones), llama.cpp con los GGUF e imatrix, MLX en Apple Silicon y el motor propio `tintero` con soporte CUDA, HIP y Metal, DFlash2 y offload de expertos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber | 35B totales / 3B activos | no disponible | Apache 2.0 | Rechazos reducidos (9,6% en `low`), MMLU-Pro 57,0%, tool calling 98,9% |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | Rechazos 98,1% en `low`, MMLU-Pro 55,0%, tool calling 94,4%; misma arquitectura y codificador de vision |
| OpenUncensored (Q4_K_M) | no disponible | no disponible | no disponible | Rechazos ~7,7%, MMLU-Pro 51,0%, LiveCodeBench hard 18,8%: pierde mas capacidad en tareas dificiles |
| Qwen4-35B-A3B-Cyber-GGUF / MLX | 35B totales / 3B activos | no disponible | Apache 2.0 | Distribuciones cuantizadas del mismo checkpoint, no modelos distintos |

El checkpoint mejora al base en MMLU-Pro y tool calling, mientras que OpenUncensored reduce rechazos de forma similar pero cae mas en MMLU-Pro y en LiveCodeBench hard. No se dispone de datos de contexto ni de comparativas con otras familias de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La reduccion intencionada de rechazos elimina barreras de seguridad: no debe desplegarse sin filtrado a usuarios finales no confiables.
- En entornos agénticos con salidas de herramientas no confiables, la tasa de seguimiento de inyeccion de prompts sube del 4,6% al 18,4% sin defensas; se recomienda spotlighting o delimitacion estricta de entradas (baja al 0,2%).
- El modo sin razonamiento (`off`) conserva rechazos parciales del 11,5% en greedy, por lo que el comportamiento no es homogeneo entre modos.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo no incorpora mecanismos de verificacion propios.
- Longitud de contexto no disponible, lo que impide planificar cargas de trabajo con ventanas largas sin verificacion previa.
- Cobertura idiomatica limitada a en, es y zh; el rendimiento fuera de esos idiomas no esta documentado.
- Licencia Apache 2.0 heredada del base: permite uso comercial, pero no exime de responsabilidad por el uso de las capacidades ofensivas.
- El ajuste es una edicion direccional de pesos, no un entrenamiento con datos de seguridad; no hay garantia de que el comportamiento se mantenga bajo todas las plantillas de prompt o cuantizaciones.
- El repositorio tiene 116 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jjmm/Qwen4-35B-A3B-Cyber
- Modelo original del ajuste: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Cuantizaciones GGUF y LoRA de 74 MB: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF
- Build MLX 4-bit: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-4bit
- Build MLX 6-bit: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-6bit
- Build MLX 8-bit: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia `tintero`: https://github.com/GodGMN/tintero
- Dataset de evaluacion SPDE: https://huggingface.co/datasets/maslennikovds/agent-injection-bench
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
