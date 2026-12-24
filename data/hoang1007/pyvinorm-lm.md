# hoang1007/pyvinorm-lm

## Resumen

pyvinorm-lm es un modelo de lenguaje estadistico de tipo n-gram (trigramas) entrenado con KenLM para normalizacion de texto en vietnamita. Lo desarrolla el autor hoang1007 y se utiliza como componente interno de la libreria pyvinorm para desambiguar la lectura de abreviaturas ambiguas a partir del contexto de las palabras vecinas: por ejemplo, decidir si "CN" significa "chu nhat" (domingo), "chi nhanh" (sucursal) o "cong nghiep" (industrial) segun la frase.

No es un transformer ni un modelo neuronal: es un modelo de n-gramas de orden 3 con un vocabulario de 148.000 palabras y un fichero de pesos de 133 MB, entrenado sobre 989 millones de palabras del dataset VTSNLP/vietnamese_curated_dataset. Su relevancia radica en que ofrece una alternativa muy ligera (0,1 GB de repo, inferencia en CPU) frente a modelos neuronales de normalizacion, con una precision del 90,2% en la tarea de recuperar la forma completa de abreviaturas, superando a modelos de 4 y 5 gramas de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje estadistico n-gram (KenLM), orden 3 (trigramas) |
| Parametros totales | No disponible (modelo n-gram; 148.000 palabras en vocabulario) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana efectiva de 3 palabras, orden del n-gram) |
| Tipos de cuantizacion | No aplica (formato binario KenLM, 133 MB) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Binario KenLM (`trigram-v2.0.bin`) |

## Arquitectura y entrenamiento

El modelo es un n-gram de orden 3 implementado con la libreria KenLM, que almacena probabilidades condicionales de trigramas sobre un vocabulario de 148.000 palabras. El fichero `trigram-v2.0.bin` ocupa 133 MB. Al ser un modelo estadistico, no hay capas de atencion ni embeddings; la puntuacion se calcula como log10 de la probabilidad de la secuencia, de modo que una puntuacion mayor indica mayor probabilidad.

El entrenamiento se realizo sobre un subconjunto del dataset VTSNLP/vietnamese_curated_dataset con 989 millones de palabras. No se documenta en la informacion disponible si hubo fases de ajuste fino, RLHF o DPO, ni detalles sobre la composicion exacta del dataset. La innovacion practica del modelo es su integracion en pyvinorm para sustituir la version anterior (`trigram-v1.0`, 104 MB), mejorando la precision de desambiguacion de 73,9% a 90,2%.

## Capacidades

- Puntuacion de secuencias de texto en vietnamita mediante log10 de probabilidad (trigramas de orden 3).
- Desambiguacion de abreviaturas ambiguas por contexto: selecciona entre 53 significados distintos para 25 abreviaturas.
- Normalizacion de texto como componente de pyvinorm (expansion de abreviaturas a su forma completa).
- Inferencia muy ligera en CPU, sin necesidad de GPU.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- No es multilingue: solo vietnamita.
- Requiere entrada preprocesada: minusculas, Unicode NFC, palabras separadas por espacios, sin puntuacion y numeros escritos con palabras.

## Casos de uso

- Normalizacion de texto para TTS en vietnamita: pyvinorm usa el modelo para expandir abreviaturas antes de sintetizar voz, eligiendo la lectura correcta de "CN" segun el contexto ("chu nhat" frente a "chi nhanh").
- Preprocesado de corpus para entrenamiento de modelos: normalizar abreviaturas en grandes volumenes de texto vietnamita con un coste computacional minimo en CPU.
- Limpieza de datos para pipelines de NLP: convertir abreviaturas a formas completas antes de tareas de tokenizacion, etiquetado o analisis morfologico.
- Correccion de texto en aplicaciones de mensajeria o formularios: expandir abreviaturas frecuentes ("tnhh", "cn", "dh") en entradas de usuario antes de almacenarlas o procesarlas.
- Indexacion y busqueda en vietnamita: normalizar consultas y documentos para mejorar la coincidencia entre formas abreviadas y completas.
- Sistemas de bajo recursos: despliegue en entornos sin GPU (servidores modestos, dispositivos embebidos) donde un modelo neuronal de normalizacion seria inviable por memoria y latencia.
- Evaluacion comparativa de modelos de lenguaje en vietnamita: servir como linea base estadistica ligera frente a modelos neuronales.

