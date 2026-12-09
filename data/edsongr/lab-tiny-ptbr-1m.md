# edsongr/lab-tiny-ptbr-1M

## Resumen

lab-tiny-ptbr-1M es un modelo de lenguaje minúsculo de 918.592 parámetros entrenado desde cero en portugués de Brasil por el autor independiente edsongr. Forma parte de un estudio de replicación del trabajo TinyStories (Eldan y Li, 2023) que cubre siete tamanos (1M, 3M, 7M, 9M, 13M, 22M y 33M); este repositorio corresponde al escalon mas pequeno. El modelo resuelve una pregunta de investigacion concreta: hasta que punto un transformer diminuto puede producir texto gramatical y narrativamente coherente cuando se entrena exclusivamente con cuentos infantiles sinteticos.

La arquitectura es un transformer decoder-only con RoPE, RMSNorm, MLP GELU de expansion 4x y embeddings de entrada y salida compartidos, con 64 dimensiones de modelo, 8 capas, 2 cabezas de atencion, contexto de 1024 tokens y un vocabulario BPE propio de 8192 tokens. No utiliza la libreria `transformers`; el codigo del modelo vive en un `model.py` propio y los pesos se distribuyen en formato safetensors junto con el tokenizador.

El repositorio ofrece dos variantes: `base/`, que continua un texto a partir de un prefijo (por ejemplo, "Era uma vez"), y `sft/`, ajustada con instrucciones para escribir historias o textos sobre historia a partir de una peticion estructurada con campos como publico, personajes, tono o final. Es relevante como banco de pruebas de bajo coste para estudiar el orden en que emergen gramatica y coherencia en modelos pequenos y para validar recetas de entrenamiento en lenguas distintas del ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE, RMSNorm, MLP GELU 4x y embeddings de entrada/salida compartidos |
| Parametros totales | 918.592 (394.304 sin contar embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (no se documentan variantes cuantizadas) |
| Idiomas soportados | Portugues de Brasil (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria pytorch) |
| Dimension del modelo | 64 |
| Capas | 8 |
| Cabezas de atencion | 2 |
| Vocabulario | 8192 tokens (BPE propio) |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas con dimension oculta de 64 y solo 2 cabezas de atencion, lo que da una dimension por cabeza de 32. Usa RoPE para la codificacion posicional, RMSNorm como normalizacion, una MLP con activacion GELU y factor de expansion 4x, y comparte los embeddings de entrada con la proyeccion de salida (weight tying). El vocabulario es un BPE propio de 8192 tokens entrenado para el corpus en portugues de Brasil. La implementacion es autocontenida y no depende de `transformers`.

El preentrenamiento consistio en 3 epocas sobre aproximadamente 2,03 mil millones de tokens, procedentes de unos 3 GB de texto (676 millones de tokens unicos) repartidos a partes iguales entre tres fuentes: historias y textos sobre historia generados en el propio estudio con Gemma 3, el dataset Boakpe/historinhas y DominuZ/TinyStories-pt-BR. Los siete tamanos del estudio vieron los mismos datos en el mismo orden, lo que permite comparaciones controladas por escala. El ajuste fino (SFT) uso 30.000 pares peticion-respuesta extraidos de los datos generados y excluidos del preentrenamiento, durante 3 epocas y con la perdida calculada solo sobre la respuesta. Una fraccion pequena de los datos generados (aproximadamente el 1,5% del preentrenamiento y el 1,4% del SFT) provino de Gemini Flash-Lite y no se redistribuye. Los logs y la configuracion estan en `base/treino.json` y `sft/treino.json`.

## Capacidades

- Generacion de texto en portugues de Brasil dentro del dominio de cuentos infantiles cortos.
- Continuacion de texto a partir de un prefijo (variante `base`), por ejemplo "Era uma vez um gato".
- Generacion condicionada por instrucciones estructuradas (variante `sft`) con campos opcionales como Tipo, Publico, Palavras, Personagens, Cenario, Tom, Estilo, Problema, Caracteristicas, Final y Tamano.
- Generacion de textos sobre historia (meta-texto explicativo) con campos propios como Tema, Foco, Formato, Analogia o Palavra.
- Adaptacion a cuatro franjas de publico usadas en el entrenamiento: ninos de 3 a 5, 6 a 8 y 9 a 11 anos, y adolescentes de 12 a 14 anos.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo de pensamiento, vision ni audio.
- Capacidad multilingue practicamente nula: solo portugues de Brasil.

## Casos de uso

- Investigacion sobre emergencia de capacidades: el modelo sirve como punto de partida de una curva de escala de siete tamanos con datos y orden de entrenamiento identicos, lo que permite estudiar en que momento aparece la gramatica frente a la coherencia.
- Docencia y divulgacion: su tamano (menos de un millon de parametros) y su implementacion autocontenida en `model.py` lo hacen adecuado para explicar el funcionamiento interno de un transformer decoder-only sin la complejidad de una libreria completa.
- Generacion de cuentos infantiles controlados por atributos: la variante `sft` acepta peticiones con publico, personajes, tono y final, util para prototipar sistemas de generacion de relatos para ninos con restricciones de contenido.
- Pruebas de pipelines de datos sinteticos: permite validar de extremo a extremo un flujo de generacion con LLM, filtrado, tokenizacion BPE propia y entrenamiento, a un coste computacional minimo.
- Benchmark de referencia para modelos pequenos en portugues: al publicar perdidas de validacion desglosadas por fuente, sirve como linea base reproducible para comparar tokenizadores, recetas de SFT o tecnicas de regularizacion en modelos de menos de 1M de parametros.
- Experimentos de ajuste fino de bajo coste: el SFT con perdida solo en la respuesta y 30.000 pares es replicable en una sola GPU consumer, lo que lo convierte en un banco de pruebas para estudiar formatos de instruccion estructurada.

## Benchmarks y rendimiento

Los resultados publicados son evaluaciones con un evaluador LLM (DeepSeek V4 Pro) sobre 210 textos generados por la variante SFT a partir de una bateria de 70 peticiones, con notas de 1 a 5.

| Metrica | Valor |
|---|---|
| Perdida de validacion (preentrenamiento, split de datos generados) | 2,919 |
| Perdida de validacion (preentrenamiento, Historinhas) | 2,419 |
| Perdida de validacion (preentrenamiento, TinyStories-pt-BR) | 2,221 |
| Perdida (SFT) | 2,732 |
| Nota media (evaluador LLM) | 1,77 |
| Coherencia | 1,21 |
| Adecuacion al publico | 2,01 |

Como referencia, los textos originales del generador usados como patron obtuvieron una nota media de 4,51. El autor senala que ningun modelo del estudio produce textos coherentes de forma consistente: la gramatica emerge antes que la coherencia, pero esta queda muy por debajo de la del estudio TinyStories original. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en fp32 para los 918.592 parametros, mas el overhead del runtime de PyTorch; cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas, incluidas GPUs integradas.
- Opciones de despliegue: al no usar `transformers`, la via documentada es el script `gerar.py` con `torch`, `tokenizers` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; dado el tamano, se espera generacion en tiempo real incluso en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| lab-tiny-ptbr-1M | 918.592 | 1024 | pt-BR | Apache-2.0 | Replicacion TinyStories, 7 tamanos en el estudio |
| Otros tamanos del mismo estudio (3M a 33M) | 3M a 33M | 1024 | pt-BR | Apache-2.0 | Mismos datos y orden; comparacion controlada por escala |
| TinyStories original (Eldan y Li, 2023) | ~1M a 33M | No disponible | Ingles | No disponible en la informacion | Referencia metodologica; coherencia superior segun el autor |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria mas alla de las notas del evaluador LLM y las perdidas de validacion. Las alternativas directas mas cercanas son los otros seis tamanos del propio estudio, cuyos resultados completos estan en el repositorio de GitHub del autor.

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no sirve para uso en produccion.
- Coherencia baja: los textos presentan contradicciones frecuentes y hechos historicos erroneos; la nota media de coherencia es 1,21 sobre 5.
- Dominio muy restringido: entrenado solo con cuentos infantiles cortos; fuera de ese dominio la salida carece de sentido.
- Contexto limitado a 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo portugues de Brasil; no hay capacidad multilingue.
- Sesgos heredados de los generadores de datos: Gemma 3, GPT-3.5/4 (via TinyStories) y el generador de Historinhas.
- Riesgo alto de alucinacion, especialmente en los textos sobre historia, que pueden contener datos facticos incorrectos.
- Licencia Apache-2.0 permite uso comercial, pero las limitaciones tecnicas lo desaconsejan; ademas, parte de los datos de entrenamiento (Gemini Flash-Lite) no se redistribuye.
- No integra `transformers`, por lo que no es compatible directamente con herramientas estandar de despliegue y evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edsongr/lab-tiny-ptbr-1M
- Codigo, analisis y memoria del estudio: https://github.com/Edsongr/Laboratorio-TinyStories-PT-BR
- Dataset Boakpe/historinhas: https://huggingface.co/datasets/Boakpe/historinhas
- Dataset DominuZ/TinyStories-pt-BR: https://huggingface.co/datasets/DominuZ/TinyStories-pt-BR
- Paper original TinyStories (Eldan y Li, 2023): https://arxiv.org/abs/2305.07759
