# edsongr/lab-tiny-ptbr-9M

## Resumen

lab-tiny-ptbr-9M es un modelo de lenguaje minúsculo de 8.392.960 parámetros entrenado desde cero en portugués de Brasil por el autor independiente edsongr. Forma parte de un estudio de replicación del trabajo TinyStories (Eldan y Li, 2023) que abarca siete tamanos: 1M, 3M, 7M, 9M, 13M, 22M y 33M. El objetivo no es competir con modelos de gran escala, sino explorar hasta que punto un transformer diminuto puede producir texto gramatical y coherente cuando se entrena exclusivamente con historias infantiles cortas.

El modelo se distribuye en dos variantes: una base, que continúa un texto a partir de un prefijo, y una variante con ajuste fino supervisado (SFT) que genera historias o textos sobre historia a partir de una petición estructurada con campos como tipo, público, personajes, tono o final. La arquitectura es un transformer decoder-only con RoPE, RMSNorm, MLP GELU de factor 4x y embeddings de entrada y salida compartidos, con un contexto de 1024 tokens y un vocabulario BPE propio de 8192 tokens.

Su relevancia es fundamentalmente metodológica: documenta de forma abierta el proceso de entrenamiento, las curvas de pérdida por fuente de datos y una evaluación con juez LLM, lo que lo convierte en un banco de pruebas útil para estudiar escalado, calidad de datos sintéticos y el orden en que emergen gramática y coherencia en modelos muy pequenos. No está pensado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE, RMSNorm, MLP GELU 4x y embeddings de entrada/salida compartidos |
| Parametros totales | 8.392.960 (6.295.808 sin contar embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no publica variantes cuantizadas) |
| Idiomas soportados | Portugues de Brasil (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria pytorch; no usa transformers) |

Dimensiones internas: 256 de dimension de modelo, 8 capas, 4 cabezas de atencion, vocabulario de 8192 tokens con tokenizer BPE propio.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas y 256 dimensiones, con 4 cabezas de atencion, RoPE para codificacion posicional, RMSNorm y un MLP con activacion GELU de factor de expansion 4x. Los embeddings de entrada y salida estan compartidos, lo que reduce el recuento de parametros hasta los 6,29 millones sin embeddings. El codigo del modelo vive en `model.py` del repositorio y no depende de la libreria `transformers`; la generacion se realiza con un script propio (`gerar.py`) que requiere torch, tokenizers y safetensors.

El preentrenamiento consistio en 3 epocas sobre aproximadamente 2,03 mil millones de tokens procesados, a partir de unos 3 GB de texto (676 millones de tokens) procedente de tres fuentes en partes iguales: historias y textos sobre historia generados en el propio estudio con Gemma 3, el dataset Boakpe/historinhas y DominuZ/TinyStories-pt-BR. Los siete tamanos del estudio vieron los mismos datos en el mismo orden, lo que permite comparaciones controladas de escalado. El ajuste fino supervisado uso 30.000 pares peticion-respuesta extraidos de los datos generados y excluidos del preentrenamiento, con 3 epocas y perdida calculada solo sobre la respuesta. Una fraccion pequena de los datos generados (aproximadamente el 1,5% del preentrenamiento y el 1,4% del SFT) provino de Gemini Flash-Lite y no se redistribuye.

## Capacidades

- Generacion de texto en portugues de Brasil dentro del dominio de historias infantiles cortas.
- Continuacion de texto a partir de un prefijo en la variante base (por ejemplo, "Era uma vez").
- Generacion condicionada por peticion estructurada en la variante SFT, con campos opcionales como Tipo, Publico, Palavras, Personagens, Cenario, Tom, Estilo, Problema, Caracteristicas, Final y Tamano.
- Generacion de textos sobre historia (variante de peticion "Tipo: texto sobre historia") con campos Tema, Foco, Publico, Formato, Analogia, Palavra, Tom y Tamano.
- Adaptacion a cuatro franjas de publico presentes en el entrenamiento: 3 a 5, 6 a 8 y 9 a 11 anos, y adolescentes de 12 a 14 anos.
- No dispone de soporte documentado de tool calling, function calling, razonamiento multi-paso, modo thinking, vision ni audio.
- Capacidad multilingue practicamente nula: solo portugues de Brasil y limitado al dominio infantil.

## Casos de uso

