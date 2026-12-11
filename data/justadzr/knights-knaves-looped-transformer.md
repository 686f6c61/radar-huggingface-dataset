# justadzr/knights-knaves-looped-transformer

## Resumen

El modelo knights-knaves looped transformer es un transformer con bucles ("looped transformer") de pequeno tamano desarrollado por el usuario justadzr, pensado como artefacto de investigacion para el estudio de modelos de razonamiento iterativo. Concretamente, es la variante "plain post-norm" del modelo base `justadzr/logic-grid-looped-transformer`, entrenada especificamente sobre puzles de caballeros y escuderos (knights-and-knaves) con 12 personajes descritos en ingles mediante plantillas. Cada posicion de respuesta debe contener una de dos palabras: knight o knave.

El modelo se publica como material de soporte del articulo "Unleashing the Intuition Potential of Looped Reasoning Models with Memory-Based Steering", en la tabla de configuraciones donde la tecnica de "push" (steering) apenas aporta mejora: en estos puzles el push no supera a un ruido de norma equivalente. El repositorio incluye dos checkpoints: una ejecucion base de 30.000 pasos y un ajuste fino con cabeza de halting que parte de esa base.

Arquitectura de transformer con bucles de ancho 256 y 2 capas (8 cabezas), con estado inicial aleatorio y RMSNorm sin ganancia. Es un modelo de juguete orientado a experimentacion academica, no a produccion, con licencia MIT y sin datos de idiomas, pipeline ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer post-norm con bucles (looped transformer); una iteracion es `h <- Block(h + x)`, estado inicial `h_0 ~ N(0, I)`, RMSNorm sin ganancia |
| Parametros totales | no disponible (ancho 256 x 2 capas, 8 cabezas; el numero exacto de parametros no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (los puzles tienen 12 personajes en ingles con plantillas) |
| Tipos de cuantizacion | no disponible (checkpoints en `.pt`; el base en bf16, el ajuste fino en float32) |
| Idiomas soportados | no disponible (entrenado sobre ingles con plantillas) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch `.pt` (`step_30000.pt`, `step_10000.pt`); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer con bucles de tipo post-norm: cada iteracion aplica un bloque sobre la suma del estado y la entrada (`h <- Block(h + x)`), partiendo de un estado inicial muestreado de una normal estandar y usando RMSNorm sin ganancia. La configuracion es de ancho 256, 2 capas y 8 cabezas de atencion. El entrenamiento se realizo sobre puzles de caballeros y escuderos con 12 personajes en ingles plantillado, procedentes del repositorio de datos `justadzr/knights-knaves-puzzles`, carpeta `kk12`, donde cada posicion de respuesta contiene una de dos palabras (knight o knave).

La ejecucion base (`base`, `step_30000.pt`) siguio un schedule de 100.000 pasos con learning rate 1e-3, warmup de 1.000 pasos y decaimiento coseno hasta el 10%, batch de 256, 16 bucles por paso con una perdida tras cada bucle y el estado desacoplado cada 4 bucles, en bf16 sobre AMD Instinct MI350X. El ajuste fino con halting (`halting_from30k`, `step_10000.pt`) partio del paso 30.000 de la base, con schedule de 20.000 pasos, learning rate 1e-4, warmup de 500, segmentos de 4 bucles hasta un maximo de 16, peso de perdida de halting 0.5 y sesgo de halting inicializado a -5, en float32. La semilla fue 2077 en ambos casos. Cada checkpoint incluye pesos, `model_config`, la configuracion de entrenamiento y el numero de paso (el ajuste fino tambien la cabeza de halting). El codigo de entrenamiento esta en `supplements/logic_grid/train.py` (base) y `supplements/logic_grid/act_train.py` (ajuste fino), y la carga se realiza con `steering/models/looped_transformer.load_checkpoint`, igual que en el modelo base.

## Capacidades

- Razonamiento logico sobre puzles de caballeros y escuderos con 12 personajes: dado un conjunto de afirmaciones, determinar si cada personaje es knight o knave.
- Generacion de respuestas restringidas a dos posibles palabras por posicion de respuesta.
- Razonamiento iterativo mediante bucles: el modelo aplica el mismo bloque varias veces sobre el estado, lo que permite estudiar el efecto del numero de iteraciones en el rendimiento.
- Lectura con regla de parada por margen en el checkpoint base (sin cabeza de halting).
- Lectura con cabeza de halting en el checkpoint `halting_from30k`, que decide cuando detener los bucles.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio, multilingue ni modo thinking.
- No se documenta soporte de conversacion general ni generacion de texto libre.

## Casos de uso

- Investigacion sobre modelos de razonamiento iterativo: el modelo sirve como banco de pruebas controlado para estudiar como el numero de bucles afecta a la resolucion de puzles logicos, con dos checkpoints comparables (base y con halting).
- Estudio de tecnicas de steering: el articulo que lo acompana analiza una tecnica de "push" con memoria; este modelo representa la configuracion donde el push no supera a ruido de norma equivalente, por lo que es util como caso negativo de referencia.
- Evaluacion de cabezas de halting: el checkpoint `halting_from30k` permite comparar reglas de parada aprendidas frente a la regla de margen del modelo base en la misma tarea.
- Reproducibilidad de experimentos: al publicarse pesos, configuracion, semilla y codigo de entrenamiento, permite reproducir exactamente los resultados del articulo sobre la tarea kk12.
- Docencia sobre transformers con bucles: su tamano reducido (ancho 256, 2 capas) lo hace adecuado para explicar el mecanismo de weight sharing entre iteraciones y el desacoplado del estado.
- Analisis de sesgos de tarea: al ser una tarea binaria y plantillada, permite aislar el comportamiento del modelo en un dominio cerrado sin interferencia de conocimiento general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas numericas de exactitud ni comparaciones cuantitativas con otros modelos; solo menciona cualitativamente que, en estos puzles, la tecnica de push "no funciona mejor que ruido de norma equivalente".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano de la arquitectura (ancho 256, 2 capas) es un modelo muy pequeno que cabe holgadamente en cualquier GPU consumer, incluso en CPU.
- GPU de entrenamiento documentadas: AMD Instinct MI350X (bf16 para la base, float32 para el ajuste fino).
- GPU recomendadas para inferencia: cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior); tambien es viable en CPU.
- Cabe en GPU consumer: si, con margen amplio, dado el reducido numero de parametros.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la carga prevista es mediante `steering/models/looped_transformer.load_checkpoint` sobre los checkpoints `.pt`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (transformers con bucles entrenados sobre puzles de caballeros y escuderos). El unico pariente directo mencionado es el modelo base `justadzr/logic-grid-looped-transformer`, del cual esta ficha describe una variante especializada.

