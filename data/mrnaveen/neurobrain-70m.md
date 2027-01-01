# MrNaveen/NeuroBrain-70M

## Resumen
NeuroBrain-70M (denominado HybridBrain-70M en su model card) es un modelo de lenguaje causal de 74,41 millones de parámetros desarrollado por MrNaveen y entrenado desde cero en PyTorch. Su propuesta principal es una arquitectura híbrida de complejidad lineal O(N) que combina atención local con ventana deslizante de 128 tokens y una memoria asociativa de tipo Hebbian fast weights de bajo rango en bloques, evitando el crecimiento cuadrático del coste y del estado recurrente de un transformer estándar.

El modelo se distribuye en dos variantes: una base para completar texto y una Instruct afinada con SFT sobre 67.631 pares de instrucciones en inglés. La ventana de contexto es de 1.024 tokens en preentrenamiento y 512 en SFT, con un vocabulario propio de 16.384 tokens (SentencePiece BPE). Está publicado bajo licencia Apache-2.0 con pesos en safetensors y una librería propia, `hybridbrain`, disponible en PyPI.

Su relevancia radica en que sirve como referencia reproducible de una arquitectura alternativa a la atención cuadrática, con paper en Zenodo, repositorio en GitHub y un pipeline de entrenamiento documentado en tres etapas, además de un tamaño lo bastante reducido como para ejecutarse en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HybridBrain-V2, híbrida lineal O(N): atención causal con ventana deslizante (RoPE) más memoria asociativa Hebbian fast weights de bajo rango en bloques |
| Parametros totales | 74.849.420 (metadatos del Hub); 74,41 M según la model card |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 1.024 tokens en preentrenamiento; 512 tokens en SFT |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16, aproximadamente 149 MB) |

Datos arquitectónicos adicionales: `embed_dim` de 640, 12 bloques híbridos (`res_scale = 1 / sqrt(2 * num_layers)`), atención local con `num_heads=10`, `head_dim=64` y `window_size=128`, memoria Hebbian con `rank=192`, `decay=0.98`, `alpha=0.1` y `chunk_size=128`, FFN SwiGLU con `mlp_ratio=2.8` y `hidden_dim=1792`, con RMSNorm y embeddings de entrada y salida atados.

## Arquitectura y entrenamiento
El modelo sustituye el bloque transformer convencional por un bloque híbrido con dos mecanismos. Por un lado, una atención causal con ventana deslizante de 128 tokens y RoPE se ocupa de la sintaxis de corto alcance. Por otro, una memoria asociativa de tipo Hebbian fast weights de bajo rango (rango 192), procesada en bloques de 128 tokens con decaimiento 0,98, factor alfa 0,1 y compuertas sigmoides aprendidas, mantiene el recuerdo de largo alcance. De este modo, el coste computacional y el estado recurrente quedan acotados de forma lineal respecto a la longitud de secuencia, frente al O(N²) y el KV cache creciente de la atención completa. El FFN es SwiGLU con RMSNorm.

El entrenamiento parte de inicialización aleatoria (loss de entropía cruzada inicial de aproximadamente 9,86) y se divide en tres fases. La etapa 1 de preentrenamiento fundacional usa 1.000 millones de tokens de una mezcla de FineWeb-Edu, SimpleStories, Wikipedia y PG-19, con lo que la validación baja de 9,86 a 3,0167 (test de 3,0966). La etapa 2 de refinamiento de gramática y coherencia emplea 300 millones de tokens compuestos por un 50 % de Cosmopedia-v2, un 30 % de FineWeb-Edu y un 20 % de SimpleStories, alcanzando una validación de 2,6479 y un test de 2,6284 (perplejidad 13,85). La etapa 3 es un SFT supervisado sobre 67.631 pares de instrucciones en inglés libres de `<unk>` procedentes de alpaca-cleaned, dolly-15k, no_robots y queensland-ai-meetup-sft-v2, con máscara de tokens de prompt, hasta una loss de validación de 2,2643 (perplejidad 9,62). No se documentan fases de RLHF ni DPO.

