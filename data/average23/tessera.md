# average23/TESSERA

## Resumen

TESSERA Joint 0.0.1 es un modelo de investigacion multimodal y recurrente publicado por el autor average23 (averagedigital) en Hugging Face. Se trata de una linea base experimental que unifica multiples tareas de prediccion estructurada en un unico nucleo recurrente de 128 dimensiones: preguntas sobre imagenes, dialogo, recuperacion de informacion, aritmetica, memoria a largo plazo, pronostico de movimiento y puntuacion de pares.

El modelo completo tiene 9 145 532 parametros y esta pensado para quien necesita estudiar arquitecturas recurrentes con memoria por slots en lugar de modelos de lenguaje generativos. El autor advierte explicitamente de que no puede generar respuestas libres ni consumir archivos de video arbitrarios: el llamante debe elegir una interfaz de tarea concreta.

Su relevancia actual es limitada y muy academica: el repositorio registra 0 descargas y 0 likes, el tamano del repo figura como 0.0 GB y la evaluacion se hizo sobre un split reutilizado durante el desarrollo del modelo. Resulta util como referencia reproducible para investigacion comparativa entre arquitecturas recurrentes y Transformers pequenos, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nucleo recurrente con slots de 128 dimensiones (multitarea, multimodal) |
| Parametros totales | 9 145 532 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch sin cuantizacion publicada) |
| Idiomas soportados | No disponibles |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE) |
| Formato de pesos | PyTorch (`tessera-0.0.1.pt`), con verificacion SHA-256 |

## Arquitectura y entrenamiento

El modelo emplea un nucleo recurrente compartido entre todas las tareas, con 128 slots de estado que actuan como memoria estructurada. El cargador `Joint.load_baseline` devuelve componentes (`world`, `sensors`, `forecast`, `order`, `stats`) que comparten instancia de nucleo, lo que permite reutilizar la misma representacion latente entre interfaces como dialogo, recuperacion, aritmetica o pronostico de movimiento. La evaluacion publicada compara este diseno con un Transformer de tres capas y 9 011 130 parametros, es decir, un presupuesto de parametros casi identico.

Los datos de entrenamiento incluyen los conjuntos GRID, GQA, MultiWOZ, MSC y QMSum para las cinco tareas macro, observaciones emparejadas para aritmetica y memoria, y simulaciones junto con trayectorias registradas para el pronostico de movimiento. No se indican en la informacion disponible el numero total de tokens, la composicion exacta del corpus ni si se aplicaron tecnicas de RLHF o DPO. El autor senala que los historiales de entrenamiento y el computo difieren entre ambos modelos, lo que impide una comparacion estrictamente justa.

Una particularidad de la release es que reemplaza 1 701 cadenas del vocabulario que contenian diez o mas digitos consecutivos por entradas reservadas, sin alterar indices de embedding ni tensores aprendidos; esas cadenas pasan a mapearse a tokens desconocidos en texto crudo, mientras que las puntuaciones de benchmark usan las entradas indexadas originales.

## Capacidades

- Preguntas sobre imagenes: interfaz para responder preguntas visuales segun el contrato de entrada documentado.
- Dialogo: procesamiento de turnos de conversacion y devolucion de tensores de estado con forma verificable.
- Recuperacion de informacion: puntuacion de pares, util para reordenacion o matching.
- Aritmetica: operaciones sobre pares de observaciones emparejadas, con evaluacion de las cuatro operaciones basicas.
- Memoria y recall: recuperacion de observaciones tras varios pasos de recurrencia (evaluado a 16 pasos).
- Pronostico de movimiento: prediccion de trayectorias sobre simulaciones y trayectorias registradas.
- Interfaz de multiples tareas: el llamante elige la cabecera de tarea concreta sobre el mismo nucleo recurrente.
- No soporta generacion de texto libre, ni vision generativa, ni tool calling, ni funcionamiento como agente.

## Casos de uso

- Investigacion en arquitecturas recurrentes con memoria por slots: sirve como linea base reproducible para comparar disenos de estado frente a Transformers de presupuesto equivalente, ya que el autor publica la tabla de evaluacion y el contrato de entrada.
- Estudio comparativo de eficiencia en parametros: con 9 145 532 parametros y un Transformer de 9 011 130, permite medir el efecto del sesgo inductivo recurrente en tareas de memoria a largo plazo sin variar el presupuesto.
- Analisis de recall a largo plazo: la metrica de recall tras 16 pasos facilita experimentos sobre degradacion de memoria y su sensibilidad a la arquitectura.
- Investigacion en fusion multimodal: el nucleo compartido entre sensores, mundo y pronostico permite estudiar como se comparte representacion entre modalidades en modelos pequenos.
- Evaluacion de politicas de licencia en investigacion: el caso MITNC-1.0 es un ejemplo practico de licencia con exclusion nominal de partes, util para analisis de cumplimiento.
- Docencia y replicabilidad: el modelo se ejecuta en CPU con Python 3.12 y un script de descarga con verificacion SHA-256, lo que lo hace adecuado para practicas de laboratorio sobre carga y serializacion segura de pesos.
- Prototipado de prediccion estructurada: para tareas cerradas de puntuacion de pares o clasificacion sobre conjuntos como GQA o MultiWOZ, puede usarse como referencia cualitativa, siempre fuera de produccion.

