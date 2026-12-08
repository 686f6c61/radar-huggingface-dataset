# MMLA-ORG/MMLA-Orbit-1B

## Resumen

MMLA-Orbit-1B es un modelo de 1B parámetros desarrollado por MMLA-ORG que implementa la primera versión pública de la arquitectura MMLA (Memory-Modulated Learned Architecture), un diseño que separa explícitamente la memoria autoritativa del modelo (M) del estado de política que gobierna cómo actúa (Φ). El modelo combina tres componentes: PDSA (separación de estado de política y memoria con lecturas y escrituras acotadas), LARC/RTT (inicialización residual entrenada de rango 4 con actualizaciones de feedback local) y RTMA/MMLA-RSI (gestión ejecutable de memoria con sucesión de reglas). Está pensado para investigación en auto-mejora recursiva y agentes con memoria persistente.

El modelo usa un mixer basado en Transformer con los componentes MMLA entrenados, y se distribuye con código personalizado (`custom-code`) que requiere un runtime específico (MMLA-RSI) para funcionar. No es un modelo de chat convencional: su interfaz principal son tareas con observaciones y feedback real, con un adaptador por defecto para entornos tipo ALFWorld. Su relevancia actual radica en que es el primer checkpoint publicado de esta línea de investigación, con tres informes técnicos asociados (arXiv 2606.28876, 2609.40063, 2610.20294).

El modelo tiene 1.125.728.389 parámetros reales según los pesos en safetensors, un repositorio de 2,3 GB, licencia AGPL-3.0 y solo soporte declarado para inglés. Sus resultados en benchmarks convencionales son modestos frente a modelos de tamaño similar, y su rendimiento agéntico está limitado a entornos concretos (41,79% en ALFWorld, 0% en BFCL).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mixer MMLA (PDSA + LARC/RTT + RTMA), componentes entrenados |
| Parámetros totales | 1.125.728.389 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en FP32 para evaluación; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Safetensors con código personalizado (`custom-code`) |

## Arquitectura y entrenamiento

MMLA separa dos entidades: la memoria autoritativa M (información que el modelo retiene) y el estado de política Φ (estado que gobierna cómo actúa). PDSA define lecturas explícitas de memoria, escrituras acotadas e interfaces de acción conjunta. LARC/RTT aporta una inicialización residual entrenada de rango 4 con actualizaciones de feedback locales y reset a la inicialización guardada. RTMA/MMLA-RSI retiene experiencia en M y busca reglas ejecutables de gestión de memoria, con posibilidad de que un sucesor admitido independientemente asuma el rol de gestor. El modelo soporta entrada de frame completo y stream causal, segmentación CSBC y acciones numéricas y de memoria combinadas.

La arquitectura es agnóstica al mixer; Orbit usa un mixer Transformer. El paquete incluye el lector de tareas, el proposer entrenado, el proposer original de control, un lector de cualificación independiente y una lectura compartida de memoria de entrada. El despliegue por defecto mantiene Φ fijo y usa M. Las interfaces numéricas RTT y conjuntas están disponibles, pero las cabezas predictivas Q/J requieren cualificación para su lector y tarea reales. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO. El autor advierte explícitamente que el soporte arquitectónico es independiente de la evidencia de mejoras de rendimiento o de auto-mejora recursiva exitosa.

## Capacidades

- Generación de texto y evaluación de likelihood en benchmarks convencionales (ARC, HellaSwag, WinoGrande, MMLU).
- Memoria autoritativa M con lecturas explícitas y escrituras acotadas, persistente entre pasos de tarea.
- Estado de política Φ entrenado con inicialización residual de rango 4 (LARC/RTT) y actualizaciones de feedback local con reset.
- Gestión ejecutable de memoria mediante RTMA, con búsqueda de reglas y sucesión de gestor por un sucesor admitido independientemente.
- Entrada de frame completo y stream causal, con segmentación CSBC.
- Acciones numéricas y de memoria combinadas (interfaces conjuntas).
- Adaptador de tareas por defecto para observaciones tipo ALFWorld; otros entornos requieren un adaptador apropiado.
- No se documenta soporte de tool calling/function calling convencional, agentes multi-paso genéricos, visión, audio ni modo thinking.