## Capacidades
- Generación de texto causal en inglés, con variante base para completar texto y variante Instruct con plantilla de chat (`system_message` y `user_message`).
- Seguimiento de instrucciones y respuesta a preguntas en formato conversacional, entrenado en la etapa de SFT.
- Razonamiento físico de sentido común y conocimiento elemental de ciencias: el autor reporta 63,5 en PIQA y 39,5 en ARC-Easy en modo zero-shot.
- Generación de prosa narrativa y educativa, alineada con los corpora de historia y material didáctico empleados en el preentrenamiento.
- Control de la generación mediante `temperature`, `top_k`, `top_p`, `repetition_penalty` y `max_new_tokens`.
- Tokenizador propio SentencePiece BPE de 16.384 tokens incluido en la librería `hybridbrain`.
- No se documentan tool calling, function calling, uso de agentes, multimodalidad, modo de razonamiento con etiquetas think ni soporte de audio.

## Casos de uso
- Generación de texto de dominio acotado en inglés: con una ventana de 1.024 tokens y 74 millones de parámetros, el modelo base sirve para completar párrafos, descripciones y textos educativos breves en aplicaciones donde el coste por consulta y el consumo de memoria deben ser mínimos.
- Asistentes conversacionales ligeros en inglés: la variante Instruct admite `system_message` y conversación de un turno con hasta 512 tokens de contexto, suficiente para atención al cliente de tipo FAQ o soporte de primer nivel con respuestas cortas.
- Experimentación e investigación en arquitecturas lineales: su implementación abierta y su paper permiten reproducir ablaciones sobre atención con ventana deslizante frente a memoria Hebbian de bajo rango con hardware modesto.
- Docencia y formación en machine learning: la librería `hybridbrain`, con las funciones `generate_reply` y `generate_text`, permite ilustrar el ciclo completo de preentrenamiento, cooldown y SFT sin infraestructura de gran escala.
- Punto de partida para ajuste fino en un idioma o dominio concreto: al ser un modelo pequeño de 74,41 M con licencia Apache-2.0 y pesos safetensors en bfloat16 (unos 149 MB), se puede reentrenar en una única GPU de consumo para dominios muy especializados.
- Prototipado de plugins o complementos de autocompletado para entornos de documentación en inglés, aprovechando que el modelo cabe en repositorio de 0,3 GB y puede empaquetarse junto a la aplicación.
- Evaluación de técnicas de memoria asociativa en despliegues con secuencias largas: el coste O(N) y el estado recurrente acotado lo hacen apto para medir el equilibrio entre ventana local y retención de información en comparación con transformers equivalentes.

## Benchmarks y rendimiento
Datos declarados por el autor del modelo en el `model-index` de la model card (métricas marcadas como no verificadas):

