# ExclusiveMoviesOfficial/MR-EX-ASI-LSTM-Sequence-Regressor-arz

## Resumen

MR-EX-ASI-LSTM-Sequence-Regressor-arz es una red LSTM de juguete publicada por ExclusiveMoviesOfficial en Hugging Face. No es un modelo de lenguaje: es un regresor de secuencias a nivel de byte que, dada una ventana de 64 bytes (t-63..t), predice los siguientes 8 valores de byte como numeros reales en el intervalo [0, 1]. Se entreno desde cero sobre texto en arabe de Tatoeba con el entrenador propio del autor (`LstmArchitecture.fit_sequence`), usando inicializacion Glorot determinista y Adam sobre gradientes exactos.

El modelo tiene 320 parametros en total (hidden de 8 unidades, ventana de 64 bytes, horizonte de 8 y un canal de entrada) y se distribuye como un archivo NumPy de 3.732 bytes (`row4_lstm.npz`) que contiene `Wx` (1,32), `Wh` (8,32), `b` (32) y una cadena `config`. Su relevancia es puramente demostrativa: sirve como prueba de que la arquitectura LSTM del autor entrena de extremo a extremo con una metrica medida antes y despues del entrenamiento (MSE en ventanas reservadas), no como una herramienta de generacion o comprension de texto.