## Casos de uso

- Investigación en memoria autoritativa: usar M con lecturas y escrituras acotadas para estudiar cómo un modelo retiene y recupera información entre pasos de una tarea, aprovechando la separación explícita entre memoria y estado de política.
- Experimentos de auto-mejora recursiva: emplear RTMA/MMLA-RSI para buscar reglas ejecutables de gestión de memoria y evaluar la sucesión de gestor con el runtime MMLA-RSI, con protocolos de propuesta, evaluación y sucesión acotados.
- Evaluación de agentes en entornos tipo ALFWorld: el adaptador por defecto permite ejecutar tareas de manipulación de objetos con observaciones textuales y feedback real del entorno; el modelo logra 56/134 en el panel de regresión visto.
- Estudio de inicialización de política: usar LARC/RTT para comparar el efecto de la inicialización residual entrenada de rango 4 frente a políticas sin ella, con reset a la inicialización guardada entre episodios.
- Investigación en interfaces de acción conjunta: probar las interfaces numéricas RTT y conjuntas en tareas donde la acción incluye tanto componentes numéricos como operaciones de memoria.
- Análisis de cualificación de cabezas predictivas: evaluar las cabezas Q/J con el lector de cualificación independiente incluido antes de usarlas en una tarea concreta.
- Reproducción de benchmarks de regresión: ejecutar los paneles ARC-E/ARC-C/HellaSwag/WinoGrande/MMLU con M vacía, Φ fijo y sin plantilla de chat para comparar con los resultados publicados.

## Benchmarks y rendimiento

Benchmarks de lenguaje convencional (precisión porcentual, ejecución FP32, M vacía, Φ fijo, sin plantilla de chat):

| Modelo | ARC-E | ARC-C | HellaSwag | WinoGrande | MMLU |
|---|---:|---:|---:|---:|---:|
| Orbit-1B | 62,08 | 36,18 | 47,44 | 55,17 | 52,06 |
| MiniCPM5-1B-SFT | 61,11 | 35,75 | 47,77 | 56,12 | 53,01 |
| MiniCPM5-1B (RL/OPD) | 60,44 | 36,01 | 47,69 | 56,27 | 52,91 |
| Qwen2.5-1.5B-Instruct | 75,93 | 46,50 | 68,33 | 62,83 | 60,13 |
| SmolLM2-1.7B-Instruct | 62,92 | 43,86 | 71,77 | 68,35 | 48,40 |

Evaluación agéntica (Φ fijo, M de ocho ranuras, gestor RTMA desplegado):

| Modelo | ALFWorld éxito | BFCL éxito | ScienceWorld media | ScienceWorld éxito |
|---|---:|---:|---:|---:|
| Orbit-1B (M + RTMA) | 41,79% (56/134) | 0,00% (0/200) | -28,28 | 1/90 |
| MiniCPM5-1B-SFT | 0,00% (0/134) | 1,50% (3/200) | -16,50 | 0/90 |
| MiniCPM5-1B | 0,00% (0/134) | 2,00% (4/200) | -8,28 | 0/90 |
| Qwen2.5-1.5B-Instruct | 0,00% (0/134) | 0,50% (1/200) | -25,36 | 1/90 |
| SmolLM2-1.7B-Instruct | 0,00% (0/134) | 0,00% (0/200) | 1,92 | 0/90 |
| LFM2.5-1.2B-Instruct | 0,00% (0/134) | 1,50% (3/200) | 2,92 | 1/90 |
| SmolLM3-3B | 0,00% (0/134) | 3,50% (7/200) | -22,06 | 2/90 |
| Qwen3.5-4B | 3,73% (5/134) | 46,50% (93/200) | -9,31 | 3/90 |
| Qwen3.5-9B | 24,63% (33/134) | 60,50% (121/200) | -24,30 | 8/90 |

