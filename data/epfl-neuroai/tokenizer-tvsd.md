# epfl-neuroai/tokenizer-tvsd

## Resumen

`tokenizer-tvsd` es un tokenizador neuronal desarrollado por el laboratorio NeuroAI de la EPFL que convierte la respuesta de la corteza ventral del macaco a una imagen en 128 (o 124) enteros y permite reconstruirla. La respuesta se refiere a la actividad multiunidad de los 1.704 electrodos en V1, V4 e IT de dos monos del THINGS Ventral Stream Spiking Dataset (TVSD), tal como la predice el modelo `encoder-tvsd` del mismo autor.

El modelo no genera texto ni codigo: es un cuantizador vectorial de un solo proposito, pensado para entrenar modelos generativos autorregresivos o enmascarados de respuestas neuronales. Usa cuantizacion FSQ (Finite Scalar Quantization) con un vocabulario de 15.360 tokens y una interfaz comun que admite dos variantes: `ar-fsq`, con tokens ordenados, y `masked-fsq`, con tokens independientes por matriz de electrodos.

Es relevante ahora porque proporciona una representacion discreta y comprimida de la actividad de 1.704 electrodos (mas de 13x de reduccion) con altas tasas de reconstruccion (R² de 0,981 en predicciones y 0,918 en grabaciones reales en la variante autorregresiva), lo que facilita aplicar tecnicas de modelado tipo lenguaje a datos de neurofisiologia. Sus metadatos en el Hub indican 15.859.514 parametros y un repositorio de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuantizador vectorial con FSQ; variante `ar-fsq` con mascara causal sobre tokens ordenados y proyeccion compartida; variante `masked-fsq` con 4 tokens por matriz de electrodos (31 matrices) |
| Parametros totales | 15.859.514 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (salida de 128 tokenes en `ar-fsq` o 124 en `masked-fsq` por respuesta; 1.704 electrodos) |
| Tipos de cuantizacion | FSQ (Finite Scalar Quantization) con vocabulario de 15.360 tokens; no se documentan formatos alternativos |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; codigo personalizado (`custom_code`), requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo tokeniza respuestas de 1.704 electrodos (actividad multiunidad de V1, V4 e IT de los monos N y F) en secuencias discretas. `ar-fsq` sigue el diseno de FlexTok (arXiv:2502.13967): tokens ordenados con mascara causal, leidos conjuntamente con las matrices de electrodos, entrenamiento con numeros aleatorios de tokens, una proyeccion compartida por todos los tokens, FSQ, y alineacion del decodificador con caracteristicas de un modelo preentrenado. Difiere de FlexTok en que: (1) la perdida del decodificador es error cuadratico y devuelve una unica respuesta, frente al decodificador tipo flow que genera muestras; (2) las caracteristicas objetivo son las de Qwen3-Omni, no las de DINOv2; y (3) el enmascaramiento usa una longitud aleatoria uniforme sobre la mitad de las respuestas de entrenamiento, y el vector aprendido que sustituye a los tokens ausentes se situa antes de la proyeccion hacia el decodificador. `masked-fsq` no tiene tokens ordenados y comparte cuantizador, perdida y alineacion.

Los datos de entrenamiento incluyen las grabaciones de las imagenes de entrenamiento de TVSD y las predicciones de `encoder-tvsd` (variante `efficient`) para esas imagenes, imagenes adicionales de THINGS e imagenes de validacion de ImageNet; las 100 imagenes de test no se usaron. El autor declara una comprobacion de exportacion: en la misma GPU y version de PyTorch, los archivos publicados producen exactamente los mismos ids que el codigo de entrenamiento y respuestas decodificadas con una diferencia inferior a 1e-5 de su desviacion estandar.

## Capacidades

