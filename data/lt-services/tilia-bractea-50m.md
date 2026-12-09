# LT-services/Tilia-Bractea-50M

## Resumen

Tilia Bractea-50M es un modelo de lenguaje base de 48.251.136 parámetros (48,25 M), entrenado desde cero por LT Services. Es el tercer tamaño de la serie Bractea, la rama de modelos pequeños de la familia Tilia, por detrás de Bractea-3M y Bractea-10M. Su relevancia radica en ser un ejercicio de preentrenamiento completo —tokenizador incluido— sobre un corpus abierto y diverso, con una receta de entrenamiento documentada y reproducible, lo que lo convierte en un banco de pruebas útil para investigación en modelos de escala muy reducida.

La arquitectura es un transformer decoder-only con el layout de Qwen3: atención con GQA (8 cabezas de consulta, 4 de clave-valor), QK-norm, RoPE y SwiGLU, con 14 capas, anchura 512 y FFN de 1.536. Emplea embeddings atados y un tokenizador BPE byte-level de 8.192 tokens entrenado también desde cero. La ventana de contexto es de solo 1.024 tokens.

El modelo se ha preentrenado con 5.000 millones de tokens en precisión mixta y pesos almacenados en fp32, usando Muon para matrices y AdamW para el resto, con un schedule warmup-stable-decay. Se publica bajo licencia Apache 2.0. Es un modelo exclusivamente base: no tiene ajuste por instrucciones ni alineamiento de seguridad, y a este tamaño produce texto con apariencia fluida pero frecuentemente incorrecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, layout Qwen3 (GQA, QK-norm, RoPE, SwiGLU) |
| Parametros totales | 48.251.136 (embeddings atados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo sigue un diseño decoder-only de 14 capas con anchura 512 y FFN de 1.536, 8 cabezas de consulta y 4 de clave-valor (GQA), QK-norm, RoPE y activacion SwiGLU. Los embeddings de entrada y salida estan atados, lo que reduce el recuento efectivo de parametros. El tokenizador es un BPE byte-level de 8.192 tokens entrenado desde cero y compartido con Bractea-3M y Bractea-10M.

El preentrenamiento cubre 5.000 millones de tokens con precision mixta y pesos finales en fp32. Se uso el optimizador Muon para las matrices y AdamW para el resto de parametros, con un schedule warmup-stable-decay; el 20% final de los pasos (1.000 millones de tokens) aplica un decaimiento lineal hasta el 5% de la tasa maxima sobre una mezcla con mayor peso de tutoriales, preguntas y respuestas y texto reescrito. El corpus combina ClimbMix, conjuntos educativos filtrados (FineWeb-Edu, DCLM-Edu, FineWeb-HQ), web cruda (DCLM-baseline), libros de texto y tutoriales (Cosmopedia), preguntas y respuestas (PleIAs SYNTH, StackExchange), matematicas (FineMath, Orca-Math, OpenMathReasoning, OpenMathInstruct-2 y aritmetica sintetica generada localmente) y web reescrita (FinePhrase). Se eliminaron los documentos solapados con los conjuntos de test de HellaSwag, ARC y PIQA antes del entrenamiento. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles, sin ajuste por instrucciones.
- Razonamiento basico y respuesta a preguntas de conocimiento general, con calidad limitada por el tamano.
- Aritmetica simple: el modelo fue entrenado con datos matematicos y aritmetica sintetica, y se evalua con ArithMark-2 y ArithMark-3.
- Modelado de lenguaje y continuacion de texto (completion) sobre prompts cortos.
- Capacidades multilingues: solo ingles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Investigacion en preentrenamiento a escala minima: sirve como referencia reproducible para estudiar el efecto de la mezcla de datos, el optimizador Muon y el schedule WSD en modelos de menos de 50 M de parametros.
- Experimentos de destilacion y curricula: al ser un modelo base pequeno y con receta documentada, es un punto de partida para probar tecnicas de ajuste fino supervisado o destilacion desde modelos mayores en entornos academicos.
- Pruebas de infraestructura y pipelines de entrenamiento: su tamano permite validar flujos completos (tokenizacion, empaquetado, evaluacion con lm-evaluation-harness) en una sola GPU consumer antes de escalar.
- Generacion de texto de relleno y prototipado de interfaces: util para maquetar demos de aplicaciones de texto donde la correccion factual no es critica, dado su bajo coste de inferencia.
- Evaluacion de benchmarks de razonamiento aritmetico: el modelo publica resultados en ArithMark-2 y ArithMark-3, por lo que puede integrarse como linea base en comparativas de aritmetica en modelos pequenos.
- Educacion y divulgacion: permite ilustrar en clase o en articulos como se construye un LLM desde cero, incluido el entrenamiento del tokenizador, con pesos y datos abiertos bajo Apache 2.0.

## Benchmarks y rendimiento

Resultados zero-shot con lm-evaluation-harness 0.4.12, metrica `acc_norm`:

| Benchmark | Resultado |
|---|---|
| HellaSwag | 30,89 |
| ARC-Easy | 40,28 |
| ARC-Challenge | 22,95 |
| PIQA | 62,08 |
| ArithMark-3 | 41,40 |
| ArithMark-2 | 67,80 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K, ni comparativas directas con otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: con 48,25 M de parametros en fp32 los pesos ocupan aproximadamente 0,19 GB; en fp16 unos 0,10 GB. La VRAM total depende sobre todo del contexto (1.024 tokens) y del tamano de lote, y en la practica cabe en cualquier GPU con 1-2 GB libres.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo no requiere A100 ni H100. Una RTX 4090, RTX 3060 o incluso una GPU integrada con suficiente memoria son suficientes.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales, y tambien en CPU.
- Opciones de despliegue: transformers (referencia de la model card), text-generation-inference (el repo incluye la etiqueta correspondiente) y endpoints compatibles. No se documentan variantes GGUF para llama.cpp u Ollama, aunque la conversion a GGUF seria viable por el tamano.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano, se espera una latencia muy baja en GPU y throughput alto en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tilia Bractea-50M | 48,25 M | 1.024 | Apache 2.0 | Base, solo ingles, receta from-scratch documentada |
| Tilia Bractea-10M | no disponible | no disponible | Apache 2.0 | Mismo autor, misma familia y tokenizador |
| Tilia Bractea-3M | no disponible | no disponible | Apache 2.0 | Mismo autor, misma familia y tokenizador |
| SmolLM2-135M | no disponible en la informacion proporcionada | no disponible | no disponible | Alternativa de la misma categoria de modelos pequenos; datos no verificados aqui |

No se dispone en la informacion proporcionada de datos de rendimiento de los modelos comparables, por lo que la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo exclusivamente base: no tiene ajuste por instrucciones ni alineamiento de seguridad, por lo que no debe usarse como asistente conversacional sin un ajuste posterior.
- A 48 M de parametros produce texto con apariencia fluida pero frecuentemente incorrecto; el riesgo de alucinacion es alto.
- Ventana de contexto muy corta (1.024 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo soporta ingles; no hay capacidades multilingues.
- Sesgos: al entrenarse sobre web y conjuntos educativos en ingles, hereda los sesgos de esas fuentes; no se documenta ninguna mitigacion.
- Licencia Apache 2.0: permite uso comercial, pero al no haber alineamiento de seguridad el despliegue en produccion exige filtros y evaluacion propios.
- No se documentan variantes cuantizadas ni formatos GGUF, lo que limita el despliegue en herramientas como llama.cpp u Ollama sin conversion previa.
- Los resultados de benchmarks son bajos en terminos absolutos (ARC-Challenge 22,95, HellaSwag 30,89) y deben interpretarse como linea base, no como indicador de utilidad practica general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LT-services/Tilia-Bractea-50M
- Bractea-3M: https://huggingface.co/LT-services/Tilia-Bractea-3M
- Bractea-10M: https://huggingface.co/LT-services/Tilia-Bractea-10M
- Dataset ArithMark-3.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- Dataset ArithMark-2.0: https://huggingface.co/datasets/AxiomicLabs/ArithMark-2.0
