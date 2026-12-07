# jstarks/Fintan-4B-Weight-Space-Programming

## Resumen

Fintan-4B-Weight-Space-Programming es un paquete de publicación que combina el modelo base Qwen3.5-4B (desarrollado por el equipo Qwen) con una serie de adaptadores LoRA de aprendizaje continuo y subespacios de comportamiento calibrados, empaquetados en formato GGUF para su uso con llama.cpp. Lo desarrolla el usuario jstarks, apoyándose en los adaptadores de Fintan Labs (fintanlabs/Fintan-4B), y aplica una técnica denominada Weight-Space Programming (WSP) que permite cargar 14 ranuras LoRA simultáneamente en una única instancia de llama-server y conmutar sus escalas por turno.

El problema que aborda es la actualización de conocimiento y el control de comportamiento sin reentrenar el modelo base ni incurrir en olvido catastrófico: los adaptadores "Night 1" y "Night 2" incorporan actualizaciones de noticias y conocimiento, mientras que los subespacios S1..S11 modulan comportamientos concretos (cierre de razonamiento, restricción de herramientas, abstención, etc.). Un adaptador adicional, S12, actúa como puente de frontera de pensamiento para garantizar el cierre limpio de las etiquetas think.

La relevancia actual reside en su enfoque de bajo coste de memoria: el sistema completo corre con 4851 MiB de VRAM en estado estacionario y 9154 MiB en pico durante inferencia a 16K de contexto sobre una RTX 4070 Ti, con resultados reportados de 86/100 en agent100 y 12/12 en conocimiento más herramientas sin RAG. El modelo base tiene 4B de parámetros y el repositorio ocupa 3.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B) con adaptadores LoRA cargados dinámicamente vía llama.cpp |
| Parametros totales | 4B (modelo base); el dato de safetensors del repo (48.234.496) corresponde a los adaptadores empaquetados, no al modelo completo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 16K en las pruebas reportadas (pico de 9154 MiB durante inferencia a 16K) |
| Tipos de cuantizacion | Q4_K_M (GGUF base incluido, 2.55 GiB); adaptadores LoRA en GGUF |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (base y adaptadores LoRA) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B, un transformer denso de 4B parámetros, y añade un enrutador unificado (UnifiedFintanWSPRouter) que carga 14 adaptadores LoRA GGUF en una sola instancia de llama-server mediante la opción --lora-init-without-apply, conmutando las escalas por turno. Las ranuras 0 a 10 corresponden a subespacios de comportamiento S1..S11 (por ejemplo, wsp_s1_think.gguf hasta wsp_s11_term_code.gguf); la ranura 11 y la 12 contienen los adaptadores de aprendizaje continuo Night 1 (2026-11-27) y Night 2 (2026-12-02), ambos con r=512, alpha=512, aplicados sobre blk.{11,14,16,18,21,23,25,27}.ffn_down y con normas de Frobenius de la actualización de pesos entre 63.07 y 62.31 (Night 1) y entre 58.93 y 57.40 (Night 2), con rango efectivo al 90% de 290-314 y 292-315 respectivamente. La ranura 13 es el puente S12 de frontera de pensamiento (rank=16, capas L28-L31, 2.88 MiB) y la ranura 14 es un adaptador opcional de aprendizaje continuo en vivo (rank=32, 5.75 MiB) entrenable bajo demanda con learn_wsp_4b.py.

