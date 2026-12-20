# ExclusiveMoviesOfficial/MR-EX-ASI-GRU-Sequence-Regressor-arz

## Resumen

MR-EX-ASI-GRU-Sequence-Regressor-arz es un modelo recurrente de tipo GRU entrenado desde cero por ExclusiveMoviesOfficial sobre texto en arabe (Tatoeba Arabic). Su tarea no es la generacion de lenguaje, sino la regresion de secuencia a nivel de byte: dado un ventana de 64 bytes, predice los 8 valores de byte siguientes como numeros reales en el intervalo [0, 1]. La metrica empleada es el error cuadratico medio (MSE) sobre ventanas reservadas.

El modelo es deliberadamente minimo: 264 parametros en total, con estado oculto de 8 unidades y una unica canal de entrada. Se publica como un archivo NPZ de NumPy de 3.522 bytes, sin objetos serializados con pickle, lo que permite cargarlo con `allow_pickle=False` sin ejecutar codigo del repositorio. Su relevancia es metodologica: demuestra que la arquitectura GRU del proyecto (convencion de puertas al estilo PyTorch, reset-after) entrena de extremo a extremo con una medicion antes y despues del entrenamiento.

No es un modelo de lenguaje, no genera texto y no publica bits por byte. La reduccion de MSE reportada es del 90,7 % respecto a la inicializacion Glorot con semilla fija.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU (recurrente, convencion de puertas PyTorch, reset-after) |
| Parametros totales | 264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de 64 bytes de entrada, horizonte de prediccion de 8 bytes |
| Tipos de cuantizacion | no disponible (pesos en precision nativa del NPZ) |
| Idiomas soportados | arabe (ar) |
| Licencia | exclusive-movies-ltd (licencia propietaria, etiqueta `other`) |
| Formato de pesos | NPZ de NumPy (`row5_gru.npz`, 3.522 bytes) |

## Arquitectura y entrenamiento

La red es un GRU con estado oculto de 8 unidades y una unica canal de entrada. Los tensores publicados son `Wx` de forma (1, 24), `Wh` de forma (8, 24), `bx` de 24 y `bh` de 24, ademas de una cadena `config`. El modulo procede de `neural_networks/recurrent/gru_architecture.py`, con dos modulos stub para `NeuralBase` y `ModuleConfig`. El repositorio incluye el paso forward y backward del modulo, pero no un entrenador; el bucle de Adam se escribio sobre `sequence_forward` y `sequence_backward`.

El entrenamiento se ejecuto en CPU durante 21,0 segundos, con 40 epocas, 4.000 ventanas de entrenamiento, Adam con tasa de aprendizaje 0,02, recorte de norma de gradiente de 1,0 y semilla 0, sin pasos recortados. La perdida de entrenamiento bajo de 0,6090 a 0,0571; las tres ultimas epocas registraron 0,05761, 0,05737 y 0,05710. La evaluacion se hizo sobre 4.243 ventanas reservadas de Tatoeba Arabic (sha256 `368e5b247fdc3086bdfa78662eb05eb15684d221f7cfe5e8f9ae2cc12ab4204c`).

## Capacidades

- Regresion de secuencia a nivel de byte: predice los 8 valores de byte siguientes a partir de una ventana de 64 bytes.
- Modelado de dependencias locales en texto arabe a nivel de byte.
- Inferencia con NumPy puro, sin dependencias de frameworks de aprendizaje profundo.
- Carga segura sin pickle (`allow_pickle=False`).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling, function calling ni agentes multi-paso.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Demostracion de entrenamiento end-to-end de la arquitectura GRU del proyecto: sirve como referencia reproducible (semilla 0, 21 segundos de CPU) para validar que el modulo GRU del repositorio aprende con una medicion antes y despues.
- Prueba de regresion de infraestructura de entrenamiento: al ser un modelo de 264 parametros y 3.522 bytes, permite verificar pipelines de carga, evaluacion y verificacion de hashes sin coste computacional.
- Comparacion controlada de arquitecturas recurrentes: comparte instrumento de evaluacion con la fila LSTM del mismo proyecto (8 bytes predichos desde ventana de 64 bytes), lo que permite contrastar MSE entre ambas con las mismas ventanas reservadas.
- Analisis de modelado de bytes en arabe: util para estudiar la predictibilidad local de secuencias de bytes en Tatoeba Arabic con un modelo minimo y sin sesgos de tokenizacion.
- Docencia y experimentacion sobre GRU: el modelo permite inspeccionar pesos y matrices de puertas (formas (1, 24), (8, 24), (24)) en un caso real y de tamano manejable.
- Verificacion de carga segura de artefactos: ejemplo practico de publicacion de pesos en NPZ sin pickle, con hash verificable, para auditorias de cadena de suministro de modelos.

