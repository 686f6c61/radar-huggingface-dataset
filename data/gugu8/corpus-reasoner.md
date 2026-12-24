# Gugu8/Corpus-Reasoner

## Resumen

Corpus-Reasoner es la primera publicacion publica de la arquitectura Kestrel, un modelo de lenguaje orientado al razonamiento y desarrollado por el usuario Gugu8. No es un transformer convencional: en lugar de apilar capas y mantener una cache KV completa, itera un unico bloque con pesos compartidos hasta un punto de parada aprendido (Adaptive Computation Time), almacena el historial en una memoria asociativa de tamano fijo (Partitioned Delta Memory) y mezcla tokens mediante una atencion relacional dispersa con `sparsemax`.

El modelo es muy pequeno (1.204.243 parametros en un unico bloque con pesos compartidos) y se entrenó en una Tesla T4 en 13,6 minutos como parte de una curriculum de Phase A. Su tesis principal es que un modelo diminuto con computo adaptativo puede generalizar a profundidades de derivacion nunca vistas en entrenamiento: alcanza 1,000 de precision en cadenas de 5 a 8 saltos tras entrenar solo con 1 a 4.

Su relevancia ahora es fundamentalmente de investigacion: publica pesos, codigo de referencia en PyTorch, paper y resultados de ablaciones, ademas de un resultado negativo honesto sobre su modo de verificacion (Phase B). No es un modelo de produccion para tareas generales de NLP, sino una prueba de concepto reproducible de arquitectura alternativa para entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kestrel: bloque unico con pesos compartidos iterado hasta parada aprendida (ACT), Partitioned Delta Memory, Sparse Relational Attention con `sparsemax` y tokens de control de doble rol (`solve` / `check` / `revise`) |
| Parametros totales | 1.204.243 (bloque unico con pesos compartidos); los pesos de `check_experimental.safetensors` no tienen recuento indicado |
| Parametros activos | No aplica (no es MoE); el computo varia por iteraciones adaptativas, no por parametros activos |
| Longitud de contexto | No disponible como numero de tokens; la memoria de inferencia es constante respecto a la longitud de contexto (sin cache KV) |
| Tipos de cuantizacion | INT8 con cuantizacion falsa (fake-quant) evaluada sin degradacion; no se listan otros formatos |
| Idiomas soportados | No disponibles; el entrenamiento y la evaluacion son sobre vocabulario simbolico y tareas sinteticas / bAbI en ingles |
| Licencia | Open Data Attribution Training Disclosure License 1.0 (ODATL-1.0), identificada como `license: other` |
| Formato de pesos | `safetensors` (`model.safetensors`, `check_experimental.safetensors`) |

## Arquitectura y entrenamiento

Kestrel sustituye el apilamiento de capas por un unico bloque con pesos compartidos que se ejecuta repetidamente hasta que la cabeza de halting decide parar (Adaptive Computation Time). Esto desacopla los parametros de la profundidad de razonamiento: el numero de parametros es fijo independientemente de cuantos pasos necesite la derivacion, y el computo crece con la dificultad de la instancia. El historial no se guarda en una cache KV creciente, sino en una Partitioned Delta Memory: un tablero asociativo de tamano fijo con registros direccionables por clave, actualizables mediante la regla delta con compuerta, lo que hace que la memoria de inferencia sea constante en longitud de contexto.

La mezcla de informacion entre tokens usa Sparse Relational Attention, que aplica `sparsemax` sobre una ventana local union el soporte de la iteracion anterior, formando un grafo de inferencia que evoluciona con el numero de iteraciones (el numero de saltos equivale al numero de iteraciones). El diseno es libre de exponenciales y compatible con INT8 por construccion. Ademas, el modelo expone tokens de control de doble rol (`solve`, `check`, `revise`) para que un mismo conjunto de pesos pueda derivar, verificar y reparar derivaciones. La revision Kestrel-2 describe el bucle como un ejecutor de programa latente: una pequena maquina de registros que en cada iteracion elige una operacion con `sparsemax` sobre `{READ_RULE, READ_FACT, COMPOSE, TEST, HALT}`, selecciona operandos y destino de escritura de forma suave, direcciona la tabla delta con una clave de norma unitaria y para con ACT.

