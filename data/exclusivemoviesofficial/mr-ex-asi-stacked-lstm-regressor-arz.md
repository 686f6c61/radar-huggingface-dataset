# ExclusiveMoviesOfficial/MR-EX-ASI-Stacked-LSTM-Regressor-arz

## Resumen

MR-EX-ASI-Stacked-LSTM-Regressor-arz es un regresor de secuencias muy pequeno desarrollado por ExclusiveMoviesOfficial dentro de su linea "MR EX ASI". Se trata de una LSTM apilada entrenada desde cero sobre texto en arabe (Tatoeba Arabic) a nivel de byte, cuyo objetivo no es generar lenguaje, sino predecir los siguientes ocho valores de byte en cada posicion de una ventana de 64 bytes. El modelo forma parte de una serie de experimentos internos de la organizacion y se publica como checkpoint de NumPy, no como un modelo de lenguaje utilizable de forma general.

La relevancia tecnica es limitada: con solo 392 parametros (entrada de 1, una capa oculta de 8 unidades y salida de 8) y entrenamiento mediante SGD basico en CPU, el modelo sirve como pieza de validacion de la infraestructura propia de entrenamiento e inferencia del autor, no como herramienta de produccion. La model card es explicitamente cauta y senala que el modelo no es un lector ni un generador, que no reporta bits por byte y que no se ha ejecutado ninguna prueba de aceptacion.