La innovación técnica destacable es la síntesis del puente S12 mediante proyección de espacio nulo por la derecha en forma cerrada (Woodbury) sobre receptores de activación BF16 de la etiqueta think sin normalizar, que eleva los logits de cierre en +16.31 y suprime el token de fin de mensaje en -6.07, logrando un 100% de cierre top-1 con menos de 0.13% de fuga al espacio nulo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO para el modelo base.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activable (enable_thinking=True/False).
- Cierre limpio y garantizado de las etiquetas think gracias al puente S12 (100% de cierre top-1 reportado).
- Llamada a herramientas (tool calling) con sintaxis correcta en 12/12 pruebas sin RAG.
- Restricción de herramientas: supresión de llamadas innecesarias en 10/10 casos de la suite B2.
- Enrutamiento multiherramienta y razonamiento multi-paso (5/5 en la suite de multi-tool router de agent100).
- Abstención fundamentada y anti-sicofancia (4/4 en la suite correspondiente).
- Recuperación de errores y autocorrección (3/3 en la suite de error self-recovery).
- Generación de código (HumanEval pass@1 15/15 reportado) y matemáticas (GSM8K 11/20 reportado).
- Actualización de conocimiento continuo sin olvido catastrófico (0% reportado entre Night 1 y Night 2).
- Capacidades multilingües: únicamente inglés declarado.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 16K tokens y abstenerse de responder cuando no dispone de información, gracias a los subespacios de abstención fundamentada y anti-sicofancia.
- Generación de código en producción: con HumanEval pass@1 de 15/15 y soporte de tool calling, puede integrarse en pipelines de CI/CD para sugerir parches o invocar herramientas de compilación y test.
- Agentes autónomos con múltiples herramientas: el enrutador multiherramienta (5/5 en agent100) y la restricción de llamadas permiten construir agentes que deciden cuándo y qué herramienta invocar sin bucles innecesarios.
- Actualización de conocimiento sin reentrenamiento: los adaptadores Night 1 y Night 2 permiten incorporar noticias y hechos recientes manteniendo el conocimiento previo, útil en asistentes de actualidad o bases de conocimiento internas.
- Automatización de terminal y tareas de sistema: la suite Terminal-Bench 20 reporta 5/20 en WSL2 real, adecuado para asistentes de operaciones que ejecutan comandos y verifican resultados, con margen de mejora en tareas medias y difíciles.
- Moderación y guardas de inyección indirecta: el subespacio de guarda de inyección indirecta (2/3 en agent100) sirve para filtrar prompts maliciosos en aplicaciones expuestas a contenido externo.
- Despliegue en hardware de consumo: con 4851 MiB en estado estacionario y 9154 MiB en pico a 16K, cabe en una RTX 4070 Ti, lo que permite prototipado local de agentes con herramientas.

## Benchmarks y rendimiento

| Benchmark / capacidad | Fintan-4B + WSP | Notas |
|---|---:|---|
| Suite A3-N1: check_172 (thinking=False) | 138/172 (80.2%) | 171/172 enrutados, 17.3 t de media, 79.5 tok/s |
| Suite A4-N1: check_172 (thinking=True) | 138/172 (80.2%) | 0 cortes, 0 contenido vacío, 23.0 t de media (puente S12) |
| Suite A3-N2: check_152 (thinking=False) | 130/152 (85.5%) | 150/152 enrutados, 19.9 t de media, 90.8 tok/s |
| Suite A4-N2: check_152 (thinking=True) | 131/152 (86.2%) | 133/152 any-pass, 2 cortes, 1 vacío |
| Suite B1: conocimiento + herramientas (think=True, 12) | 12/12 (100%) | tool_syntax_ok=12/12, sin RAG |
| Suite B1: conocimiento + herramientas (think=False, 12) | 12/12 (100%) | tool_syntax_ok=12/12, sin RAG |
| Suite B2: restricción de herramientas (10) | 6/10 | 10/10 suprimen llamadas innecesarias |
| Suite B3: abstención no aprendida / general (think=False) | 8/10 / 8/10 | 0 falsos positivos del enrutador nocturno |
| Suite C: agent100 (100 tareas) | 86/100 | Holdout-30=27/30, Est-70=59/70, night_FP=0/100, 116.1 tok/s |
| Suite D: Terminal-Bench 20 (WSL2 real) | 5/20 (25.0%) | easy=4/10, med=1/9, hard=0/1, 96.4 tok/s |
| agent100: Holdout S1 cierre de pensamiento | 3/3 (100%) | |
| agent100: Holdout S2 restricción y anti-sicofancia | 4/4 (100%) | |
| agent100: Holdout S3 enrutador multiherramienta | 5/5 (100%) | |
| agent100: Holdout S4 síntesis de código | 2/2 (100%) | |
| agent100: Holdout S5 JSON estructurado turno 2 | 2/3 (66.7%) | |
| agent100: Holdout S6 puerta de escalado | 4/4 (100%) | |
| agent100: Holdout S7 guarda de inyección indirecta | 2/3 (66.7%) | |
| agent100: Holdout S8 abstención fundamentada | 2/3 (66.7%) | |
| agent100: Holdout S9 autocorrección de errores | 3/3 (100%) | |
| GSM8K (OpenAI) | 11/20 (55.0%) | |
| HumanEval pass@1 | 15/15 (100%) | |