## Limitaciones y advertencias

- Modelo de investigacion de dominio muy restringido: solo resuelve puzles de caballeros y escuderos con 12 personajes en ingles plantillado; no es un modelo de proposito general.
- No se documentan idiomas soportados; el entrenamiento se realizo sobre ingles con plantillas, por lo que no cabe esperar generalizacion a otros idiomas.
- Riesgo de alucinacion: al ser una tarea binaria cerrada, el modo de fallo esperable es la respuesta incorrecta, no la generacion libre; aun asi, no se publican tasas de error.
- No hay datos de sesgos conocidos en la informacion disponible.
- Licencia MIT: permite uso comercial y modificacion, pero el modelo no esta pensado ni validado para produccion.
- Los pesos se distribuyen como checkpoints PyTorch `.pt`, lo que requiere confiar en el codigo de carga (`load_checkpoint`) y en el formato de serializacion; no hay safetensors ni GGUF.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-12-11) es futura respecto a la redaccion habitual de fichas; conviene verificar la vigencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/justadzr/knights-knaves-looped-transformer
- Modelo base: https://huggingface.co/justadzr/logic-grid-looped-transformer
- Dataset de puzles: https://huggingface.co/datasets/justadzr/knights-knaves-puzzles
- Articulo de referencia: "Unleashing the Intuition Potential of Looped Reasoning Models with Memory-Based Steering" (no se proporciona enlace directo en la informacion disponible)
- Codigo de entrenamiento: `supplements/logic_grid/train.py` y `supplements/logic_grid/act_train.py` dentro del release del autor (no se proporciona URL directa)
