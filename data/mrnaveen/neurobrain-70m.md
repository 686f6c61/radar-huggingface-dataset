# MrNaveen/NeuroBrain-70M

## Resumen

HybridBrain-70M es un modelo de lenguaje causal de 74,8 millones de parámetros (74,41M según la model card) desarrollado por MrNaveen y diseñado, entrenado y empaquetado desde cero en PyTorch. Su principal singularidad es una arquitectura híbrida custom (`HybridBrain-V2`) que combina atención local con ventana deslizante de 128 tokens (con RoPE) y una memoria asociativa de largo alcance basada en fast weights hebbianos de bajo rango, con el objetivo de escalar de forma lineal O(N) en lugar de la O(N²) del transformer estándar y mantener una caché KV de memoria constante.

El modelo resuelve el problema del coste cuadrático y del crecimiento de la caché KV en secuencias largas, polarizando el trabajo en dos componentes: un mezclador local para la sintaxis de corto alcance y una memoria hebbiana para el recuerdo asociativo de largo alcance. Se distribuye con tokenizador SentencePiece BPE propio de 16.384 tokens, y está publicado en dos variantes: base (`hybridbrain-Base-70M`) e instruct (`hybridbrain-Instruct-70M`), junto con el paquete Python `hybridbrain-llm`.

