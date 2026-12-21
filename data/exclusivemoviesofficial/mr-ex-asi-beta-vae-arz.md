# ExclusiveMoviesOfficial/MR-EX-ASI-Beta-VAE-arz

## Resumen

MR-EX-ASI-Beta-VAE-arz es un modelo generativo de tipo beta-VAE (autoencoder variacional con ponderacion beta de la divergencia KL) entrenado desde cero por ExclusiveMoviesOfficial. No es un modelo de lenguaje: opera sobre bloques de 8 bytes consecutivos de texto en arabe procedente del corpus Tatoeba, codificando cada bloque en un latente gaussiano de 4 dimensiones y reconstruyendolo mediante un decodificador que emite 8 distribuciones categoricas independientes de 256 clases.

El modelo tiene 133.576 parametros y se publica en formato NumPy (`.npz`), con dos brazos de entrenamiento identicos en arquitectura que solo difieren en el valor de beta: beta = 1.0 y beta = 0.1. El interes tecnico del artefacto es experimental: demuestra de forma medible el fenomeno de colapso del latente en beta-VAE (con beta = 1.0 el termino KL cae a 3,10e-07 bits por dimension y el modelo degenera en un producto de marginales por posicion) frente a un brazo con beta = 0.1 donde el latente si transporta informacion y la cota de ELBO negativo baja 2,21 bits por dimension respecto al histograma independiente.

Su relevancia es acotada pero clara para investigadores: sirve como caso reproducible y verificable de estimacion de densidad sobre datos discretos, con artefactos de medicion adjuntos (ficheros JSON con la tabla de resultados) y un protocolo de comprobacion numerica frente a funciones de referencia en NumPy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Beta-VAE sobre bloques de 8 bytes: encoder de tabla de bytes (8x256x32), latente gaussiano de 4 dimensiones, decodificador tanh de 32 unidades y 8 salidas categoricas independientes de 256 clases |
| Parametros totales | 133.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el modelo procesa bloques fijos de 8 bytes adyacentes, sin contexto largo |
| Tipos de cuantizacion | no disponible; los pesos se almacenan como un vector plano float64 |
| Idiomas soportados | no disponible como listado formal; los datos de entrenamiento son frases en arabe de Tatoeba |
| Licencia | exclusive-movies-ltd (propietaria, EXCLUSIVE MOVIES LTD) |
| Formato de pesos | `.npz` de NumPy con un vector plano `w` en orden de modulo y una cadena `config` |

## Arquitectura y entrenamiento

La arquitectura es un beta-VAE discreto. El encoder recibe 8 bytes y aplica una tabla de embedding de dimension 8x256x32; a partir de esa representacion se obtienen la media y el logaritmo de la varianza de un latente gaussiano de 4 dimensiones. El decodificador es una capa tanh de 32 unidades que alimenta 8 cabezas categoricas independientes de 256 clases, una por cada posicion del bloque. La divergencia KL se calcula con la funcion `kl_gaussian(mu, logvar, beta)` del propio modulo y el muestreo con `reparameterize(mu, logvar, eps)`, sin rederivacion.

El entrenamiento se realizo desde cero sobre bloques de 8 bytes de Tatoeba Arabic: 340.459 bloques de entrenamiento y 38.194 bloques de validacion (fichero `heldout.txt` con sha256 `368e5b24...4204c`). Se uso el optimizador Adam, 6.000 pasos, tamano de lote 512, tasa de aprendizaje 3e-3 con decaimiento coseno y semilla 0. El tiempo de ejecucion fue de 85,4 s para beta = 1.0 y 84,6 s para beta = 0.1, ambos en CPU. Antes de entrenar, el harness verifica que la ruta de entrenamiento en PyTorch coincide con las funciones NumPy de referencia sobre entradas fijas: diferencia absoluta de 0,0 tanto en KL como en reparametrizacion en float64, y se rechaza el entrenamiento si alguna supera 1e-12.

## Capacidades

- Modelado de densidad sobre bloques de 8 bytes discretos, con salida de 8 distribuciones categoricas de 256 clases.
- Codificacion en un espacio latente gaussiano continuo de 4 dimensiones y muestreo mediante reparametrizacion.
- Estimacion de cotas de ELBO negativo en bits por dimension con un protocolo de 8 extracciones Monte-Carlo fijas por elemento.
- Reproduccion determinista de la medicion para una semilla dada.
- No es un modelo de lenguaje: no genera texto libre, no responde instrucciones y no tiene soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de pensamiento, vision ni audio.

## Casos de uso

