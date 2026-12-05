# MaagDeveloper/NeoLM-Small-Base

## Resumen

NeoLM-Small-Base es un modelo de lenguaje de tipo decoder-only de 61,3 millones de parámetros entrenado desde cero por el desarrollador independiente MaagDeveloper. Se trata de un modelo base de predicción del siguiente token, no de un asistente conversacional ajustado por instrucciones, orientado exclusivamente al inglés. Forma parte del proyecto de investigación NeoLM, cuyo objetivo declarado es comprender el entrenamiento de modelos de lenguaje a pequeña escala mediante experimentos reproducibles.

Arquitectónicamente es un transformer convencional de 12 capas con dimensión oculta de 512, atención con 8 cabezas de consulta y 2 de clave-valor (GQA), MLP SwiGLU, normalización RMSNorm con QK Norm y codificación posicional RoPE. Emplea un tokenizador ByteLevel BPE propio de 49.152 entradas, entrenado específicamente sobre el corpus de entrenamiento, y una ventana de contexto de 1.024 tokens.

La relevancia de esta ficha es acotada: se trata de un checkpoint de investigación publicado en bfloat16, útil como referencia educativa y para experimentación con arquitecturas pequeñas, pero sin datos de benchmarks estandarizados, sin licencia declarada y con un contexto muy limitado para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (implementación custom `NeoLMForCausalLM`) |
| Parametros totales | 61.356.032 (embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (solo se publica BF16 en safetensors) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors en bfloat16 |

Detalles adicionales de arquitectura: 12 capas, dimensión oculta 512, 8 cabezas de consulta y 2 de clave-valor (GQA), MLP SwiGLU con tamaño intermedio 1.536, RMSNorm con QK Norm, RoPE, vocabulario de 49.152 tokens (ByteLevel BPE custom), EOS con ID 0 y PAD con ID 1, sin token BOS.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estándar implementado con PyTorch y Hugging Face Transformers mediante código propio (`trust_remote_code=True`). Incorpora atención con grouped-query attention (8 cabezas de consulta frente a 2 de clave-valor), SwiGLU en el MLP, RMSNorm con normalización adicional sobre query y key, y RoPE para la codificación posicional. Los embeddings de entrada y salida están atados, lo que explica el recuento de 61,3 millones de parámetros únicos.

El entrenamiento se realizó sobre la configuración `foundation` del dataset NeoCorpus, derivado de un subconjunto filtrado en inglés de Karpathy ClimbMix Shuffle (a su vez basado en NVIDIA Nemotron-ClimbMix). El split de entrenamiento contiene 1.889.952 documentos y 1.147.218.931 tokens contados con el tokenizador de esta release; validación y test quedaron excluidos del preentrenamiento. El tokenizador ByteLevel BPE se entrenó exclusivamente sobre el split de entrenamiento. El checkpoint publicado corresponde a la trayectoria de continuación de 30K pasos adicionales sobre el checkpoint Foundation original (aproximadamente 202K pasos antes de una interrupción del sistema, más 20K y luego 10K adicionales, unos 232K pasos totales). El calendario original de tres épocas no se completó. No se documenta RLHF, DPO ni ajuste por instrucciones: es un modelo puramente de preentrenamiento.

## Capacidades

- Generación de texto en inglés mediante predicción del siguiente token.
- Modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni mantiene formato conversacional.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés; el tokenizador se entrenó sobre un corpus filtrado en inglés.
- Sin modo de razonamiento (thinking), sin visión ni audio.
- Completado de texto y continuación de secuencias con ventana de 1.024 tokens.

## Casos de uso

- Investigación educativa sobre entrenamiento de transformers: el modelo sirve como caso de estudio reproducible de un pipeline completo (tokenizador propio, preentrenamiento desde cero, evaluación por perplejidad), adecuado para quienes quieran replicar el proceso con recursos reducidos.
- Experimentación con tokenizadores personalizados: al incluir un ByteLevel BPE entrenado desde cero sobre 1,89 millones de documentos, permite estudiar el impacto del tokenizador en la perplejidad y en la eficiencia de codificación.
- Pruebas de infraestructura de inferencia: con 61M parámetros y 0,2 GB de repo, es adecuado para validar pipelines de despliegue, exportación y carga con `trust_remote_code` en entornos de desarrollo antes de escalar a modelos mayores.
- Generación de texto de dominio restringido como prueba de concepto: continuación de texto genérico en inglés para demostrar flujos de generación, siempre con expectativas ajustadas a su tamaño y perplejidad (en torno a 25,76 en test).
- Evaluación comparativa de checkpoints: la publicación de métricas de validación y test por checkpoint permite estudiar metodologías de selección de checkpoints y el efecto de continuaciones cortas de entrenamiento.
- Docencia sobre métricas de lenguaje: la perplejidad reportada en validación y test (26,25 y 25,76) sirve como ejemplo práctico de interpretación de métricas y de la diferencia entre loss de validación y de test.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta métricas de perplejidad y pérdida sobre los splits retenidos de Foundation:

| Checkpoint | Loss validación | PPL validación | Loss test | PPL test |
|---|---:|---:|---:|---:|
| Foundation continued 20K | 3,2685 | 26,27 | 3,2498 | 25,78 |
| Foundation continued 30K | 3,2677 | 26,25 | 3,2489 | 25,76 |

La mejora del checkpoint de 30K sobre el de 20K es de aproximadamente 0,0008 en loss de validación, un cambio pequeño que el propio autor describe como no indicativo de un salto cualitativo de capacidades. También se menciona una comparación local de validación rápida de 256 bloques entre versiones de pesos, cuyos resultados no se detallan en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 0,13 GB para los pesos (61,3M parámetros × 2 bytes), más overhead de activaciones y del runtime; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU consumer y también en CPU para inferencia de baja latencia relativa.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía documentada; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y la implementación custom puede requerir adaptaciones para esos motores.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables publicados para este modelo, por lo que la comparación se limita a características estructurales frente a alternativas de tamaño similar ampliamente conocidas. Los datos de los modelos alternativos no forman parte de la información proporcionada y deben verificarse en sus respectivas fichas.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NeoLM-Small-Base | 61,3M | 1.024 | no disponible | Hugging Face, código custom |
| GPT-2 small | 124M | 1.024 | MIT | Hugging Face, transformers estándar |
| Pythia-70M | 70M | 2.048 | Apache 2.0 | Hugging Face, transformers estándar |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Hugging Face, transformers estándar |

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no debe usarse como asistente conversacional ni esperar que siga instrucciones.
- Contexto muy limitado (1.024 tokens), insuficiente para tareas de documento largo o conversaciones multi-turno extensas.
- Solo inglés; el corpus de entrenamiento está filtrado en ese idioma.
- Licencia no declarada: no hay garantía de uso comercial y conviene contactar con el autor antes de cualquier despliegue productivo.
- Riesgo elevado de alucinación y de texto incoherente dado su tamaño (61M parámetros) y su perplejidad en test (25,76).
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; debe auditarse antes de usarlo en entornos sensibles.
- Sin token BOS y con EOS en ID 0: puede requerir ajustes en pipelines que asuman convenciones estándar.
- El calendario de entrenamiento original no se completó y el checkpoint es resultado de continuaciones parciales; el autor advierte de que la mejora medida es pequeña.
- No se han publicado evaluaciones de sesgo ni de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MaagDeveloper/NeoLM-Small-Base
- Repositorio GitHub del proyecto: https://github.com/maagdeveloper/NeoLM
- Dataset de entrenamiento: https://huggingface.co/datasets/MaagDeveloper/NeoCorpus
- Dataset base ClimbMix Shuffle: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Dataset NVIDIA Nemotron-ClimbMix: https://huggingface.co/datasets/nvidia/Nemotron-ClimbMix