## Benchmarks y rendimiento

Datos publicados por el autor con semilla 17 y pesos congelados, comparando TESSERA Joint frente a un Transformer de tres capas y 9 011 130 parametros:

| Metrica | Joint | Transformer |
|---|---:|---:|
| Precision macro en cinco tareas (%) | 52.51 | 48.37 |
| Pares MNIST, cuatro operaciones correctas (%) | 52.83 | 28.33 |
| Recall de contacto tras 16 pasos (%) | 62.00 | 49.92 |
| Contacto a silueta tras 8 pasos (%) | 49.75 | 49.92 |
| Error en pronostico largo simulado, paso 16 | 0.1136 | 0.3006 |
| Error en turnos reservados, paso 16 | 0.2681 | 0.2315 |

El autor indica que una linea base de velocidad constante supera a ambos modelos en las dos pruebas grabadas de paso 16, y que el recall entre sensores esta cerca del azar. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; con 9 145 532 parametros en precision completa (float32) el modelo ocupa aproximadamente 35-40 MB de pesos, sin contar activaciones.
- GPU recomendadas: innecesaria; la model card propone carga y ejecucion en CPU.
- Cabe en cualquier GPU de consumo, incluidas integradas, y en Raspberry Pi siempre que se instale PyTorch para la plataforma.
- Opciones de despliegue: Python 3.12 con el codigo fuente de la release v0.0.1 y `requirements.txt`. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| TESSERA Joint 0.0.1 | 9 145 532 | No disponible | Recurrente multitarea | MITNC-1.0 | Hugging Face y GitHub (v0.0.1) |
| Transformer de referencia (autor) | 9 011 130 | No disponible | Transformer de 3 capas | No disponible | Solo reportado en la model card |
| Alternativas generativas pequenas (p. ej. modelos de ~10-100 M) | Mayor rango | No disponible | Transformer decoder | Variables | No evaluadas contra TESSERA en la informacion disponible |

No se dispone de otros modelos comparables con arquitectura recurrente multitarea de este tamano evaluados en los mismos conjuntos dentro de la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce respuestas en texto libre y exige que el llamante seleccione una interfaz de tarea.
- No consume archivos de video arbitrarios; el pronostico de movimiento trabaja con observaciones estructuradas.
- El split de evaluacion se reutilizo durante el desarrollo del modelo, por lo que las cifras pueden estar sobreestimadas.
- Los historiales de entrenamiento y el computo difieren entre TESSERA y el Transformer de referencia, asi que la comparativa no es controlada.
- Una linea base trivial de velocidad constante supera a ambos modelos en las dos pruebas grabadas de paso 16.
- El recall entre sensores esta cerca del azar, lo que limita la transferencia entre modalidades.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si el riesgo de sobreconfianza en metricas de prediccion en tareas fuera de distribucion.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; el vocabulario solo esta documentado indirectamente mediante la sustitucion de 1 701 cadenas numericas por tokens desconocidos.
- Licencia MITNC-1.0: es permisiva salvo para las partes excluidas (Anthropic PBC, sus afiliadas y los sistemas controlados por ellas). Incluye una opt-out explicita de mineria de texto y datos y establece que cualquier redistribucion, sublicencia o trabajo derivado debe permanecer sujeta a la seccion de exclusion; cualquier licencia otorgada a una parte excluida se considera nula.
- Si el desarrollador o la organizacion mantiene relacion con una parte excluida, no puede usar el trabajo, incluidos los pesos, los benchmarks o el codigo.
- Uso en produccion desaconsejado: es una linea base de investigacion con 0 descargas y 0 likes, sin pipeline declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/average23/TESSERA
- Pesos (release v0.0.1): https://huggingface.co/average23/TESSERA/resolve/v0.0.1/tessera-0.0.1.pt
- Repositorio de codigo: https://github.com/averagedigital/TESSERA
- Codigo fuente v0.0.1: https://github.com/averagedigital/TESSERA/tree/v0.0.1
- Tablas de benchmark: https://github.com/averagedigital/TESSERA/blob/v0.0.1/README.md
- Contrato de arquitectura y entrada: https://github.com/averagedigital/TESSERA/blob/v0.0.1/docs/joint.md
- Licencia: https://github.com/averagedigital/TESSERA/blob/v0.0.1/LICENSE