- Investigacion sobre escalado de modelos de lenguaje: el modelo sirve como punto de datos de 9M en una curva controlada de siete tamanos entrenados con los mismos datos y orden, util para estudiar leyes de escalado en regimenes de datos muy restringidos.
- Estudio de calidad de datos sinteticos: las perdidas de validacion por fuente (1,997 en generados, 1,614 en Historinhas, 1,534 en TinyStories-pt-BR) permiten analizar como afecta cada corpus a la dificultad de aprendizaje.
- Docencia y divulgacion: su tamano reducido y su codigo autonomo sin `transformers` lo hacen apropiado para explicar en clase el funcionamiento interno de un transformer decoder-only y el pipeline completo de tokenizacion y generacion.
- Generacion de microcuentos infantiles para pruebas de interfaz: la variante SFT puede producir borradores de historias cortas con personajes y tono especificados, utiles como datos de relleno en prototipos de aplicaciones de lectura infantil.
- Evaluacion de metodologias de juicio automatico: el estudio publica notas de un juez LLM (DeepSeek V4 Pro) sobre 210 textos, lo que permite contrastar protocolos de evaluacion automatica frente a referencias humanas o generadas.
- Experimentos de destilacion y ajuste fino de bajo coste: con 0,1 GB de repositorio, es viable reentrenarlo o ajustarlo en un portatil para probar tecnicas de SFT, curriculum o filtrado de datos sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta metricas propias de validacion y una evaluacion con juez LLM:

| Metrica | Valor |
|---|---|
| Perdida de validacion (preentrenamiento, split de generados) | 1,997 |
| Perdida de validacion (preentrenamiento, Historinhas) | 1,614 |
| Perdida de validacion (preentrenamiento, TinyStories-pt-BR) | 1,534 |
| Perdida de validacion (SFT) | 1,873 |
| Nota media (juez LLM, escala 1-5, 210 textos) | 2,61 |
| Coherencia (juez LLM, escala 1-5) | 2,01 |
| Adecuacion al publico (juez LLM, escala 1-5) | 3,00 |
| Nota media de los textos de referencia del generador | 4,51 |

El propio autor senala que ningun modelo del estudio escribe textos coherentes de forma consistente y que la coherencia queda muy por debajo de la del estudio TinyStories original.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 para los pesos (8,39M de parametros), con overhead adicional minimo de activaciones dado el contexto de 1024 tokens.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el modelo se ejecuta sin problemas en CPU. Una RTX 4090 o una A100 estan enormemente sobredimensionadas para este tamano.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU con suficiente memoria compartida; tambien en Raspberry Pi y entornos similares.
- Opciones de despliegue: el autor proporciona `gerar.py` con torch, tokenizers y safetensors. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y al no usar `transformers` la integracion con esos ecosistemas requeriria conversion manual.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, la generacion en CPU es interactiva para secuencias cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| lab-tiny-ptbr-9M | 8,39M | 1024 | pt-BR | Apache-2.0 | Replicacion TinyStories, siete tamanos, sin `transformers` |
| TinyStories original (Eldan y Li) | ~1M a ~33M | No disponible | Ingles | No disponible | Referencia metodologica del estudio |
| DominuZ/TinyStories-pt-BR | No disponible | No disponible | pt-BR | CDLA-Sharing-1.0 | Fuente de datos del preentrenamiento, no modelo comparable directo |
| Otros tamanos del mismo estudio (1M, 3M, 7M, 13M, 22M, 33M) | 1M a 33M | 1024 | pt-BR | Apache-2.0 | Mismos datos y orden; comparacion de escalado controlada |

No se dispone de datos de rendimiento comparables con modelos de la misma categoria fuera de este estudio.

## Limitaciones y advertencias

- Modelo de investigacion: el autor declara explicitamente que no sirve para uso en produccion.
- Coherencia baja: los textos presentan contradicciones frecuentes y errores en hechos historicos; la nota media de coherencia es 2,01 sobre 5.
- Dominio muy restringido: entrenado solo con historias infantiles cortas; fuera de ese dominio la salida carece de sentido.
- Contexto limitado a 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo portugues de Brasil; no hay capacidad multilingue.
- Hereda los sesgos de los modelos que generaron los datos (Gemma 3, GPT-3.5/4 via TinyStories y el generador de Historinhas).
- Riesgo alto de alucinacion, especialmente en cualquier consulta factual.
- La licencia Apache-2.0 cubre los pesos, pero parte de los datos de entrenamiento (Gemini Flash-Lite) no se redistribuye y los terminos de las fuentes originales deben respetarse en cualquier uso derivado.
- No usa `transformers`, por lo que la integracion con herramientas estandar requiere trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edsongr/lab-tiny-ptbr-9M
- Codigo, analisis y memoria del estudio: https://github.com/Edsongr/Laboratorio-TinyStories-PT-BR
- Paper original de TinyStories: https://arxiv.org/abs/2305.07759
- Dataset Boakpe/historinhas: https://huggingface.co/datasets/Boakpe/historinhas
- Dataset DominuZ/TinyStories-pt-BR: https://huggingface.co/datasets/DominuZ/TinyStories-pt-BR
