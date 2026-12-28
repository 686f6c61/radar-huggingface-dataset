# MrNaveen/HybridBrain-70M

## Resumen

HybridBrain-70M es un modelo de lenguaje causal de 74,41 millones de parámetros desarrollado por MrNaveen y publicado en Hugging Face bajo licencia Apache 2.0. Su propuesta principal es una arquitectura híbrida de complejidad lineal O(N) que sustituye la atención completa cuadrática por una combinación de atención local deslizante de 128 tokens con memoria asociativa de largo alcance basada en pesos rápidos hebbianos de bajo rango, manteniendo además una caché KV de tamaño constante O(1).

El modelo se entrenó desde inicialización aleatoria en tres fases (pretraining de 1.000 millones de tokens, cooldown de 300 millones y SFT con 67.631 pares libres de tokens desconocidos) sobre corpus educativos y narrativos en inglés como FineWeb-Edu, Cosmopedia-v2, SimpleStories y varios conjuntos de instrucciones. La ventana de contexto es de 1.024 tokens en pretraining y 512 en SFT.

Su relevancia radica en que sirve como experimento reproducible de arquitecturas no cuadráticas en un tamaño pequeño (el repositorio ocupa 0,3 GB), con código propio empaquetado en PyPI (`hybridbrain-llm`), lo que permite validar ideas de eficiencia de memoria y escalado lineal en hardware de consumo. Es un modelo orientado exclusivamente a inglés y con capacidades de razonamiento de nivel bajo, no un sustituto de modelos generales de mayor tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | HybridBrain-V2, híbrida lineal O(N): atención deslizante local (window_size=128, RoPE) + memoria hebbiana de pesos rápidos de bajo rango (rank=192, decay=0,98, alpha=0,1, chunk_size=128) |
| Parámetros totales | 74.849.420 (74,41 M, embeddings de entrada y salida compartidos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (pretraining) / 512 tokens (SFT) |
| Tipos de cuantización | No disponible (pesos en bfloat16; no se documentan cuantizaciones GGUF, GPTQ ni AWQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, aproximadamente 149 MB) |

Datos adicionales de arquitectura: `embed_dim`=640, 12 bloques híbridos (`res_scale = 1 / sqrt(2 * num_layers)`), 10 cabezas de atención con `head_dim`=64, FFN SwiGLU con `mlp_ratio`=2,8 y `hidden_dim`=1792, RMSNorm, y vocabulario de 16.384 tokens con tokenizador SentencePiece BPE personalizado.

## Arquitectura y entrenamiento

HybridBrain-70M combina dos mecanismos en cada bloque híbrido: un mezclador de sintaxis local consistente en atención causal deslizante con ventana de 128 tokens y codificación rotacional RoPE, y una memoria asociativa de largo alcance implementada como pesos rápidos hebbianos de bajo rango (rango 192) procesados por trozos (chunk_size=128) con decaimiento 0,98, factor alpha 0,1 y compuerta sigmoidea aprendida. El objetivo declarado es eliminar el crecimiento lineal de la caché KV de los transformers cuadráticos y mantener un coste computacional lineal respecto a la longitud de secuencia.

El entrenamiento partió de inicialización aleatoria (pérdida de entropía cruzada inicial aproximada de 9,86) y constó de tres etapas. La etapa 1 de pretraining fundacional utilizó 1.000 millones de tokens de un corpus mixto educacional y narrativo (FineWeb-Edu, SimpleStories, Wikipedia y PG-19), bajando la pérdida de validación de 9,86 a 3,0167 (test 3,0966). La etapa 2 de cooldown gramatical y de coherencia usó 300 millones de tokens con un 50 % de Cosmopedia-v2, 30 % de FineWeb-Edu y 20 % de SimpleStories, alcanzando pérdida de test de 2,6284 y perplejidad de 13,85. La etapa 3 aplicó SFT supervisado con 67.631 pares de instrucciones y preguntas-respuestas en inglés filtrados para eliminar tokens `<unk>` (Alpaca-clean, databricks-dolly-15k, no_robots y queensland-ai-meetup-sft-v2) con máscara sobre los tokens de prompt. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generación de texto en inglés con completado causal y modo instructivo de chat mediante `generate_reply`.
- Seguimiento básico de instrucciones tras la fase de SFT, con mensajes de sistema y de usuario separados.
- Razonamiento de sentido común físico elemental (63,5 % de precisión en PIQA en zero-shot) y preguntas de ciencias escolares (39,5 % en ARC-Easy en zero-shot).
- Generación de texto narrativo y completado de prompts con controles de muestreo (temperatura, top_k, top_p, repetición).
- Escalado lineal O(N) y caché KV constante O(1), lo que permite procesar secuencias de hasta 1.024 tokens con coste predecible en memoria.
- No se documenta soporte de tool calling, function calling, uso de agentes, razonamiento multi-paso, visión, audio ni modo de etiquetas think.

## Casos de uso

- Prototipado e investigación de arquitecturas lineales: el modelo sirve como banco de pruebas reproducible para comparar atención deslizante más memoria hebbiana frente a transformers cuadráticos en entornos académicos con recursos limitados.
- Generación de texto narrativo corto: con 1.024 tokens de contexto, puede completar relatos, cuentos y párrafos educativos a partir de un prompt, tarea para la que se entrenó explícitamente con SimpleStories y PG-19.
- Asistente de chat ligero en inglés: el checkpoint instructivo (`hybridbrain-Instruct-70M`) permite mantener conversaciones de una o varias vueltas cortas con mensajes de sistema, control de temperatura y penalización de repetición, apto para demos locales o interfaces web domésticas.
- Generación de respuestas a preguntas de cultura escolar y física intuitiva: con un 63,5 % en PIQA y un 39,5 % en ARC-Easy, puede usarse en ejercicios de evaluación de razonamiento de baja exigencia o como línea base en pipelines de investigación.
- Integración en pipelines de Python propios: la librería `hybridbrain-llm` de PyPI expone `hybridbrainForCausalLM` y `hybridbrainTokenizer`, lo que facilita incrustar el modelo en scripts de procesamiento de texto, clasificación por generación o aumento de datos sintéticos.
- Despliegue en hardware de consumo para demostraciones de eficiencia: con aproximadamente 149 MB en bfloat16, es viable ejecutarlo en una GPU doméstica o incluso en CPU para ilustrar en charlas o talleres cómo un modelo lineal reduce el coste de memoria de la caché KV.
- Evaluación comparativa como baseline pequeño: apto para experimentos controlados de fine-tuning sobre dominios ingleses concretos, dado su tamaño reducido y su licencia permisiva Apache 2.0.

## Benchmarks y rendimiento

Datos declarados por el autor y no verificados (`verified: false` en el model-index):

| Prueba | Dataset | Métrica | Valor |
|---|---|---|---|
| Modelado de lenguaje causal (etapa 2 base) | Split de test propio educativo y de historias, BPE 16K | Cross-entropy loss | 2,6284 |
| Modelado de lenguaje causal (etapa 2 base) | Split de test propio educativo y de historias, BPE 16K | Perplejidad | 13,85 |
| Razonamiento físico zero-shot | PIQA (validation) | Accuracy | 63,5 |
| Ciencias escolares zero-shot | ARC-Easy (test) | Accuracy | 39,5 |
| Seguimiento de instrucciones y chat (SFT) | Split de validación SFT multiorigen filtrado | Loss | 2,2643 |
| Seguimiento de instrucciones y chat (SFT) | Split de validación SFT multiorigen filtrado | Perplejidad | 9,62 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas oficiales frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 150-200 MB en bfloat16 para los pesos más las estructuras de estado de la memoria hebbiana; la caché KV es de tamaño constante O(1) independientemente de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre, como GTX 1060, RTX 2060, RTX 3060, RTX 4090, A100 o H100; el modelo no aprovecha memoria de gran capacidad pero puede ejecutarse en todas ellas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU doméstica de los últimos años, y también es viable en CPU para generación lenta.
- Opciones de despliegue: la librería oficial `hybridbrain-llm` (PyPI) con `hybridbrainForCausalLM` y `hybridbrainTokenizer` en PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni servidores estándar de Hugging Face, al tratarse de una arquitectura personalizada.
- Latencia y throughput: no disponible; no se publican mediciones de tokens por segundo ni latencia por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| HybridBrain-70M | 74,41 M | 1.024 / 512 tokens | Híbrida lineal O(N) con memoria hebbiana | Apache 2.0 | Perplejidad 13,85; PIQA 63,5; ARC-Easy 39,5 |
| GPT-2 small | 124 M | 1.024 tokens | Transformer cuadrático | Modificada (OpenAI) | No disponible en la información proporcionada |
| Pythia-70M | 70 M | 2.048 tokens | Transformer cuadrático | Apache 2.0 | No disponible en la información proporcionada |
| SmolLM-135M | 135 M | No disponible | Transformer cuadrático | Apache 2.0 | No disponible en la información proporcionada |

La comparativa se limita a parámetros, contexto, arquitectura y licencia, ya que la información proporcionada no incluye datos de benchmarks de los modelos alternativos. La diferencia estructural clave de HybridBrain-70M frente a GPT-2 small, Pythia-70M y SmolLM-135M es su escalado lineal y su caché KV constante, a costa de un contexto máximo menor (1.024 tokens) y de un ecosistema de herramientas mucho más restringido.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; el entrenamiento se realizó únicamente con datos en inglés de fuentes web educativas y narrativas, lo que probablemente hereda los sesgos de esos corpus.
- Riesgo de alucinación: alto en proporción a su tamaño; con 74 millones de parámetros y una precisión de 39,5 % en ARC-Easy, no debe usarse para preguntas factuales sin verificación humana.
- Limitaciones de idioma: exclusivamente inglés; sin soporte documentado de castellano ni de otros idiomas.
- Limitaciones de contexto: la ventana efectiva es de 1.024 tokens en pretraining y 512 en SFT; el autor declara además atención local de 128 tokens, por lo que la recuperación de información más allá de esa ventana depende únicamente del estado hebbiano, lo que introduce la Límite de fidelidad en los tramos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, pero exige conservar avisos de licencia y atribución; el tokenizador y los datos subyacentes pueden tener condiciones propias (FineWeb-Edu, Cosmopedia-v2, etc.) que conviene revisar antes de un uso comercial.
- Caveats para producción: arquitectura propietaria con una librería PyPI mantenida por un único autor, sin soporte documentado en servidores de inferencia estándar (vLLM, TGI, llama.cpp, Ollama); cargarla exige confiar en el paquete `hybridbrain-llm`; los benchmarks del model-index no están verificados; el número de descargas es bajo (101) y el proyecto no muestra señales de mantenimiento recurrente.
- El autor no publica resultados de herramientas de evaluación habituales (MMLU, HumanEval, GSM8K), lo que dificulta la comparación directa con modelos estándar.
- La model card usa las etiquetas think de razonamiento en otros materiales del autor, pero este modelo no documenta un modo de razonamiento explicativo; no asuma capacidades de cadena de pensamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrNaveen/HybridBrain-70M
- Modelo instructivo: https://huggingface.co/MrNaveen/hybridbrain-Instruct-70M
- Modelo base: https://huggingface.co/MrNaveen/hybridbrain-Base-70M
- Paquete PyPI: https://pypi.org/project/hybridbrain-llm/ (instalación `pip install hybridbrain-llm`)
- Dataset del autor: https://huggingface.co/datasets/MrNaveen/HybridBrain
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- SimpleStories: https://huggingface.co/datasets/SimpleStories/SimpleStories
- Cosmopedia-v2: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia-v2
- Alpaca-clean: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Databricks Dolly 15K: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- No Robots: https://huggingface.co/datasets/HuggingFaceH4/no_robots
- Queensland AI Meetup SFT v2: https://huggingface.co/datasets/mrdbourke/queensland-ai-meetup-sft-v2
- PIQA: https://huggingface.co/datasets/baber/piqa
- ARC-Easy: https://huggingface.co/datasets/allenai/ai2_arc
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
