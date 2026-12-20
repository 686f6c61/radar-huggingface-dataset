# ExclusiveMoviesOfficial/MR-EX-ASI-Bidirectional-LSTM-Regressor-arz

## Resumen

MR-EX-ASI-Bidirectional-LSTM-Regressor-arz es un modelo de regresión a nivel de byte desarrollado por ExclusiveMoviesOfficial (Exclusive Movies Ltd.) dentro de una familia interna de experimentos denominada "estate". No es un modelo de lenguaje generativo: es una LSTM bidireccional entrenada desde cero con NumPy que, dada una ventana de 64 bytes, predice en cada posición los siguientes 8 valores de byte normalizados (byte/255). El objetivo es medir el error cuadrático medio (MSE) de regresión sobre texto árabe de Tatoeba.

El modelo tiene 776 parámetros (entrada de 1 dimensión, una capa oculta de 8 unidades por dirección, salida de 8) y se publica como referencia metodológica, no como herramienta de producción. Su rasgo distintivo es que es no causal: la pasada inversa lee bytes posteriores a la posición evaluada, por lo que su error no es alcanzable por un modelo en streaming ni comparable con las filas causales del mismo estate.

Su relevancia es acotada pero explícita: sirve como punto de comparación etiquetado para estudiar si la bidireccionalidad aporta ventaja en regresión de bytes con presupuestos de entrenamiento pequeños. El propio autor advierte que, con 4.000 actualizaciones, la diferencia frente a la versión causal es de 8,6e-08 en MSE, por lo que no debe citarse como evidencia de que la bidireccionalidad ayude.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM bidireccional (no causal), 1 capa oculta de 8 unidades por direccion |
| Parametros totales | 776 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana fija de 64 bytes |
| Tipos de cuantizacion | no disponible (pesos en precision nativa NumPy, checkpoint de 8.858 bytes) |
| Idiomas soportados | Arabe (ar) |
| Licencia | exclusive-movies-ltd (licencia "other" definida por Exclusive Movies Ltd.) |
| Formato de pesos | Archivo NumPy `.npz` (`row7_bilstm.npz`), sin objetos pickled |

## Arquitectura y entrenamiento

La arquitectura es una LSTM bidireccional de una sola capa oculta con 8 unidades por dirección, entrada de dimensión 1 y cabeza de salida de 8 valores. El código fuente proviene de la cadena `finite_bidirectional_lstm_regressor.py` -> `finite_stacked_lstm_regressor.py` -> `stacked_lstm.py` -> `finite_recurrent_ops.py` -> `lstm_architecture.py`, con dos módulos stub para `NeuralBase` y `ModuleConfig`. El propio encabezado del módulo indica que no es un modelo causal en streaming.

El entrenamiento se realizó con el método `fit()` del propio módulo: SGD plano, un paso por llamada, con `steps` limitado a 100 y batch a 16. Se ejecutaron 4.000 llamadas de un solo paso sobre lotes de 16, ciclando sobre las primeras 4.000 ventanas de entrenamiento, con tasa de aprendizaje 0,1, semilla 0 y ejecución en CPU durante 2.240,8 segundos. El corpus es Tatoeba Arabic. El conjunto de validación (held-out) comprende 4.243 ventanas, con hash SHA-256 `368e5b247fdc3086bdfa78662eb05eb15684d221f7cfe5e8f9ae2cc12ab4204c`. El presupuesto de entrenamiento no es equivalente al de otras filas del estate (4.000 ventanas x 40 épocas), y el autor lo señala explícitamente.

## Capacidades

- Regresión de valores de byte: en cada posición de una ventana de 64 bytes predice los 8 valores de byte siguientes (normalizados como byte/255).
- Procesamiento bidireccional no causal: usa tanto el contexto anterior como el posterior dentro de la ventana.
- Evaluación de error cuadrático medio sobre ventanas held-out de texto árabe.
- No genera texto, no es un modelo de lenguaje y no informa de bits por byte.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No soporta inferencia en streaming ni autorregresiva.

## Casos de uso

