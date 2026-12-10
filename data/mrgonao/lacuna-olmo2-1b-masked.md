# MrGonao/lacuna-olmo2-1b-masked

## Resumen

lacuna-olmo2-1b-masked es una coleccion de cuatro ejecuciones de preentrenamiento continuado con enmascaramiento de gradientes sobre el modelo base allenai/OLMo-2-0425-1B (revision stage1-step1907359-tokens4001B). Lo desarrolla el usuario MrGonao y su proposito no es ofrecer un modelo de proposito general, sino servir como artefacto de investigacion sobre localizacion de conocimiento y especializacion de subconjuntos de parametros dentro de un transformer de 1B de parametros.

Cada ejecucion aplica un diseno de mascara distinto sobre las capas MLP (neuronas completas o capas MLP enteras asignadas a grupos de datos concretos), de modo que solo una fraccion de los parametros recibe gradiente durante el entrenamiento sobre el subconjunto de datos correspondiente. El entrenamiento se realiza durante una epoca (14.432 pasos, batch global de 128 x 4.096 tokens, learning rate 1,5e-4 con decaimiento coseno) sobre el corpus cohort_complete48, compuesto por texto web mas 1.200 personas sinteticas del conjunto PANORAMA divididas en seis grupos de 200.

El modelo es relevante ahora por su interes metodologico: permite estudiar hasta que punto el conocimiento factual sobre individuos puede aislarse en regiones concretas de la red y como afecta el enmascaramiento a la capacidad general del modelo base. La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors dentro de subcarpetas por ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de OLMo-2 1B) |
| Parametros totales | no disponible (modelo base de 1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints de transformers) |

## Arquitectura y entrenamiento

El modelo parte de OLMo-2-0425-1B, un transformer decoder-only de aproximadamente 1.000 millones de parametros. Sobre esa base se realizan cuatro ejecuciones de preentrenamiento continuado con enmascaramiento de gradientes. En run6 se enmascaran 9.064 neuronas MLP completas por grupo, dispersas por las capas 0 a 13, sin tocar la atencion, con una cuota del 3,75% por grupo. En runB se asignan dos capas MLP enteras por grupo (g0: capas 8 y 11; g3: capas 9 y 12; g5: capas 10 y 13) con una cuota del 6,78%. En runC se asignan tres capas MLP por grupo (g0: 5, 8 y 11; g3: 6, 9 y 12; g5: 7, 10 y 13) con una cuota del 10,17%. En hybrid se usan las capas de runC pero solo el 50% aleatorio de las neuronas de cada capa asignada (semilla 0), con una cuota del 5,08%.

El entrenamiento se ejecuta durante una epoca completa (14.432 pasos) con batch global de 128 secuencias de 4.096 tokens y learning rate 1,5e-4 con decaimiento coseno. El corpus cohort_complete48 combina texto web con 1.200 personas sinteticas PANORAMA repartidas en seis grupos de 200; en runB, runC y hybrid solo los grupos 0, 3 y 5 reciben entrenamiento, mientras que los grupos 1, 2 y 4 actuan como controles no entrenados. Cada ejecucion incluye checkpoints intermedios en los pasos 3.600, 7.200, 10.800 y 14.400, un checkpoint final de preentrenamiento, un ajuste por instrucciones con LoRA de rango 16 sobre las capas 14 y 15 ya fusionado, y artefactos de extraccion (summary.json, per_group.json), mascara y metricas de entrenamiento y evaluacion. La infraestructura de entrenamiento esta en el repositorio spar-IFs-localization, carpeta masked-pretraining.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base OLMo-2 1B.
- Razonamiento basico y comprension lectora propias de un modelo de 1B de parametros.
- Generacion de codigo limitada, sin garantias de calidad en tareas complejas.
- Ajuste por instrucciones mediante LoRA fusionado incluido en cada ejecucion (carpeta instruction_tuned_one_space*).
- Capacidad de servir como sujeto experimental para estudiar localizacion de conocimiento factual por grupo de datos.
- No hay evidencia de soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Capacidades multilingues no documentadas.