- Cuantizacion de respuestas neuronales de 1.704 electrodos en 128 tokens (`ar-fsq`) o 124 (`masked-fsq`) con vocabulario de 15.360 tokens.
- Reconstruccion del vector de respuesta desde la secuencia de tokens (`decode`).
- Distincion entre estadisticas de predicciones y de grabaciones reales mediante el parametro `source` (`"predictions"`, `"recordings"` o `None` para entradas ya z-scored).
- Decodificacion parcial en `ar-fsq`: reconstruccion a partir de los primeros N tokens (`decode(ids, first=N)`), con degradacion controlada del R².
- Conversion entre formato plano (1.704 electrodos) y formato estructurado por mono y area (`join` / `split`).
- Enmascaramiento arbitrario de tokens en `masked-fsq` para entrenamiento de modelos generativos enmascarados.
- Requiere ejecucion en float32 fuera de autocast: la baja precision altera algunos ids.

## Casos de uso

- **Entrenamiento de modelos generativos autorregresivos de respuestas neuronales**: usar `ar-fsq` para modelar las respuestas como secuencias de 128 tokens ordenados, habilitando prediccion token a token con modelos tipo lenguaje condicionados a estimulos o contexto.
- **Entrenamiento de modelos enmascarados con prediccion en cualquier orden**: usar `masked-fsq`, cuyos 31 grupos de 4 tokens permiten enmascarar y predecir matrices de electrodos de forma independiente.
- **Compresion de registros neurofisiologicos**: reducir respuestas de 1.704 electrodos a 128 enteros (mas de 13x de reduccion) con R² de reconstruccion de 0,918 en grabaciones reales, utiles para almacenamiento o transmision eficiente de datos experimentales.
- **Prediccion y validacion de codificacion cerebral**: comparar las predicciones de `encoder-tvsd` tokenizadas frente a grabaciones reales tokenizadas para detectar discrepancias en areas concretas (V1, V4, IT).
- **Decodificacion progresiva**: en `ar-fsq`, reconstruir una respuesta aproximada con solo 16 tokens (R² de 0,926 en predicciones y 0,790 en grabaciones), util para analisis exploratorio rapido o decodificacion incremental.
- **Investigacion sobre representaciones discretas de la corteza ventral**: estudiar como se organiza la informacion visual en tokens y como escala la reconstruccion con el numero de tokens (R² de 0,578 con 1 token a 0,981 con 128 en predicciones).

## Benchmarks y rendimiento

Reconstruccion (R² entre respuesta original y decodificada) en el split de test de TVSD (100 imagenes), con cada electrodo dividido por su desviacion estandar y su media eliminada:

| Fuente | Area | `ar-fsq` | `masked-fsq` |
|---|---|---:|---:|
| Predicciones | Todas | 0,981 | 0,985 |
| Predicciones | V1 | 0,984 | 0,988 |
| Predicciones | V4 | 0,977 | 0,981 |
| Predicciones | IT | 0,980 | 0,985 |
| Grabaciones | Todas | 0,918 | 0,931 |
| Grabaciones | V1 | 0,932 | 0,944 |
| Grabaciones | V4 | 0,901 | 0,910 |
| Grabaciones | IT | 0,904 | 0,923 |

Reconstruccion progresiva con `ar-fsq` desde los primeros tokens:

| Tokens usados | Predicciones (R²) | Grabaciones (R²) |
|---:|---:|---:|
| 1 | 0,578 | 0,448 |
| 2 | 0,724 | 0,582 |
| 4 | 0,799 | 0,647 |
| 8 | 0,872 | 0,722 |
| 16 | 0,926 | 0,790 |
| 32 | 0,954 | 0,843 |
| 64 | 0,972 | 0,889 |
| 128 | 0,981 | 0,918 |

`masked-fsq` siempre utiliza los 124 tokens.

Rendimiento (medido en una NVIDIA H100 80GB HBM3):

| Variante | Tokens | Vocabulario | Descarga | Encode (imagenes/s) | Decode (imagenes/s) |
|---|---:|---:|---:|---:|---:|
| `ar-fsq` (por defecto) | 128 | 15.360 | 63 MB | 15.000 | 16.000 |
| `masked-fsq` | 124 | 15.360 | 63 MB | 77.000 | 81.000 |

