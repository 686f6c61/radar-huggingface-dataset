# edsongr/lab-tiny-ptbr-7M

## Resumen

lab-tiny-ptbr-7M es un modelo de lenguaje minúsculo de 6.886.080 parámetros entrenado desde cero en portugués de Brasil por el autor independiente edsongr. Forma parte de un estudio de replicación del trabajo TinyStories (Eldan y Li, 2023) que cubre siete tamanos (1M, 3M, 7M, 9M, 13M, 22M y 33M), todos entrenados con los mismos datos y en el mismo orden para permitir comparaciones controladas entre escalas.

El modelo es un transformer decoder-only con RoPE, RMSNorm, MLP GELU de factor 4x y embeddings de entrada y salida compartidos, con 192 dimensiones de modelo, 12 capas, 3 cabezas de atencion, contexto de 1024 tokens y un vocabulario BPE propio de 8192 tokens. Se distribuye en dos variantes: una de preentrenamiento (`base/`), que continua texto a partir de un prefijo, y otra ajustada con SFT (`sft/`), que genera historias infantiles o textos sobre historia a partir de una peticion estructurada con campos como publico, personajes, tono o final.

Su relevancia es fundamentalmente de investigacion: sirve para estudiar como emergen gramatica y coherencia en modelos extremadamente pequenos y en un idioma distinto del ingles, y como referencia reproducible para experimentos de scaling a baja escala. No esta pensado para produccion: el propio autor advierte de contradicciones frecuentes y hechos historicos erroneos en las salidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE, RMSNorm, MLP GELU 4x y embeddings de entrada/salida compartidos |
| Parametros totales | 6.886.080 (5.313.216 sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (solo pesos en safetensors de precision original) |
| Idiomas soportados | Portugues de Brasil (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria PyTorch, sin `transformers`) |

Especificaciones adicionales: dimension de modelo 192, 12 capas, 3 cabezas de atencion, vocabulario de 8192 tokens con BPE propio. Tamano del repositorio: 0,1 GB.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clasica de transformer decoder-only con normalizacion RMSNorm, embeddings rotatorios (RoPE) para la codificacion posicional, una MLP con activacion GELU y factor de expansion 4x, y weight tying entre los embeddings de entrada y la capa de salida. La implementacion es propia (`model.py`) y no depende de la libreria `transformers`, lo que simplifica la replicacion pero exige usar el codigo del autor para la inferencia.

El preentrenamiento consistio en 3 epocas sobre aproximadamente 2,03 mil millones de tokens procesados, a partir de unos 3 GB de texto (676 millones de tokens unicos) repartidos en tres fuentes a partes iguales: historias y textos sobre historia generados en el propio estudio con Gemma 3, el dataset Boakpe/historinhas y el dataset DominuZ/TinyStories-pt-BR. Los siete tamanos del estudio vieron exactamente los mismos datos en el mismo orden. El ajuste fino (SFT) se realizo sobre 30.000 pares peticion-respuesta extraidos de los datos generados y excluidos del preentrenamiento, durante 3 epocas y calculando la perdida solo sobre la respuesta. Una fraccion pequena de los datos generados (aproximadamente el 1,5 % del preentrenamiento y el 1,4 % del SFT) provino de Gemini Flash-Lite y no se redistribuye.

## Capacidades

- Generacion de texto en portugues de Brasil dentro del dominio de historias infantiles cortas.
- Continuacion de texto a partir de un prefijo (variante `base`), por ejemplo "Era uma vez".
- Generacion de historias a partir de peticiones estructuradas con campos opcionales: tipo, publico, palabras, personajes, escenario, tono, estilo, problema, caracteristicas, final y tamano (variante `sft`).
- Generacion de textos sobre historia con campos especificos: tema, foco, publico, formato, analogia, palabra, tono y tamano.
- Adaptacion a publicos definidos en el entrenamiento: ninos de 3 a 5, 6 a 8 y 9 a 11 anos, y adolescentes de 12 a 14 anos.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue practicamente nula: solo portugues de Brasil.

## Casos de uso

- Investigacion sobre scaling en modelos pequenos: permite comparar la evolucion de perdida, gramatica y coherencia frente a las otras seis variantes del estudio (1M a 33M) usando identicos datos y orden de entrenamiento, lo que aisla el efecto del tamano.
- Estudio de emergencia de gramatica en portugues: util para analizar en que punto de escala aparecen concordancia, tiempos verbales y estructura oracional en un idioma distinto del ingles, replicando la metodologia de TinyStories.
- Generacion de cuentos infantiles controlados por atributos: la variante `sft` acepta campos de publico, personajes, tono y final, lo que permite experimentar con generacion condicionada por atributos en un entorno de bajo coste computacional.
- Docencia y divulgacion: su tamano (0,1 GB de repositorio, 6,9M de parametros) permite ejecutarlo en cualquier portatil y explicar de forma tangible el funcionamiento interno de un transformer sin necesidad de infraestructura.
- Generacion de datos sinteticos de baja calidad para pruebas de pipelines: sirve para validar formateadores, tokenizadores o sistemas de evaluacion antes de conectar un modelo mayor, aunque sus salidas no deben usarse como datos de entrenamiento reales.
- Experimentos de alineacion y SFT a escala reducida: el par `base`/`sft` con el mismo backbone facilita estudiar el efecto del ajuste fino supervisado en un modelo diminuto, comparando perdidas y comportamiento antes y despues.
- Benchmark de evaluadores automaticos: el estudio emplea un evaluador LLM con notas de 1 a 5 sobre 210 textos, un caso replicable para probar metodologias de evaluacion de calidad textual en modelos pequenos.

## Benchmarks y rendimiento

| Metrica | lab-tiny-ptbr-7M (SFT) | Referencia (textos del generador) |
|---|---|---|
| Perdida de validacion (preentrenamiento) | 2,050 | No disponible |
| Perdida (SFT) | 1,917 | No disponible |
| Nota media (1-5, evaluador LLM) | 2,58 | 4,51 |
| Coherencia (1-5) | 2,00 | No disponible |
| Adecuacion al publico (1-5) | 2,90 | No disponible |

Las notas provienen de un evaluador LLM (DeepSeek V4 Pro) sobre 210 textos generados por la variante SFT a partir de una bateria de 70 peticiones. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor senala que ningun modelo del estudio escribe textos coherentes de forma consistente: la gramatica emerge antes que la coherencia, pero esta queda muy por debajo de la del estudio TinyStories original.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision original (6,9M de parametros en fp32 ocupan unos 28 MB; el repositorio completo pesa 0,1 GB).
- GPU recomendadas: cualquier GPU, incluida una GTX 1050 o una iGPU moderna; tambien funciona en CPU sin problema.
- Cabe holgadamente en cualquier GPU de consumo, e incluso en Raspberry Pi y dispositivos embebidos.
- Opciones de despliegue: el autor proporciona `gerar.py` basado en PyTorch, `tokenizers` y `safetensors`. No hay soporte nativo en vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no usa `transformers` ni se distribuye en GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera generacion en tiempo real incluso en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| lab-tiny-ptbr-7M | 6,9M | 1024 | pt-BR | Apache-2.0 | Estudio de replicacion, sin benchmarks estandar |
| Otras variantes del mismo estudio (1M, 3M, 9M, 13M, 22M, 33M) | 1M-33M | 1024 | pt-BR | Apache-2.0 | Mismos datos y orden; comparacion directa de escala |
| TinyStories original (Eldan y Li, 2023) | 1M-33M | No disponible | ingles | No disponible | Referencia metodologica; coherencia superior segun el autor |
| TinyStories-pt-BR (DominuZ) | No disponible | No disponible | pt-BR | CDLA-Sharing-1.0 | Fuente de datos del preentrenamiento, no modelo comparable directo |

No se dispone de datos de benchmarks comparables entre estas alternativas en la informacion proporcionada; la comparacion con el estudio original es cualitativa y basada en las afirmaciones del autor.

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no sirve para produccion.
- Coherencia baja: los textos presentan contradicciones frecuentes y hechos historicos erroneos; la nota media de coherencia es 2,00 sobre 5.
- Dominio muy restringido: entrenado solo con textos infantiles cortos; fuera de ese dominio las salidas carecen de sentido.
- Contexto limitado a 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo portugues de Brasil; no hay capacidad multilingue practica.
- Sesgos heredados de los generadores de datos (Gemma 3, GPT-3.5/4 a traves de TinyStories y el generador de Historinhas).
- Riesgo alto de alucinacion: el propio autor documenta hechos historicos incorrectos en las salidas.
- Licencia Apache-2.0 permite uso comercial, pero las limitaciones tecnicas lo hacen inadecuado para ello; ademas, parte de los datos de entrenamiento (Gemini Flash-Lite) no se redistribuye.
- Requiere el codigo propio del autor (`model.py`, `gerar.py`); no es compatible con `transformers`, vLLM ni llama.cpp sin adaptacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edsongr/lab-tiny-ptbr-7M
- Codigo, analisis y memoria del estudio: https://github.com/Edsongr/Laboratorio-TinyStories-PT-BR
- Paper original de TinyStories: https://arxiv.org/abs/2305.07759
- Dataset Boakpe/historinhas: https://huggingface.co/datasets/Boakpe/historinhas
- Dataset DominuZ/TinyStories-pt-BR: https://huggingface.co/datasets/DominuZ/TinyStories-pt-BR