El entrenamiento de Phase A se realizo en una Tesla T4 durante 13,6 minutos sobre una curriculum de alcanzabilidad transitiva simbolica con aristas barajadas, entrenando solo con cadenas cortas y evaluando en cadenas mas largas que las vistas. El modo `check` de Phase B se entrenó sobre derivaciones de 4 pasos de Math-CoT con corrupciones por permutacion de pasos, en un kernel de 28,8 minutos en T4, y constituye un resultado negativo documentado. No consta el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Razonamiento simbolico multi-paso sobre grafos dirigidos: alcanzabilidad transitiva con cadenas de saltos nunca vistas en entrenamiento.
- Razonamiento deductivo con reglas y hechos: encadenamiento hacia delante con aristas de retorno, donde cada `READ_RULE` equivale a un paso de modus ponens hacia atras.
- Generalizacion a profundidad de derivacion mayor que la de entrenamiento: 1,000 de precision en saltos 5 a 8 tras entrenar con 1 a 4.
- Computo adaptativo: el numero esperado de iteraciones crece de forma monotona con la longitud de la derivacion (1,05 a 1,13 de las 16 disponibles), de modo que alrededor del 90 % del presupuesto de profundidad no se gasta en esta familia de tareas.
- Traza legible: la traza argmax del ejecutor de programa latente se puede leer como texto, lo que hace la derivacion interpretable.
- Tokens de control de rol (`solve`, `check`, `revise`) para derivar, verificar y reparar dentro de un mismo conjunto de pesos.
- Soporte de cuantizacion INT8 sin degradacion observada en la tarea de alcanzabilidad transitiva.
- No consta soporte de tool calling, function calling, agentes generales, vision, audio ni capacidades multilingues en la informacion proporcionada.
- El modo `check` no detecta derivaciones corruptas: accuracy 0,404 y AUC 0,401, por debajo del azar.

## Casos de uso

- Investigacion de arquitecturas alternativas al transformer: el paquete incluye `kestrel.py` (implementacion de referencia en PyTorch para CPU, sin dependencias mas alla de torch), `paper.tex` / `paper.pdf` y los informes `T4_TRAIN_REPORT.md` y `RESULTS.md`, de modo que un grupo de investigacion puede reproducir el entrenamiento completo en una T4 en menos de 15 minutos y contrastar las ablaciones publicadas.
- Prueba de concepto de razonamiento sobre grafos y bases de conocimiento: el modelo resuelve alcanzabilidad transitiva con generalizacion a cadenas mas largas que las de entrenamiento, lo que permite evaluar si un esquema de memoria delta direccionable por clave sustituye a una cache KV en consultas encadenadas.
- Validacion de computo adaptativo en entornos de presupuesto fijo: como la memoria de inferencia es constante en longitud de contexto y el numero de iteraciones se ajusta a la dificultad (1,05 a 1,13 de 16 en la tarea evaluada), sirve para medir el ahorro real de computo frente a un transformer con cache KV en hardware limitado.
- Banco de pruebas para cuantizacion INT8: el modelo se entrenó y evaluó con fake-quant INT8 sin perdida de precision (1,000 en saltos 5 a 8), por lo que es un candidato para validar pipelines de cuantizacion en arquitecturas con atencion libre de exponenciales.
- Estudio de interpretabilidad mediante trazas: la traza argmax del ejecutor latente se lee como texto y su longitud coincide con el numero de pasos de razonamiento, lo que permite auditar derivaciones paso a paso sin herramientas adicionales.
- Referencia para diseno de curriculum: el entrenamiento con cadenas cortas (1 a 4 saltos) y la evaluacion en cadenas largas (5 a 8) configura un protocolo reproducible de generalizacion fuera de distribucion que se puede reutilizar para comparar otras arquitecturas pequenas.
- Evaluacion comparativa en bAbI: el port `Muennighoff/babi` con 900 ejemplos de entrenamiento y 1.000 de test por tarea, tope de 96 tokens y restriccion a cada conjunto de respuestas permite reproducir la comparativa frente a transformer y LSTM en tres semillas.