No se han publicado resultados de benchmarks estandar de NLP (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo tiene 15.859.514 parametros y un tamano de descarga de 63 MB por variante, por lo que ocupa del orden de decenas de MB en float32.
- El autor recomienda ejecutar en float32 fuera de autocast; la baja precision cambia algunos ids.
- GPU de referencia para las cifras publicadas: NVIDIA H100 80GB HBM3.
- No se proporcionan requisitos minimos ni pruebas en GPU de consumo (RTX 4090, etc.); por tamano, deberia caber en cualquier GPU de consumo, pero no esta documentado.
- Opciones de despliegue: mediante `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`, o sin `transformers` usando `huggingface_hub` + `importlib` para cargar `modeling.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput en H100: 15.000 / 16.000 imagenes/s en `ar-fsq` y 77.000 / 81.000 en `masked-fsq` (encode / decode).
- Latencia por imagen no disponible explicitamente.

## Comparativa con modelos similares

| Modelo | Proposito | Tokens por muestra | Vocabulario | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `tokenizer-tvsd` (`ar-fsq`) | Tokenizar respuestas neuronales de TVSD | 128 | 15.360 | Apache-2.0 | Hugging Face (`epfl-neuroai`) |
| FlexTok | Tokenizador de imagenes (tokens ordenados, FSQ) | no especificado | no especificado | no disponible | arXiv:2502.13967 |
| `encoder-tvsd` | Codificador de imagen a respuestas neuronales (contraparte del tokenizador) | no aplica (salida continua de 1.704 electrodos) | no aplica | no disponible | Hugging Face (`epfl-neuroai`) |

No se dispone de datos de modelos directamente comparables en la misma tarea; la comparacion con FlexTok se limita a la arquitectura descrita por el autor.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no realiza generacion de texto, razonamiento, codigo ni matematicas.
- Requiere `trust_remote_code=True`, lo que ejecuta codigo Python del repositorio en la maquina local; conviene revisarlo y fijar `revision`.
- Debe ejecutarse en float32 y fuera de autocast; en menor precision cambian algunos ids.
- Incluso en float32, alrededor de 1 id entre 10.000 puede variar entre dispositivos o versiones de PyTorch, aunque sin efecto visible en la respuesta decodificada.
- En `tokenizer-tvsd`, las estadisticas de `source="predictions"` corresponden a la variante `efficient` de `encoder-tvsd`; usar otra variante puede introducir desajustes.
- Las grabaciones reales tienen mayor variabilidad que las predicciones: el R² disminuye de 0,981 a 0,918 (todas las areas) en `ar-fsq`.
- El orden de electrodos se fija al del codificador (mono N, luego mono F, con V1, V4 e IT en ese orden); usar otro orden invalida la reconstruccion.
- Las cifras de reconstruccion se evaluaron solo en 100 imagenes del split de test de TVSD, con estadisticas por electrodo; la generalizacion fuera de TVSD no esta documentada.
- Dependencia de un `snapshot_download` completo: descarga ambas variantes (126 MB) si no se selecciona con `variant`.
- La licencia Apache-2.0 permite uso comercial, pero la validez de la reconstruccion depende de la disponibilidad de datos y del codigo del dataset TVSD.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/epfl-neuroai/tokenizer-tvsd
- Modelo codificador asociado: https://huggingface.co/epfl-neuroai/encoder-tvsd
- Paper FlexTok: https://arxiv.org/abs/2502.13967
- Paper arXiv:2611.36740 (segun etiquetas del repositorio): https://arxiv.org/abs/2611.36740
- Paper arXiv:2411.05712 (segun etiquetas del repositorio): https://arxiv.org/abs/2411.05712
- Organizacion EPFL NeuroAI: https://huggingface.co/epfl-neuroai