- Docencia y validacion del colapso del latente en beta-VAE: el par de brazos beta = 1.0 y beta = 0.1 permite mostrar en un laboratorio como el termino KL se anula y el modelo degenera en un producto de marginales, con numeros medidos y reproducibles.
- Investigacion en estimacion de densidad discreta: sirve como linea base verificable frente a histogramas independientes por posicion, con cota de ELBO negativo comparada directamente contra la longitud de codigo exacta del histograma.
- Pruebas de harness de entrenamiento: los ficheros `.npz` y los `record.json` permiten comprobar que un pipeline de entrenamiento reproduce bit a bit las funciones de referencia `kl_gaussian` y `reparameterize` en float64.
- Analisis de sensibilidad al hiperparametro beta: el mismo codigo y los mismos datos con dos valores de beta permiten aislar el efecto de la ponderacion KL sin confundirlo con cambios de arquitectura o de datos.
- Auditoria de artefactos de machine learning: el repositorio incluye hashes sha256 de pesos, registros y del fichero de validacion, util para verificar integridad en pipelines de trazabilidad.
- Referencia para modelos de bytes de juguete en CPU: con 133.576 parametros y un entrenamiento de menos de 90 segundos en CPU, es adecuado como ejemplo minimo de un modelo generativo entrenado desde cero sin GPU.

## Benchmarks y rendimiento

Las mediciones publicadas usan ELBO negativo en bits por dimension sobre los bloques de validacion, con 8 extracciones Monte-Carlo fijas por elemento. Es una cota, no una verosimilitud exacta.

| Brazo | Antes (inicio, semilla 0) | Despues (6.000 pasos) | Cambio | Componente KL | Cota menos histograma independiente |
|---|---|---|---|---|---|
| beta = 1.0 | 8,002927705334073 | 4,060169183955279 | -3,942758521378795 | 3,10e-07 | -1,47e-05 |
| beta = 0.1 | 7,996214171212928 | 1,8459599362239154 | -6,1502542349890135 | 0,1008 | -2,214223928148932 |

Referencias medidas sobre los mismos bloques de validacion:

| Referencia | bits/dimension |
|---|---|
| Uniforme | 8,0 |
| Histograma independiente por posicion de 256 bins con suavizado add-0.5 | 4,060183864372847 |
| Gaussiana independiente por posicion | 7,958573744025896 |

## Requisitos de hardware

- Inferencia en CPU: el modelo tiene 133.576 parametros almacenados en float64 (vector plano de aproximadamente 1,07 MB por fichero `.npz`), por lo que cabe en cualquier maquina convencional.
- VRAM estimada: no disponible; el artefacto publicado es NumPy y no requiere GPU.
- GPU recomendadas: no aplica; no se documenta despliegue en GPU.
- Cabe en GPU de consumo: si, en cualquier GPU, aunque no es necesario dado el tamano.
- Opciones de despliegue: no hay soporte de vLLM, llama.cpp, Ollama ni TGI; la reconstruccion del modelo se hace con la clase `BetaVAE` de `row14.py`, incluida en el codigo del kernel de Kaggle, cargando el vector `w` y la cadena `config` del `.npz`.
- Latencia y throughput: no disponibles como cifras de inferencia; el entrenamiento completo de 6.000 pasos tardo 85,4 s (beta = 1.0) y 84,6 s (beta = 0.1) en CPU.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. El propio autor indica que este artefacto no es un modelo de lenguaje y no es comparable con filas de bits por byte, por tratarse de otra unidad, otro objeto y otro instrumento de medida. Las unicas referencias cuantitativas disponibles son las lineas base sobre los mismos bloques de validacion (uniforme, histograma independiente y gaussiana independiente), recogidas en la seccion de benchmarks.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no sigue instrucciones y no debe evaluarse con benchmarks de LLM.
- Modela bloques fijos de 8 bytes adyacentes; no hay contexto largo ni dependencias mas alla de esos 8 bytes.
- La metrica publicada es una cota (ELBO negativo), no una verosimilitud exacta: que la cota de beta = 0.1 quede por debajo de la longitud de codigo exacta del histograma no prueba que el modelo sea mejor que el histograma.
- La cota con 8 extracciones Monte-Carlo es determinista para la semilla empleada, pero no es un valor convergido; haria falta un estimador mas ajustado (mas extracciones o importance weighting) para comparar de forma justa.
- Con beta = 1.0 el latente colapsa y el modelo equivale practicamente a un producto de marginales por posicion.
- Los datos de entrenamiento son frases en arabe de Tatoeba; no se documenta cobertura de otros idiomas ni evaluacion de sesgos.
- Licencia propietaria de EXCLUSIVE MOVIES LTD: cualquier uso comercial requiere autorizacion expresa del titular.
- El repositorio de Hugging Face figura con 0,0 GB y sin descargas ni likes; los pesos se distribuyen como `.npz` de NumPy, no como safetensors ni GGUF, lo que limita su integracion con herramientas estandar de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/MR-EX-ASI-Beta-VAE-arz
- Perfil del autor en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial
- Kernel de entrenamiento (Kaggle): https://www.kaggle.com/code/midom80802000/row14-beta-vae
- Corpus Tatoeba Arabic: https://downloads.tatoeba.org/exports/per_language/ara/ara_sentences.tsv.bz2