## Benchmarks y rendimiento

Alcanzabilidad transitiva simbolica con aristas barajadas, entrenando solo con cadenas cortas y evaluando en cadenas mas largas que las vistas:

| Ejecucion | Parametros | Saltos de entrenamiento | Precision en saltos no vistos |
|---|---|---|---|
| Demo en CPU (2 nucleos / 1 GB RAM) | 61.963 | 1-3 | 0,973 en saltos 4-6 (transformer con igual numero de parametros: 0,267) |
| Corpus-Reasoner (T4, 13,6 min) | 1.204.243 | 1-4 | 1,000 en saltos 5-8 |
| Corpus-Reasoner, fake-quant INT8 | 1.204.243 | - | 1,000 (sin degradacion) |

Modo `check` de Phase B (Math-CoT, derivaciones de 4 pasos, corrupciones por permutacion de pasos): accuracy en holdout 0,404 y AUC 0,401, por debajo del azar.

bAbI-1k (port `Muennighoff/babi`, 900 de entrenamiento / 1.000 de test por tarea, tope de 96 tokens, 1000 pasos, batch 32, 3 semillas):

| Tarea | Habilidad | Azar | Kestrel-2 | Transformer | LSTM |
|---|---|---|---|---|---|
| 1 | Hecho de soporte unico | 0,167 | 0,613±0,11 | 0,409±0,01 | 0,429±0,10 |
| 2 | Dos hechos de soporte | 0,167 | 0,315±0,01 | 0,243±0,02 | 0,194±0,05 |
| 4 | Relaciones de dos argumentos | 0,167 | 0,912±0,14 | 0,691±0,03 | 0,507±0,08 |
| 6 | Si/no | 0,5 | 0,755±0,01 | 0,532±0,03 | 0,495±0,01 |
| 9 | Negacion simple | 0,5 | 0,751±0,04 | 0,585±0,01 | 0,644±0,01 |
| 11 | Correferencia basica | 0,167 | 0,823±0,03 | 0,615±0,01 | 0,699±0,02 |
| 12 | Conjuncion | 0,5 | 0,800±0,18 | 0,586±0,01 | 0,699±0,06 |
| 13 | Correferencia compuesta | 0,167 | 0,927±0,03 | 0,875±0,02 | no disponible |

La tabla completa de bAbI en la model card aparece truncada en la fila de la tarea 13; el resto de tareas no esta disponible.

## Requisitos de hardware

- Inferencia: con 1.204.243 parametros, los pesos ocupan del orden de unos pocos megabytes en punto flotante de 32 bits (no se proporciona el tamano exacto en disco). Cabe holgadamente en cualquier GPU consumer, en CPU y en entornos de 1 GB de RAM: la demo de 61.963 parametros se ejecuto en 2 nucleos de CPU con 1 GB de RAM.
- Memoria de inferencia constante en longitud de contexto gracias a la Partitioned Delta Memory, sin cache KV; no se publican cifras de pico de VRAM.
- GPU recomendadas: no hay requisitos especificos publicados; la referencia de entrenamiento es una Tesla T4 y la inferencia de referencia es compatible con CPU.
- Despliegue: el paquete incluye `kestrel.py`, implementacion de referencia en PyTorch para CPU sin dependencias mas alla de torch. No consta soporte de vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Latencia y throughput: no disponibles. Si se conoce el coste de entrenamiento: 13,6 minutos en una T4 para Phase A y 28,8 minutos en una T4 para el kernel de Phase B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea evaluada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Corpus-Reasoner / Kestrel-2 | 1.204.243 (bloque unico con pesos compartidos) | Memoria de inferencia constante (sin cache KV) | 1,000 en saltos 5-8; bAbI tareas 1-13 por encima de transformer y LSTM en las filas publicadas | ODATL-1.0 (`license: other`) | Pesos, codigo y paper en el repositorio de Hugging Face |
| Transformer con igual numero de parametros | Mismo recuento que el modelo de 61.963 parametros (comparativa de la demo) | No disponible | 0,267 en saltos 4-6 | No disponible | Referencia interna de la comparativa |
| Transformer (bAbI) | No disponible | Tope de 96 tokens | Tarea 1: 0,409; tarea 4: 0,691; tarea 11: 0,615 | No disponible | Referencia interna de la comparativa |
| LSTM (bAbI) | No disponible | Tope de 96 tokens | Tarea 1: 0,429; tarea 4: 0,507; tarea 11: 0,699 | No disponible | Referencia interna de la comparativa |

