# MrNaveen/HybridBrain-70M

## Resumen

HybridBrain-70M es un modelo de lenguaje de 74,41 millones de parámetros desarrollado por MrNaveen, entrenado desde cero en PyTorch con una arquitectura híbrida propia denominada HybridBrain-V2. Su rasgo diferencial es que sustituye la atención completa cuadrática por una combinación de atención local con ventana deslizante de 128 tokens y una memoria asociativa de largo alcance basada en fast weights hebbianos de bajo rango, con coste computacional lineal O(N) y estado recurrente acotado.

El modelo se ha entrenado en tres fases: preentrenamiento base con 1.000 millones de tokens de corpus educativos y narrativos, una fase de refinamiento gramatical de 300 millones de tokens y un ajuste supervisado final con 67.631 pares de instrucciones en inglés. Todo ello se distribuye con licencia Apache-2.0, en safetensors bfloat16, con una ventana de contexto de 1.024 tokens en preentrenamiento y 512 tokens en SFT.

Es relevante para desarrolladores e investigadores que quieran evaluar alternativas a la atención cuadrática tradicional en modelos pequeños: su escala de 70M permite experimentar en hardware de consumo, inspeccionar el código y el entrenamiento completos y comparar directamente una arquitectura híbrida perenne contra transformers estándar de tamaño similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HybridBrain-V2: hibridación de atención local con ventana deslizante (RoPE) y memoria asociativa hebbiana de bajo rango (chunked low-rank Hebbian fast weights); bloques híbridos con SwiGLU y RMSNorm |
| Parametros totales | 74.849.420 (74,41M); embeddings de entrada y salida enlazados |
| Parametros activos | no disponible (arquitectura densa, no MoE) |
| Longitud de contexto | 1.024 tokens en preentrenamiento; 512 tokens en SFT |
| Tipos de cuantizacion | no disponible (los pesos se publican en bfloat16; no se documentan formatos cuantizados) |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16, aproximadamente 149 MB); repositorio de 0,3 GB |

Datos adicionales de la arquitectura publicados por el autor:

| Componente | Valor |
|---|---|
| Vocabulario | 16.384 (tokenizador SentencePiece BPE propio) |
| Dimensión oculta (embed_dim) | 640 |
| Capas | 12 bloques híbridos (res_scale = 1 / sqrt(2 * num_layers)) |
| Atención local | causal con ventana de 128 tokens, 10 cabezas, head_dim=64, RoPE |
| Memoria hebbiana | rango 192, decay=0,98, alpha=0,1, chunk_size=128, compuerta sigmoidea aprendida |
| FFN | SwiGLU, mlp_ratio=2,8, hidden_dim=1792, con RMSNorm |
| Librería | `hybridbrain` (pip install hybridbrain) |

## Arquitectura y entrenamiento

HybridBrain-70M es un transformer híbrido causal que combina dos mecanismos. Por un lado, una atención local con ventana deslizante de 128 tokens y 10 cabezas con RoPE, diseñada para capturar sintaxis de corto alcance. Por otro, una memoria asociativa de largo alcance implementada como fast weights hebbianos de bajo rango (rango 192) procesados por chunks de 128 tokens, con factor de decaimiento 0,98 y una compuerta sigmoidea aprendida. Este diseño evita el crecimiento cuadrático de la caché KV y mantiene un estado recurrente acotado, con coste O(N) en secuencia. Cada bloque combina el mezclador local, la memoria y una FFN SwiGLU con normalización RMSNorm.

El entrenamiento parte de inicialización aleatoria (pérdida de entropía cruzada inicial de aproximadamente 9,86) y se divide en tres etapas. La etapa 1 de preentrenamiento fundacional usa 1.000 millones de tokens mezclados de FineWeb-Edu, SimpleStories, Wikipedia y PG-19, y reduce la pérdida de validación de 9,86 a 3,0167 (pérdida de test de 3,0966). La etapa 2, de cooldown gramatical y de coherencia, emplea 300 millones de tokens compuestos por un 50 % de Cosmopedia-v2, un 30 % de FineWeb-Edu y un 20 % de SimpleStories, y mejora la pérdida de validación hasta 2,6479 (pérdida de test de 2,6284, perplejidad de 13,85). La etapa 3 aplica SFT sobre 67.631 pares de instrucciones en inglés, filtrados para evitar el token `<unk>`, procedentes de yahma/alpaca-cleaned, databricks-databricks-dolly-15k, HuggingFaceH4/no_robots y mrdbourke/queensland-ai-meetup-sft-v2, con enmascaramiento de los tokens de prompt; la pérdida de validación SFT final es de 2,2643 (perplejidad de 9,62).

