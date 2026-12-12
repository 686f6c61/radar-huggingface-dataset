# Jadro-ML/Nejtron-25M-Base

## Resumen

Nejtron-25M-Base es un modelo de lenguaje de 24,6 millones de parámetros entrenado desde cero por Jadro ML sobre el conjunto de datos TinyStories, una colección de relatos infantiles sencillos en inglés. Se trata de un modelo base, es decir, no ha sido ajustado para seguir instrucciones ni para mantener conversaciones: su única función es continuar texto a partir de un inicio dado, manteniendo la coherencia narrativa dentro del dominio de las historias infantiles.

El modelo emplea una arquitectura tipo Llama (`LlamaForCausalLM`) con 6 capas, dimensión oculta de 512, 8 cabezas de atención, tamaño de feed-forward de 1536, normalización RMSNorm, embeddings rotatorios (RoPE), activación SwiGLU y embeddings de entrada y salida compartidos. Dispone de una ventana de contexto de 512 tokens y un tokenizador SentencePiece BPE propio de 8192 tokens entrenado específicamente sobre TinyStories.

Su relevancia es fundamentalmente educativa y de investigación: demuestra que es posible entrenar un modelo coherente en un dominio restringido con hardware de consumo (una única AMD Radeon RX 6800 con ROCm) en menos de tres horas, alcanzando una pérdida de validación de 1,192 (perplejidad 3,3). Resulta útil como banco de pruebas para experimentos de entrenamiento, tokenización y despliegue a pequeña escala, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (`LlamaForCausalLM`): 6 capas, 512 de dimensión oculta, 8 cabezas de atención, feed-forward de 1536, RMSNorm, RoPE, SwiGLU, embeddings de entrada/salida compartidos |
| Parametros totales | 24.648.192 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos originales en fp32; existen ficheros GGUF en el repositorio `Jadro-ML/Nejtron-25M-Base-GGUF`) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32, `model.safetensors`, 99 MB); GGUF en repositorio separado |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con el layout estándar de Llama, adaptado a un tamaño muy reducido: 6 capas, 512 de dimensión oculta, 8 cabezas de atención (64 dimensiones por cabeza) y una capa feed-forward de 1536. Emplea RMSNorm para la normalización, RoPE para la codificación posicional, SwiGLU como activación y embeddings de entrada y salida compartidos (tied embeddings), lo que reduce el recuento total de parámetros. El tokenizador es un SentencePiece BPE propio de 8192 tokens, entrenado sobre TinyStories, con el token `<|endoftext|>` (ID 3) como token de fin de secuencia.

El entrenamiento se realizó sobre el split de entrenamiento de TinyStoriesV2-GPT4 (2,7 millones de historias, 532 millones de tokens), con 500 millones de tokens vistos en aproximadamente una pasada sobre los datos, lo que equivale a unos 20 tokens por parámetro. Se ejecutaron 61.035 pasos con un batch de 16 secuencias de 512 tokens, optimizador AdamW (weight decay 0,1), tasa de aprendizaje de 5e-4 con 600 pasos de calentamiento y decaimiento coseno hasta 5e-5, recorte de gradiente de 1,0 y precisión mixta fp16. Todo el entrenamiento se completó en una única AMD Radeon RX 6800 con ROCm en 2,9 horas, alcanzando una pérdida de validación final de 1,192 (perplejidad 3,3) sobre el split de validación. No se aplicaron técnicas de RLHF, DPO ni ajuste por instrucciones: es un modelo puramente preentrenado.

## Capacidades

- Generación y continuación de texto narrativo en inglés dentro del dominio de historias infantiles sencillas (animales, objetos cotidianos, emociones básicas).
- Coherencia narrativa local a corto y medio plazo, con cierre autónomo de la historia mediante el token `<|endoftext|>`.
- Cierre automático de la secuencia: el modelo aprende a terminar la historia por sí mismo.
- Generación con muestreo configurable (temperatura, top-k), tal como se documenta en la model card.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No soporta visión, audio ni otras modalidades.
- No soporta modo de razonamiento (thinking mode).
- Multilingüismo: únicamente inglés; no se ha entrenado con otros idiomas.

## Casos de uso