## Casos de uso

- Investigacion sobre localizacion de conocimiento: comparar run6, runB, runC y hybrid para medir en que medida el conocimiento sobre las personas de cada grupo queda aislado en las neuronas o capas enmascaradas, usando los grupos 1, 2 y 4 como controles negativos.
- Estudio de olvido catastrofico: evaluar con eval_metrics.jsonl como afecta el enmascaramiento de gradientes a la perplejidad y a las capacidades generales del modelo base en tareas ajenas al corpus de especializacion.
- Analisis de especializacion de capas MLP: aprovechar los checkpoints intermedios (pasos 3.600 a 14.400) para trazar la evolucion temporal de la representacion de cada grupo de personas a lo largo del entrenamiento.
- Reproducibilidad de experimentos de preentrenamiento continuado: el repositorio spar-IFs-localization y los artefactos mask.json y status.log permiten replicar exactamente cada configuracion de mascara.
- Punto de partida para ajuste fino supervisado: el checkpoint final de cada ejecucion (full/) puede servir como inicializacion para tareas posteriores, comparando el impacto del enmascaramiento previo.
- Docencia y divulgacion: ilustrar de forma tangible como se asignan subconjuntos de parametros a subconjuntos de datos y que consecuencias tiene en un modelo pequeno ejecutable en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye archivos eval_metrics.jsonl por ejecucion, pero sus valores no se detallan en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 2 GB para los pesos de un modelo de 1B, mas el overhead del runtime y la cache KV.
- En cuantizacion de 8 bits o 4 bits (si se convierte a GGUF, no disponible en el repositorio) cabria en GPUs consumer con 4-8 GB de VRAM.
- GPUs recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente para inferencia en bf16 o fp16; para entrenamiento continuado se recomienda al menos una A100 o H100 por el coste de 14.432 pasos con batch global de 524.288 tokens.
- Despliegue: compatible con transformers (AutoModelForCausalLM y AutoTokenizer con subfolder por ejecucion); vLLM, llama.cpp, Ollama y TGI no estan documentados para este modelo, aunque al ser un transformer estandar deberian poder adaptarse.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lacuna-olmo2-1b-masked | ~1B | no disponible | Preentrenamiento continuado con mascara de gradientes | Apache 2.0 | Hugging Face (0 descargas) |
| allenai/OLMo-2-0425-1B | ~1B | no disponible | Modelo base de proposito general | Apache 2.0 | Hugging Face (modelo base) |
| Modelos de localizacion tipo ROME/MEMIT sobre GPT-2 | ~124M-1B | no disponible | Edicion de conocimiento via intervencion | variable | Repositorios de investigacion |

La comparativa con alternativas de la misma categoria es limitada: no se dispone de datos de rendimiento publicados para este modelo ni de una evaluacion directa frente a otros artefactos de localizacion.

## Limitaciones y advertencias

- Modelo de investigacion: no esta pensado para uso en produccion ni como asistente general; su rendimiento en tareas abiertas puede degradarse respecto al base por el enmascaramiento de gradientes.
- Riesgo de alucinacion alto, inherente a un modelo de 1B de parametros y agravado por el entrenamiento sobre datos sinteticos de personas (PANORAMA).
- Sesgos potenciales derivados del corpus web y de las personas sinteticas generadas; no se documenta ninguna mitigacion.
- Idiomas soportados no documentados; se desconoce el comportamiento multilingue.
- Longitud de contexto no documentada; se hereda del base pero sin garantia explicita.
- Los grupos 1, 2 y 4 de runB, runC y hybrid son controles no entrenados: no deben interpretarse como especializados en esos datos.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion externa de la calidad de los checkpoints.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no esta validado para ello y su naturaleza experimental lo desaconseja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrGonao/lacuna-olmo2-1b-masked
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B
- Repositorio de entrenamiento spar-IFs-localization: https://github.com/caiiris/spar-IFs-localization
