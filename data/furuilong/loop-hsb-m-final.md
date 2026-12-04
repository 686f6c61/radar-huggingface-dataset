# FURUILONG/loop-hsb-m-final

## Resumen

Loop-HSB (loop-hsb-m-final) es un modelo de investigación de 4,09 millones de parámetros desarrollado por Ruilong Fu (FURUILONG) que explora la mejora recursiva de modelos minúsculos mediante razonamiento latente. Se trata de un Transformer recurrente de 2 capas con pesos compartidos (weight-tied), denominado LoopTRM, acoplado a una cabeza de lectura autorregresiva causal de 4 pasos que opera sobre un espacio de estados de registro Z16^4. El modelo no es un LLM de propósito general: está diseñado para ejecutar pequeños programas de una máquina virtual (un ISA básico con operaciones como ADDI) y predecir el estado final de los registros.

El modelo se entrena mediante un proceso de autoarranque (self-bootstrapping) sin verificador externo, partiendo de un checkpoint atómico base (loop-hsb-m0-atomic) y aplicando descomposición homomórfica heterogénea 2+2, supervisión latente en el punto medio y repetición de anclas atómicas al 30%. La propuesta central es el escalado de cómputo en tiempo de inferencia: la profundidad de recurrencia T es ajustable en inferencia gracias a embeddings sinusoidales de paso, de modo que un mismo conjunto de pesos puede ejecutarse más veces para intentar resolver problemas de mayor horizonte.

