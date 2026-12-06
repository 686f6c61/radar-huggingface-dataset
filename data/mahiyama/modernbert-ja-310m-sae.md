# mahiyama/modernbert-ja-310m-sae

## Resumen

modernbert-ja-310m-sae es un autoencoder disperso (sparse autoencoder, SAE) de tipo Top-K entrenado sobre los estados ocultos de la última capa del modelo sbintuitions/modernbert-ja-310m, un encoder ModernBERT en japones de 310 millones de parametros. Lo desarrolla el usuario de Hugging Face mahiyama y su funcion es descomponer el vector oculto de 768 dimensiones de cada token en 65.536 caracteristicas interpretables, de las cuales solo 16 permanecen activas por token, y reconstruir el estado original a partir de ellas.

El modelo no es un generador de texto ni un encoder de recuperacion listo para produccion: es una pieza de infraestructura interpretable. Su utilidad practica principal es que sirvio para inicializar la capa de salida del modelo de recuperacion dispersa aprendida mahiyama/sae-splade-ja-310m, donde los pesos de este SAE se mantuvieron congelados mientras se entrenaba el modelo base para retrieval. Para tareas de busqueda real se debe usar sae-splade-ja-310m, no este SAE directamente.

La relevancia actual reside en que aplica la tecnica Top-K SAE de Gao et al. (2024) al dominio japones sobre una arquitectura ModernBERT, un area con pocos recursos de interpretabilidad publicados. El repositorio ocupa 1,7 GB, tiene licencia MIT y se distribuye en safetensors, con integracion en sentence-transformers mediante la clase SparseEncoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder disperso Top-K (SAE) sobre encoder ModernBERT (base sbintuitions/modernbert-ja-310m) |
| Parametros totales | 314.611.968 (modelo base ~315M; encoder y decoder del SAE ~50M cada uno, segun model card) |
| Parametros activos | No aplica (no es MoE); 16 caracteristicas activas por token en el SAE |
| Longitud de contexto | 1.024 tokens (longitud usada para entrenar el SAE) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (SAE en 1_SAETopKPooling/model.safetensors; pesos del base en safetensors) |
| Dimension de entrada | 768 (estado oculto de la ultima capa) |
| Numero de caracteristicas | 65.536 |
| Caracteristicas activas por token (k) | 16 |
| Framework | sentence-transformers 6.2.0 (clase SparseEncoder), transformers AutoModel |
| Dimension de salida dispersa | 65.536 |

## Arquitectura y entrenamiento

El SAE sigue el diseno Top-K de Gao et al. (2024). Dado un estado oculto h de 768 dimensiones, calcula las activaciones como z = TopK_16(ReLU(W_enc · h + b_enc)), donde W_enc tiene forma [65536, 768] y el sesgo del encoder ya incorpora la resta del sesgo del decoder. La reconstruccion es h_hat = W_dec · z + b_dec, con W_dec de forma [768, 65536]. Solo se conservan los 16 valores mayores por token; el resto se anula. La funcion de perdida es de reconstruccion mas la perdida auxiliar AuxK del mismo paper, que evita que queden caracteristicas sin usar (dead features). Durante el entrenamiento los pesos del modelo base permanecieron congelados.

Los datos de entrenamiento suman 846 millones de tokens: 70,1% documentos (incluyendo negativos), 14,9% consultas y 14,9% articulos de Wikipedia en japones (primeros 4.000 caracteres de articulos de 2.000 caracteres o mas). Los documentos y consultas provienen de los conjuntos de entrenamiento de retrieval mqa-ja, mmarco-ja, miracl-retrieval, mrtydi, quiz-works, quiz-no-mori, amagasaki-qna, kosodate-faq-pairs-ja y anlp-meeting-retrieval, deduplicados. El conjunto mqa-ja aporta por si solo 425.378.366 tokens (50,3%). Ademas se usaron JMTEB, Mintaka y Wikipedia de Wikimedia como fuentes. La innovacion tecnica destacable es el uso de un SAE como inicializacion de la capa de salida de un modelo SPLADE japones, lo que conecta interpretabilidad y recuperacion dispersa aprendida.

## Capacidades

