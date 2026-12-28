# dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6

## Resumen

K2-L8-R6-CODE es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario de Hugging Face dimitarpg13 dentro de la familia SemSimula (generación 3), un estudio de ablación de mecanismos sobre código Python. A diferencia de un transformer, no utiliza capas de atención: cada capa avanza los estados de los tokens mediante un paso Δt de un flujo amortiguado de segundo orden en un potencial escalar aprendido (mecánica lagrangiana, potencial gaussiano anisotrópico), de modo que la red es completamente conservativa.

El modelo tiene 8 capas, 53.115.091 parámetros totales (14,5 millones fuera de los embeddings, frente a los 14,2 millones de un GPT-2 emparejado) y una ventana de contexto de 512 tokens en evaluación. Se entrenó exactamente con 315.392.000 tokens de CodeParrot (Python), igualando el presupuesto de tokens de otros modelos de la escalera de profundidad, y su resultado principal es una perplejidad de validación de 5,54, una mejora del 2,2 % frente a la variante de rango 4 (5,67).

Su relevancia es de investigación: es una pieza de un estudio pre-registrado y emparejado paso a paso que compara profundidad, número de "pozos" del potencial y rango de la actualización de precisión en un modelo sin atención, con el objetivo de medir si modelos no-transformer de este tipo pueden acercarse a un GPT-2 de presupuesto equivalente. El modelo aún queda un 11,8 % por detrás del GPT-2 emparejado en perplejidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo conservativo no-transformer sin bloque de atención: flujo amortiguado de segundo orden con potencial escalar (Scott-Fock / parFLM con integrador BAOAB y métrica de Jacobi) |
| Parametros totales | 53.115.091 (14,5 M fuera de los embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (bloque de evaluación y entrenamiento) |
| Tipos de cuantizacion | No disponible (solo se indica PyTorch; no se documenta GGUF ni cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch, repositorio de 0,2 GB); safetensors no confirmado |

## Arquitectura y entrenamiento

La arquitectura sustituye la atención por una simulación física: los estados de los tokens evolucionan como un sistema de segundo orden amortiguado (integrador BAOAB) bajo un potencial escalar aprendido V_θ (potencial gaussiano anisotrópico, "pozos" o wells). La integración total se mantiene fija en T = L · Δt = 8, repartida en L = 8 capas con pasos Δt más cortos. En esta variante concreta (K2-L8-R6) hay dos pozos y el rango de la actualización de precisión de cada pozo es 6 en lugar de 4, lo que añade 2.950.656 parámetros respecto a K2-L8-CODE. Se emplea una métrica de Jacobi (geometría riemanniana) y un potencial de Scott-Fock (fock-space, cfc).

El entrenamiento se realizó sobre `codeparrot/codeparrot-clean-train` con exactamente 315.392.000 tokens (19.250 pasos × 32 × 512), planificador WSD sobre 16.250 pasos y 3.000 pasos finales al learning rate mínimo, semilla 0, en una única sesión de 19,5 horas (3,65 s/paso) con 37,1 GB de pico en entrenamiento y 55,4 GB en evaluación. No se documenta RLHF, DPO ni ajuste por instrucciones. Los gradientes permanecieron finitos en los 385 pasos registrados (norma mediana 0,38, máximo 1,40 en el warmup), sin disparos del watchdog, y el monitor de fugas SCAF quedó limpio en las 4 auditorías. Todos los modelos de la escalera se entrenaron con los mismos lotes, de modo que las evaluaciones son emparejadas paso a paso.

## Capacidades

- Generación de texto autoregresiva (pipeline text-generation), orientada a código Python.
- Modelado de lenguaje sobre código: perplejidad medida sobre `codeparrot/codeparrot-clean-valid`.
- Comportamiento de modelo de lenguaje base: no se documentan capacidades de razonamiento, matemáticas, visión ni audio.
- Tool calling / function calling: no disponible / no documentado.
- Soporte de agentes y razonamiento multi-paso: no disponible / no documentado.
- Multilingüe: no; la model card declara únicamente inglés y el corpus es código Python.
- Capacidad especial: es un mecanismo experimental sin atención, con potencial escalar aprendido y métrica de Jacobi; pensado para estudios de ablación reproducibles (estudio pre-registrado, "ladder study").

## Casos de uso

- Investigación en arquitecturas no-transformer: sirve como punto de control para reproducir el estudio de escalado vertical (profundidad) del autor, ya que comparte los mismos lotes y presupuesto de tokens con las variantes L2, L4 y L8.
- Ablación del rango de actualización de precisión: permite medir el efecto de pasar de rango 4 a rango 6 en los pozos del potencial con todo lo demás constante (esta es la hipótesis R6-1 a R6-4 del estudio).
- Educación e ilustración de física computacional: ilustra cómo un potencial gaussiano anisotrópico y un integrador BAOAB generan dinámicas de lenguaje; útil para cursos o laboratorios que quieran ver el mecanismo en lugar de cajas negras de atención.
- Evaluación de modelos de lenguaje sobre código Python a pequeña escala: con 53 M de parámetros y ventana de 512 tokens es viable calcular perplejidad de referencia en CPU/GPU pequeña sobre el split de validación de CodeParrot.
- Generación de completados de código exploratorios: puede usarse como baseline de código de baja capacidad en comparativas internas de modelos pequeños (no recomendado para producción).
- Reproducción de experimentos de biología de ecuaciones (SCAF, gradientes vivos): los informes de salud del entrenamiento (norma de gradiente, fugas SCAF) permiten auditar la estabilidad de un modelo conservativo.

## Benchmarks y rendimiento

| Modelo | Capas | Pozos | Rango | Parametros | Perplejidad (settled) | Frente a K2-L8-CODE |
|---|---:|---:|---:|---:|---:|---:|
| SO-CODE | 2 | 8 | 4 | 76.572.109 | 6,00 | +5,8 % |
| L4-CODE | 4 | 8 | 4 | 76.625.361 | 5,48 | −3,2 % |
| L8-CODE | 8 | 8 | 4 | 76.731.865 | 5,35 | −5,5 % |
| K2-L8-CODE | 8 | 2 | 4 | 50.164.435 | 5,67 | — |
| **K2-L8-R6-CODE (este modelo)** | 8 | 2 | 6 | 53.115.091 | **5,54** | **−2,2 %** |
| GPT-2 emparejado (no en el Hub) | 8 | — | — | no disponible | 4,96 | −12,5 % |

Detalle del resultado de este modelo: perplejidad de validación de 5,54, media de las evaluaciones en los pasos 18.000, 18.500 y 19.000 (valores 5,44, 5,55 y 5,64); mejor perplejidad de 5,44 en el paso 18.000. Dataset de evaluación: `codeparrot/codeparrot-clean-valid` (primeros 2 millones de tokens, split a nivel de fichero). El modelo arroja una mejora del 2,2 % respecto a K2-L8-CODE y recupera el 41 % de lo que aportan ocho pozos en L8-CODE con una novena parte de sus parámetros. Las predicciones pre-registradas R6-1 (rango 6 ayuda: diferencia emparejada −0,023 nats, SD 0,0016), R6-4 (ratio de participación mediana 4,87 de 6) y R6-5 (estabilidad, sin gradiente no finito en 385 pasos) se cumplieron; R6-2 y R6-3 fallaron. No hay más benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no documentada por el autor. Con 53,1 M de parámetros totales y pesos en fp32 (~212 MB) o fp16 (~106 MB), el modelo cabe en cualquier GPU de consumo; el autor reporta 55,4 GB de pico en evaluación, dato que corresponde a la batería de evaluaciones con lotes grandes y no al modelo aislado.
- GPU recomendadas: no disponibles. Por tamaño de parámetros, cualquier GPU de consumo con ≥2 GB de VRAM (p. ej. RTX 3060, RTX 4090) debería bastar para inferencia aislada.
- Cabe en GPU de consumo: sí, presumiblemente, dada la escala de 53 M de parámetros, aunque el autor no lo certifica.
- Opciones de despliegue: PyTorch (librería declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y al ser una arquitectura no-transformer personalizada es improbable que estos servidores soporten el modelo sin adaptación.
- Latencia y throughput: no disponibles. El autor sí reporta 3,65 s por paso de entrenamiento (con checkpoint del campo V_φ y sin layer checkpointing) y pico de 37,1 GB en entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (CodeParrot valid) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| K2-L8-R6-CODE (este) | 53,1 M | 512 | 5,54 | CC-BY-4.0 | Hugging Face |
| K2-L8-CODE | 50,2 M | 512 | 5,67 | CC-BY-4.0 | Hugging Face (misma colección) |
| L8-CODE (8 pozos) | 76,7 M | 512 | 5,35 | CC-BY-4.0 | Hugging Face (misma colección) |
| GPT-2 emparejado (8 capas, 14,2 M fuera de embeddings) | no disponible | 1024 en GPT-2 estándar; 512 en el emparejamiento | 4,96 | no disponible | no está en el Hub |

La comparativa es interna a la colección "depth-on-code": los tres primeros modelos son variantes del mismo estudio con presupuesto de tokens idéntico. Como alternativa de la misma categoría general (modelos de código pequeños), un GPT-2 emparejado es el único contraste documentado; no se citan otros modelos comparables de terceros.

## Limitaciones y advertencias

- Rendimiento: queda un 11,8 % por encima (peor) que el GPT-2 emparejado en perplejidad (5,54 frente a 4,96). No es un modelo competitivo para producción.
- No apto para instrucciones: no se documenta entrenamiento con RLHF/DPO ni formato de chat; es un modelo de lenguaje base.
- Contexto muy limitado: ventana de 512 tokens, insuficiente para contextos largos de código o conversaciones multi-turno largas.
- Idioma: solo inglés (y código Python); no hay cobertura multilingüe.
- Riesgo de alucinación alto: 53 M de parámetros y 315 M de tokens de entrenamiento; puede generar código sintácticamente incorrecto o incoherente.
- Inferencia fuera de PyTorch no documentada: sin formatos GGUF/Ollama documentados, no es trivial desplegarlo en servidores estándar.
- Arquitectura experimental y de autor único: no hay publicación revisada por pares en la información proporcionada, y el propio autor marca el model-index como `verified: false`.
- Sesgos: no se documenta análisis de sesgos; el corpus (CodeParrot) puede contener sesgos de código y datos de GitHub sin filtrado explícito en la ficha.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar los términos del dataset CodeParrot y del propio modelo antes de reutilizarlo.
- Advertencia de página de búsqueda: el único resultado de búsqueda web devuelto fue un listado de una tienda Lidl en Loriol-sur-Drôme, sin relación alguna con el modelo.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2-r6)
- [K2-L8-CODE (variante de rango 4)](https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2-k2)
- [SO-CODE (2 capas)](https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2)
- [L4-CODE (4 capas)](https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l4-none-norc-sr2)
- [L8-CODE (8 pozos)](https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l8-none-norc-sr2)
- [Colección del estudio de profundidad sobre código](https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-depth-on-code-6ae76925374cab20b1cb7d5e)
- [Notebook de diagnóstico (celda 6b-4) en el repositorio de notas](https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md#n-cell-6b-4)
- [Dataset CodeParrot clean (entrenamiento)](https://huggingface.co/datasets/codeparrot/codeparrot-clean-train)
- [Dataset CodeParrot clean (validación)](https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid)
