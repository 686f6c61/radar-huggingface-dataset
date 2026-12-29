# MrNaveen/NeuroBrain-Instruct-70M

## Resumen

NeuroBrain-Instruct-70M (denominado HybridBrain-70M en su model card) es un modelo de lenguaje causal de 74,41 millones de parámetros desarrollado por el usuario MrNaveen y publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un experimento de arquitectura híbrida personalizada, implementada desde cero en PyTorch y distribuida mediante la librería propia `hybridbrain-llm`, que sustituye la atención densa cuadrática por una combinación de atención local con ventana deslizante de 128 tokens y una memoria asociativa de "fast weights" hebbiana de bajo rango, con el objetivo de lograr escalado lineal O(N) en cómputo y un KV cache de tamaño constante O(1).

El modelo se entrenó íntegramente desde inicialización aleatoria en tres fases: preentrenamiento fundacional (1.000 millones de tokens), un "cooldown" de coherencia gramatical (300 millones de tokens) y un ajuste supervisado (SFT) sobre 67.631 pares de instrucción en inglés. Tiene una ventana de contexto operativa de 1024 tokens en preentrenamiento y 512 tokens en SFT, un vocabulario de 16.384 tokens con tokenizador SentencePiece BPE propio y un tamaño de repositorio de 0,2 GB.

