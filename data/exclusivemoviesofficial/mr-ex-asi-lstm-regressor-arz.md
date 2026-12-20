# ExclusiveMoviesOfficial/MR-EX-ASI-LSTM-Regressor-arz

## Resumen

MR-EX-ASI-LSTM-Regressor-arz es un regresor LSTM de gran simplicidad desarrollado por ExclusiveMoviesOfficial, entrenado desde cero sobre texto en arabe procedente de Tatoeba. No es un modelo de lenguaje generativo: es una red recurrente de 392 parametros que, dada una ventana de 64 bytes, predice en cada posicion los siguientes 8 valores de byte normalizados (byte/255). Su metrica es el error cuadratico medio (MSE) sobre ventanas reservadas.

El modelo destaca no por su capacidad, sino por su proposito comparativo: reproduce exactamente (hasta 17 digitos significativos) el resultado de otro regresor LSTM apilado del mismo autor, pero con un tiempo de ejecucion 10,2 veces menor (94,4 s frente a 963,1 s). La diferencia se debe unicamente a la sobrecarga del wrapper apilado, no a una mejora matematica. Es, por tanto, una pieza de documentacion tecnica sobre eficiencia de implementacion, no una herramienta de produccion.

El checkpoint se distribuye como archivo `.npz` de NumPy (4.968 bytes) sin objetos serializados con pickle, cargable sin codigo del repositorio. La licencia es propietaria (`exclusive-movies-ltd`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM simple (una capa oculta de 8 unidades), byte-level |
| Parametros totales | 392 (entrada 1, oculta 8, salida 8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de 64 bytes |
| Tipos de cuantizacion | no disponible (pesos en float64) |
| Idiomas soportados | arabe (texto de entrenamiento: Tatoeba Arabic) |
| Licencia | exclusive-movies-ltd (propietaria) |
| Formato de pesos | `.npz` de NumPy (Wx, Wh, b, head, bias, config) |

## Arquitectura y entrenamiento

La arquitectura es una LSTM clasica de una sola capa oculta con 8 unidades, implementada en NumPy puro (`math`, `copy` y `numpy` como unicas dependencias). La entrada es un byte normalizado y la salida son 8 valores de byte predichos para las siguientes posiciones. El modulo fuente es `neural_networks/recurrent/finite_lstm_regressor.py`, sin modificaciones, y hereda de `lstm_architecture.py`.

El entrenamiento se realizo con el `fit()` propio del modulo: SGD plano, un paso por llamada chunked, con un limite de 100 pasos y batch de 16. Se ejecutaron 4.000 llamadas de un paso sobre batches de 16, ciclando sobre las primeras 4.000 ventanas de entrenamiento, con tasa de aprendizaje 0,1, semilla 0 y CPU. El presupuesto de entrenamiento no es equivalente al de otras filas del mismo autor (que vieron 4.000 ventanas x 40 epocas), y el autor lo indica explicitamente. No se menciona RLHF, DPO ni ninguna innovacion como decodificacion especulativa o atencion lineal.

## Capacidades

- Prediccion de valores de byte: en cada posicion de una ventana de 64 bytes predice los siguientes 8 valores (byte/255).
- Regresion supervisada: el objetivo es minimizar el MSE sobre ventanas reservadas.
- No genera texto: el autor indica explicitamente que "no es un lector ni un generador".
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: solo se entreno con arabe.
- No dispone de modo thinking, vision ni audio.
- Carga segura sin pickle: el archivo `.npz` se abre con `allow_pickle=False`.

## Casos de uso

- Comparacion de eficiencia de implementaciones: sirve como referencia para medir la sobrecarga de wrappers frente a modulos planos en entrenamiento de redes recurrentes, con una diferencia medida de 10,2x en tiempo de reloj.
- Validacion de reproducibilidad numerica: permite comprobar que dos implementaciones distintas alcanzan el mismo MSE hasta 17 digitos significativos y que las diferencias de pesos son solo redondeo float64 (maximo 2,8e-16).
- Docencia e investigacion sobre LSTM: ejemplo minimo y autocontenido (392 parametros, NumPy puro) para ilustrar el funcionamiento interno de una LSTM y su entrenamiento con SGD.
- Analisis de rendimiento de entrenadores: el autor documenta que `fit()` hace deepcopy del conjunto de parametros en cada llamada y recorre filas y timesteps en Python; el modelo sirve como caso de estudio de cuellos de botella.
- Referencia de benchmarking de regresores byte-level: la metrica `valid_timestep_output_mean_squared_error` sobre 4.243 ventanas reservadas de Tatoeba Arabic (sha256 `368e5b247fdc3086bdfa78662eb05eb15684d221f7cfe5e8f9ae2cc12ab4204c`) puede usarse como linea base en experimentos similares.
- Verificacion de integridad de checkpoints: el archivo `row8_lstm.npz` (4.968 bytes, sha256 `6fe42f75b4d653940a797dc484d19027acc4e2bb86e263260d802cc24c3eaf54`) ejemplifica un flujo de carga y verificacion sin dependencias externas.

## Benchmarks y rendimiento

| Metrica | Antes del entrenamiento (init con semilla) | Despues del entrenamiento | Cambio |
|---|---|---|---|
| MSE en reserva | 0,4802234019084614 | 0,05573712901984632 | 0,42448627288861507 (reduccion relativa del 88,4%) |

Comparacion con el wrapper apilado del mismo autor (misma funcion, mismos datos, mismo presupuesto):

| | Wrapper apilado (fila 6) | Modulo plano (esta fila) |
|---|---|---|
| MSE en reserva antes | 0,4802234019084614 | 0,4802234019084614 |
| MSE en reserva despues | 0,05573712901984632 | 0,05573712901984632 |
| Tiempo de reloj | 963,1 s | 94,4 s |
| Segundos por actualizacion | 0,241 | 0,0236 |
| Bytes del checkpoint | 4.992 | 4.968 |

La metrica es el MSE sobre las 64 posiciones de cada ventana, con prediccion de los siguientes 8 bytes en cada posicion. El autor advierte que no es comparable con otras filas de regresores del mismo autor que solo puntuan la posicion final de la ventana. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; el checkpoint ocupa 4.968 bytes y los parametros son 392 en float64.
- GPU recomendadas: no se requiere GPU; el entrenamiento y la evaluacion se ejecutaron en CPU.
- Cabe en cualquier GPU de consumo y en CPU sin requisitos especiales.
- Opciones de despliegue: carga directa con NumPy (`np.load` con `allow_pickle=False`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: el entrenamiento de 4.000 actualizaciones tardo 94,4 s en CPU (0,0236 s por actualizacion). No se documenta latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MSE en reserva | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MR-EX-ASI-LSTM-Regressor-arz (esta ficha) | 392 | 64 bytes | 0,05573712901984632 | exclusive-movies-ltd | Hugging Face |
| Wrapper LSTM apilado del mismo autor (fila 6) | 392 | 64 bytes | 0,05573712901984632 | exclusive-movies-ltd | Hugging Face (mismo autor) |
| Otros regresores del mismo autor (puntuacion en posicion final) | no disponible | no disponible | no comparable | exclusive-movies-ltd | Hugging Face (mismo autor) |

No se conocen modelos comparables de terceros en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: predice valores de byte y no produce texto.
- Una sola semilla (semilla 0); no se midio la dispersion entre semillas.
- El presupuesto de entrenamiento no es equivalente al de otras filas del autor (4.000 llamadas de un paso frente a 4.000 ventanas x 40 epocas).
- No se ejecuto ninguna prueba de aceptacion para esta fila.
- Solo arabe; no hay soporte multilingue.
- La metrica no es comparable con las de otros regresores del autor que puntuan solo la posicion final.
- Licencia propietaria `exclusive-movies-ltd`: el uso comercial esta sujeto a los terminos del titular, no disponibles en la informacion proporcionada.
- Riesgo de alucinacion no aplicable en el sentido habitual, pero el modelo no debe interpretarse como generador fiable de texto.
- El checkpoint no es byte-identico al del wrapper apilado (nombres de capas y cadenas de configuracion distintos), aunque los valores de los parametros coinciden con diferencia maxima de 2,8e-16.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/MR-EX-ASI-LSTM-Regressor-arz
- Perfil del autor: https://huggingface.co/ExclusiveMoviesOfficial
- Licencia: https://huggingface.co/ExclusiveMoviesOfficial
- Kernel de entrenamiento citado: `midom80802000/row8-lstm-regressor`, version 3 (sin URL directa en la informacion disponible)
