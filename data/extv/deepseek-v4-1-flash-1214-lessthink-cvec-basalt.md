# ExTV/DeepSeek-V4.1-Flash-1214-lessthink-cvec-Basalt

## Resumen

DeepSeek V4.1 Flash 1214 less-think es un control vector de 821 KB publicado por ExTV que se aplica sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` para reducir el gasto de tokens de razonamiento (overthinking). No aporta pesos nuevos ni requiere recuantizar: se carga junto a un pack Basalt existente del modelo base y actúa en tiempo de ejecución.

El vector proyecta una direccion de "reflexion" fuera del residual stream despues de cada capa (40 capas, 5.120 float32 por capa). En las pruebas del autor sobre LiveCodeBench v6 (12 tareas de codigo, decodificacion greedy) mantiene el 11/12 de acierto con un 41% menos de tokens de salida (59.849 frente a 100.892) y un 39% menos de tiempo de pared (423 s frente a 691 s), con velocidad de decodificacion practicamente identica (141 frente a 146 tok/s).

Es relevante porque demuestra una via de optimizacion de coste en modelos de razonamiento sin reentrenamiento: un ajuste de steering de menos de 1 MB que reduce latencia y consumo de tokens en pipelines de agentes y generacion de codigo. La direccion original la descubrio y publico CBNCBN siguiendo el metodo SEAL; este repositorio solo la reempaqueta como control vector para el motor Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Control vector (steering) sobre un transformer DeepSeek V4.1 Flash 1214; no es un modelo independiente |
| Parametros totales | No aplica al adaptador (821.152 bytes de vector); parametros del modelo base: no disponibles en la informacion proporcionada |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo base) |
| Tipos de cuantizacion | El vector se distribuye en GGUF (float32 interno); probado sobre un pack UD-IQ1_S de 1 bit del modelo base |
| Idiomas soportados | Solo ingles (no probado en otros idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (control vector, `controlvector.mode_hint = project`) y `direction_r.npy` original |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado, sino un vector de direccion de 40 posiciones (`direction.0` a `direction.39`, 5.120 float32 cada una) que Basalt aplica sobre el residual stream despues de cada capa en modo `project`, con escala 1 y en todas las capas (unica configuracion probada). El modelo subyacente es DeepSeek V4.1 Flash 1214, referenciado como modelo base y usado en su variante cuantizada a 1 bit (UD-IQ1_S) para las mediciones.

La direccion proviene de CBNCBN, que la obtuvo siguiendo SEAL (Chen et al., 2025, *SEAL: Steerable Reasoning Calibration of Large Language Models for Free*) y la publico en `CBNCBN/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp-lessthink`, donde se integra en una cuantizacion MLX editando los pesos que escriben en el residual stream. ExTV aplica la misma direccion en tiempo de ejecucion sobre el residual stream tras cada capa, lo que no es una operacion identica a la del repositorio original. El script `mkvec.py` reproduce el GGUF bit a bit desde `direction_r.npy`.

## Capacidades

- Reduccion de tokens de razonamiento: elimina una direccion de reflexion en el residual stream, con un 41% menos de tokens de salida en el test de codigo del autor.
- Generacion de codigo: probado en LiveCodeBench v6, 12 tareas (6 medias, 6 dificiles), con 11/12 aciertos identicos al modelo sin vector.
- Tool calling: la sonda de 20 turnos de dos pasos mantiene 20/20 llamadas correctas, sin efectos observados sobre las llamadas a herramientas.
- Uso en agentes: en un chat de agente real a bajo esfuerzo pasa de 25.579 a unos 18.700 tokens de salida (-27%).
- Control del limite de pensamiento: en el modelo sin vector, 3 de 12 tareas tocaban el tope de 18.436 tokens de razonamiento; con el vector, 0.
- Capacidades heredadas del modelo base (multilingue, vision, etc.): no verificadas con el vector aplicado; el autor solo probo en ingles y sin imagenes.

## Casos de uso

- Pipelines de generacion de codigo en CI: aplicar el vector sobre el pack Basalt ya desplegado reduce el consumo de tokens por tarea (-41% en la prueba del autor) sin degradar el acierto (11/12 en ambos casos), lo que baja coste y tiempo de pared (423 s frente a 691 s).
- Razonamiento con presupuesto de tokens acotado: al evitar que las tareas lleguen al tope de 18.436 tokens de pensamiento (0 de 12 frente a 3 de 12), encaja en entornos con limite duro de tokens por peticion.
- Agentes conversacionales de varias vueltas: la sonda de tool calling mantiene 20/20 con menos tokens de salida, por lo que sirve para flujos de agente donde el coste por turno domina.
- Servir el modelo con un alias distinto en Basalt (`deepseek-lessthink` con `base: deepseek-v4.1-flash`) permite comparar en caliente el modelo con y sin vector desde el mismo servidor, util para validar en un entorno propio antes de fijar el escalado.
- Despliegue con cuantizacion extrema (1 bit): el vector se probo sobre un pack UD-IQ1_S, pensado para ejecutar el modelo base en un PC de escritorio con VRAM limitada (RTX 5090 + RTX 4070 Ti SUPER, 96 GB de RAM).
- Evaluacion de tecnicas de steering en investigacion: al ser un GGUF reproducible desde `direction_r.npy` con `mkvec.py`, permite reproducir el experimento y comparar proyectar en el residual stream (Basalt) frente a editar pesos (release MLX de CBNCBN).

## Benchmarks y rendimiento

Pruebas del autor (ExTV) en un PC con RTX 5090 + RTX 4070 Ti SUPER y 96 GB de RAM, Basalt main @ `2fefceb0d` con parches de DeepSeek, expertos Unsloth UD-IQ1_S, thinking activado y esfuerzo por defecto. Modelo plano y con vector cargados en el mismo arranque del servidor (2026-12-30).

| Test | Modelo plano | Con el vector |
|---|---|---|
| LiveCodeBench v6, 12 tareas (greedy), aciertos | 11 / 12 | 11 / 12 (misma tarea fallada) |
| Tokens de salida en esas 12 tareas | 100.892 | 59.849 (-41%) |
| Tiempo de pared | 691 s | 423 s (-39%) |
| Tareas que alcanzaron el tope de 18.436 tokens de pensamiento | 3 | 0 |
| Velocidad de decodificacion | 146 tok/s | 141 tok/s |
| Sonda de tool calling, 20 turnos de dos pasos | 20 / 20 | 20 / 20 |
| Un chat de agente real a bajo esfuerzo, tokens de salida | 25.579 | ~18.700 (-27%) |

CBNCBN publica benchmarks propios (AIME, GPQA-Diamond, LiveCodeBench y tareas agenticas) sobre su cuantizacion MLX. No se detallan cifras concretas en la informacion disponible.

## Requisitos de hardware

- El vector ocupa 821.152 bytes y se suma al pack del modelo base; los requisitos de VRAM los determina el pack Basalt que se cargue (probado con un pack UD-IQ1_S de 1 bit).
- Entorno de prueba del autor: RTX 5090 + RTX 4070 Ti SUPER con 96 GB de RAM; es la unica configuracion reportada.
- Cabe en GPU de consumo: si, ya que el experimento se ejecuto con GPU Ampere/Ada/Blackwell (RTX 4070 Ti SUPER y RTX 5090) sobre un pack de 1 bit; no se indica en que GPU se coloco cada parte del modelo.
- Opciones de despliegue: exclusivamente Basalt (configuracion JSON con `adapter.file`, `mode: project`, `scale: 1`); llama.cpp no fue probado y el autor indica que el vector es solo para Basalt.
- Throughput observado: 141 tok/s de decodificacion con el vector frente a 146 tok/s sin el, sin perdida apreciable; el borrador especulativo de Basalt ejecuta el modelo plano y no se midio la tasa de aceptacion por separado.
- El servidor debe mostrar en el log `basalt adapter: ... 40 places, control vector, mode project, scale 1` para confirmar la carga.

## Comparativa con modelos similares

| Modelo / variante | Tipo | Tamano | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExTV/DeepSeek-V4.1-Flash-1214-lessthink-cvec-Basalt (este) | Control vector para Basalt | 821.152 bytes | Proyecta la direccion fuera del residual stream tras cada capa, en tiempo de ejecucion | MIT | Hugging Face, GGUF |
| CBNCBN/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp-lessthink | Cuantizacion MLX con edicion horneada | No disponible en la informacion | Edita los pesos que escriben en el residual stream | MIT | Hugging Face; benchmarks propios en AIME, GPQA-Diamond, LiveCodeBench |
| DeepSeek-V4.1-Flash-1214 (base) | Modelo de razonamiento | Parametros no disponibles en la informacion | Sin steering de menos-pensamiento | No disponible en la informacion | deepseek-ai en Hugging Face |

Las diferencias clave: el repositorio de CBNCBN integra la direccion en una cuantizacion MLX concreta (oQ2.5e) y cabe una cuantizacion distinta; este repositorio deja los pesos intactos y permite aplicar o quitar el efecto por configuracion en Basalt. Las dos operaciones no son identicas segun el propio autor.

## Limitaciones y advertencias

- Una sola ejecucion por test y muestras pequenas (12 tareas de codigo): el tamano de la mejora debe tratarse como aproximado.
- Solo ingles: ni el autor ni CBNCBN probaron otros idiomas.
- No probado con imagenes, sesiones de agente muy largas, muestreo con temperatura 1.0 en multiples ejecuciones, otras cuantizaciones ni otras intensidades del vector.
- Modifica las salidas: es una edicion de steering, no una aceleracion sin perdida de calidad; el resultado depende de la entrada (una tarea dificil paso de 5.356 a 9.127 tokens con el vector).
- El efecto no es uniforme: aunque el agregado baja, hay tareas individuales que aumentan en tokens.
- Solo Basalt: la direccion se midio sobre una cuantizacion MLX del mismo modelo y aqui se aplica al residual stream tras cada capa (los cuatro streams), mientras que CBNCBN edita pesos; no se probo llama.cpp.
- Configuracion validada: solo `scale` 1 en todas las capas; otras escalas o subconjuntos de capas (opciones de Basalt) no se probaron.
- Con el borrador especulativo de Basalt no se observo perdida de velocidad, pero no se midio la aceptacion por separado.
- Licencia MIT heredada de la fuente: modelo base DeepSeek, direccion y metodo de CBNCBN (tras SEAL); verificar terminos del modelo base para uso comercial.
- El recuento de parametros del modelo base no esta verificado en la informacion disponible; no se deben inferir tamanos ni VRAM a partir de el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExTV/DeepSeek-V4.1-Flash-1214-lessthink-cvec-Basalt
- Direccion original y metodo (CBNCBN): https://huggingface.co/CBNCBN/DeepSeek-V4.1-Flash-1214-oQ2.5e-mtp-lessthink
- Motor Basalt: https://github.com/jesdga95/basalt
- Parches de DeepSeek para Basalt en RTX 5090/4070: https://github.com/ExTV/basalt-deepseek-5090-4070
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referencia de `base_model`; no se proporciona URL directa en la informacion disponible)
- Paper de referencia: Chen et al., 2025, *SEAL: Steerable Reasoning Calibration of Large Language Models for Free* (no se proporciona URL directa en la informacion disponible)
