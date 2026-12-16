# labos-halo/gemma-4-26b-a4b-lab-os-merged

## Resumen

Lab OS es un ajuste fino (LoRA fusionado a BF16) de `google/gemma-4-26B-A4B-it` desarrollado por labos-halo para la categoría `ft-gemma` de la White Circle Halo Competition. El modelo está especializado en simulación de control de instrumentación científica (criostato, potenciostato, CSTR, HPLC, ScreenCheck y Manual2Driver), donde el agente debe emitir llamadas a herramientas, interpretar las respuestas del simulador y recuperarse de estados transitorios antes de medir o actuar.

El ajuste se realizó con LoRA en el framework Halo y se publica como merge en BF16. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token, lo que permite inferencia con un coste computacional cercano al de un modelo de 4B. La relevancia práctica está en el uso de tool calling multi-paso y razonamiento con realimentación de herramientas en dominios de laboratorio simulado, un escenario poco cubierto por los ajustes públicos habituales.

Los resultados publicados por el autor muestran una mejora sustancial frente al modelo base en las seis suites del simulador (0,6826 frente a 0,0176 en la media de cinco ejecuciones emparejadas), aunque todas las evaluaciones son internas del equipo y no proceden de un organizador externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Gemma 4 |
| Parametros totales | 26B (según model card) |
| Parametros activos | ~4B por token (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el merge publicado está en BF16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (merge BF16; el repositorio ocupa 258,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer MoE de 26B parámetros totales con unos 4B activos por token. Sobre esa base se aplicó un ajuste LoRA en el framework Halo (repositorio `whitecircle/halo`) para la categoría `ft-gemma` de la competición. El resultado se fusionó a BF16 y se publicó como checkpoint evaluado, con una revisión inmutable (`c49843852322be6d949a8776e828b69ac75f7274`) destinada a la reproducción.

El entrenamiento se centró en seis dominios de simulación: criostato, potenciostato, CSTR, HPLC, ScreenCheck y Manual2Driver. En Manual2Driver el modelo debe escribir un driver a partir de un manual sintético. En el criostato, el ajuste enseña al modelo a releer la temperatura antes de medir, ya que un comando puede tener éxito antes de que la muestra alcance la temperatura objetivo. No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. Tampoco se documentan innovaciones de decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling y function calling, con parser específico `gemma4` en vLLM (`--enable-auto-tool-choice --tool-call-parser gemma4`).
- Razonamiento multi-paso con realimentación de herramientas: el modelo debe comprobar respuestas del simulador y recuperarse de estados transitorios antes de actuar.
- Control de instrumentación simulada en seis suites: criostato, potenciostato, CSTR, HPLC, ScreenCheck y Manual2Driver.
- Escritura de drivers a partir de manuales sintéticos (suite Manual2Driver).
- Capacidad multilingüe limitada al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre tool calling en agentes: el modelo sirve para estudiar cómo un LLM emite llamadas a herramientas, interpreta sus respuestas y se recupera de errores en un entorno simulado reproducible.
- Evaluación de robustez ante instrucciones reformuladas: el panel de 24 pares con instrucciones de apertura reescritas y mundos de simulación distintos permite medir la generalización del ajuste frente al modelo base.
- Reproducción de experimentos de ajuste LoRA sobre Gemma 4: el repositorio incluye revisión inmutable, comandos de vLLM y scripts de replay, lo que facilita replicar la evaluación emparejada.
- Desarrollo de protocolos de laboratorio simulados: las suites de criostato, potenciostato, CSTR y HPLC permiten entrenar y comparar agentes que ejecutan secuencias de comandos instrumentales antes de trasladarlos a entornos reales.
- Generación de código de control a partir de documentación: la suite Manual2Driver evalúa la capacidad de escribir un driver desde un manual sintético, aplicable a la creación asistida de adaptadores para equipos.
- Replay de episodios sin GPU: el comando `python -m projects.lab_os_halo.demo replay lab-night --cast replay-lab-night.json` permite reproducir seis episodios grabados con Python 3.10 o superior, útil para depurar agentes y comparar trayectorias sin cargar los pesos.

## Benchmarks y rendimiento

Los datos publicados son puntuaciones medias de tarea en escala 0 a 1 (no tasas de aprobado), obtenidas por el equipo del autor:

| Evaluación | Stock (Gemma 4 26B-A4B-it) | Tuned (Lab OS) | Ganancia emparejada |
|---|---:|---:|---:|
| Media de seis suites (5 ejecuciones emparejadas) | 0,017555 | 0,682576 | +0,665022 |
| Media sin ScreenCheck | 0,021066 | 0,635758 | no disponible |
| Panel de 24 pares con instrucciones reescritas (merge BF16 fijado) | 0,0072 | 0,6315 | +0,6244 (IC 95 % [+0,5298, +0,7049]) |
| 72 pares con tres semillas nuevas | 0,007507 | 0,676065 | +0,668558 (IC 95 % [+0,623843, +0,709865]) |
| Manual2Driver (media tuned) | no disponible | 0,291776 | no disponible |

Notas del autor: las cinco ejecuciones emparejadas usaron los mismos 72 casos por brazo en los índices 0 a 2, y los índices 0 a 8 se emplearon para selección de checkpoint, por lo que las repeticiones miden repetibilidad sobre casos reutilizados. En Manual2Driver, sobre 144 pares de ejecución en los dos ensayos, la mediana de intentos fue de 60 para el modelo base y 23 para el ajustado. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 258,1 GB y el merge se publica en BF16, pero no se documenta el ajuste de memoria en GPU.
- GPU recomendadas: no disponible. El autor indica que le gustaría ejecutarlo en un ordenador pequeño in situ, pero no ha medido el ajuste de memoria ni la latencia en ese entorno.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con `--dtype bfloat16`, `--enable-auto-tool-choice` y `--tool-call-parser gemma4`; el lanzador del simulador (`projects/lab_os_halo/demo/launch.sh`) sirve el checkpoint fijado con vLLM para las seis estaciones. No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lab OS (gemma-4-26b-a4b-lab-os-merged) | 26B totales, ~4B activos | no disponible | 0,6826 de media en seis suites (evaluación interna) | apache-2.0 | Hugging Face, revisión inmutable |
| Gemma 4 26B-A4B-it (base) | 26B totales, ~4B activos | no disponible | 0,0176 de media en seis suites | no disponible en esta ficha | Hugging Face |
| Otros ajustes de la competición `ft-gemma` | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente al modelo base. No se han publicado resultados de otros participantes ni de modelos alternativos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Todos los instrumentos, datos y replays son simulados; no se usó hardware real. El autor desaconseja explícitamente el uso para control físico, trabajo clínico u operación desatendida.
- Riesgo de alucinación en la emisión de comandos y en la interpretación de respuestas del simulador; el ajuste reduce la tasa de intentos en Manual2Driver (mediana de 60 a 23), pero la media tuned en esa suite es la más baja (0,291776).
- Las evaluaciones son puntuaciones del equipo, no resultados del organizador, y se obtuvieron sobre casos reutilizados; el panel de 24 pares con instrucciones reescritas no tiene comando público para reproducirlo exactamente.
- Un grader reservado de ScreenCheck informó revisiones de ejemplos en un corpus ancestro; no se sabe qué ejemplos revisados vio el modelo.
- La comprobación de coincidencia exacta de texto no establece novedad semántica ni ausencia de esos casos en el pretraining.
- La ruta de puntuación emparejada (`eval_command.py`) ejecuta programas de Manual2Driver sin confinamiento por caso de sistema de ficheros y red; debe ejecutarse en un entorno desechable sin credenciales ni montajes sensibles.
- El modelo está entrenado y documentado solo en inglés.
- La licencia es apache-2.0, pero no se detallan restricciones adicionales del modelo base Gemma 4 en la información disponible.
- No se han medido ajuste de memoria ni latencia en el ordenador pequeño in situ que menciona el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/labos-halo/gemma-4-26b-a4b-lab-os-merged
- Revisión inmutable evaluada: https://huggingface.co/labos-halo/gemma-4-26b-a4b-lab-os-merged/tree/c49843852322be6d949a8776e828b69ac75f7274
- Dataset de evaluación con instrucciones reescritas: https://huggingface.co/datasets/labos-halo/lab-os-eval-reworded/tree/ea2a0adc9eec660b15954e1b42e520501f19291f
- Writeup del autor: https://labos-halo-lab-os.static.hf.space/writeup.html
- Página de reproducción: https://labos-halo-lab-os.static.hf.space/reproduce.html#command
- Resultados con semilla nueva: https://labos-halo-lab-os.static.hf.space/results.html#new-seed
- Framework Halo: https://github.com/whitecircle/halo
- Checkout de Lab OS (commit fijado): https://github.com/aktanazat/halo/tree/861c7d46a6fa21cfcff1a4e5808dddeb1a2ff238
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