La ficha describe un artefacto experimental de 34,1 segundos de computo en CPU, con un unico seed (seed 0) y sin pruebas de aceptacion ejecutadas. Cualquier uso en produccion de NLP queda fuera de su alcance declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM recurrente a nivel de byte (implementacion propia en `neural_networks/recurrent/lstm_architecture.py`) |
| Parametros totales | 320 (hidden 8, ventana 64 bytes, horizonte 8, un canal de entrada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de entrada de 64 bytes; horizonte de prediccion de 8 bytes |
| Tipos de cuantizacion | no disponible (pesos en punto flotante NumPy; no se documenta cuantizacion) |
| Idiomas soportados | arabe (ar); entrenado sobre Tatoeba Arabic |
| Licencia | exclusive-movies-ltd (licencia personalizada, `license: other`) |
| Formato de pesos | archivo NumPy `.npz` (`row4_lstm.npz`, 3.732 bytes, sha256 `75007257964235e8f509e9bdef916548b19ff8d9babe63a6d2c1ff21dec8aded`) |

## Arquitectura y entrenamiento

La arquitectura es una LSTM estandar con estado oculto de 8 dimensiones que consume una ventana de 64 bytes y emite 8 valores continuos en [0, 1], uno por cada byte futuro a predecir. Los tensores publicados son `Wx` de forma (1,32), `Wh` de forma (8,32) y el sesgo `b` de forma (32); el archivo incluye ademas una cadena `config`. El entrenamiento se realizo con `LstmArchitecture.fit_sequence`, con inicializacion Glorot determinista a partir de una semilla y optimizacion Adam sobre gradientes exactos calculados por `sequence_backward`. No se reimplemento la matematica recurrente para este modelo.

El run se ejecuto en el kernel `midom80802000/row4-lstm-sequence`: 40 epocas, 4.000 ventanas de entrenamiento, tasa de aprendizaje 0,02, seed 0, en CPU, con una duracion de 34,1 segundos. Las perdidas de las tres ultimas epocas fueron 0,05709, 0,05721 y 0,05732, es decir, planas al detenerse el entrenamiento; una epoca alcanzo el recorte por norma de gradiente. La evaluacion se hizo sobre una particion reservada de Tatoeba Arabic de 4.243 ventanas (sha256 `368e5b247fdc3086bdfa78662eb05eb15684d221f7cfe5e8f9ae2cc12ab4204c`), obteniendo un MSE de 0,38800462111176987 antes del entrenamiento y 0,05717151485933865 despues, una reduccion relativa del 85,3 % (0,33083310625243123 en terminos absolutos). El autor advierte explicitamente que esta metrica no es bits por byte y que solo es comparable con runs que predigan 8 valores de byte desde la misma ventana.

## Capacidades

- Prediccion de los 8 valores de byte siguientes a una ventana de 64 bytes, como valores reales en [0, 1].
- Regresion de secuencias a nivel de byte sobre texto en arabe.
- Carga segura como archivo NumPy sin objetos serializados (`allow_pickle=False`), sin necesidad de codigo del repositorio.
- No es un modelo de lenguaje: no genera texto ni realiza lectura o comprension.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: solo arabe.
- No dispone de modo de pensamiento, vision ni audio.

## Casos de uso

- Demostracion educativa de entrenamiento LSTM desde cero: el modelo permite reproducir en 34 segundos de CPU un ciclo completo de inicializacion, entrenamiento con Adam y evaluacion con MSE antes y despues, util en materiales didacticos sobre redes recurrentes.
- Verificacion de pipelines de carga segura de pesos: al ser un `.npz` sin pickles, sirve para probar rutinas de carga con `allow_pickle=False` y comprobacion de hashes sha256 en entornos de integracion continua.
- Pruebas de regresion de infraestructura de entrenamiento: el run documentado (kernel, seed, hiperparametros, hashes) funciona como caso de referencia para validar que un framework propio de entrenamiento produce resultados reproducibles.
- Banco de pruebas de metricas de evaluacion: su MSE sobre 4.243 ventanas reservadas permite comprobar la implementacion de evaluadores que comparan predicciones de 8 bytes frente a objetivos continuos.
- Estudio comparativo de instrumentos de medida: el autor lo usa para contrastar su metrica de regresion de 8 valores con metricas de bits por byte y con MSE de prediccion de un solo byte, lo que resulta util en discusiones metodologicas.
- Prototipado de modelos de juguete en entornos sin GPU: con 320 parametros y 3,7 KB de pesos, es adecuado para pruebas de humo de librerias de carga de modelos o de visores de checkpoints en documentacion interna.

## Benchmarks y rendimiento

| Metrica | Antes del entrenamiento (pesos iniciales con seed) | Despues del entrenamiento | Cambio |
|---|---|---|---|
| MSE en ventanas reservadas (Tatoeba Arabic, 4.243 ventanas) | 0,38800462111176987 | 0,05717151485933865 | 0,33083310625243123 (reduccion relativa del 85,3 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica que la metrica reportada no es comparable con filas de bits por byte ni con modelos que predicen un unico byte.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; los pesos ocupan 3.732 bytes en disco y 320 parametros en memoria.
- GPU recomendadas: no se requiere GPU; el entrenamiento documentado se ejecuto en CPU en 34,1 segundos.
- Cabe en cualquier GPU de consumo y tambien en CPU, telefonos o microcontroladores.
- Opciones de despliegue: carga directa con NumPy (`np.load` con `allow_pickle=False`); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje con pesos en safetensors o GGUF.
- Latencia y throughput: no disponibles de forma explicita; el unico dato de computo es la duracion del entrenamiento (34,1 segundos en CPU para 40 epocas y 4.000 ventanas).

## Comparativa con modelos similares

No disponible. El autor no proporciona comparaciones con otros modelos y la metrica empleada (MSE de prediccion de 8 valores de byte) solo es comparable con runs que predigan 8 bytes desde la misma ventana, segun la propia model card.

## Limitaciones y advertencias

- Un unico seed (seed 0); no se ha medido la dispersion entre semillas.
- No se ejecuto ninguna prueba de aceptacion: el valor de retorno del entrenador incluye `"trained_model_acceptance": false`.
- Tamano deliberadamente minimo (320 parametros, 34 segundos de computo): es una demostracion, no una declaracion de capacidad.
- No es un lector ni un generador: predice valores de byte y no produce texto ni garantiza calidad aguas abajo.
- La metrica reportada no es bits por byte y no es comparable con modelos que predicen un solo byte.
- Entrenado exclusivamente con texto en arabe de Tatoeba; no hay cobertura de otros idiomas.
- Ventana de contexto fija de 64 bytes y horizonte de 8 bytes; no admite contextos mas largos.
- Licencia personalizada `exclusive-movies-ltd` (`license: other`): las condiciones de uso comercial no estan detalladas en la informacion disponible y deben consultarse en el enlace de licencia del autor.
- Las perdidas de las ultimas tres epocas estaban planas y una epoca alcanzo el recorte por norma de gradiente, lo que sugiere que el entrenamiento no estaba mejorando de forma apreciable al detenerse.
- Riesgo de alucinacion no aplicable en el sentido habitual, al no generar texto; el riesgo es de predicciones de byte sin significado linguistico garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/MR-EX-ASI-LSTM-Sequence-Regressor-arz
- Licencia (enlace del autor): https://huggingface.co/ExclusiveMoviesOfficial
- Perfil del autor: https://huggingface.co/ExclusiveMoviesOfficial
