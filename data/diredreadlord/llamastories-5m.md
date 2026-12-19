# DireDreadlord/LlamaStories-5M

## Resumen

LlamaStories-5M es un modelo de lenguaje de tipo decoder-only con arquitectura estilo Llama, desarrollado por el usuario DireDreadlord y entrenado desde cero sobre el conjunto de datos TinyStories V2 GPT-4. Con 4.984.064 parámetros, es un modelo de escala muy reducida concebido como ejercicio de entrenamiento de un pequeño modelo de lenguaje capaz de generar historias infantiles coherentes en inglés. Su interés radica en que demuestra que una arquitectura transformer moderna (RoPE, RMSNorm, SwiGLU, embeddings atados) puede entrenarse en una GPU de consumo (RTX 3050 Laptop de 4 GB) y producir texto gramaticalmente correcto en un dominio muy acotado.

El modelo emplea un vocabulario de 4096 tokens con tokenizador BPE a nivel de byte entrenado sobre el mismo corpus, una ventana de contexto de 512 tokens y 6 capas con tamaño oculto de 256. No está pensado para uso general, sino como referencia educativa o base para experimentos de entrenamiento a pequeña escala: no soporta tool calling, ni agentes, ni capacidades multilingües más allá del inglés.

Su relevancia actual es limitada en términos de producción, pero resulta útil para estudiar el comportamiento de modelos pequeños en tareas de generación de texto estructurado y para validar pipelines de entrenamiento con presupuesto reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (RoPE, RMSNorm, SwiGLU, MHA) |
| Parametros totales | 4.984.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp16/bf16) |
| Idiomas soportados | inglés (en) |
| Licencia | cdla-sharing-1.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de 6 capas, tamaño oculto 256, 8 cabezas de atención multi-cabeza (MHA) y MLP con activación SwiGLU e dimensión intermedia 512. Usa embeddings atados (tied embeddings), sin sesgos, normalización RMSNorm con epsilon 1e-05 y codificación posicional rotatoria RoPE con theta igual a 10000. El vocabulario de 4096 tokens emplea un tokenizador BPE a nivel de byte entrenado sobre el mismo corpus, con token EOS `<|endoftext|>` (id 0) que también actúa como pad token.

El entrenamiento se realizó desde cero exclusivamente sobre `TinyStoriesV2-GPT4-train.txt`, con el split oficial de validación reservado para evaluación. Se procesaron aproximadamente 200 millones de tokens con objetivo de entropía cruzada de predicción del siguiente token sobre secuencias empaquetadas de 512 tokens, optimizador AdamW, programación de learning rate coseno, precisión fp16 y una única RTX 3050 Laptop de 4 GB. No se reporta uso de RLHF, DPO ni técnicas de alineación adicionales.

## Capacidades

- Generación de texto narrativo en inglés, orientada a historias infantiles cortas y coherentes.
- Continuación de prompts narrativos con coherencia local dentro de la ventana de 512 tokens.
- Tokenización BPE a nivel de byte con vocabulario reducido de 4096 tokens.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas exclusivamente al inglés.
- No dispone de modo de razonamiento explícito ni etiquetas think.
- No dispone de visión, audio ni otras modalidades.

## Casos de uso

- Generación de cuentos infantiles cortos: el modelo puede completar prompts del estilo "Once upon a time" produciendo historias simples y coherentes, aprovechando que fue entrenado específicamente sobre TinyStories.
- Investigación educativa sobre entrenamiento de LLM: sirve como caso de estudio reproducible para analizar cómo un modelo de 5 millones de parámetros aprende gramática y estructura narrativa con solo 200 millones de tokens.
- Validación de pipelines de entrenamiento: su bajo coste computacional permite usarlo como modelo de pruebas para verificar configuraciones de tokenizador, empaquetado de secuencias y métricas de perplejidad antes de escalar a modelos mayores.
- Generación de datos sintéticos simples en inglés: puede utilizarse para producir corpus de historias cortas destinadas a tareas auxiliares de entrenamiento o evaluación de modelos mayores en dominios infantiles.
- Benchmark de infraestructura de inferencia: con menos de 5 millones de parámetros, es adecuado para medir latencia y throughput en configuraciones de despliegue (vLLM, llama.cpp, TGI) sin requerir GPU de gama alta.
- Demostración de decodificación con Transformers: su integración directa con `AutoModelForCausalLM` y `AutoTokenizer` lo hace útil como ejemplo mínimo funcional en tutoriales y documentación.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split oficial de validación de TinyStories V2 GPT-4:

| Metrica | Valor |
|---|---|
| Perplejidad de validación | 4.40 |
| Entropía cruzada | 1.48 nats |
| Precisión top-1 siguiente token | 62.5% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp16 (aproximadamente 10 MB para los pesos de 5M parámetros más overhead de activaciones y contexto).
- GPU recomendadas: cualquier GPU moderna, incluidas integradas; el entrenamiento se realizó en una RTX 3050 Laptop de 4 GB.
- Cabe holgadamente en cualquier GPU de consumo, incluso en CPU.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference y endpoints compatibles según los tags del Hub; llama.cpp y Ollama no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LlamaStories-5M | 4,98M | 512 | cdla-sharing-1.0 | Hugging Face (DireDreadlord) |
| TinyStories-1M (roneneldan) | ~1M | 512 (aprox.) | no disponible | Hugging Face |
| TinyStories-33M (roneneldan) | ~33M | 512 (aprox.) | no disponible | Hugging Face |
| SmolLM-135M | 135M | 2048 | Apache 2.0 | Hugging Face |

Los modelos TinyStories de roneneldan son los comparables más directos por dominio y escala; LlamaStories-5M se sitúa entre el de 1M y el de 33M, con arquitectura estilo Llama. SmolLM-135M es un modelo pequeño de uso más general, con mayor contexto y licencia permisiva, pero no está especializado en historias infantiles. No se dispone de datos comparativos de benchmarks entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse únicamente sobre TinyStories, hereda los sesgos y simplificaciones del corpus, orientado a narrativa infantil en inglés.
- Riesgo de alucinación: alto fuera del dominio narrativo; el modelo no está alineado y puede generar contenido incoherente si se le consulta sobre temas factuales.
- Limitaciones de contexto: ventana de solo 512 tokens, insuficiente para tareas que requieran contexto extenso.
- Limitaciones de idioma: únicamente inglés; no se garantiza comportamiento correcto en castellano ni en otros idiomas.
- Restricciones de licencia: CDLA-Sharing-1.0 impone condiciones específicas de compartición de datos; conviene revisar los términos antes de uso comercial o redistribución.
- Caveats para producción: modelo sin alineación (sin RLHF/DPO), sin filtros de seguridad y con vocabulario muy reducido (4096 tokens), lo que limita su cobertura léxica.
- No dispone de soporte para tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para aplicaciones que requieran esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/DireDreadlord/LlamaStories-5M
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories (referencia del dataset): no disponible en la información proporcionada
- Repositorio o demo adicional: no disponible en la información proporcionada