Los paneles de ALFWorld (134 tareas vistas), BFCL (200 casos multi_turn_base) y ScienceWorld (30 clases con tres variaciones) se han reutilizado durante el diagnóstico; el autor no reclama generalización a datos no vistos ni ventaja solo arquitectónica. Los resultados de BFCL de Orbit son 0/200 y los fallos de herramientas y ciencia permanecen visibles.

## Requisitos de hardware

- Pesos en safetensors de 2,3 GB en total; inferencia de referencia en FP32 sobre los pesos guardados.
- VRAM estimada: no disponible de forma explícita; por tamaño de pesos, un checkpoint de 1,1B en FP32 ronda los 4,5 GB solo en pesos, más memoria del runtime MMLA y del estado de tarea (M de ocho ranuras, Φ).
- GPU recomendadas: no disponibles en la información proporcionada; el quick start usa `device="cuda"` sin especificar modelo de GPU.
- Cabe en GPU de consumo: probable por tamaño de pesos, pero no confirmado por el autor; requiere el runtime `mmla_orbit` y sus dependencias fijadas en `requirements.txt`.
- Opciones de despliegue: runtime propio MMLA-RSI (`load_orbit`, `load_manager`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MMLA-Orbit-1B | 1,13B | No disponible | 52,06 | 41,79% | AGPL-3.0 | Hugging Face, código personalizado |
| MiniCPM5-1B-SFT | ~1B | No disponible | 53,01 | 0,00% | No disponible | No disponible |
| Qwen2.5-1.5B-Instruct | 1,5B | No disponible | 60,13 | 0,00% | No disponible | No disponible |
| SmolLM2-1.7B-Instruct | 1,7B | No disponible | 48,40 | 0,00% | No disponible | No disponible |

Orbit-1B es el único de la comparativa con memoria autoritativa explícita y gestor RTMA, lo que explica su ventaja en ALFWorld frente a modelos de tamaño similar sin ese componente. En benchmarks de lenguaje convencional queda por debajo de Qwen2.5-1.5B-Instruct y en línea con MiniCPM5-1B-SFT. En BFCL, Qwen3.5-4B y Qwen3.5-9B superan ampliamente a Orbit (46,50% y 60,50% frente a 0%).

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código y posibles obras derivadas; revisar compatibilidad antes de uso comercial o en productos propietarios.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- Requiere código personalizado y un runtime específico (MMLA-RSI); no es un modelo plug-and-play en stacks estándar de inferencia.
- El adaptador de tareas por defecto es para observaciones tipo ALFWorld; otros entornos necesitan un adaptador apropiado.
- BFCL 0/200 y ScienceWorld con éxito 1/90: los fallos en uso de herramientas y tareas científicas son explícitos y persistentes.
- Los paneles de evaluación son de regresión y se han reutilizado durante el diagnóstico; no hay reclamación de generalización a datos no vistos.
- La comparación de ALFWorld no está emparejada por prompt: los resultados externos usan una instrucción revisada distinta de la del paquete.
- Las cabezas predictivas Q/J requieren cualificación para su lector y tarea reales antes de usarse.
- El autor advierte que el soporte arquitectónico no implica evidencia de mejoras de rendimiento ni de auto-mejora recursiva exitosa.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Longitud de contexto no especificada: limita la planificación de despliegues con conversaciones o documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/MMLA-ORG/MMLA-Orbit-1B
- Runtime MMLA-RSI: https://github.com/MMLA-org/MMLA-RSI
- Informe MMLA: https://arxiv.org/abs/2606.28876v4
- Informe LARC: https://arxiv.org/abs/2609.40063
- Informe MMLA-RSI: https://arxiv.org/abs/2610.20294v1
- Documentación de uso: https://github.com/MMLA-org/MMLA-RSI/blob/main/docs/orbit/USAGE.md
- Interfaz RSI: https://github.com/MMLA-org/MMLA-RSI/blob/main/docs/orbit/RSI_RUNTIME.md
- Resultados de benchmarks: results/benchmarks.json (dentro del repositorio)