Su relevancia para desarrolladores e investigadores radica en que es un experimento reproducible de arquitectura híbrida lineal, licenciado como Apache-2.0, entrenado sobre corpus educativos y narrativos en inglés y con una ventana de contexto de 1024 tokens (pretraining) / 512 tokens (SFT), útil como banco de pruebas de memorias asociativas y atención lineal a escala pequeña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HybridBrain-V2, híbrida lineal O(N): atención causal con ventana deslizante local (128 tokens, RoPE, 10 cabezas, head_dim 64) + memoria hebbiana de bajo rango chunked (rank=192, decay=0,98, alpha=0,1, chunk_size=128) con gating sigmoide aprendido; FFN SwiGLU (mlp_ratio=2,8, hidden_dim=1792) + RMSNorm; 12 bloques híbridos; hidden_dim 640 |
| Parametros totales | 74.849.420 (74,8M en metadatos del Hub; 74,41M en la model card) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | 1024 tokens (pretraining) / 512 tokens (SFT) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16, ~149 MB); el repo ocupa 0,3 GB |
| Vocabulario | 16.384 (SentencePiece BPE propio) |
| Libreria | hybridbrain-llm (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido con dos mecanismos de mezcla por bloque: atención causal con ventana deslizante de 128 tokens con RoPE para dependencias sintácticas locales, y una memoria asociativa hebbiana de fast weights de bajo rango (rank 192) aplicada por chunks de 128 tokens con decaimiento 0,98 y gating sigmoide aprendido, que actúa como almacén asociativo de largo alcance. Los bloques usan SwiGLU con ratio de MLP 2,8 (hidden_dim 1792), RMSNorm y un factor de reescalado residual de 1/sqrt(2·num_layers). Los embeddings de entrada y salida están atados y el vocabulario es de 16.384 tokens con tokenizador propio.

El entrenamiento parte de inicialización aleatoria (loss inicial ~9,86) en tres fases: Stage 1, pretraining fundacional con 1.000 millones de tokens sobre una mezcla de FineWeb-Edu, SimpleStories, Wikipedia y PG-19, que lleva la loss de validación a 3,0167 (test 3,0966); Stage 2, cooldown de gramática y coherencia con 300 millones de tokens (50% Cosmopedia-v2, 30% FineWeb-Edu, 20% SimpleStories), que reduce la loss de test a 2,6284 (perplejidad 13,85); y Stage 3, SFT supervisado con 67.631 pares de instrucciones en inglés libres de `<unk>` (Alpaca-cleaned, Dolly-15k, No Robots y queensland-ai-meetup-sft-v2) con masking de tokens de prompt, llegando a una loss de validación SFT de 2,2643 (perplejidad 9,62). No se especifican datasheets de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto causal en inglés a partir de prompts (variante base).
- Instrucciones y conversación de turno único con rol de sistema definido por el usuario (variante instruct).
- Recuerdo asociativo de largo alcance mediante memoria hebbiana de bajo rango, con coste de decodificación lineal y caché KV constante.
- Generación con parámetros de muestreo configurables: temperature, top_k, top_p y repetition_penalty.
- Procesado de secuencias de hasta 1024 tokens en pretraining (512 en SFT) con complejidad O(N).
- Interfaz de programa sencilla en Python mediante `HybridBrainForCausalLM` y `HybridBrainTokenizer`.
- Capacidades multilingües: solo inglés.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Visión, audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Completado de texto narrativo y educativo en inglés: con la variante base, completar cuentos o explicaciones sencillas (por ejemplo, continuar prompts de historias a partir de 100 tokens generados), apropiado por su entrenamiento sobre SimpleStories y FineWeb-Edu.
- Asistente instructivo ligero en inglés: con la variante Instruct, responder preguntas de conocimiento general y resumir textos cortos mediante `generate_reply`, usando el rol de sistema para acotar la respuesta y un presupuesto de 150 tokens.
- Investigación sobre arquitecturas lineales y memorias asociativas: servir como baseline ejecutable en PyTorch para comparar atención de ventana deslizante y fast weights hebbianos frente a transformers de tamaño comparable en tareas de modelado causal.
- Experimentos de bajo coste en CPU y GPUs de consumo: con ~149 MB en bfloat16, puede ejecutarse en entornos con poca VRAM, ideal para pruebas de nuevas funciones de atención y decodificación.
- Generación de QA sintético y filtrado de corpus: producir pares de pregunta-respuesta en inglés para datálogos o datasets de SFT de baja calidad que luego se filtran por un modelo mayor.
- Prototipado de chatbots embebidos: despliegues en porteras o aplicaciones locales que solo requieren respuestas cortas en inglés y no tienen GPU dedicada.
- Banchmarking de escalado O(N): medir latencia y coste de memoria con secuencias crecientes hasta 1024 tokens para validar empíricamente las afirmaciones de caché KV constante.
- Estrategia educativa de recuperación: usar la variante base para autocompletado contrato en aplicaciones de escritorio con clientes sin conectividad.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Causal Language Modeling (Stage 2 Base) | MrNaveen/HybridBrain, split test (16K BPE) | Test Cross-Entropy Loss | 2,6284 |
| Causal Language Modeling (Stage 2 Base) | MrNaveen/HybridBrain, split test (16K BPE) | Test Perplexity | 13,85 |
| Zero-Shot Physical Commonsense Reasoning | PIQA, validation | Zero-Shot Accuracy | 63,5 |
| Zero-Shot Grade-School Science | ARC-Easy, test | Zero-Shot Accuracy | 39,5 |
| Instruction Following & Chat (SFT) | MrNaveen/HybridBrain, split validation (SFT multi-source) | SFT Validation Loss | 2,2643 |
| Instruction Following & Chat (SFT) | MrNaveen/HybridBrain, split validation (SFT multi-source) | SFT Validation Perplexity | 9,62 |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible. Los datos anteriores son declarados por el autor y no cuentan con verificación independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: ~149 MB en bfloat16 para los pesos; con una secuencia de 1024 tokens y estado de fast weights el uso total se mantiene en un rango de cientos de MB gracias a la caché KV O(1). No se dispone de medida experimental publicada de pico de VRAM.
- GPU recomendadas: al ser un modelo de 70M, cualquier GPU moderna lo ejecuta con holgura; modelos de referencia razonables serían una RTX 3060 de 6 GB o superior, y en servidor una T4, L4 o A100, aunque la VRAM necesaria es muy inferior a la de todas ellas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer con al menos 1 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, etc.), y también en CPU.
- Opciones de despliegue: el paquete oficial `hybridbrain-llm` (`pip install hybridbrain-llm` o `pip install hybridbrain`) en PyTorch; no consta soporte en vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles; la arquitectura declara complejidad O(N) y caché KV constante, pero no se han publicado medidas de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada; la comparativa se limita a características estructurales anunciadas.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HybridBrain-70M | 74,8M | 1024 (base) / 512 (SFT) | PPL 13,85 (test base); PIQA 63,5; ARC-Easy 39,5 (declarados por el autor) | Apache-2.0 | Hugging Face + PyPI |
| GPT-2 124M (referencia de misma escala) | 124M | 1024 | no disponible en la informacion proporcionada | MIT (según repositorio) | Hugging Face |
| TinyLlama 1.1B | 1,1B | 2048 | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |
| SmolLM-135M | 135M | 2048 | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe declarado, por lo que no es adecuado para castellano u otros idiomas.
- Ventana de contexto corta: 1024 tokens en pretraining y 512 en SFT, muy por debajo de los modelos actuales de su escala.
- Tamaño pequeño (74,8M): esperar razonamiento limitado, errores factuales frecuentes y alucinaciones en tareas de conocimiento abierto; el ARC-Easy de 39,5 sugiere un conocimiento científico escolar muy limitado.
- Benchmarks no verificados: los resultados del model-index están marcados con `verified: false`, y las métricas de perplejidad se calculan sobre un split propio (MrNaveen/HybridBrain), no directamente comparable con perplejidades de otros modelos.
- Arquitectura y librería no estándar: requiere el paquete `hybridbrain-llm`; no hay soporte confirmado en vLLM, llama.cpp, Ollama ni TGI, lo que limita su integración en infraestructura de serving habitual.
- Sin datos de cuantización publicados: no se especifican versiones GGUF, GPTQ o AWQ, por lo que el despliegue cuantizado no está documentado.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de la licencia (incluir aviso de copyright y licencia); no hay restricciones adicionales conocidas, pero las cláusulas de patents y atribución deben respetarse.
- Entrenamiento corto: 1,3B tokens totales de pretraining más 67.631 pares de SFT; la cobertura temática y la robustez serán inferiores a las de modelos entrenados con corpus mucho mayores.
- Reproducibilidad: el autor no documenta hiperparámetros completos de entrenamiento ni semillas en la información disponible, y el dataset propio MrNaveen/HybridBrain no tiene descripción detallada.
- Fecha de creación reciente (diciembre de 2026) y bajas descargas (276): ecosistema y soporte comunitario incipientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrNaveen/NeuroBrain-70M
- Modelo Instruct: https://huggingface.co/MrNaveen/hybridbrain-Instruct-70M
- Modelo Base: https://huggingface.co/MrNaveen/hybridbrain-Base-70M
- Dataset propio: https://huggingface.co/datasets/MrNaveen/HybridBrain
- Paquete PyPI: https://pypi.org/project/hybridbrain-llm/
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- SimpleStories: https://huggingface.co/datasets/SimpleStories/SimpleStories
- Cosmopedia-v2: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia-v2
- Alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- No Robots: https://huggingface.co/datasets/HuggingFaceH4/no_robots
- Queensland AI Meetup SFT v2: https://huggingface.co/datasets/mrdbourke/queensland-ai-meetup-sft-v2
- Paper: no disponible en la información proporcionada
- Blog o demo: no disponible en la información proporcionada
