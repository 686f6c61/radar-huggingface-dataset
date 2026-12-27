# abooka8/ATOM-5B-GRPO-v3

## Resumen
ATOM-5B-GRPO-v3 es un ajuste fino post-entrenamiento del modelo Qwen/Qwen3.5-4B desarrollado por abooka8, orientado a tareas de razonamiento y resolucion de problemas en ingles y ruso. Pertenece a la clase de modelos de <=5B de parametros (4.539.265.536 parametros unicos) y combina aprendizaje supervisado con refuerzo por verificacion de reglas y optimizacion GRPO. Su enfoque tecnico destacable es la evaluacion "solver-free": los resultados reportados se obtienen sin solvers programaticos ni enrutamiento de herramientas en tiempo de inferencia.

El modelo resuelve el problema de mejorar capacidades de razonamiento, matematicas, codigo y logica en un tamano pequeno, manteniendo latencia y coste bajos en comparacion con modelos de mayor escala. Su relevancia actual radica en que, segun la model card, supera al modelo base Qwen3.5-4B en 32 tareas de un total de 740 (p = 1.015e-04 en McNemar exacto) con una media de 539 tokens por respuesta en el subconjunto HARD-EXT-300. No obstante, la propia model card advierte de que los conjuntos de evaluacion se usaron repetidamente durante el desarrollo y no constituyen un held-out intacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B (finetune) |
| Parametros totales | 4.539.265.536 parametros unicos (clase <=5B) |
| Parametros activos | No aplica (no se indica arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (formato en tags y repo) |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento
El modelo es un finetune sobre Qwen/Qwen3.5-4B, una arquitectura transformer, con 4.539.265.536 parametros unicos. Aunque los tags incluyen "image-text-to-text", la pipeline declarada es text-generation y las capacidades multimodales no se detallan en la informacion disponible. El entrenamiento combina una fase de ajuste supervisado (ATOM-5B-SFT en versiones v1 a v4, segun la tabla comparativa) con aprendizaje por refuerzo. La model card cita RLVR (Reinforcement Learning from Verifiable Rewards) y GRPO (Group Relative Policy Optimization) como tecnicas de post-entrenamiento.

El proceso de evaluacion se caracteriza por ser "solver-free": no se emplean solvers programaticos ni enrutamiento de herramientas en tiempo de prueba. Los conjuntos de evaluacion (V1-Dev-240, EXT-200 y HARD-EXT-300) tienen hashes SHA-256 fijos, pero el autor aclara que se usaron repetidamente durante el desarrollo, por lo que no son un conjunto held-out no contaminado. Se reportan tests de significancia McNemar exactos de dos colas frente al modelo base y frente a otros modelos de la familia ATOM.

## Capacidades
- Generacion de texto y razonamiento en ingles y ruso (modelo bilingue declarado).
- Resolucion de tareas de matematicas (evaluado en GSM8K y MATH-500).
- Generacion y resolucion de problemas de codigo (evaluado en MBPP y tareas de Python).
- Tareas de logica, documentos, SQL y uso de herramientas (subconjuntos "documents", "sql", "logic", "tools" con precisiones entre 87.5% y 100% en V1-Dev-240).
- Soporte declarado de tool calling mediante el tag "tools" y la pipeline "endpoints_compatible".
- Capacidad de think mode: la model card reporta resultados para modos "Off" y "Think512" (presupuesto de razonamiento de 512 tokens), aunque en este modelo Think512 rinde peor que Off en HARD-EXT-300 (69.7% vs 77.3%).
- Capacidades de conversacion declaradas en tags (conversational).
- Modalidad image-text-to-text en tags, aunque sin detalles tecnicos publicados.

## Casos de uso
- Tutoria de matematicas en ingles y ruso: el modelo resuelve problemas de aritmetica y algebra (GSM8K 97/100, MATH-500 77/100) con respuestas de ~539 tokens de media, adecuado para sistemas de ayuda educativa sin acceso a calculadora o solver externo.
- Asistencia en programacion: genera y corrige codigo Python (MBPP 56/100 y tarea "python" 40/40 en V1-Dev-240), integrable en editores o asistentes de desarrollo que requieran inferencia local en GPUs de gama media.
- Generacion y depuracion de consultas SQL: la tarea "sql" alcanza 35/40 (87.5%) en V1-Dev-240, util para asistentes de BI o integracion con bases de datos donde se necesita validar sintaxis y semantica.
- Procesamiento de documentos estructurados: la tarea "documents" obtiene 40/40 en V1-Dev-240, aplicable a extraccion y transformacion de informacion documental en pipelines administrativos.
- Atencion al cliente bilingue (es/en/ruso segun disponibilidad): soporta conversaciones en ingles y ruso con modo "Off" de baja verbosidad, apropiado para respuestas rapidas multi-turno siempre que no se requiera contexto de muy largo alcance.
- Sistemas agenticos con tool calling: al declarar soporte de herramientas y compatibilidad con endpoints, puede integrarse en flujos de agente que invoquen APIs externas (busqueda, calculo, base de datos) sin depender de solvers programaticos internos.
- Evaluacion comparativa de investigacion en RLVR/GRPO: sirve como referencia reproducible para estudiar el efecto del post-entrenamiento por recompensas verificables en modelos de clase <=5B.

## Benchmarks y rendimiento
Resultados solver-free reportados en la model card (740 tareas totales):

| Modelo (<=5B) | Total (740) | Public-500 | V1-Dev (240) | EXT-200 (GSM8K/MBPP) | HARD-EXT (300) | MATH/MMLU-Pro/RU-HARD | Media tokens / limites |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-4B Base (Off) | 585 (79.1%) | 378 (75.6%) | 207 (86.2%) | 153 (96/57) | 225 (75.0%) | 73 / 68 / 84 | 622.3 / 38 |
| ATOM-5B-SFT-v2 (Off) | 589 (79.6%) | 366 (73.2%) | 223 (92.9%) | 150 (94/56) | 216 (72.0%) | 68 / 67 / 81 | 604.5 / 44 |
| ATOM-5B-SFT-v3 (Off) | 601 (81.2%) | 377 (75.4%) | 224 (93.3%) | 150 (97/53) | 227 (75.7%) | 75 / 71 / 81 | 571.9 / 33 |
| ATOM-5B-SFT-v4 (Off) | 614 (83.0%) | 381 (76.2%) | 233 (97.1%) | 152 (97/55) | 229 (76.3%) | 76 / 69 / 84 | 571.2 / 39 |
| ATOM-5B-RLVR-v2 (Off) | 608 (82.2%) | 378 (75.6%) | 230 (95.8%) | 152 (96/56) | 226 (75.3%) | 75 / 69 / 82 | 585.5 / 39 |
| Nanbeige4.3-3B-BF16 (B1536) | no disponible | no disponible | no disponible | no disponible | 192 (64.0%) | 44 / 73 / 75 | 1239.7 / 23 |
| ATOM-5B-GRPO-V3 (Off) | 617 (83.4%) | 385 (77.0%) | 232 (96.7%) | 153 (97/56) | 232 (77.3%) | 77 / 71 / 84 | 539.0 / 33 |
| ATOM-5B-GRPO-V3 (Think512) | no disponible | no disponible | no disponible | no disponible | 209 (69.7%) | 69 / 55 / 85 | 1006.3 / 66 |

Desglose V1-Dev-240 de ATOM-5B-GRPO-V3 (Off):

| Tarea | Aciertos | Precision |
|---|---:|---:|
| documents | 40/40 | 100.0% |
| python | 40/40 | 100.0% |
| sql | 35/40 | 87.5% |
| logic | 39/40 | 97.5% |
| math | 38/40 | 95.0% |
| tools | 40/40 | 100.0% |

Tests McNemar exactos (dos colas) frente al modelo base Qwen3.5-4B Base (Off): en 740 tareas, delta +32 (b=49, c=17, p=1.015e-04); en V1-Dev-240, delta +25 (b=25, c=0, p=5.960e-08). Frente a Nanbeige4.3-3B-BF16 (B1536) en HARD-EXT-300, delta +40 (p=1.466e-05).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Para un modelo de ~4.54 mil millones de parametros en FP16, se requieren aproximadamente 9-10 GB solo para pesos, mas overhead de KV cache; no obstante, el autor no publica cifras de VRAM.
- GPU recomendadas: no disponibles; el autor no especifica minimos ni maximos.
- Cabe en consumer GPU: no confirmado, aunque por tamano de parametros seria teoricamente viable en GPUs con >=16 GB si se cuantiza a 8 bits o menos; no se aporta validacion empirica.
- Opciones de despliegue: el modelo se publica en formato Transformers (safetensors) y GGUF, lo que permite despliegue con llama.cpp y Ollama; el tag endpoints_compatible sugiere compatibilidad con endpoints gestionados. No se detallan configuraciones para vLLM o TGI.
- Latencia y throughput: no disponibles. La model card solo reporta la media de tokens generados (539.0 en HARD-EXT-300 en modo Off), sin datos de latencia por token ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Total 740 (solver-free) | HARD-EXT-300 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ATOM-5B-GRPO-v3 | 4.539.265.536 unicos | no disponible | 617 (83.4%) | 232 (77.3%) | Apache-2.0 | Hugging Face (Transformers + GGUF) |
| Qwen3.5-4B Base | no disponible | no disponible | 585 (79.1%) | 225 (75.0%) | no disponible en la ficha | Hugging Face (modelo base de ATOM) |
| ATOM-5B-SFT-v4 | no disponible | no disponible | 614 (83.0%) | 229 (76.3%) | Apache-2.0 (por herencia del repo) | Hugging Face (familia ATOM) |
| ATOM-5B-Instruct-v1.0 | no disponible | no disponible | 880/1056 tareas del proyecto | no disponible | no disponible | Hugging Face (recomendado por el autor) |
| Nanbeige4.3-3B-BF16 | no disponible | no disponible | 519 (70.1%) | 192 (64.0%) | no disponible | Hugging Face (referencia comparativa) |

## Limitaciones y advertencias
- Contaminacion de evaluacion: la model card reconoce que los conjuntos de evaluacion se usaron repetidamente durante el desarrollo, por lo que las cifras no deben interpretarse como rendimiento en un held-out no visto.
- El modelo tiene un sucesor recomendado por el propio autor, ATOM-5B-Instruct-v1.0, que resuelve 880/1056 tareas frente a 859 de GRPO-v3; conviene evaluar si GRPO-v3 sigue vigente para nuevos desarrollos.
- El modo Think512 degrada el rendimiento en HARD-EXT-300 (69.7% frente a 77.3% en modo Off) y aumenta los tokens generados (1006.3 frente a 539.0), lo que desaconseja su uso por defecto.
- Cobertura de idiomas limitada a ingles y ruso; no se declara soporte para espanol ni otros idiomas, por lo que su uso en mercados hispanohablantes no esta respaldado.
- Riesgo de alucinacion: no se reportan tasas de alucinacion especificas; las tareas de razonamiento y codigo tienen tasas de acierto inferiores al 100% (por ejemplo, mbpp 56/100, MATH-500 77/100), lo que implica respuestas incorrectas en entornos de produccion.
- Licencia Apache-2.0 permisiva para uso comercial, pero conviene verificar que las dependencias y datos de entrenamiento heredados de Qwen3.5-4B cumplan con lo declarado.
- No se publican datos de longitud de contexto, VRAM requerida, latencia ni throughput, lo que impide dimensionar despliegues en produccion sin pruebas propias.
- El repo ocupa 16.3 GB, reflejo de pesos en safetensors y GGUF, con implicaciones de almacenamiento y transferencia.
- Soporte multimodal (image-text-to-text) declarado en tags pero sin documentacion tecnica, por lo que no debe asumirse en produccion sin validacion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/abooka8/ATOM-5B-GRPO-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Sucesor recomendado por el autor: https://huggingface.co/abooka8/ATOM-5B-Instruct-v1.0
- No se han encontrado papers, blogs adicionales, repositorios ni demos en la informacion disponible.