No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto causal en inglés con completado de prompts y continuación de texto.
- Ajuste de instrucciones y conversación mediante la variante Instruct (`MrNaveen/hybridbrain-Instruct-70M`), con soporte de mensaje de sistema, temperatura, top-k, top-p y penalización por repetición en la API `generate_reply`.
- Razonamiento básico de sentido común físico y conocimiento escolar elemental en modo zero-shot, evaluado en PIQA y ARC-Easy.
- Comprensión y generación de narrativa breve y contenido educativo, gracias a la composición del corpus (SimpleStories, FineWeb-Edu, Cosmopedia-v2).
- Memoria asociativa de largo alcance dentro de la ventana de contexto mediante los fast weights hebbianos, con coste lineal en la longitud de la secuencia.
- Capacidad de completar instrucciones de Q&A en inglés derivada del SFT multi-fuente.
- No se declara soporte de tool calling, function calling, uso de agentes, multimodalidad ni capacidades de visión o audio.
- No se declara un modo de razonamiento con etiquetas think ni capacidades de razonamiento extendido.

## Casos de uso

- Investigación sobre arquitecturas lineales: el modelo sirve como banco de pruebas reproducible (entrenamiento de 1,3B tokens más SFT, código y pesos públicos) para medir empíricamente el compromiso entre atención local con ventana de 128 tokens y memoria hebbiana de rango 192 frente a transformers cuadráticos de tamaño comparable.
- Prototipado de asistentes educativos en inglés: con la variante Instruct y la API `generate_reply`, puede integrarse en aplicaciones de Q&A sobre ciencias de nivel escolar (ARC-Easy es el punto de referencia), útil para validar flujos de conversación en entornos de desarrollo.
- Generación de narrativa y contenido breve: su etapa de cooldown con SimpleStories y Cosmopedia-v2 lo hace adecuado para completar prompts de cuentos o textos pedagógicos en prototipos de editores y generadores de contenido.
- Evaluación de despliegue en hardware de consumo: al ser un modelo denso de 74,41M en bfloat16 (unos 149 MB), permite probar tuberías de inferencia en portátiles o GPUs de gama baja sin necesidad de infraestructura de centro de datos.
- Docencia y formación técnica sobre LLM: al incluir tokenizador propio de 16.384 tokens, arquitectura híbrida documentada y métricas de entrenamiento por etapas (pérdida de validación y perplejidad), sirve para explicar el ciclo completo de preentrenamiento, cooldown y SFT.
- Experimentos de perplejidad y calibración: los splits de validación y test publicados (perplejidad de 13,85 en base y 9,62 en SFT) permiten reproducir mediciones de perplejidad como línea base en comparaciones de técnicas de cuantización o de técnicas de decodificación.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (métricas no verificadas, `verified: false` en el model-index):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Causal Language Modeling (Stage 2 Base) | Clean Educational & Story Held-Out Test Split (16K BPE), split test | Test Cross-Entropy Loss | 2,6284 |
| Causal Language Modeling (Stage 2 Base) | Clean Educational & Story Held-Out Test Split (16K BPE), split test | Test Perplexity | 13,85 |
| Razonamiento físico zero-shot | PIQA, validation | Accuracy | 63,5 |
| Ciencias escolares zero-shot | ARC-Easy, test | Accuracy | 39,5 |
| Instruction Following & Chat (SFT) | Filtered Multi-Source English SFT Validation Split, validation | SFT Validation Loss | 2,2643 |
| Instruction Following & Chat (SFT) | Filtered Multi-Source English SFT Validation Split, validation | SFT Validation Perplexity | 9,62 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de comparativas oficiales con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en bfloat16 ocupa aproximadamente 149 MB de pesos, por lo que cabe con holgura en cualquier GPU con 1 GB de memoria o más; el estado recurrente acotado y la ventana de 1.024 tokens mantienen bajo el pico de activaciones durante la generación. Para cuantización no hay datos publicados.
- GPU recomendadas: funciona en cualquier GPU NVIDIA con soporte de bfloat16 (Ampere o posterior), como RTX 3090, RTX 4090, A100 o H100; no requiere modelos de gran memoria y también es viable en GPUs de consumo inferiores o en CPU.
- Cabe en GPU de consumo: sí, sin restricciones prácticas para un modelo de 74,41M; incluso en GPU integrada o en CPU la inferencia es viable para aplicaciones de baja concurrencia.
- Opciones de despliegue: el paquete oficial `hybridbrain` (pip install hybridbrain) con `HybridBrainForCausalLM` y `HybridBrainTokenizer` en PyTorch. Dado que la arquitectura es un transformer híbrido personalizado, no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible (sin datos publicados de tokens por segundo ni latencia).

