# AndZHONG/agentic-data-curation

## Resumen

`AndZHONG/agentic-data-curation` es un repositorio de checkpoints de robótica y aprendizaje por imitación publicado por el usuario AndZHONG, asociado al proyecto Agentic Data Curation. No se trata de un modelo de lenguaje generativo, sino de un conjunto de pesos de una política de control robótico basada en un BC-Transformer (Behavior Cloning Transformer) de robomimic, entrenada sobre el entorno MimicGen Threading D1. El repositorio incluye tres variantes entrenadas con distintos conjuntos de datos (benchmark_data, initial_code y final_code), cada una con su checkpoint `model_epoch_2000.pth` y los resultados de evaluación en escenas held-out.

El propósito del repositorio es documentar y reproducir el efecto de la curación de datos (data curation) sobre el rendimiento de una política de imitación: los tres checkpoints difieren únicamente en los datos de entrenamiento empleados, lo que permite comparar directamente el impacto de la selección de demostraciones. La variante `final_code`, entrenada con 866 demostraciones, alcanza un 90,5 % de éxito en 200 escenas held-out, frente al 41,5 % de la variante con datos publicados (1.000 demos) y el 29,5 % de la variante inicial (989 demos).

La relevancia actual reside en que demuestra, con un protocolo reproducible y código abierto bajo licencia MIT, que la curación agéntica de datos puede multiplicar por más de dos el éxito de una política BC-Transformer en tareas de manipulación robótica, con menos demostraciones. El tamaño del repositorio es de 0,2 GB y el pipeline declarado en Hugging Face es `robotics`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BC-Transformer (robomimic, receta oficial) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de imitación por observación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch); checkpoints `model_epoch_2000.pth` |
| Tarea / entorno | MimicGen Threading D1 (`mimicgen_threading_bctransformer`) |
| Pasos de entrenamiento | 200.000 (epoch 2000, seed 101, último checkpoint) |
| Tamaño del repositorio | 0,2 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La política es un BC-Transformer de robomimic, entrenado con la receta oficial de behavior cloning durante 200.000 pasos, con semilla 101, y se publica el último checkpoint (`model_epoch_2000.pth`). El entrenamiento se realiza sobre el entorno MimicGen Threading D1, una tarea de manipulación que requiere insertar un hilo o cable a través de un orificio, con variaciones de escena generadas automáticamente.

Se publican tres variantes que comparten arquitectura, hiperparámetros y semilla, y difieren solo en el conjunto de datos de entrenamiento:

| Carpeta | Datos de entrenamiento | Éxito held-out (200 escenas) |
|---|---|---:|
| `mimicgen_threading_bctransformer/benchmark_data` | Datos publicados de MimicGen Threading D1 (1.000 demos) | 41,5 % |
| `mimicgen_threading_bctransformer/initial_code` | Datos de código inicial (989 demos) | 29,5 % |
| `mimicgen_threading_bctransformer/final_code` | Datos de código final (866 demos) | 90,5 % |

La innovación técnica destacable no está en la arquitectura de la red, sino en el procedimiento de curación de datos: la variante `final_code` emplea menos demostraciones (866 frente a 1.000) y obtiene un éxito de 90,5 % frente al 41,5 % de los datos publicados, lo que sugiere que la calidad y la selección de las trayectorias pesan más que el volumen bruto en este régimen de imitación.

## Capacidades

- Control robótico por imitación en la tarea MimicGen Threading D1 (inserción de hilo/cable).
- Política de behavior cloning basada en transformer que mapea observaciones a acciones.
- Evaluación reproducible mediante `scripts/eval.py --split heldout`, con resultados guardados en `heldout.json`.
- Tres checkpoints comparables para estudiar el efecto de la curación de datos.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbólico, no soporta tool calling, agentes conversacionales ni capacidades multilingües.
- No dispone de visión general ni audio; la percepción se limita a las observaciones del entorno robomimic/MimicGen.

## Casos de uso