## Benchmarks y rendimiento

| Metrica | Antes del entrenamiento (Glorot, semilla fija) | Despues del entrenamiento | Cambio |
|---|---|---|---|
| MSE en ventanas reservadas (8 bytes predichos desde ventana de 64 bytes) | 0,6097106524581675 | 0,05669217957555931 | 0,5530184728826082 (reduccion relativa del 90,7 %) |

- Conjunto reservado: Tatoeba Arabic, 4.243 ventanas, sha256 `368e5b247fdc3086bdfa78662eb05eb15684d221f7cfe5e8f9ae2cc12ab4204c`.
- Perdida de entrenamiento: de 0,6090 a 0,0571 en 40 epocas; ultimas tres epocas: 0,05761, 0,05737, 0,05710.
- Referencia interna del mismo proyecto: la fila LSTM alcanza 0,05717151485933865 con el mismo instrumento; la diferencia de 0,0005 es menor que la dispersion entre semillas medida hasta ahora en el proyecto, y cada fila usa una sola semilla.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; el archivo de pesos ocupa 3.522 bytes y la carga se realiza en memoria principal con NumPy.
- GPU recomendadas: no requiere GPU; el entrenamiento se ejecuto en CPU en 21,0 segundos.
- Cabe en cualquier GPU de consumo y en CPU sin requisitos especiales.
- Opciones de despliegue: NumPy puro (`np.load("row5_gru.npz", allow_pickle=False)`); no se ha publicado integracion con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un regresor de este tipo.
- Latencia y throughput: no disponibles de forma explicita; el coste de inferencia es despreciable para 264 parametros y ventanas de 64 bytes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / instrumento | MSE reservado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MR-EX-ASI-GRU-Sequence-Regressor-arz | 264 | ventana 64 bytes, horizonte 8 bytes | 0,05669217957555931 | exclusive-movies-ltd | Hugging Face (0 descargas, 0 likes) |
| Fila LSTM del mismo proyecto | no disponible | ventana 64 bytes, horizonte 8 bytes | 0,05717151485933865 | no disponible | no disponible |
| Fila GRU finita del mismo proyecto | no disponible | MSE de un solo byte | no comparable | no disponible | no disponible |

No se dispone de otros modelos comparables en la informacion proporcionada. La comparacion con la fila LSTM se limita al mismo instrumento de evaluacion y a una unica semilla por fila, por lo que no permite concluir superioridad de una arquitectura sobre otra.

## Limitaciones y advertencias

- Una sola semilla (semilla 0); la dispersion entre semillas no se ha medido, por lo que los resultados no son una clasificacion robusta.
- No es un modelo de lenguaje: no genera texto, no lee texto y no informa de bits por byte.
- El MSE no es comparable con el MSE de un solo byte de la fila GRU finita ni con metricas de bits por byte de otros modelos.
- Limitado al arabe (Tatoeba Arabic); no hay evidencia de generalizacion a otros idiomas.
- Ventana de contexto muy corta (64 bytes) y horizonte de prediccion de 8 bytes.
- Licencia propietaria `exclusive-movies-ltd` (etiqueta `other`); el uso comercial requiere consultar los terminos del autor, enlazados en su perfil de Hugging Face.
- El optimizador Adam no forma parte del repositorio original; el bucle de entrenamiento se escribio sobre el modulo, lo que afecta a la reproducibilidad exacta fuera de ese entorno.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay pipeline declarado ni documentacion de despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/MR-EX-ASI-GRU-Sequence-Regressor-arz
- Perfil del autor y terminos de licencia: https://huggingface.co/ExclusiveMoviesOfficial
- Kernel de entrenamiento citado en la model card: `midom80802000/row5-gru-architecture` (no se proporciona URL en la informacion disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
