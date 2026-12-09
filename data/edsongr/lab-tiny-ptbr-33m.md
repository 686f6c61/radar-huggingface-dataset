# edsongr/lab-tiny-ptbr-33M

## Resumen

lab-tiny-ptbr-33M es un modelo de lenguaje minúsculo de 32.515.584 parámetros entrenado desde cero en portugués de Brasil por el autor independiente edsongr, como parte de un estudio de replicación del trabajo TinyStories (Eldan y Li, 2023) que cubre siete tamanos: 1M, 3M, 7M, 9M, 13M, 22M y 33M. El modelo se distribuye en dos variantes: una base de preentrenamiento orientada a continuar texto y una variante con ajuste fino supervisado (SFT) que redacta historias infantiles a partir de una peticion estructurada.

Se trata de un transformer decoder-only con RoPE, RMSNorm, MLP GELU de factor 4x y embeddings de entrada y salida compartidos, con 512 dimensiones, 9 capas, 8 cabezas de atencion, contexto de 1024 tokens y un vocabulario BPE propio de 8192 tokens. No utiliza la libreria `transformers`; el codigo del modelo esta en un `model.py` independiente y los pesos se sirven en safetensors.

Su relevancia es acotada y de caracter investigador: sirve para estudiar como emergen gramatica y coherencia en modelos de juguete en portugues, y como banco de pruebas de bajo coste para pipelines de entrenamiento y evaluacion. El propio autor advierte que no es apto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RoPE, RMSNorm, MLP GELU 4x y embeddings de entrada/salida compartidos |
| Parametros totales | 32.515.584 (28.321.280 sin embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Portugues de Brasil (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

Otros datos dimensionales: 512 dimensiones de modelo, 9 capas, 8 cabezas de atencion, vocabulario de 8192 tokens con BPE propio. Tamano del repositorio: 0,3 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 9 capas con 512 dimensiones ocultas y 8 cabezas, que emplea RoPE para la codificacion posicional, RMSNorm como normalizacion y un MLP con activacion GELU de factor de expansion 4x. Los embeddings de entrada y salida estan atados (weight tying), lo que explica la diferencia entre los 32,5M parametros totales y los 28,3M sin embeddings. La implementacion es autocontenida en `model.py` y no depende de `transformers`.

El preentrenamiento consistio en 3 epocas, equivalentes a 2,03 mil millones de tokens, sobre aproximadamente 3 GB de texto (676 M tokens) procedente a partes iguales de tres fuentes: historias y textos sobre historia generados en el propio estudio con Gemma 3, el dataset Boakpe/historinhas y el dataset DominuZ/TinyStories-pt-BR. Los siete tamanos del estudio vieron los mismos datos en el mismo orden. El ajuste fino supervisado uso 30.000 pares peticion-respuesta extraidos de los datos generados y excluidos del preentrenamiento, durante 3 epocas y con la perdida calculada solo sobre la respuesta. Una parte pequena de los datos generados (aproximadamente el 1,5% del preentrenamiento y el 1,4% del SFT) provino de Gemini Flash-Lite y no se redistribuye. Los logs y la configuracion estan en `base/treino.json` y `sft/treino.json`.

## Capacidades

- Generacion de texto en portugues de Brasil, limitada al dominio de historias infantiles cortas.
- Continuacion de texto en la variante base (por ejemplo, a partir de "Era uma vez").
- Generacion de historias a partir de una peticion estructurada en la variante SFT, con campos como Tipo, Publico, Palabras, Personajes, Escenario, Tom, Estilo, Problema, Caracteristicas, Final y Tamano.
- Generacion de textos sobre historia (meta-texto) con campos Tema, Foco, Publico, Formato, Analogia, Palabra, Tom y Tamano.
- Adaptacion a cuatro franjas de edad usadas en el entrenamiento: 3 a 5, 6 a 8, 9 a 11 y 12 a 14 anos.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre emergencia de gramatica y coherencia: el modelo permite reproducir a escala de juguete el experimento TinyStories en portugues y analizar la curva entre los siete tamanos del estudio, con la ventaja de que el coste de entrenamiento e inferencia es minimo.
- Docencia y divulgacion: sirve para explicar de forma tangible que es un transformer decoder-only, como funciona el weight tying o que aporta RoPE, ejecutandose en cualquier portatil.
- Generacion de cuentos infantiles controlados por metadatos: la variante SFT acepta restricciones de publico, palabras obligatorias, personajes y final feliz, lo que permite experimentar con generacion condicionada por atributos sin depender de APIs externas.
- Banco de pruebas de pipelines de evaluacion: la bateria de 70 peticiones y las notas de un evaluador LLM descritas en la model card pueden replicarse para validar metodologias de evaluacion automatica de texto en portugues.
- Prototipado de interfaces de prompt estructurado: los campos de la peticion SFT son un ejemplo real de prompt con esquema fijo que se puede usar para probar parsers y validadores de entrada en aplicaciones de investigacion.
- Baseline de referencia en estudios comparativos: cualquier equipo que entrene modelos pequenos en portugues puede usar este modelo como linea base publica con licencia Apache-2.0 y pesos abiertos.
- Pruebas de despliegue en entornos con recursos minimos: con 32,5M de parametros y pesos en safetensors de 0,3 GB, permite validar scripts de carga, tokenizacion y generacion en CPU o GPU de gama baja.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Los unicos datos de evaluacion son la perdida de validacion y una bateria de 210 textos generados a partir de 70 peticiones, puntuados de 1 a 5 por un evaluador LLM (DeepSeek V4 Pro):

| Metrica | Valor |
|---|---|
| Perdida de validacion (preentrenamiento, split de textos generados) | 1,691 |
| Perdida de validacion (preentrenamiento, split Historinhas) | 1,370 |
| Perdida de validacion (preentrenamiento, split TinyStories-pt-BR) | 1,330 |
| Perdida (SFT) | 1,579 |
| Nota media (1-5) | 3,03 |
| Coherencia (1-5) | 2,39 |
| Adecuacion al publico (1-5) | 3,48 |
| Nota media de los textos de referencia del generador | 4,51 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (32,5M de parametros, aproximadamente 130 MB de pesos mas tokenizador y activaciones), y del orden de decenas de MB en fp16 o bf16.
- GPU recomendadas: cualquier GPU consumer sirve; no se requiere A100, H100 ni RTX 4090. Una GTX 1650, una RTX 3060 o incluso CPU son suficientes.
- Cabe en cualquier GPU consumer y en CPU sin problemas; el cuello de botella es la latencia de generacion, no la memoria.
- Opciones de despliegue: al no usar `transformers`, el modelo se ejecuta con el script `gerar.py` del repositorio y las dependencias `torch`, `tokenizers` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF no es directamente compatible con llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| lab-tiny-ptbr-33M | 32,5M | 1024 | pt-BR | Apache-2.0 | TinyStories en portugues, sin `transformers` |
| TinyStories original (Eldan y Li, 2023) | Rango de 1M a 33M aprox. | No disponible | Ingles | No disponible | Referencia del estudio; los tamanos coinciden con los del trabajo replicado |
| DominuZ/TinyStories-pt-BR | No disponible | No disponible | pt-BR | CDLA-Sharing-1.0 | Fuente de datos del preentrenamiento; no es un modelo comparable en parametros segun la informacion disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de investigacion: el autor indica explicitamente que no sirve para produccion.
- Coherencia baja: los textos presentan contradicciones frecuentes y hechos historicos erroneos; la nota media de coherencia es 2,39 sobre 5.
- Dominio muy restringido: entrenado solo con historias infantiles cortas; fuera de ese dominio la salida carece de sentido.
- Ventana de contexto de solo 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Unico idioma soportado: portugues de Brasil; no hay capacidades multilingues.
- Sesgos heredados de los generadores de datos (Gemma 3, GPT-3.5/4 a traves de TinyStories y el generador de Historinhas).
- Riesgo de alucinacion alto en cualquier contenido factual, incluidos los hechos historicos mencionados en los textos sobre historia.
- Licencia Apache-2.0 permite uso comercial, pero las condiciones de las fuentes de datos subyacentes (CDLA-Sharing-1.0 para TinyStories-pt-BR) deben revisarse antes de cualquier explotacion.
- Parte de los datos de entrenamiento (Gemini Flash-Lite) no se redistribuye, lo que limita la reproducibilidad exacta del entrenamiento.
- No hay soporte documentado para ecosistemas de despliegue estandar (vLLM, TGI, llama.cpp, Ollama) ni pesos cuantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edsongr/lab-tiny-ptbr-33M
- Codigo, analisis y memoria del estudio: https://github.com/Edsongr/Laboratorio-TinyStories-PT-BR
- Paper original de TinyStories: https://arxiv.org/abs/2305.07759
- Dataset Boakpe/historinhas: https://huggingface.co/datasets/Boakpe/historinhas
- Dataset DominuZ/TinyStories-pt-BR: https://huggingface.co/datasets/DominuZ/TinyStories-pt-BR