## Comparativa con modelos similares

No hay comparativas oficiales publicadas en la información disponible. Como referencia estructural según los datos de la propia ficha, se puede contrastar con modelos pequeños de arquitectura habitual, aunque los datos de terceros no forman parte de la información proporcionada:

| Aspecto | HybridBrain-70M | Transformers pequeños tipo GPT/LLaMA de 60-100M |
|---|---|---|
| Parámetros | 74,41M | Rango habitual equivalente |
| Contexto | 1.024 tokens (512 en SFT) | Variable según modelo |
| Mecanismo de atención | Ventana deslizante de 128 tokens + memoria hebbiana | Atención global cuadrática |
| Licencia | Apache-2.0 | Apacha-2.0 / MIT en la mayoría de familias conocidas |
| Benchmarks comparativos | No disponibles en la información proporcionada | No disponible |

No se dispone de resultados cruzados con otros modelos en la información proporcionada, por lo que cualquier comparación de rendimiento quedaría sin respaldo numérico.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el modelo solo habla inglés y su corpus (FineWeb-Edu, SimpleStories, Cosmopedia-v2, Wikipedia, PG-19) sesga el conocimiento hacia dominio educativo y narrativo en inglés.
- Riesgo de alucinación: relevante en un modelo de 74,41M con licencia de investigación y SFT de ~67K pares; la perplejidad de validación SFT (9,62) indica coherencia lingüística, no fiabilidad factual. Debe evitarse su uso como fuente de verdades sin verificación.
- Limitaciones de idioma: declarado únicamente en inglés; no hay evidencia de capacidad multilingüe y el tokenizador de 16.384 tokens está optimizado para inglés.
- Limitación de contexto: la ventana efectiva es de 1.024 tokens en preentrenamiento y 512 en SFT; para tareas largas el modelo no ha sido entrenado y la evidencia de memoria de largo alcance fuera de ese rango no está documentada.
- Métricas no verificadas: todos los resultados de benchmarks tienen `verified: false` en el model-index; son cifras declaradas por el autor y no auditadas de forma independiente.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la evaluación se ha hecho en su mayoría con datos no comerciales y sin garantías del autor sobre rendimiento en producción.
- Caveat de ecosistema: la arquitectura es personalizada y depende de la librería `hybridbrain`; no hay soporte documentado en motores de inferencia estándar (vLLM, llama.cpp, TGI), lo que limita su integración en infraestructuras existentes.
- Capacidades ausentes: no se documenta tool calling, uso de agentes, multimodalidad ni modo de razonamiento explícito; el modelo no es adecuado para pipelines de agentes con uso de herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrNaveen/HybridBrain-70M
- Variante Instruct: https://huggingface.co/MrNaveen/hybridbrain-Instruct-70M
- Modelo base: https://huggingface.co/MrNaveen/hybridbrain-70M
- Repositorio en GitHub: https://github.com/proj24ai-26/HybridBrainLM
- Paper en Zenodo (v1.0.0): https://doi.org/10.5281/zenodo.25792139
- Paquete PyPI: pip install hybridbrain
- Datasets de referencia citados en la model card: HuggingFaceFW/fineweb-edu, SimpleStories/SimpleStories, HuggingFaceTB/cosmopedia-v2, yahma/alpaca-cleaned, databricks/databricks-dolly-15k, HuggingFaceH4/no_robots, mrdbourke/queensland-ai-meetup-sft-v2
