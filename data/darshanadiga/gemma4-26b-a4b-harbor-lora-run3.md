# DarshanAdiga/gemma4-26b-a4b-harbor-lora-run3

## Resumen

`gemma4-26b-a4b-harbor-lora-run3` es un adaptador LoRA de PEFT entrenado sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer con mezcla de expertos (MoE) de 26.000 millones de parametros totales y 4.000 millones activos por token, segun la nomenclatura del identificador. Lo desarrolla DarshanAdiga (equipo MenInBlack) en el contexto de la competicion White Circle Halo, pista `ft-gemma`, y su objetivo es convertir el modelo base en un agente de terminal capaz de resolver tareas de codigo mediante llamadas a herramientas.

El adaptador se ha entrenado con GRPO asincrono en linea usando Halo 1.3.0 y el entorno `halo-harbor-env`, partiendo del modelo base y con una funcion de recompensa redisenada que penaliza el numero de llamadas a herramientas, los tokens consumidos y los errores de herramienta. El resultado es un checkpoint intermedio (paso 5 de 10) de un entrenamiento que se detuvo al alcanzar el limite de 4 horas, y que el propio autor declara como no evaluado sobre el conjunto de tareas reservado.

Su relevancia es fundamentalmente metodologica y de trazabilidad: documenta un intento de ajuste fino con RL sobre un modelo MoE de gran tamano con los expertos congelados, y publica las metricas de las rollouts de entrenamiento. No es un modelo listo para produccion ni un artefacto con rendimiento validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE `google/gemma-4-26B-A4B-it` |
| Parametros totales | 26B en el modelo base; adaptador LoRA de ~74M parametros entrenables |
| Parametros activos | 4B en el modelo base (MoE, segun nomenclatura A4B) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 64 y alpha 128 sobre las proyecciones de atencion q/k/v/o y sobre el MLP denso del modelo base. Los expertos de la mezcla (MoE) permanecen congelados, de modo que solo se actualizan aproximadamente 74 millones de parametros. El entrenamiento usa GRPO asincrono en linea con la libreria Halo 1.3.0 y el entorno `halo-harbor-env`, con escalado de ventaja por grupo (suelo de 0.05), coeficiente KL beta 0.04, tasa de aprendizaje 5e-5, un pool de 76 tareas y un limite de 2.048 tokens de razonamiento (etiquetas think).

La funcion de recompensa combina la resolucion de la tarea con penalizaciones: `solved · (1 + 0.3·(1 − calls/30)) − 0.15·min(1, tokens/32768)·[solved] − 0.02·tool errors`. El autor reporta que el ajuste de recompensa funciono: los grupos con todas las respuestas correctas concentraron el 13 % de la masa de ventaja, frente al 2-3 % de las ejecuciones 1 y 2. La norma de la actualizacion en atencion (‖ΔW‖) fue de 0.034 tras 5 pasos, 2,8 veces la de la ejecucion 2 tras 13 pasos. El entrenamiento se detuvo al alcanzar el limite de 4 horas tras 9 de los 10 pasos previstos, antes de la comprobacion de continuidad, y este es el ultimo checkpoint guardado (paso 5).

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Gemma 4, con modo de razonamiento acotado a 2.048 tokens durante el entrenamiento (etiquetas think).
- Agente de terminal: el adaptador esta entrenado para resolver tareas mediante llamadas a herramientas en un entorno tipo Harbor.
- Uso de herramientas (tool calling) como eje central del entrenamiento, con recompensa que penaliza el exceso de llamadas y los errores de herramienta.
- Razonamiento multi-paso orientado a tareas de codigo y resolucion de problemas en terminal.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en RL para agentes: el adaptador y su receta (configuracion YAML publicada) sirven como referencia reproducible para experimentar con GRPO sobre modelos MoE con expertos congelados.
- Analisis de funciones de recompensa: el cambio en la distribucion de ventajas (del 2-3 % al 13 % en grupos con todo correcto) permite estudiar como el diseno de recompensa afecta al aprendizaje en tareas de agente.
- Punto de partida para ajuste fino posterior: al ser un checkpoint intermedio con licencia Gemma, puede servir de inicializacion para entrenamientos mas largos o con mayor presupuesto de computo.
- Evaluacion comparativa de adaptadores: util para contrastar el efecto de distintas recetas (SFT frente a GRPO) sobre el mismo modelo base en tareas de terminal.
- Docencia y divulgacion: ejemplo realista de un entrenamiento que no converge a mejoras medibles, util para explicar la diferencia entre curvas de entrenamiento y rendimiento real.
- Reproduccion de experimentos: el dataset de rollouts `DarshanAdiga/halo-ftgemma-runs` permite reanalizar las trayectorias sin reejecutar el entrenamiento.