Su publicacion resulta relevante unicamente en el contexto de reproducibilidad y trazabilidad de experimentos: incluye hashes del checkpoint y del conjunto de evaluacion, y documenta con precision la metrica empleada (MSE en todas las posiciones de la ventana), advirtiendo que no es comparable con otras filas del mismo proyecto que evaluan solo la ultima posicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM apilada (stacked LSTM) a nivel de byte, con capa de salida lineal |
| Parametros totales | 392 (entrada 1, una capa oculta de 8, salida 8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 64 bytes |
| Tipos de cuantizacion | No disponible (checkpoint en NumPy float, sin cuantizacion publicada) |
| Idiomas soportados | Arabe (codigo `ar`, variante `arz`) |
| Licencia | Exclusive Movies Ltd. (licencia personalizada, `license: other`) |
| Formato de pesos | Archivo `.npz` de NumPy (`row6_stacked_lstm.npz`, 4.992 bytes) |

## Arquitectura y entrenamiento

La arquitectura es una LSTM apilada implementada con codigo propio del repositorio del autor (`finite_stacked_lstm_regressor.py`, `stacked_lstm.py`, `finite_recurrent_ops.py`, `lstm_architecture.py`), con dos modulos auxiliares para `NeuralBase` y `ModuleConfig`. El modelo recibe una ventana de 64 bytes y, en cada posicion, predice los siguientes 8 valores de byte normalizados (byte/255). La salida es un vector de 8 valores continuos por posicion, no una distribucion de probabilidad sobre vocabulario.

El entrenamiento se realizo con el metodo `fit()` del propio modulo, que aplica SGD plano con un paso por llamada, con un limite de 100 pasos y batches de 16. Se ejecutaron 4.000 llamadas de un solo paso sobre batches de 16, recorriendo las primeras 4.000 ventanas de entrenamiento, con tasa de aprendizaje 0,1, semilla 0 y en CPU, durante 963,1 segundos. El autor advierte explicitamente que el presupuesto de entrenamiento no es equivalente al de otras filas del proyecto (4.000 ventanas x 40 epocas) y que la comparativa no procede.

## Capacidades

- Prediccion de los siguientes 8 valores de byte en cada posicion de una ventana de 64 bytes.
- Modelado estadistico de secuencias de bytes en arabe a nivel de caracter (no tokenizacion subword).
- Capacidad de regresion continua sobre representaciones de byte normalizadas (byte/255).
- No es un modelo de lenguaje: no genera texto, no produce distribuciones de vocabulario y no reporta bits por byte.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento, vision, audio ni capacidades multimodales.
- Soporte multilingue limitado al arabe (`ar`) segun la model card.

## Casos de uso

- Validacion de pipelines de entrenamiento propios: sirve como caso de prueba para verificar que la infraestructura de `fit()`, carga de checkpoints y evaluacion del autor funciona de extremo a extremo con un modelo minimo de 392 parametros.
- Reproduccion de experimentos de investigacion interna: al incluir hashes del checkpoint y del conjunto de evaluacion, permite reproducir la medicion de MSE antes y despues del entrenamiento en un entorno controlado.
- Pruebas de regresion de codigo de redes recurrentes: el modelo puede emplearse como fixture para comprobar que cambios en `finite_recurrent_ops.py` o `lstm_architecture.py` no alteran las salidas numericas esperadas.
- Referencia de linea base para modelos byte-level en arabe: ofrece un punto de partida con MSE de 0,0557 en el conjunto de evaluacion, util para detectar si un modelo mayor mejora o empeora en la misma metrica.
- Docencia de LSTMs apiladas: por su tamano reducido y su checkpoint en `.npz` sin objetos serializados, es adecuado para ilustrar el flujo de datos y las ecuaciones de una LSTM apilada con fines formativos.
- Evaluacion de seguridad de carga de checkpoints: al cargarse con `allow_pickle=False` y sin requerir codigo del repositorio, sirve como ejemplo de empaquetado seguro de pesos en NumPy.

## Benchmarks y rendimiento

| Metrica | Antes del entrenamiento (inicializacion con semilla) | Despues del entrenamiento |
|---|---|---|
| MSE en ventanas de evaluacion (todas las posiciones, prediccion de 8 bytes) | 0,4802234019084614 | 0,05573712901984632 |
| Reduccion relativa | — | 88,4 % (cambio absoluto 0,42448627288861507) |

Conjunto de evaluacion: Tatoeba Arabic, 4.243 ventanas, con hash sha256 `368e5b247fdc3086bdfa78662eb05eb15684d221f7cfe5e8f9ae2cc12ab4204c`. El autor advierte que esta metrica no es comparable con la de otras filas del proyecto que evaluan solo la ultima posicion de la ventana.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, y el modelo no es apto para ellos por su naturaleza de regresor de bytes.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el checkpoint ocupa 4.992 bytes y los 392 parametros caben en cualquier CPU.
- GPU recomendadas: no requiere GPU; el entrenamiento se ejecuto en CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: carga directa con NumPy (`np.load` con `allow_pickle=False`); no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; el autor no publica mediciones de inferencia, solo el tiempo de entrenamiento (963,1 s en CPU para 4.000 llamadas de `fit()`).

## Comparativa con modelos similares

No disponible. El autor indica explicitamente que no establece ranking frente a otras filas del proyecto porque la metrica y el presupuesto de entrenamiento difieren. No se han identificado modelos publicos comparables de regresion byte-level con 392 parametros y esta instrumentacion concreta.

## Limitaciones y advertencias

- Una sola semilla (semilla 0); no se ha medido la dispersion entre semillas.
- Sin ranking frente a otros modelos del proyecto: metrica distinta y presupuesto de entrenamiento distinto.
- No es un lector ni un generador: predice valores de byte y no produce texto.
- Sin prueba de aceptacion: el estado interno del modulo registra `trained_model_acceptance: False`.
- Entrenamiento limitado: 4.000 llamadas de un solo paso sobre batches de 16, con SGD plano y tasa de aprendizaje 0,1; no se ha explorado ajuste de hiperparametros.
- Capacidad expresiva muy reducida: 392 parametros y una capa oculta de 8 unidades limitan severamente la calidad de las predicciones.
- Cobertura linguistica restringida al arabe (`ar`) segun la model card.
- Licencia personalizada de Exclusive Movies Ltd. (`license: other`), con enlace a la pagina de la organizacion; conviene revisar las condiciones antes de cualquier uso comercial.
- Riesgo de alucinacion no aplicable en el sentido habitual, pero el modelo puede producir predicciones de byte sin sentido fuera de la distribucion de entrenamiento.
- El checkpoint se distribuye como `.npz` de NumPy; debe cargarse con `allow_pickle=False` para evitar riesgos de deserializacion.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/MR-EX-ASI-Stacked-LSTM-Regressor-arz
- Pagina de licencia del autor: https://huggingface.co/ExclusiveMoviesOfficial
- Kernel de entrenamiento citado en la model card: `midom80802000/row6-stacked-lstm-regressor` (no se proporciona URL directa en la informacion disponible)
