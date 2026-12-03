# edsongr/lab-tiny-ptbr-33M

## Resumen

lab-tiny-ptbr-33M es un modelo de lenguaje en minúscula escala (32.515.584 parámetros) entrenado desde cero en portugués de Brasil por el autor independiente edsongr. Forma parte de una replicación del estudio TinyStories (Eldan y Li, 2023) que cubre siete tamanos (1M, 3M, 7M, 9M, 13M, 22M y 33M); este repositorio corresponde al mayor de ellos. El objetivo del trabajo es estudiar hasta qué punto un transformer muy pequeno puede producir texto gramatical y coherente cuando se entrena exclusivamente con historias infantiles cortas.

El modelo emplea una arquitectura transformer decoder-only con RoPE, RMSNorm, MLP GELU de factor 4x y embeddings de entrada y salida compartidos. Tiene dimension 512, 9 capas, 8 cabezas de atencion, contexto de 1024 tokens y un vocabulario BPE propio de 8192 tokens. No utiliza la libreria `transformers`: el codigo de inferencia vive en un `model.py` propio y los pesos se distribuyen en safetensors.

El repositorio incluye dos variantes: `base/`, resultado del preentrenamiento y orientada a continuar texto, y `sft/`, ajustada con instrucciones para generar historias o textos sobre historia a partir de una peticion estructurada. Su relevancia es fundamentalmente de investigacion: sirve como banco de pruebas de bajo coste para estudiar la emergencia de gramatica y coherencia en modelos diminutos, no como componente para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE, RMSNorm, MLP GELU 4x y embeddings de entrada/salida compartidos |
| Parametros totales | 32.515.584 (28.321.280 sin embeddings) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | portugues de Brasil (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carga mediante PyTorch y `tokenizers`, sin `transformers`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 9 capas con dimension oculta 512 y 8 cabezas de atencion, usando RoPE para la codificacion posicional, RMSNorm como normalizacion y un MLP con activacion GELU de factor de expansion 4x. Los embeddings de entrada y salida estan compartidos, lo que reduce el recuento de parametros efectivo: de los 32,5M totales, 28,3M corresponden a pesos no asociados al embedding. El tokenizador es un BPE propio de 8192 tokens.

El preentrenamiento consistio en 3 epocas, equivalentes a 2.030 millones de tokens, sobre aproximadamente 3 GB de texto (676 millones de tokens unicos). Los datos se reparten a partes iguales entre tres fuentes: historias y textos sobre historia generados en el propio estudio con Gemma 3, el dataset Boakpe/historinhas y el dataset DominuZ/TinyStories-pt-BR. Los siete tamanos del estudio vieron los mismos datos en el mismo orden. El ajuste fino supervisado (SFT) uso 30.000 pares peticion-respuesta extraidos de los datos generados y excluidos del preentrenamiento, con 3 epocas y calculo de perdida solo sobre la respuesta. Una fraccion menor de los datos generados (aproximadamente el 1,5% del preentrenamiento y el 1,4% del SFT) provino de Gemini Flash-Lite y no se redistribuye. Los logs y la configuracion estan en `base/treino.json` y `sft/treino.json`.

## Capacidades

- Generacion de texto en portugues de Brasil, limitada a historias infantiles cortas y textos divulgativos sobre historia.
- Continuacion de texto en la variante `base` (por ejemplo, a partir de "Era uma vez").
- Generacion condicionada por peticion estructurada en la variante `sft`, con campos opcionales como `Tipo`, `Publico`, `Palavras`, `Personagens`, `Cenario`, `Tom`, `Estilo`, `Problema`, `Caracteristicas`, `Final` y `Tamanho`.
- Adaptacion al publico: el entrenamiento cubre ninos de 3 a 5, 6 a 8 y 9 a 11 anos, y adolescentes de 12 a 14 anos.
- Generacion de "texto sobre historia" con campos propios (`Tema`, `Foco`, `Publico`, `Formato`, `Analogia`, `Palavra`, `Tom`, `Tamanho`).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre emergencia de gramatica y coherencia: el modelo permite reproducir el experimento TinyStories en portugues y comparar curvas de perdida y calidad entre los siete tamanos del estudio con un coste de computo minimo.
- Generacion de cuentos infantiles de relleno para pruebas: la variante `sft` produce historias breves a partir de una peticion con personajes, palabras obligatorias y tono, util para poblar entornos de prueba de aplicaciones editoriales o educativas.
- Docencia y divulgacion: sirve para ilustrar en clase como un transformer diminuto aprende gramatica antes que coherencia, con artefactos visibles y reproducibles.
- Experimentos de tokenizacion: al usar un BPE propio de 8192 tokens, es un banco de pruebas para estudiar el efecto del vocabulario en lenguas con morfologia rica como el portugues.
- Ajuste fino academico de bajo coste: con 33M de parametros, un SFT adicional sobre un dominio concreto cabe en una unica GPU de consumo, lo que lo hace adecuado para practicas de laboratorio.
- Evaluacion de pipelines de generacion: por su tamano, permite medir latencia, throughput y consumo de memoria de frameworks de inferencia en escenarios controlados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de validacion (preentrenamiento) | 1,691 |
| Perdida (SFT) | 1,579 |
| Nota media (escala 1-5, evaluador LLM) | 3,03 |
| Coherencia (escala 1-5) | 2,39 |
| Adecuacion al publico (escala 1-5) | 3,48 |

Las notas provienen de un evaluador LLM (DeepSeek V4 Pro) sobre 210 textos generados por la variante SFT a partir de una bateria de 70 peticiones. Los textos de referencia del generador obtienen una nota media de 4,51 en la misma escala. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (unos 130 MB de pesos) y por debajo de 100 MB en fp16; el cuello de botella real es el contexto y el tokenizador, no los pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; cabe holgadamente en GTX 1650, RTX 3060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU discreta moderna e incluso en CPU para generacion de textos cortos.
- Opciones de despliegue: al no usar `transformers`, la via prevista es el script `gerar.py` del repositorio con PyTorch, `tokenizers` y `safetensors`. No hay integracion publicada con vLLM, llama.cpp, Ollama ni TGI; requeriria una conversion manual de los pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| lab-tiny-ptbr-33M | 32,5M | 1024 | pt-BR | Apache-2.0 | Replicacion de TinyStories en portugues; nota media 3,03 sobre 5 |
| TinyStories original (Eldan y Li, 2023) | 1M-33M (varios tamanos) | no disponible | en | no disponible | Estudio de referencia en ingles; coherencia superior segun la model card |
| DominuZ/TinyStories-pt-BR | no disponible | no disponible | pt-BR | CDLA-Sharing-1.0 | Fuente de datos del preentrenamiento; usado como referencia de dominio |
| Otros tamanos de la replicacion (1M-22M) | 1M-22M | 1024 | pt-BR | Apache-2.0 | Mismo corpus y orden de datos; comparables directamente en perdida y calidad |

## Limitaciones y advertencias

- Modelo de investigacion: el autor indica explicitamente que no sirve para produccion; los textos presentan contradicciones frecuentes y hechos historicos erroneos.
- Entrenado solo con textos infantiles cortos; fuera de ese dominio la salida carece de sentido.
- Coherencia limitada: la nota de coherencia (2,39 sobre 5) queda muy por debajo de los textos de referencia (4,51) y del estudio TinyStories original.
- Riesgo alto de alucinacion factual, especialmente en la variante de "texto sobre historia".
- Contexto de solo 1024 tokens, insuficiente para tareas de contexto largo.
- Sesgos heredados de los generadores de los datos (Gemma 3, GPT-3.5/4 a traves de TinyStories y el generador de Historinhas).
- Licencia Apache-2.0 permisiva para uso comercial, pero los terminos de las fuentes de datos (CDLA-Sharing-1.0 para TinyStories-pt-BR) deben revisarse si se redistribuyen derivados; parte de los datos generados con Gemini Flash-Lite no se redistribuye.
- Sin soporte en `transformers`, vLLM, llama.cpp ni Ollama: la integracion requiere usar el codigo propio del repositorio o convertir los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edsongr/lab-tiny-ptbr-33M
- Repositorio de codigo y analisis: https://github.com/Edsongr/Laboratorio-TinyStories-PT-BR
- Paper original TinyStories: https://arxiv.org/abs/2305.07759
- Dataset Boakpe/historinhas: https://huggingface.co/datasets/Boakpe/historinhas
- Dataset DominuZ/TinyStories-pt-BR: https://huggingface.co/datasets/DominuZ/TinyStories-pt-BR