| Tarea | Conjunto de datos | Métrica | Valor |
|---|---|---|---|
| Causal Language Modeling (Stage 2 Base) | Clean Educational & Story Held-Out Test Split (16K BPE), split test | Test Cross-Entropy Loss | 2,6284 |
| Causal Language Modeling (Stage 2 Base) | Clean Educational & Story Held-Out Test Split (16K BPE), split test | Test Perplexity | 13,85 |
| Zero-Shot Physical Commonsense Reasoning | PIQA, split validation | Zero-Shot Accuracy | 63,5 |
| Zero-Shot Grade-School Science | ARC-Easy, split test | Zero-Shot Accuracy | 39,5 |
| Instruction Following & Chat (SFT) | Filtered Multi-Source English SFT Validation Split, split validation | SFT Validation Loss | 2,2643 |
| Instruction Following & Chat (SFT) | Filtered Multi-Source English SFT Validation Split, split validation | SFT Validation Perplexity | 9,62 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K ni comparaciones directamente contra otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: con 74,41 M de parámetros en bfloat16 (unos 149 MB de pesos) más el estado recurrente y la caché local, el modelo se ajusta con holgura en cualquier GPU con 1-2 GB de VRAM libres; en cuantización de 8 bits o inferior la huella sería aún menor, aunque el autor no publica formatos de cuantización.
- GPU recomendadas: cualquier GPU reciente, incluidas RTX 4090, RTX 3090, RTX 4060 o GPUs integradas con aceleración; también funciona en CPU, dado el tamaño.
- Cabe en GPU de consumo: sí, en la práctica totalidad de las GPU de consumo actuales y en gran parte del hardware de gama baja.
- Opciones de despliegue: la vía oficial es la librería `hybridbrain` (`pip install hybridbrain`) con `HybridBrainForCausalLM` y `HybridBrainTokenizer`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. El despliegue con estanterías estándar de Hugging Face no está confirmado, al tratarse de una arquitectura personalizada (`custom-architecture`).
- Latencia y throughput estimados: no disponible; el autor no publica mediciones. La complejidad O(N) y la ventana local de 128 tokens implican un coste de atención reducido respecto a un transformer equivalente, pero sin cifras declaradas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| NeuroBrain-70M (HybridBrain-70M) | 74,41 M | 1.024 (preentrenamiento) / 512 (SFT) | Híbrida lineal O(N) con ventana deslizante y memoria Hebbian | Apache-2.0 | Loss 2,6284 y perplejidad 13,85 en test propio; PIQA 63,5; ARC-Easy 39,5 |
| Modelos causales de ~70-125 M tipo GPT-2 o Pythia (referencia de tamaño) | En torno a 70-125 M | No disponible en esta ficha | Transformer causal estándar | No disponible en esta ficha | No disponible en esta ficha |

No se dispone en la información proporcionada de experimentos comparativos con modelos de la misma categoría, por lo que no se puede establecer una comparación cuantitativa directa; la única referencia disponible es la justificación teórica del autor sobre el escalado O(N) frente al O(N²) de los transformers convencionales.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre corpora en inglés (FineWeb-Edu, Cosmopedia-v2, Wikipedia, PG-19 y datasets de instrucciones), es previsible la presencia de los sesgos propios de esas fuentes.
- Riesgo de alucinación: elevado en proporción al tamaño (74,41 M de parámetros) y a las métricas de razonamiento reportadas (ARC-Easy zero-shot de 39,5), que indican un conocimiento factual y científico limitado; no es adecuado para tareas que requieran precisión factual alta sin verificación.
- Limitaciones de contexto e idioma: el idioma es exclusivamente inglés y la ventana efectiva es de 1.024 tokens en la base y 512 en el SFT, lo que restringe la gestión de documentos largos y conversaciones extensas.
- Licencia: Apache-2.0 permite uso comercial y modificación con atribución y conservación del aviso de licencia; el paper asociado se publica bajo CC BY 4.0.
- Caveats para producción: la arquitectura es personalizada y depende de la librería `hybridbrain`, sin soporte documentado en servidores de inferencia habituales, por lo que la integración y el escalado recaen en el equipo que lo despliegue. Las métricas del `model-index` figuran como no verificadas. La model card del Hub corresponde a la variante base, mientras que el identificador `MrNaveen/NeuroBrain-70M` no coincide con los identificadores citados en el README (`MrNaveen/hybridbrain-70M` e `MrNaveen/hybridbrain-Instruct-70M`), lo que conviene comprobar antes de usar los pesos en producción. No se documentan cuantizaciones, mediciones de latencia ni pruebas de seguridad.

## Enlaces
- Hugging Face: https://huggingface.co/MrNaveen/NeuroBrain-70M
- Variante Instruct citada en la model card: https://huggingface.co/MrNaveen/hybridbrain-Instruct-70M
- Variante base citada en la model card: https://huggingface.co/MrNaveen/hybridbrain-70M
- Repositorio GitHub (HybridBrain-LLM): https://github.com/proj24ai-26/HybridBrainLM
- Paper en Zenodo (v1.0.0): https://doi.org/10.5281/zenodo.25792139
- Paquete PyPI: `pip install hybridbrain`