- Descomposicion interpretable de estados ocultos: descompone el vector de 768 dimensiones de cada token en 65.536 caracteristicas con solo 16 activas, permitiendo inspeccionar que rasgos activa cada token.
- Reconstruccion de estados ocultos: reconstruye h_hat a partir de las 16 caracteristicas activas mediante el decoder.
- Extraccion de caracteristicas dispersas: cargado como SparseEncoder, codifica texto en un vector disperso de 65.536 dimensiones aplicando log1p a los valores por token y tomando el maximo de cada caracteristica sobre todo el texto, excluyendo tokens especiales.
- Base para recuperacion dispersa: sirve como inicializacion congelada de la capa de salida de sae-splade-ja-310m.
- Procesamiento de texto en japones: tokenizacion y encoding de frases y documentos en japones.
- No soporta generacion de texto, tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Analisis de interpretabilidad de ModernBERT japones: cargar el modelo base con AutoModel, extraer los estados de la ultima capa y aplicar el SAE para obtener los indices de caracteristicas activas por token; util para estudiar que rasgos linguisticos codifica el encoder en japones.
- Inicializacion de modelos de recuperacion dispersa: reutilizar los pesos del SAE como capa de salida congelada al entrenar un SPLADE japones, como se hizo en sae-splade-ja-310m, reduciendo el coste de arranque del entrenamiento.
- Diagnostico de representaciones internas: comparar la reconstruccion h_hat con h para detectar tokens cuya representacion se reconstruye mal, lo que puede indicar rasgos poco cubiertos por el diccionario de caracteristicas.
- Investigacion sobre monosemanticidad: agrupar tokens que activan la misma caracteristica para identificar direcciones interpretables en el espacio latente de 768 dimensiones del encoder japones.
- Construccion de embeddings dispersos para prototipos de busqueda: usar SparseEncoder para generar vectores de 65.536 dimensiones con 16 activos por token y evaluar recuperacion lexica-semantica en japones antes de pasar al modelo entrenado sae-splade-ja-310m.
- Auditoria de sesgos en representaciones: inspeccionar que caracteristicas se activan en textos con terminologia sensible para estudiar sesgos codificados en el encoder base, dado que el SAE expone caracteristicas discretas y rastreables.
- Docencia y divulgacion sobre SAE: ejemplo compacto (50M de parametros por modulo) de SAE Top-K aplicado a un encoder de 310M, adecuado para explicar la tecnica con codigo ejecutable en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base (315M parametros, ~1,26 GB en fp16) mas el SAE (encoder y decoder de ~50M cada uno, ~200 MB en fp16) requieren aproximadamente 1,5-2 GB en fp16, incluyendo overhead de activaciones.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090); en entornos de servidor, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 4 GB o mas.
- Opciones de despliegue: sentence-transformers con SparseEncoder (requiere trust_remote_code=True por el modulo de salida personalizado), transformers con AutoModel para el base mas carga manual del safetensors del SAE; text-embeddings-inference figura entre las etiquetas del repositorio. No se documenta soporte de llama.cpp, Ollama ni vLLM, que estan orientados a modelos generativos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mahiyama/modernbert-ja-310m-sae | ~315M base + ~100M SAE | 1.024 tokens | SAE Top-K sobre ModernBERT japones | MIT | Hugging Face |
| mahiyama/sae-splade-ja-310m | Base ~315M + SAE congelado | no disponible | Modelo de recuperacion dispersa aprendida (SPLADE) inicializado con este SAE | no disponible | Hugging Face |
| sbintuitions/modernbert-ja-310m | ~315M | no disponible en la informacion | Encoder ModernBERT japones (modelo base) | no disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estos modelos. La comparativa se limita a parametros, contexto, tipo y licencia.

## Limitaciones y advertencias

- No es un modelo de recuperacion listo para uso: la model card indica explicitamente que para retrieval se debe usar sae-splade-ja-310m; este SAE corresponde al estado previo al entrenamiento para recuperacion.
- Solo japones: el modelo base y los datos de entrenamiento estan en japones; el rendimiento en otros idiomas no esta documentado y previsiblemente sera deficiente.
- Ventana limitada: la longitud maxima de entrada es de 1.024 tokens, la usada para entrenar el SAE; textos mas largos requieren truncado o troceado.
- Reconstruccion con perdida: al retener solo 16 de 65.536 caracteristicas por token, la reconstruccion h_hat es aproximada; no debe usarse como sustituto exacto del estado oculto original.
- Riesgo de caracteristicas muertas: aunque se aplico la perdida auxiliar AuxK, no se documenta la tasa final de caracteristicas sin uso.
- Posibles sesgos heredados: el SAE aprende de los estados de un encoder entrenado con datos web y Wikipedia en japones; los sesgos de esas fuentes pueden reflejarse en las caracteristicas.
- Requiere trust_remote_code=True al cargarse como SparseEncoder, lo que implica ejecutar codigo del repositorio; conviene revisarlo antes de desplegar en produccion.
- Licencia MIT: permite uso comercial, pero la licencia del modelo base sbintuitions/modernbert-ja-310m no se detalla en la informacion disponible y debe verificarse por separado.
- Sin benchmarks publicados: no hay datos de rendimiento que permitan estimar calidad de reconstruccion o utilidad de las caracteristicas frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahiyama/modernbert-ja-310m-sae
- README en japones: https://huggingface.co/mahiyama/modernbert-ja-310m-sae/blob/main/README_ja.md
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-310m
- Modelo de recuperacion derivado: https://huggingface.co/mahiyama/sae-splade-ja-310m
- Paper del SAE Top-K (Gao et al., 2024): https://arxiv.org/abs/2406.04093
- Dataset mqa-ja: https://huggingface.co/datasets/mahiyama/mqa-ja
- Dataset JMTEB: https://huggingface.co/datasets/sbintuitions/JMTEB
- Dataset Mintaka: https://huggingface.co/datasets/AmazonScience/mintaka
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
