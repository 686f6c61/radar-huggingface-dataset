# logos42/mini-universe

## Resumen

Mini Universe (mini 宇宙) es un artefacto de investigación publicado por el usuario logos42 en Hugging Face. No es un modelo de lenguaje ni un transformer: es una tabla Q agregada de forma `(480, 6)` entrenada mediante Q-learning tabular para navegar por un simulador propio de múltiples agentes denominado "expanding lattice" (retícula en expansión). El único conjunto de parámetros aprendidos son 480 estados de rejilla multiplicados por 6 acciones posibles, compartidos entre todos los agentes del mundo simulado.

El modelo resuelve un problema muy acotado: aprender una política que lleve a un agente desde un estado inicial hasta una banda de frecuencia objetivo (la banda 10) dentro de un eje logarítmico de frecuencias que va de 1e-19 Hz a 1e81 Hz, dividido en 20 bandas de 5 décadas cada una. Las acciones disponibles son esperar, subir frecuencia, bajar frecuencia, expandir sub-espacio, expandir sub-espacios y refinar. El entrenamiento se realizó con Q-learning tabular con exploración UCB y annealing, durante 80.000 ticks con 1.024 entidades y semilla 0.

Su relevancia es la de un baseline reproducible y completamente interpretable, no la de un sistema de propósito general. El propio autor lo presenta explícitamente como "un artefacto honesto" y advierte de que no debe confundirse con inteligencia general: la evaluación reporta aprendizaje fuerte de la tarea y conservación perfecta de energía interna, pero transferencia negativa entre objetivos (interferencia catastrófica) y ausencia de estructura lingüística en las secuencias de acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (tabla Q agregada), no es un transformer ni un LLM |
| Parametros totales | 480 (tabla de forma 480 × 6: 80 estados × 6 acciones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; no es un modelo de secuencia) |
| Tipos de cuantizacion | no disponible (los pesos son enteros/flotantes de una tabla Q; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y `pytorch_model.bin` |

## Arquitectura y entrenamiento

El "mundo" es un simulador propio (v3.3) en el que cada agente ocupa una dirección en una retícula multi-capa y elige entre 6 acciones para navegar por un eje de frecuencia logarítmico dividido en 20 bandas (suelo 1e-19 Hz, techo 1e81 Hz, 5 décadas por banda). El aprendizaje es Q-learning tabular con exploración UCB y annealing, entrenado para alcanzar la banda de frecuencia objetivo (banda 10) y permanecer en ella. Los pesos publicados son la tabla Q `(480, 6)` promediada entre agentes y ponderada por conteos de visita.

No hay datos de preentrenamiento en el sentido habitual: no hay corpus de tokens, ni RLHF, ni DPO, ni decodificación especulativa. La innovación técnica, si cabe llamarla así, es la simplicidad extrema y la interpretabilidad total: la política completa cabe en una tabla de 2.880 valores y es inspeccionable celda a celda. El repositorio incluye el simulador (`pu12_v33.py`), el driver de entrenamiento/evaluación (`pu12_v33_mirror.py`) y un script de inferencia (`inference.py`) que evalúa de forma greedy si la política alcanza la banda objetivo.

## Capacidades

- Navegación a la banda de frecuencia objetivo (banda 10) dentro del simulador espejo, con permanencia en ella.
- Rollouts multi-agente con conservación perfecta de energía interna sobre la retícula en expansión.
- Reproducción de la dinámica de Q-learning tabular con exploración UCB a pequeña escala.
- No soporta tool calling ni function calling.
- No soporta agentes basados en lenguaje ni razonamiento multi-paso simbólico.
- No tiene capacidades multilingües ni procesamiento de lenguaje natural.
- No dispone de modo thinking, visión ni audio.
- No presenta estructura lingüística en las secuencias de acciones.

## Casos de uso

- Baseline de investigación en RL tabular: sirve como referencia reproducible y de bajo coste para comparar algoritmos de Q-learning con UCB en simuladores propios, gracias a que la tabla completa es inspeccionable.
- Docencia y divulgación de Q-learning: el artefacto permite mostrar de forma tangible cómo una tabla de 480 × 6 codifica una política completa y cómo se evalúa de forma greedy.
- Verificación de conservación de energía en simulaciones multi-agente: los rollouts del simulador espejo conservan energía interna de forma perfecta, lo que lo hace útil como caso de prueba de invariantes físicos.
- Estudio de interferencia catastrófica: el resultado negativo de transferencia entre bandas objetivo (plasticidad few-shot negativa) es un caso documentado para investigar olvido y transferencia en RL.
- Pruebas de reproducibilidad de pipelines de entrenamiento: los scripts `pu12_v33_mirror.py` e `inference.py` permiten regenerar el benchmark y validar entornos de ejecución con PyTorch en CPU.
- Prototipado de simuladores de retícula en expansión: el código del mundo (`pu12_v33.py`) puede reutilizarse como base para experimentos con múltiples agentes y acciones discretas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Benchmark espejo small-world | 0,62 / 1,0 | Aprendizaje fuerte de tarea y conservación perfecta de energía interna |
| Transferencia entre objetivos | Negativa | Plasticidad few-shot negativa; interferencia catastrófica |
| Estructura lingüística en acciones | Ausente | No se detecta estructura de nivel lingüístico |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es un LLM y no aplica.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; la tabla Q ocupa unos pocos kilobytes y el repositorio completo mide 0,0 GB.
- GPU recomendadas: no requiere GPU; el script de inferencia se ejecuta con `--device cpu`.
- Cabe en cualquier GPU de consumo e incluso en CPU sin problemas.
- Opciones de despliegue: ejecución directa con PyTorch (`pip install torch` y `python3 inference.py --goal-k 10 --device cpu`); no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no documentados; al tratarse de una búsqueda greedy sobre una tabla de 480 × 6, la latencia por paso es despreciable.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini Universe (logos42) | 480 (tabla Q 480 × 6) | no aplica | 0,62 / 1,0 en benchmark espejo propio | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros artefactos de RL tabular directamente comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa ni genera texto, por lo que no debe evaluarse con métricas de LLM.
- Transferencia negativa entre objetivos: la política entrenada para la banda 10 no generaliza a bandas no vistas y muestra interferencia catastrófica.
- Ausencia de estructura lingüística en las secuencias de acciones.
- No escala más allá de la única tabla compartida `(480, 6)`.
- Uso restringido al ámbito validado (simulador espejo); fuera de él, el comportamiento no está garantizado.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero la política puede fallar silenciosamente fuera del alcance validado.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Sesgos conocidos: no documentados; el artefacto es determinista dado el estado y la tabla.

## Enlaces

- Hugging Face: https://huggingface.co/logos42/mini-universe
- Repositorio fuente: https://github.com/logos-42/NODS
- Documentación complementaria en el repositorio: `current-status.md` y `log.md`