- Reproducción de experimentos de curación de datos: usar los tres checkpoints con `scripts/eval.py --split heldout` para verificar la diferencia de éxito (41,5 % vs 29,5 % vs 90,5 %) y validar el pipeline de selección de demostraciones.
- Investigación en aprendizaje por imitación: emplear la variante `final_code` como línea base fuerte (90,5 %) frente a la cual medir nuevas estrategias de filtrado, aumento o síntesis de datos.
- Desarrollo de políticas para manipulación de precisión: integrar el checkpoint en un bucle de control robomimic para tareas de inserción de cable, donde la política actúa sobre observaciones del entorno.
- Estudio de eficiencia de datos: comparar el rendimiento con 866 demos curadas frente a 1.000 demos publicadas para justificar presupuestos de recogida de datos en laboratorio.
- Evaluación de robustez en escenas held-out: ejecutar la evaluación sobre 200 escenas generadas por MimicGen para medir generalización a variaciones de posición y geometría.
- Docencia y formación en robótica: usar el repositorio como ejemplo completo y reproducible de un flujo robomimic (entrenamiento, checkpoints, script de evaluación y resultados) bajo licencia MIT.
- Auditoría de metodología de curación: analizar los datos de demostración asociados (`AndZHONG/agentic-data-curation-demos`) para entender qué trayectorias se descartaron entre `initial_code` y `final_code`.

## Benchmarks y rendimiento

Los únicos resultados disponibles son las tasas de éxito held-out sobre 200 escenas, publicadas en la model card:

| Variante | Datos de entrenamiento | Demos | Éxito held-out |
|---|---|---:|---:|
| `benchmark_data` | MimicGen Threading D1 publicado | 1.000 | 41,5 % |
| `initial_code` | Código inicial | 989 | 29,5 % |
| `final_code` | Código final | 866 | 90,5 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio (0,2 GB) incluye los tres checkpoints, por lo que cada uno ocupa previsiblemente decenas de MB, pero no se especifica la arquitectura exacta ni el coste de memoria.
- GPU recomendadas: no disponible. Al ser una política BC-Transformer de robomimic, es esperable que funcione en GPU consumer, pero no se confirma en la documentación.
- Compatibilidad con GPU consumer: no disponible de forma explícita.
- Opciones de despliegue: evaluación mediante `scripts/eval.py` del repositorio de GitHub del proyecto, con PyTorch y robomimic; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Datos / entrenamiento | Éxito held-out | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| `final_code` (este repo) | BC-Transformer, MimicGen Threading D1 | 866 demos curadas, 200k pasos | 90,5 % | MIT | Hugging Face |
| `benchmark_data` (este repo) | BC-Transformer, MimicGen Threading D1 | 1.000 demos publicadas, 200k pasos | 41,5 % | MIT | Hugging Face |
| `initial_code` (este repo) | BC-Transformer, MimicGen Threading D1 | 989 demos iniciales, 200k pasos | 29,5 % | MIT | Hugging Face |

No se dispone de información sobre otros modelos comparables externos (por ejemplo, políticas de robomimic publicadas por terceros) en la búsqueda web realizada; la única fuente adicional encontrada fue una página genérica de Google Drive sin relación con el proyecto.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal; sus etiquetas y pipeline (`robotics`) lo sitúan exclusivamente en control robótico.
- Los resultados (41,5 %, 29,5 %, 90,5 %) corresponden a un único entorno (MimicGen Threading D1), una única semilla (101) y un único checkpoint final (epoch 2000); no hay intervalos de confianza ni repeticiones por semilla en la información disponible.
- La evaluación se realiza sobre 200 escenas held-out generadas por MimicGen; el rendimiento en un robot físico real no está documentado.
- No se especifican sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no procesa lenguaje natural.
- La licencia MIT permite uso comercial y modificación, pero el usuario debe verificar las licencias de robomimic, MimicGen y los datos de demostración asociados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.
- La fecha de creación indicada (2026-12-18) y la ausencia de documentación adicional limitan la verificación de la procedencia exacta de los datos de `initial_code` y `final_code`.
- No se proporcionan requisitos de hardware ni instrucciones de instalación más allá del comando de evaluación; la reproducibilidad depende del repositorio de GitHub del proyecto.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/AndZHONG/agentic-data-curation
- Dataset de demostraciones: https://huggingface.co/datasets/AndZHONG/agentic-data-curation-demos
- Repositorio de GitHub del proyecto: https://github.com/YolandaXZhu/agentic-data-curation
- Resultado de búsqueda web sin relación con el proyecto: https://workspace.google.com/products/drive/