Las alternativas comparadas no son modelos publicados con ficha propia, sino lineas base entrenadas y evaluadas por el autor bajo el mismo protocolo; no se dispone de sus parametros, contexto ni licencia.

## Limitaciones y advertencias

- El modo `check` es un resultado negativo: accuracy 0,404 y AUC 0,401, por debajo del azar. No detecta derivaciones corruptas.
- La corrupcion por permutacion de pasos es una senal debil, porque muchos conjuntos de pasos de GSM8K son insensibles al orden, y la cabeza de consistencia lee una unica posicion agrupada. Las lineas de trabajo propuestas son corrupciones por inyeccion de valores, agrupacion por paso y pares contrastivos limpio/corrupto.
- La evaluacion se limita a tareas simbolicas sinteticas y a bAbI en ingles con vocabulario y conjuntos de respuestas restringidos; no hay evidencia de capacidades de lenguaje general, codigo, matematicas abiertas ni multilingues.
- No se declaran idiomas soportados ni resultados en benchmarks estandar de LLM (MMLU, HumanEval, GSM8K): no disponible.
- Riesgo de alucinacion: no evaluado para generacion abierta; el modelo opera con salidas restringidas al conjunto de respuestas de cada tarea, por lo que extrapolar su fiabilidad a texto libre no esta justificado.
- Licencia ODATL-1.0 (`license: other`): impone atribucion de datos y divulgacion de entrenamiento. Antes de cualquier uso comercial conviene revisar el archivo `LICENSE` del repositorio, ya que no consta autorizacion explicita en la ficha.
- El recuento de parametros se publica en la model card pero no se ha verificado de forma independiente; no debe inferirse el tamano en disco ni la VRAM a partir de atracciones del repositorio, que figura como 0,0 GB.
- La model card contiene dos registros de Phase B que llegan a contradecirse en una revision anterior (una cita de AUC sin log frente a un informe de T4 que decia que la fase se habia saltado); ambos apuntan ahora al mismo run, pero conviene leer `check_t4_report.md` y `check_t4_kernel.log` antes de citar cifras.
- La tabla de resultados de bAbI publicada esta truncada en la tarea 13; faltan filas por publicar.
- Es un artefacto de investigacion con 126 descargas y 0 likes en el momento de la consulta: no hay historial de uso en produccion ni garantia de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Gugu8/Corpus-Reasoner
- Kernel de entrenamiento de Phase B en T4: https://huggingface.co/gugu888/kestrel-check-t4
- Log del kernel de Phase B: https://huggingface.co/Gugu8/Corpus-Reasoner/blob/main/check_t4_kernel.log
- Informe de Phase B: https://huggingface.co/Gugu8/Corpus-Reasoner/blob/main/check_t4_report.md
- Implementacion de referencia: `kestrel.py` en el repositorio
- Paper: `paper.tex` y `paper.pdf` (titulo: *Kestrel: An Adaptive-Depth Delta-Memory Reasoning Engine for Constrained Environments*) en el repositorio
- Informes de entrenamiento y evaluacion: `T4_TRAIN_REPORT.md` y `RESULTS.md` en el repositorio
- Especificacion de arquitectura: `ARCHITECTURE.md` (release de codigo companero), no disponible como enlace directo
- Benchmark bAbI: `Muennighoff/babi` (port citado en la model card; no se proporciona URL directa)