## Benchmarks y rendimiento

Evaluacion sobre 11.971 frases del mismo dataset, en las que se sustituyo una forma completa por su abreviatura; la tarea consiste en recuperar la forma completa. Se evaluan 25 abreviaturas con 53 significados.

| Modelo | Orden | Tamano | Precision | Delta de precision (IC 95%) |
|---|---|---|---|---|
| `trigram-v2.0` (este modelo) | 3 | 133 MB | 90,2% | - |
| nguyenvulebinh, `vi_lm_4grams` | 4 | 1,4 GB | 87,9% | -2,3 (-4,5 a -0,0) |
| edugp/kenlm, `oscar/vi` | 5 | 2,1 GB | 82,3% | -7,9 (-14,2 a -2,9) |
| `trigram-v1.0` (version anterior de pyvinorm) | 3 | 104 MB | 73,9% | -16,3 (-21,1 a -11,4) |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo funciona en CPU y el fichero de pesos ocupa 133 MB.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer, incluidos dispositivos de baja memoria, al ocupar aproximadamente 0,1 GB en disco.
- Opciones de despliegue: libreria `kenlm` de Python (con `huggingface_hub` para descargar el fichero), o integrado automaticamente mediante pyvinorm.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un modelo de trigramas en CPU, la puntuacion de secuencias es de baja latencia, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Orden | Tamano | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pyvinorm-lm (`trigram-v2.0`) | 3 | 133 MB | 90,2% | CC BY 4.0 | Hugging Face |
| nguyenvulebinh `vi_lm_4grams` | 4 | 1,4 GB | 87,9% | No disponible | Hugging Face |
| edugp/kenlm `oscar/vi` | 5 | 2,1 GB | 82,3% | No disponible | Hugging Face |
| `trigram-v1.0` (pyvinorm anterior) | 3 | 104 MB | 73,9% | No disponible | No disponible |

## Limitaciones y advertencias

- Ventana de contexto muy corta: el modelo solo ve unas pocas palabras a cada lado, por lo que los significados que dependen del resto del articulo suelen fallar. Ejemplos documentados: "DHNN" como "dai hoc nong nghiep" tiene una recall del 44% y "SDD" como "sach da dan" una recall del 55%.
- Sesgo de evaluacion: las abreviaturas de test se generaron sustituyendo formas completas, por lo que los resultados sobre abreviaturas que la gente escribe realmente pueden diferir.
- Requisitos estrictos de entrada: minusculas, Unicode NFC, palabras separadas por espacios, sin puntuacion y numeros escritos con palabras; las abreviaturas que expande pyvinorm no estan en el vocabulario y deben puntuarse en su forma completa.
- Solo vietnamita; no sirve para otros idiomas.
- No es un modelo generativo: no produce texto, solo puntuaciones de probabilidad.
- Licencia CC BY 4.0: permite uso comercial con atribucion; no hay restricciones adicionales documentadas.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de seleccionar una lectura incorrecta de la abreviatura cuando el contexto es insuficiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hoang1007/pyvinorm-lm
- Repositorio pyvinorm: https://github.com/hoang1007/pyvinorm
- KenLM: https://github.com/kpu/kenlm
- Dataset VTSNLP/vietnamese_curated_dataset: https://huggingface.co/datasets/VTSNLP/vietnamese_curated_dataset
- Modelo comparable nguyenvulebinh/wav2vec2-base-vietnamese-250h: https://huggingface.co/nguyenvulebinh/wav2vec2-base-vietnamese-250h
- Modelo comparable edugp/kenlm: https://huggingface.co/edugp/kenlm
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
