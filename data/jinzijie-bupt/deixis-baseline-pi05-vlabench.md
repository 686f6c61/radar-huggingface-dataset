# jinzijie-bupt/deixis-baseline-pi05-vlabench

## Resumen

`deixis-baseline-pi05-vlabench` es un modelo de vision-language-action (VLA) publicado por `jinzijie-bupt` como linea base de evaluacion para el benchmark VLABench dentro del proyecto Deixis. Parte de `VLABench/pi05-primitive-10task` y se ha afinado con 5.000 demostraciones oficiales de VLABench para ejecutar tareas roboticas primitivas a partir de una instruccion en texto recibida tal cual (sin puntero ni mecanismo de referenciacion adicional).

El modelo recibe tres vistas RGB (camara frontal, segunda camara y camara de muneca) mas el estado del robot, y devuelve una secuencia de comandos de efector final y acciones de pinza; se ejecutan las cinco primeras de las diez generadas antes de pedir un nuevo bloque. Con 3.616.757.520 parametros de pesos completos (3.35B actualizados en el fine-tuning) y un repositorio de 7,2 GB en safetensors, sirve como referencia cuantitativa para medir hasta que punto el sistema Deixis mejora el seguimiento de instrucciones contrafactuales frente al baseline que toma la instruccion literal.

Su relevancia actual es metodologica: publica resultados de exito en tareas originales (27,0% con semilla 0) y contrafactuales (10,7%), lo que permite reproducir la Tabla 1 del articulo y comparar politicas VLA sobre el mismo entorno simulado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de pi0.5 / PaliGemma; detalles de capas no disponibles |
| Parametros totales | 3.616.757.520 (pesos completos); 3.35B actualizados en fine-tuning |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en bf16 segun la model card) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

Politica VLA de tipo pi0.5 construida sobre pesos PaliGemma, que combina percepcion visual multi-camara con generacion de acciones continuas del efector final y de la pinza. La model card no detalla el numero de capas, la dimension oculta ni el mecanismo exacto de flujo o difusion de acciones, por lo que esos datos quedan como no disponibles.

El fine-tuning completo parte de `VLABench/pi05-primitive-10task` y emplea 5.000 demostraciones oficiales de VLABench con las vistas de camara y el lenguaje originales. Se actualizan 3.35B parametros durante 6.000 pasos con AdamW (beta = 0,9 y 0,95), recorte de gradiente a 1,0, tamano de lote efectivo 32 y microbatch de 4 en precision bf16. Tras 300 pasos de calentamiento, la tasa de aprendizaje decae desde 2,5e-5 hasta el 10% de ese valor con un calendario coseno. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de acciones roboticas: salida de una secuencia de comandos de efector final y acciones de pinza; se ejecutan las cinco primeras de cada bloque de diez y se solicita un nuevo chunk.
- Entrada multimodal: tres vistas RGB (frontal, segunda camara y muneca) combinadas con el estado del robot en marco del robot (posicion, angulos de Euler y estado de la pinza).
- Seguimiento de instrucciones en lenguaje natural: procesa la instruccion de la tarea de forma literal, sin puntero ni referencias externas, como linea base de comparacion.
- Manipulacion de primitivas simuladas: cinco primitivas evaluadas en VLABench con acciones de agarre y movimiento.
- Capacidades agenticas o de tool calling: no disponibles; el modelo es una politica de control, no un asistente conversacional.
- Capacidades multilingues: solo ingles.
- Modo de razonamiento explicito: no disponible.

## Casos de uso

- Reproduccion de la Tabla 1 del articulo Deixis: ejecutar `scripts/eval_vlabench.py` con `--client pi05_v2 --prompt_mode verbatim` para obtener la referencia baseline frente a la que se mide la mejora con puntero.
- Evaluacion comparativa de politicas VLA: usar este checkpoint como control frente a pi0.5 con Deixis y frente a X-VLA sobre el mismo conjunto de estados e instrucciones de VLABench.
- Investigacion sobre seguimiento de instrucciones contrafactuales: medir la tasa de exito en tareas contrafactuales (10,7% con semilla 0) y la tasa de primer agarre correcto (19,0%) para analizar donde falla el condicionamiento por lenguaje.
- Desarrollo de pipelines de evaluacion en simulacion: integrar el modelo en el bucle de evaluacion de VLABench con las transformaciones de camara y accion especificas de pi0.5 y mantener las estadisticas de normalizacion del checkpoint.
- Analisis de brecha entre percepcion y ejecucion: los datos del autor muestran que un primer agarre correcto puede terminar en fallo, por lo que el modelo sirve para estudiar errores de planificacion posteriores al agarre.
- Punto de partida para nuevos fine-tunings: al estar afinado sobre 5.000 demostraciones de VLABench con receta reproducible, es una base razonable para experimentos posteriores sobre primitivas roboticas en el mismo simulador.
- Validacion de infraestructura de inferencia bf16 para politicas de ~3.6B parametros en entornos con `ASSETS` y `JOBS` separados por entorno de Python.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test de VLABench (episodios exitosos sobre el total):

