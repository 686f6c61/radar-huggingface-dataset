# McK41/vesta-1.1-base

## Resumen

vesta-1.1-base es un modelo de lenguaje de tipo tiny-LM entrenado desde cero (inicialización aleatoria) por un único desarrollador bajo el sello Neumann AI, publicado en Hugging Face por el usuario McK41. Con 151,2 millones de parámetros, se posiciona en la franja de los modelos pequenos de generación de texto, muy lejos de los LLM actuales de miles de millones de parámetros, y su propio autor lo describe explicitamente como un "juguete" con errores frecuentes en hechos simples y aritmética.

Tecnicamente es un transformer decoder-only de 14 capas con dimensión de modelo 896, 14 cabezas de atención, activación SwiGLU, embeddings rotatorios (RoPE) y embeddings atados (tied embeddings). Emplea un tokenizador BPE a nivel de byte propio con un vocabulario de 16.384 tokens y una ventana de contexto de solo 512 tokens, lo que limita mucho su uso en tareas de contexto largo.

Su relevancia es fundamentalmente educativa y de investigación: documenta de forma transparente el proceso completo de preentrenamiento (aproximadamente 4.100 millones de tokens, 130.000 pasos, mejor pérdida de validación de 2,578) realizado en una única GPU RTX 3060. Es útil como referencia reproducible de entrenamiento desde cero y como banco de pruebas de técnicas de tokenización y arquitectura a pequena escala, no como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (14 capas, d_model 896, 14 cabezas, SwiGLU, RoPE, tied embeddings) |
| Parametros totales | 151.184.768 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con 14 capas, dimensión de modelo 896 y 14 cabezas de atención, usando SwiGLU como función de activación en el bloque feed-forward, embeddings rotatorios (RoPE) para codificar posiciones y embeddings atados entre entrada y salida. La definición completa del modelo está en el archivo `model.py`, en PyTorch puro y sin kernels personalizados, lo que facilita su lectura y modificación.

El preentrenamiento se realizó desde inicialización aleatoria sobre aproximadamente 4.100 millones de tokens durante 130.000 pasos, con una mejor pérdida de validación de 2,578 (perplejidad 13,2). La composición del corpus es: FineWeb-Edu (~2.100 millones de tokens más 600 millones adicionales), libros de texto de Cosmopedia v2 (750 millones) e historias de Cosmopedia v2 (250 millones), FineMath (250 millones), Wikipedia en inglés simple (70 millones) e historia de FineWeb-Edu (70 millones). No se documenta RLHF, DPO ni ajuste instructivo: es un modelo base sin alineación conversacional.

## Capacidades

- Generación de texto autoregresiva en inglés a partir de un prompt (continuación de texto).
- Razonamiento y conocimiento factual muy limitados: el autor advierte de errores frecuentes en hechos simples y aritmética.
- Tokenización BPE a nivel de byte propia con vocabulario de 16.384 tokens.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte de agentes ni de razonamiento multi-paso.
- Capacidad multilingüe practicamente nula: entrenado solo en inglés.
- Sin modo thinking, sin visión, sin audio ni otras modalidades.

## Casos de uso

- Docencia y divulgación sobre entrenamiento de LLM: el repositorio incluye definición del modelo y receta de datos, lo que permite reproducir y explicar el pipeline completo de preentrenamiento en una sola GPU.
- Experimentación con tokenizadores: su BPE a nivel de byte propio con 16.384 tokens sirve para comparar decisiones de vocabulario y su efecto en la perplejidad.
- Pruebas de infraestructura de inferencia: al ser un modelo de 151 M de parámetros, es adecuado para validar pipelines con PyTorch, safetensors y tokenizers antes de escalar a modelos mayores.
- Generación de texto de relleno o sintético para pruebas de interfaz: útil para poblar entornos de desarrollo con texto plausible sin coste de inferencia significativo.
- Investigación en arquitecturas pequenas: permite ablaciones de RoPE, SwiGLU o tied embeddings con ciclos de entrenamiento cortos y baratos.
- Benchmark de referencia para modelos tiny: sirve como línea base de comparación en tareas como HellaSwag, ARC-Easy o PIQA a escala de 150 M de parámetros.
- No es adecuado para atención al cliente, generación de código en producción, análisis documental ni ninguna tarea que requiera fiabilidad factual.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados con su propio scorer, zero-shot y sobre los conjuntos de test completos:

| Tarea | Resultado | Azar |
|---|---|---|
| HellaSwag (acc_norm) | 32,6% | 25% |
| ARC-Easy (acc) | 52,1% | 25% |
| PIQA (acc) | 63,7% | 50% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB de pesos; en fp16/bf16, alrededor de 0,3 GB. Con overhead de activaciones y contexto de 512 tokens, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; el propio autor lo entrenó en una RTX 3060. Funciona tambien en CPU para pruebas.
- Cabe en GPU consumer: sí, en GTX 1650, RTX 3050, RTX 3060, RTX 4060 y superiores; incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo con `tokenizers` y `safetensors` (flujo documentado por el autor mediante `chat.py --raw --prompt`). No se documenta soporte oficial en vLLM, llama.cpp, Ollama ni TGI; la conversión a GGUF requeriría trabajo adicional del usuario.
- Latencia y throughput: no disponibles en la información proporcionada. Por tamano, se espera inferencia en milisegundos por token en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| vesta-1.1-base | 151,2 M | 512 | Apache 2.0 | Entrenado desde cero por un hobbyist; sin ajuste instructivo; solo inglés |
| GPT-2 small | 124 M | 1.024 | MIT | Referencia historica de la misma escala; multilingüe parcial |
| Pythia-160M | 162 M | 2.048 | Apache 2.0 | Suite de investigación de EleutherAI con checkpoints intermedios |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Modelo pequeno moderno con datos de alta calidad y variante instruct |

La comparación cuantitativa de rendimiento entre estos modelos no está disponible en la información proporcionada; los datos de benchmarks de vesta-1.1-base solo cubren HellaSwag, ARC-Easy y PIQA con su propio scorer.

## Limitaciones y advertencias

- El autor califica el modelo explicitamente como "juguete": comete errores frecuentes en hechos simples y aritmética y no debe usarse para nada fiable.
- Riesgo elevado de alucinación y de afirmaciones incorrectas, incluso en dominios cubiertos por el corpus de entrenamiento.
- Ventana de contexto de solo 512 tokens, insuficiente para documentos, conversaciones largas o código extenso.
- Entrenado exclusivamente en inglés; no hay soporte real de castellano ni de otros idiomas.
- No es un modelo instruct ni chat: no sigue instrucciones ni mantiene diálogos coherentes sin ingeniería de prompts adicional.
- Sesgos conocidos: no documentados por el autor; al derivar de FineWeb-Edu, Cosmopedia, FineMath y Wikipedia, puede heredar sesgos de esas fuentes.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribución y conservación del aviso de licencia; el archivo NOTICE recoge créditos y fuentes de datos.
- Para producción se recomienda no desplegarlo en tareas con requisitos de exactitud; su uso razonable es educativo, experimental o como línea base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/McK41/vesta-1.1-base
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados al modelo.