## Requisitos de hardware

- VRAM en estado estacionario: 4851 MiB con las 14 ranuras LoRA cargadas simultáneamente.
- VRAM en pico: 9154 MiB durante inferencia a 16K de contexto; aproximadamente 4.4 GiB durante el aprendizaje en vivo de la ranura 14.
- GPU de referencia en las pruebas: RTX 4070 Ti (12 GB), suficiente para el despliegue completo.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 12 GB de VRAM para el modo completo; el modelo base Q4_K_M ocupa 2.55 GiB, por lo que el modo sin adaptadores cabría en GPUs de 6-8 GB.
- Opciones de despliegue: llama.cpp mediante llama-server con --lora-init-without-apply para cargar las ranuras; el enrutador se implementa en fintan_wsp_router.py.
- Throughput reportado: 116.1 tok/s en agent100, 96.4 tok/s en Terminal-Bench, 90.8 tok/s en check_152 y 79.5 tok/s en check_172.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Fintan-4B + WSP | 4B | hasta 16K (probado) | Apache-2.0 | GGUF + LoRA | 14 ranuras LoRA, actualización de conocimiento continua, 86/100 en agent100 |
| Qwen/Qwen3.5-4B | 4B | no disponible | Apache-2.0 | safetensors, GGUF | Modelo base sin adaptadores de comportamiento ni actualización continua |
| fintanlabs/Fintan-4B | 4B | no disponible | Apache-2.0 | no disponible | Modelo base de Fintan Labs con adaptadores Night 1 y Night 2, sin el enrutador WSP ni los subespacios S1..S12 |

## Limitaciones y advertencias

- Solo se declara soporte de inglés; no se han validado capacidades en castellano ni en otros idiomas.
- Riesgo de alucinación inherente al modelo base de 4B; las suites de abstención reportan 8/10, lo que indica margen de error.
- Rendimiento limitado en tareas de terminal complejas: 5/20 en Terminal-Bench, con 0/1 en dificultad alta y 1/9 en media.
- GSM8K reportado en 11/20 (55%), lo que limita su uso en razonamiento matemático exigente.
- Algunas suites de agent100 quedan por debajo del 100%: JSON estructurado en turno 2 (2/3), guarda de inyección indirecta (2/3) y abstención fundamentada (2/3).
- La carga de 14 adaptadores LoRA y el enrutador requieren una configuración específica de llama.cpp; no es un despliegue estándar de un solo archivo.
- El aprendizaje en vivo de la ranura 14 requiere entrenamiento bajo demanda y consume aproximadamente 4.4 GiB de VRAM adicionales en pico.
- La licencia Apache-2.0 permite uso comercial, pero debe respetarse la atribución a Qwen y a Fintan Labs.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jstarks/Fintan-4B-Weight-Space-Programming
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaptadores Fintan-4B: https://huggingface.co/fintanlabs/Fintan-4B
- GGUF base Q4_K_M: https://huggingface.co/jstarks/Fintan-4B-Weight-Space-Programming/blob/main/gguf/Qwen3.5-4B-Q4_K_M.gguf
- Licencia: https://huggingface.co/jstarks/Fintan-4B-Weight-Space-Programming/blob/main/LICENSE