| Test | Policy seed 0 | Pooled (3 semillas) |
|---|---:|---:|
| Tarea original | 27/100 (27,0%) | 74/300 (24,7%) |
| Tarea contrafactual | 32/300 (10,7%) | 85/900 (9,4%) |
| Primer agarre correcto, contrafactual | 57/300 (19,0%) | 171/900 (19,0%) |

Notas del autor: las instrucciones originales y contrafactuales usan conjuntos de estados separados; los errores del simulador cuentan como fallo; el agrupado (pooled) cubre tres semillas de politica. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de lenguaje.

## Requisitos de hardware

- Peso del checkpoint: 7,2 GB en safetensors para 3.616.757.520 parametros, lo que corresponde a almacenamiento en bf16/fp16; en fp32 serian aproximadamente 14,5 GB.
- VRAM estimada para inferencia: no disponible de forma explicita en la documentacion; con 3.6B parametros en bf16, el peso ocupa unos 7,2 GB y hay que sumar activaciones y las tres vistas RGB.
- GPU recomendadas: no disponibles; el autor solo indica precision bf16, lo que implica GPU con soporte bf16 (por ejemplo, familia Ampere o superior).
- Encaje en GPU de consumo: no confirmado; por tamano de pesos en bf16 cabe en tarjetas con 12-16 GB o mas, pero no hay medida publicada.
- Opciones de despliegue: evaluacion via el repositorio Deixis (`scripts/eval_vlabench.py`) con entorno Python dedicado (`envs/pi05/bin/python`) y dependencias de pi0.5 y VLABench. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en VLABench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `deixis-baseline-pi05-vlabench` | 3,62B | no disponible | Original 27,0% (seed 0); contrafactual 10,7% | Gemma Terms of Use | Hugging Face |
| `VLABench/pi05-primitive-10task` (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| pi0.5 con Deixis | no disponible | no disponible | Segun el autor, unico que completa mas tareas contrafactuales que el baseline | no disponible | En el proyecto Deixis |
| X-VLA | no disponible | no disponible | Segun el autor, pierde exito en las instrucciones originales | no disponible | no disponible |

## Limitaciones y advertencias

- Cobertura limitada: la evaluacion cubre solo cinco primitivas simuladas en VLABench; no hay validacion en robot real ni en otras tareas.
- Bajo rendimiento absoluto: 27,0% en tareas originales y 10,7% en contrafactuales con semilla 0; el agrupado es 24,7% y 9,4% respectivamente.
- Error de ejecucion tras percepcion correcta: la tasa de primer agarre correcto (19,0%) es casi el doble que la de exito final en contrafactuales, lo que indica fallos en fases posteriores al agarre.
- Peor rendimiento en instrucciones relacionales, segun el autor, para ambas politicas comparadas.
- Dependencia del simulador: los errores del simulador se contabilizan como fallos, de modo que las cifras mezclan calidad de politica y estabilidad del entorno.
- Idioma: solo ingles; no hay soporte documentado para instrucciones en castellano.
- Licencia: derivada de pesos PaliGemma y sujeta a Gemma Terms of Use; hay que revisar las restricciones de uso comercial y de redistribucion antes de llevarlo a produccion.
- Reproducibilidad: los datos de evaluacion del dataset Deixis se distribuyen aparte de los activos del simulador y de las demostraciones originales del robot, por lo que la reproduccion completa requiere ensamblar varias fuentes.
- No hay informacion sobre sesgos, tasas de alucinacion en generacion de lenguaje ni sobre cuantizacion, al no ser un modelo orientado a generacion de texto libre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/deixis-baseline-pi05-vlabench
- Modelo base: https://huggingface.co/VLABench/pi05-primitive-10task
- Dataset Deixis: https://huggingface.co/datasets/jinzijie-bupt/Deixis
- Repositorio de codigo Deixis: https://github.com/jinzijie-bupt/Deixis
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