Su relevancia radica en ser un caso de estudio reproducible de arquitecturas híbridas lineales de escala reducida, publicada con pesos abiertos y paquete instalable, lo que permite evaluar en una GPU de consumo el compromiso entre eficiencia de memoria y calidad lingüística frente a transformers convencionales de tamaño equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HybridBrain-V2, transformer híbrido lineal O(N) con atención deslizante local y memoria hebbiana de fast weights |
| Parametros totales | 74.849.420 (según metadatos del Hub; la model card indica 74,41M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 1024 tokens en preentrenamiento; 512 tokens en SFT |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16 safetensors) |
| Idiomas soportados | inglés (etiqueta `en` en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (≈149 MB en bfloat16) |

## Arquitectura y entrenamiento

El modelo consta de 12 bloques híbridos con dimensión oculta de 640, embeddings de entrada y salida atados, SwiGLU con `mlp_ratio=2.8` (hidden_dim 1792), RMSNorm y escalado residual `1 / sqrt(2 * num_layers)`. Cada bloque combina dos mecanismos: una atención causal con ventana deslizante de 128 tokens (10 cabezas, head_dim 64, RoPE) para la sintaxis local, y una memoria asociativa de bajo rango hebbiana por chunks (rank 192, decay 0,98, alpha 0,1, chunk_size 128) con compuerta sigmoide aprendida para el recuerdo de largo alcance. Esta combinación evita el crecimiento del KV cache con la longitud de secuencia, algo que la model card destaca como principal innovación técnica frente a un transformer estándar.

El entrenamiento parte de inicialización aleatoria (loss inicial ≈9,86) en tres etapas. La primera (1.000M de tokens) mezcla FineWeb-Edu, SimpleStories, Wikipedia y PG-19, y baja la loss de validación a 3,0167 (test 3,0966). La segunda, de cooldown (300M de tokens), usa 50% Cosmopedia-v2, 30% FineWeb-Edu y 20% SimpleStories, alcanzando loss de test 2,6284 y perplejidad 13,85. La tercera es un SFT sobre 67.631 pares de instrucción filtrados sin tokens desconocidos (Alpaca-cleaned, Dolly-15k, no_robots y queensland-ai-meetup-sft-v2) con enmascarado de tokens de prompt. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto causal en inglés, con modo base (continuación de texto) y modo instruct (chat con mensaje de sistema, usuario y respuesta).
- Razonamiento físico y de sentido común elemental a nivel de tarea de opción binaria (PIQA).
- Conocimiento científico de nivel escolar básico (medido en ARC-Easy).
- Seguimiento de instrucciones de una o varias vueltas dentro de la ventana de contexto de 512 tokens del modelo instruct.
- Recuerdo asociativo de largo alcance dentro de la ventana de 1024 tokens mediante la memoria hebbiana de fast weights.
- Generación controlada mediante parámetros de muestreo (temperature, top_k, top_p, repetition_penalty), con valores recomendados por el autor (por ejemplo, temperature 0,55 y top_p 0,90 en modo chat).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Experimentación académica con arquitecturas híbridas lineales: permite reproducir en una sola GPU el entrenamiento e inferencia de un modelo O(N) con memoria hebbiana y comparar su perplejidad con transformers de tamaño comparable.
- Generación de cuentos y texto creativo breve: la mezcla de SimpleStories y PG-19 en el corpus lo hace adecuado para continuar narrativas de hasta 1024 tokens con parámetros de muestreo moderados.
- Prototipos de asistentes conversacionales muy acotados: el modo instruct con mensaje de sistema soporta respuestas concisas a preguntas directas en inglés dentro de 512 tokens, útil para demostraciones embebidas o tests de interfaz.
- Educación asistida de nivel primario: su rendimiento en ARC-Easy (39,5% zero-shot) es bajo para tutoría real, pero sirve como línea base para investigar mejoras en modelos pequeños de conocimiento científico.
- Evaluación de eficiencia de memoria KV: su KV cache constante O(1) lo hace adecuado para prototipos de despliegue en dispositivos con memoria muy limitada donde un transformer equivalente crecería linealmente con la secuencia.
- Fine-tuning experimental con datos propios: al ser Apache-2.0 y 74M de parámetros, es asequible reentrenar en SFT sobre dominios específicos en inglés con una única GPU de consumo.
- Comparativas de tokenizadores: su vocabulario BPE de 16.384 tokens propio permite estudiar el efecto de un vocabulario reducido en modelos instruct pequeños para inglés.

## Benchmarks y rendimiento

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Modelado de lenguaje causal (Stage 2 Base) | Split de test educativo e historias (16K BPE) | Cross-entropy loss | 2,6284 | No |
| Modelado de lenguaje causal (Stage 2 Base) | Split de test educativo e historias (16K BPE) | Perplejidad | 13,85 | No |
| Razonamiento físico zero-shot | PIQA (validation) | Accuracy | 63,5 | No |
| Ciencia escolar zero-shot | ARC-Easy (test) | Accuracy | 39,5 | No |
| Seguimiento de instrucciones y chat (SFT) | Split de validación SFT multiftuente en inglés | Loss | 2,2643 | No |
| Seguimiento de instrucciones y chat (SFT) | Split de validación SFT multiftuente en inglés | Perplejidad | 9,62 | No |

Todos los valores provienen del `model-index` declarado por el autor y están marcados como no verificados. La model card no publica comparaciones con MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,15 GB en bfloat16 (149 MB de pesos); el estado de memoria hebbiana y las activaciones añaden una cantidad adicional no especificada, pero al ser un modelo de 74M con KV cache constante resulta muy reducida.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, e incluso en GPUs de portátil modestas.
- Cabe en GPU de consumo: sí, en cualquier GPU con soporte de bfloat16 o float16, y es plausible su ejecución en CPU para inferencia puntual dado el tamaño.
- Opciones de despliegue: el modelo se sirve mediante la librería propia `hybridbrain-llm` (`pip install hybridbrain`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura es personalizada y los pesos safetensors requieren el código de la librería.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| NeuroBrain-Instruct-70M | 74,41M | 512 (SFT) / 1024 (base) | Híbrido lineal (atención deslizante + memoria hebbiana) | Apache-2.0 | PPL 13,85 en test; PIQA 63,5%; ARC-Easy 39,5% |
| GPT-2 small | 124M | 1024 | Transformer estándar | MIT (pesos de OpenAI) | No comparable en este informe |
| TinyStories-33M | 33M | 512 | Transformer estándar | Apache-2.0 (según familia) | No disponible |
| SmolLM2-135M | 135M | 2048 | Transformer estándar | Apache-2.0 | No disponible |

Los modelos alternativos se listan únicamente como referencia de categoría (modelos causales de menos de 200M de parámetros); no se dispone en la información proporcionada de datos de rendimiento comparables para incluirlos en la tabla de benchmarks.

## Limitaciones y advertencias

- Solo soporta inglés; no hay datos ni evidencia de capacidades multilingües.
- Ventana de contexto reducida: 512 tokens en el modelo instruct y 1024 en el base, muy corta para casos de uso conversacionales prolongados.
- Riesgo alto de alucinación: con 74M de parámetros y 1.300M de tokens de entrenamiento, su cobertura de conocimiento factual es muy limitada, y el rendimiento en ARC-Easy (39,5%) indica conocimientos científicos escolares insuficientes.
- Los benchmarks están declarados por el autor y no verificados ("verified": false); deben tratarse como orientativos.
- La arquitectura es personalizada y requiere la librería `hybridbrain-llm`; no es compatible con los ecosistemas estándar de despliegue (vLLM, TGI, Ollama), lo que complica su integración en producción.
- No hay datos publicados sobre sesgos; por el origen del corpus (FineWeb-Edu, Cosmopedia) es previsible un sesgo hacia contenido educativo en inglés, aunque no está documentado.
- Aunque la licencia Apache-2.0 permite uso comercial, el estado experimental del modelo, sin evaluación de seguridad ni mitigaciones documentadas, desaconseja su uso en aplicaciones comerciales críticas.
- El modelo instruct no documenta seguridad frente a prompts maliciosos ni modo de rechazo.
- El nombre de modelo en la model card ("HybridBrain-70M", 74,41M) no coincide exactamente con el ID del Hub ("NeuroBrain-Instruct-70M", 74.849.420 parámetros), lo que puede generar confusión al localizar artefactos asociados (modelo base e instruct con nombres distintos).

## Enlaces

- Hugging Face: https://huggingface.co/MrNaveen/NeuroBrain-Instruct-70M
- Modelo instruct referenciado: https://huggingface.co/MrNaveen/hybridbrain-Instruct-70M
- Modelo base referenciado: https://huggingface.co/MrNaveen/hybridbrain-Base-70M
- Paquete PyPI: `pip install hybridbrain-llm`
- Dataset de benchmarks (declarado en el model-index): https://huggingface.co/datasets/MrNaveen/HybridBrain
- No se han encontrado en la información proporcionada papers, blogs ni repositorios adicionales.