## Benchmarks y rendimiento

El autor no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Si reporta comparaciones contra el modelo base sobre las mismas tareas, a partir de las rollouts de los pasos 5 a 9:

| Metrica (frente al modelo base) | Diferencia | Intervalo |
|---|---|---|
| Tasa de resolucion | −2 puntos | [−15, +10] |
| Llamadas a herramienta en tareas resueltas | +1,6 | [−0,5, +3,9] |
| Tokens en tareas resueltas | +1.370 | [−240, +3.030] |

El autor senala que no hay cambio de comportamiento medible: los intervalos incluyen el cero en las tres metricas. La mejora aparente de la curva de entrenamiento se atribuye a la variacion en la mezcla de tareas entre pasos.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,1 GB, pero requiere cargar el modelo base `google/gemma-4-26B-A4B-it` para inferencia.
- VRAM estimada: no disponible en la informacion proporcionada; depende del modelo base y de la cuantizacion elegida. Con 26B de parametros totales, la inferencia en precision completa exige multiples GPU de 80 GB; en cuantizacion de 4 bits podria situarse en el rango de 14-16 GB, aunque este dato no lo confirma la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria `peft` sobre el modelo base; el autor no documenta integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Estado |
|---|---|---|---|---|---|
| `gemma4-26b-a4b-harbor-lora-run3` | 26B totales / 4B activos (base) + ~74M LoRA | no disponible | GRPO, 5 pasos efectivos | Gemma Terms of Use | Checkpoint intermedio, no evaluado |
| `DarshanAdiga/gemma4-26b-a4b-harbor-sft-lora` | Mismo base + LoRA | no disponible | SFT | Gemma Terms of Use | Checkpoint enviado a la competicion |
| `google/gemma-4-26B-A4B-it` | 26B totales / 4B activos | no disponible | Entrenamiento original de Google | Gemma Terms of Use | Modelo base de referencia |

No se dispone de datos de rendimiento comparables entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint no evaluado: el autor declara explicitamente que no se ha evaluado sobre las tareas reservadas y que el entrenamiento se detuvo antes de tiempo.
- Sin mejora medible: las diferencias frente al modelo base en resolucion, llamadas a herramienta y tokens tienen intervalos que incluyen el cero.
- Entrenamiento incompleto: solo 5 pasos efectivos de 10 previstos, con un limite de 4 horas alcanzado.
- Sesgos: no documentados en la informacion proporcionada; hereda los del modelo base Gemma 4.
- Riesgo de alucinacion: no cuantificado; el adaptador no ha sido validado para reducir errores factuales.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: se rige por los Gemma Terms of Use, que imponen obligaciones de uso aceptable y condiciones para redistribucion y uso comercial.
- Uso en produccion: no recomendado tal cual; es un artefacto de investigacion publicado "por completitud", segun el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DarshanAdiga/gemma4-26b-a4b-harbor-lora-run3
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Checkpoint enviado a la competicion: https://huggingface.co/DarshanAdiga/gemma4-26b-a4b-harbor-sft-lora
- Dataset de rollouts de entrenamiento: https://huggingface.co/datasets/DarshanAdiga/halo-ftgemma-runs