Su relevancia es fundamentalmente académica: demuestra que modelos de menos de 5 millones de parámetros pueden alcanzar un 98,7% de Exact Match en tareas de horizonte H=1 y un 29,2% en H=2, con degradación severa a partir de H=4. Es útil para investigadores interesados en Transformers recurrentes, razonamiento latente y cómputo adaptativo en tiempo de test, no para aplicaciones de producción de lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente de 2 capas con pesos compartidos (LoopTRM) + cabeza autorregresiva causal de 4 pasos sobre espacio Z16^4 |
| Parametros totales | 4.088.320 (4,088 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a un ISA de máquina virtual, no a lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

LoopTRM es un Transformer recurrente con pesos atados entre iteraciones: la misma capa de 2 niveles se aplica repetidamente sobre un estado latente, con profundidad de recurrencia T configurable en inferencia mediante embeddings sinusoidales de paso. La salida se produce a través de una cabeza autorregresiva causal de 4 pasos que decodifica el estado de los registros Z16^4. El modelo base (loop-hsb-m0-atomic) opera con horizonte H ≤ 1; el checkpoint final se obtiene mediante autoarranque sin verificador: descomposición homomórfica heterogénea 2+2 (π1, π2, π3, π4), supervisión latente en el punto medio y compilación Reset-to-M0 con repetición de anclas atómicas al 30%, generando 18.000 pseudoetiquetas por ronda. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset más allá de estas pseudoetiquetas.

La innovación principal es el escalado de cómputo en tiempo de test: al poder aumentar T en inferencia sin reentrenar, el modelo puede dedicar más recurrencias a problemas más difíciles. Según la model card, en modo single-pass con H=2 el rendimiento máximo se alcanza en T=6 con un 31,4% de Exact Match greedy. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Ejecución simbólica de programas de una máquina virtual básica (ISA con operaciones tipo ADDI) y predicción del estado final de registros.
- Razonamiento latente iterativo mediante recurrencia configurable en inferencia (profundidad T ajustable).
- Escalado de cómputo en tiempo de test sin reentrenamiento.
- Generación autorregresiva causal de 4 pasos sobre el espacio de estados de registro.
- Capacidad de generalización fuera de distribución limitada (H=4 OOD pass@64 del 5,8%).
- No soporta tool calling ni function calling en el sentido de los LLM.
- No soporta agentes multi-paso de propósito general.
- No tiene capacidades multilingües ni de visión, audio o texto libre.
- No dispone de modo thinking explícito con etiquetas think; el "razonamiento" es implícito en el estado latente recurrente.

## Casos de uso

- Investigación en Transformers recurrentes: permite estudiar cómo la profundidad de recurrencia T afecta a la precisión en tareas de horizonte creciente, con un modelo de 4 M de parámetros que cabe en cualquier GPU.
- Estudio de cómputo adaptativo en inferencia: sirve como banco de pruebas para comparar estrategias de asignación dinámica de pasos de recurrencia según la dificultad del problema.
- Experimentos de razonamiento latente: útil para analizar representaciones internas en el espacio Z16^4 y su relación con la corrección de la predicción final.
- Benchmark de autoarranque sin verificador: referencia reproducible para investigar entrenamiento iterativo con pseudoetiquetas y repetición de anclas.
- Docencia y prototipado rápido: al requerir solo torch, safetensors y huggingface_hub, se puede desplegar en un portátil para demostrar ejecución simbólica con modelos minúsculos.
- Validación de pipelines de exportación a Hugging Face: el módulo modeling_loophsb.py sirve como ejemplo de inferencia autocontenida sin clonar el repositorio.
- Pruebas de robustez OOD: útil para medir la caída de rendimiento al aumentar el horizonte H más allá del visto en entrenamiento.

## Benchmarks y rendimiento

Exact Match greedy single-pass, media ± desviación típica sobre 3 semillas (42, 43, 44), según la model card:

| Horizonte | H=1 | H=2 | H=4 | H=6 | H=8 | H=12 | H=16 |
|---|---|---|---|---|---|---|---|
| Exact Match (%) | 98,7 ± 0,8 | 29,2 ± 2,0 | 0,7 ± 0,3 | 0,2 ± 0,1 | 0,0 ± 0,0 | 0,0 ± 0,0 | 0,1 ± 0,1 |

Expansión de soporte con τ = 0,7: H=2 pass@64 = 60,5 ± 5,8%; OOD H=4 pass@64 = 5,8 ± 2,1%. En modo single-pass con H=2, el pico se alcanza en T=6 con 31,4% de Exact Match greedy. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (4,09 M de parámetros), por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquiera; no requiere A100, H100 ni RTX 4090. Una GTX 1050 o una iGPU son suficientes.
- Cabe en cualquier GPU consumer y en Raspberry Pi / CPU.
- Opciones de despliegue: inferencia nativa en PyTorch mediante modeling_loophsb.py o el repositorio GitHub; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, la latencia esperada es de milisegundos en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loop-HSB (loop-hsb-m-final) | 4,09 M | no disponible | Ejecución simbólica de ISA, razonamiento latente | MIT | Hugging Face + GitHub |
| loop-hsb-m0-atomic (checkpoint base del mismo autor) | no disponible | no disponible | Horizonte H ≤ 1 | MIT | Hugging Face |
| Modelos de razonamiento latente tipo Coconut / recurrentes de investigación | variable | no disponible | Razonamiento latente | variable | según publicación |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoría en la información proporcionada; la comparativa con alternativas externas se marca como no disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre ni mantiene conversaciones; su dominio es un ISA de máquina virtual concreto.
- Degradación severa del rendimiento fuera de distribución: Exact Match cae del 98,7% en H=1 al 29,2% en H=2 y por debajo del 1% a partir de H=4.
- Riesgo de alucinación en la predicción de registros cuando el horizonte supera el visto en entrenamiento; el pass@64 OOD en H=4 es solo del 5,8%.
- Sin datos publicados sobre sesgos, ya que no procesa lenguaje natural.
- Limitaciones de idioma: no aplica; no se documentan idiomas soportados.
- Licencia MIT permite uso comercial, pero el modelo no está pensado para producción de lenguaje natural; su uso comercial realista es muy limitado.
- Dependencia de un módulo de inferencia propio (modeling_loophsb.py) y de un ISA específico; no es compatible con APIs estándar de Transformers.
- Sin soporte documentado de cuantización, tool calling ni despliegue en servidores de inferencia estándar.
- Modelo de investigación con 0 descargas y 0 likes en el momento de la ficha; sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/FURUILONG/loop-hsb-m-final
- Checkpoint base: https://huggingface.co/FURUILONG/loop-hsb-m0-atomic
- Repositorio de código: https://github.com/furuilon/loop-hsb
- Paper: https://github.com/furuilon/loop-hsb/blob/main/paper/main.pdf
- Colección: https://huggingface.co/collections/FURUILONG/loop-hsb-6b1148a9c63501f263a6ab1d