- Investigación educativa sobre entrenamiento de LLM: sirve como ejemplo reproducible de entrenamiento desde cero en hardware de consumo, con hiperparámetros, pérdida y tiempo documentados, ideal para cursos y tutoriales de formación de modelos.
- Banco de pruebas de tokenizadores: al incluir un tokenizador SentencePiece BPE propio de 8192 tokens entrenado sobre el mismo corpus, permite estudiar el efecto de la tokenización en modelos pequeños y comparar con otros esquemas.
- Generación de cuentos infantiles sintéticos: dado un inicio como "Once upon a time", produce relatos cortos coherentes en inglés que pueden usarse como datos sintéticos para experimentos de aumento de datos o para prototipos de aplicaciones de cuentacuentos.
- Despliegue en dispositivos de recursos muy limitados: con 24,6 M de parámetros y pesos fp32 de 99 MB, cabe en CPU, Raspberry Pi o móviles, lo que permite probar pipelines de inferencia en el borde (edge) sin GPU.
- Evaluación de técnicas de cuantización y despliegue: los ficheros GGUF del repositorio asociado permiten comparar calidad y latencia entre cuantizaciones en llama.cpp, LM Studio u Ollama con un modelo de coste computacional despreciable.
- Pruebas de integración con `transformers` y Text Generation Inference: al ser compatible con la librería y con endpoints, sirve para validar pipelines de serving y CI/CD antes de escalar a modelos mayores.
- Estudio de alucinación y coherencia en modelos pequeños: su tendencia documentada a convertir cualquier entrada en una historia infantil lo convierte en un caso de estudio sobre cómo los modelos pequeños generalizan (o no) fuera de su dominio de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado en la model card es la pérdida de validación final de 1,192 (perplejidad 3,3) sobre el split de validación de TinyStoriesV2-GPT4.

| Metrica | Valor |
|---|---|
| Perdida de validacion (TinyStoriesV2-GPT4) | 1,192 |
| Perplejidad de validacion | 3,3 |
| Tokens vistos en entrenamiento | 500M |
| Tiempo de entrenamiento | 2,9 horas en 1x AMD Radeon RX 6800 (ROCm) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 100 MB en fp32 (pesos de 99 MB más overhead de activaciones y contexto); en cuantizaciones GGUF de 8 o 4 bits, el peso baja a decenas de MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo se entrenó en una AMD Radeon RX 6800, pero para inferencia basta una GPU integrada o una GPU de gama baja.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna e incluso en muchas integradas; también funciona en CPU.
- Opciones de despliegue: `transformers` (con `sentencepiece`), llama.cpp, LM Studio, Ollama y Text Generation Inference (el modelo está etiquetado como `text-generation-inference` y `endpoints_compatible`); los ficheros GGUF están en el repositorio `Jadro-ML/Nejtron-25M-Base-GGUF`.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo (24,6 M de parámetros y contexto de 512 tokens), se espera una latencia muy baja en CPU y prácticamente instantánea en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo orientativo, se puede situar frente a otros modelos pequeños entrenados sobre TinyStories, pero sin cifras verificables no se ofrece tabla comparativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nejtron-25M-Base | 24,6 M | 512 | Apache-2.0 | Hugging Face (`Jadro-ML/Nejtron-25M-Base`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio extremadamente restringido: solo conoce el mundo de las historias infantiles sencillas; las peticiones sobre hechos, matemáticas, código u otros idiomas se convierten en una historia infantil o en texto sin sentido.
- No responde preguntas ni sigue instrucciones: es un modelo base que únicamente continúa texto.
- Riesgo de alucinación y de incoherencia: como cualquier modelo de lenguaje, puede escribir afirmaciones contradictorias o sin sentido, especialmente en textos largos.
- Solo inglés: no se ha entrenado con otros idiomas y no se espera un comportamiento correcto fuera del inglés.
- Contexto limitado a 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al entrenarse sobre un corpus de historias infantiles sintéticas, los sesgos reflejan la composición de TinyStoriesV2-GPT4.
- Restricciones de licencia: los pesos y el código se publican bajo Apache-2.0, lo que permite uso comercial; sin embargo, los datos de entrenamiento (TinyStories) se distribuyen bajo CDLA-Sharing-1.0 y no se redistribuyen en el repositorio, por lo que deben revisarse las condiciones de esa licencia si se reutilizan los datos.
- No apto para producción en tareas de propósito general: su uso realista se limita a experimentación, docencia y prototipos dentro de su dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-25M-Base
- Repositorio GGUF: https://huggingface.co/Jadro-ML/Nejtron-25M-Base-GGUF
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper de TinyStories: https://arxiv.org/abs/2305.07759
- Paper de Llama: https://arxiv.org/abs/2302.13971
- Repositorio de transformers: https://github.com/huggingface/transformers
- Repositorio de SentencePiece: https://github.com/google/sentencepiece