- Referencia metodológica para experimentos de regresión de bytes: sirve como fila etiquetada "no causal" en comparativas internas de arquitecturas recurrentes, permitiendo aislar el efecto de la bidireccionalidad frente a la versión causal con el mismo presupuesto.
- Estudio de la relación entre presupuesto de entrenamiento y ganancia de la bidireccionalidad: con 4.000 actualizaciones la diferencia de MSE frente al modelo causal es de 8,6e-08, lo que permite documentar que a ese presupuesto la ventaja es despreciable.
- Validación de pipelines de entrenamiento NumPy: al ser un `.npz` sin pickles y con solo 776 parámetros, es útil para verificar cadenas de carga, hashes y reproducibilidad de checkpoints en entornos sin dependencias de deep learning.
- Pruebas de evaluación determinista sobre un conjunto held-out fijo: el hash del conjunto de validación permite comprobar que la evaluación se ejecuta sobre los mismos bytes que otras filas del estate.
- Docencia sobre modelos no causales: ilustra de forma mínima (776 parámetros, 8.858 bytes de checkpoint) la diferencia entre modelos causales y no causales y por qué sus métricas no son comparables.
- Auditoría de licencias y trazabilidad de artefactos: el checkpoint incluye hash SHA-256 verificado tras la subida, lo que facilita la verificación de integridad en repositorios internos.

## Benchmarks y rendimiento

| Metrica | Antes del entrenamiento (init con semilla) | Despues del entrenamiento |
|---|---|---|
| MSE held-out (todas las 64 posiciones, prediciendo los 8 bytes siguientes) | 0,4594637090171623 | 0,05573704292956597 |
| Cambio | — | 0,40372666608759633 (reduccion relativa del 87,9 %) |

Comparación con la fila causal del estate (mismo corpus, mismas 64 posiciones, mismas 4.243 ventanas held-out, mismas 4.000 llamadas `fit()` de un paso con lotes de 16, tasa 0,1, semilla 0, ancho oculto 8):

| Modelo | Parametros | MSE held-out |
|---|---|---|
| LSTM apilada causal | 392 | 0,05573712901984632 |
| Este modelo bidireccional | 776 | 0,05573704292956597 |
| Diferencia | — | 8,6e-08 |

El autor indica que ninguno de los dos entrenamientos ha convergido y que los objetivos premian cosas distintas en convergencia; la diferencia no debe interpretarse como evidencia de que la bidireccionalidad ayude en regresión de bytes.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para el checkpoint (8.858 bytes) y el estado de inferencia; el modelo cabe en CPU sin GPU.
- GPU recomendadas: no aplica; la ejecución documentada se realizó en CPU (2.240,8 s para 4.000 llamadas `fit()` de un paso).
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: carga directa con `numpy.load("row7_bilstm.npz", allow_pickle=False)`; no requiere vLLM, llama.cpp, Ollama ni TGI, y no es compatible con ellos al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma explícita; el único dato temporal es el tiempo total de entrenamiento en CPU (2.240,8 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MSE held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MR-EX-ASI-Bidirectional-LSTM-Regressor-arz | 776 | Ventana de 64 bytes | 0,05573704292956597 | exclusive-movies-ltd | Hugging Face (0 descargas, 0 likes) |
| LSTM apilada causal del estate | 392 | Ventana de 64 bytes | 0,05573712901984632 | no disponible | Interna del estate |
| Otras filas del estate | no disponible | no disponible | No comparables (instrumento distinto) | no disponible | Interna del estate |

No se conocen modelos públicos comparables de regresión de bytes con LSTM bidireccional de este tamano y licencia; el propio autor restringe la comparación a la fila causal del mismo estate.

## Limitaciones y advertencias

- No es causal: no puede usarse para inferencia en streaming ni autorregresiva; su puntuación depende de bytes que no estarían disponibles en el momento de la predicción.
- No es un modelo de lenguaje: no genera texto, no informa de bits por byte y no debe evaluarse con métricas de LM.
- Entrenado con una única semilla (semilla 0); no se midió la dispersión entre semillas.
- No hay ranking frente a otras filas del estate: el presupuesto de entrenamiento y la información disponible en inferencia difieren.
- No se ejecutó ninguna prueba de aceptación (acceptance test) para esta fila.
- El presupuesto de entrenamiento no es paritario con otras filas del estate (4.000 llamadas de un paso frente a 4.000 ventanas x 40 épocas).
- Licencia "exclusive-movies-ltd" (categoría "other"): las condiciones concretas de uso comercial no están detalladas en la información disponible y deben consultarse en el enlace de licencia del autor.
- Riesgo de alucinación: no aplica en el sentido habitual, pero el modelo no produce texto y sus predicciones son valores de byte sin validación semántica.
- Sesgos: no disponibles; el corpus es Tatoeba Arabic y no se documenta composición ni cobertura dialectal más allá de la etiqueta "ar".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/MR-EX-ASI-Bidirectional-LSTM-Regressor-arz
- Licencia: https://huggingface.co/ExclusiveMoviesOfficial
- Kernel de entrenamiento: `midom80802000/row7-bidirectional-lstm` (referenciado en la model card; no se proporciona URL directa)
