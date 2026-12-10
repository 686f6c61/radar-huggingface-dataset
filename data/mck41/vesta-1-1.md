# McK41/vesta-1.1

## Resumen

vesta-1.1 es un modelo de lenguaje conversacional de tipo tiny-LM desarrollado por McK41 (McKai Neumann / Neumann AI) y entrenado desde inicialización aleatoria por un único desarrollador aficionado en una sola GPU RTX 3060. Con 151,2 millones de parámetros, se posiciona en la categoría de modelos compactos orientados a experimentación y despliegue en hardware de consumo, no a producción seria.

La arquitectura es un transformer decoder-only de 14 capas con dimensión de modelo 896, 14 cabezas de atención, activación SwiGLU, embeddings rotatorios (RoPE) y embeddings atados (tied embeddings). El contexto es de 512 tokens y el vocabulario propio de 16.384 tokens mediante BPE a nivel de byte. El modelo base (vesta-1.1-base) se preentrenó con aproximadamente 4.100 millones de tokens durante 130.000 pasos, y la versión final se afinó para chat en 190 pasos sobre un conjunto de conversaciones verificadas manualmente.

El propio autor lo describe explícitamente como un "juguete": comete errores frecuentes y falla en hechos simples y aritmética. Su relevancia es principalmente educativa y de investigación: demuestra el ciclo completo de entrenamiento desde cero (tokenizador propio, preentrenamiento, ajuste conversacional y evaluación con scorer propio) en hardware asequible, con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (14 capas, d_model 896, 14 cabezas, SwiGLU, RoPE, tied embeddings) |
| Parámetros totales | 151.184.768 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | no disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

vesta-1.1 es un transformer decoder-only convencional implementado en PyTorch puro, sin kernels personalizados: 14 capas, dimensión de modelo 896, 14 cabezas de atención, activación SwiGLU, RoPE para codificación posicional y embeddings atados entre entrada y salida. El tokenizador es un BPE a nivel de byte propio con vocabulario de 16.384 tokens. La definición completa del modelo está en `model.py` dentro del repositorio.

El preentrenamiento del modelo base consumió aproximadamente 4.100 millones de tokens en 130.000 pasos sobre una RTX 3060. El ajuste conversacional se realizó durante 190 pasos (mejor checkpoint de una ejecución de 240 pasos, learning rate 1e-4, pérdida calculada solo sobre tokens del asistente) sobre conversaciones escritas a mano y verificadas, ejercicios aritméticos generados por código, conversaciones generadas filtradas y diálogos cotidianos. Las conversaciones de validación nunca aparecen en el entrenamiento; la mejor pérdida de validación de chat fue 1,508. El formato de prompt es `User: ...\nAssistant: ...` y las respuestas se cortan en la primera línea en blanco.

## Capacidades

- Generación de texto conversacional en inglés con formato de diálogo `User:` / `Assistant:`.
- Conversación casual multi-turno dentro de la ventana de 512 tokens.
- Aritmética muy básica, limitada a los ejercicios vistos durante el ajuste (falla en operaciones fuera de ese patrón).
- Generación de código muy limitada, derivada de los datos de ajuste; no fiable para tareas reales.
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento, agentes ni planificación multi-paso.
- Capacidades multilingües: únicamente inglés.
- No dispone de visión ni audio.

## Casos de uso

- Experimentación educativa: reproducir el ciclo completo de entrenamiento desde cero (tokenizador, preentrenamiento, SFT y evaluación) en una sola GPU de consumo, usando el repositorio como referencia didáctica.
- Pruebas de infraestructura de inferencia: validar pipelines de despliegue (carga de safetensors, tokenización BPE propia, generación con penalización de repetición) antes de escalar a modelos mayores.
- Investigación sobre modelos pequeños: estudiar el comportamiento de un LM de 151M parámetros en tareas zero-shot con contexto de 512 tokens y comparar curvas de pérdida frente a configuraciones alternativas.
- Generación de texto de relleno en demos y prototipos de interfaz: producir respuestas conversacionales plausibles en inglés cuando la exactitud factual no es un requisito, siempre con revisión humana.
- Ajuste fino posterior (fine-tuning): partir de los pesos base o de chat con licencia Apache 2.0 para tareas de dominio muy acotado donde 512 tokens de contexto sean suficientes, como clasificación de intenciones o respuestas plantilla.
- Benchmarking de hardware: medir latencia y throughput de un transformer de 151M parámetros en GPUs de consumo (RTX 3060 y superiores) como línea base para comparaciones.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el modelo base, zero-shot y con scorer propio:

| Tarea | Puntuación | Azar |
|---|---|---|
| HellaSwag (acc_norm) | 32,6% | 25% |
| ARC-Easy (acc) | 52,1% | 25% |
| PIQA (acc) | 63,7% | 50% |

No se han publicado resultados de benchmarks del modelo ajustado para chat (MMLU, HumanEval, GSM8K) en la información disponible. La mejor pérdida de validación de chat reportada es 1,508.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan aproximadamente 0,6 GB; en fp16 unos 0,3 GB. Cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: RTX 3060 (hardware de entrenamiento original), cualquier GPU consumer moderna (RTX 2060 en adelante) e incluso CPU para inferencia puntual.
- Cabe en GPU de consumo: sí, en todas las GPU consumer actuales y en muchas integradas.
- Opciones de despliegue: PyTorch nativo con `torch`, `tokenizers` y `safetensors` (flujo documentado por el autor mediante `chat.py`). No se han publicado pesos GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vesta-1.1 | 151,2M | 512 | Apache 2.0 | Hugging Face (safetensors, PyTorch) |
| GPT-2 small | 124M | 1.024 | MIT | Hugging Face, amplio ecosistema |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Hugging Face, GGUF, llama.cpp, transformers |
| Pythia-160M | 160M | 2.048 | Apache 2.0 | Hugging Face, transformers |

La comparativa se limita a parámetros, contexto y licencia: no se dispone de resultados de benchmarks de vesta-1.1 frente a estos modelos bajo un mismo scorer, por lo que no es posible establecer una comparación de rendimiento rigurosa. En términos de ecosistema, vesta-1.1 carece de cuantizaciones GGUF y de integración con frameworks de inferencia estándar, a diferencia de las alternativas.

## Limitaciones y advertencias

- El autor advierte explícitamente de que es un "juguete": comete errores frecuentes y falla en hechos simples y aritmética; no debe usarse para nada crítico.
- Riesgo elevado de alucinación y de bucles de repetición; en el sitio web del autor se aplica una penalización de repetición de 1,15 para mitigarlos.
- Ventana de contexto muy corta (512 tokens), insuficiente para documentos largos o conversaciones extensas.
- Solo inglés; sin soporte multilingüe.
- Sin tool calling, agentes ni modo de razonamiento.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ) ni integración con vLLM, llama.cpp u Ollama, lo que limita el despliegue en producción.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones técnicas hacen desaconsejable cualquier uso en producción sin supervisión.
- Modelo con cero descargas y cero likes en el momento de la ficha; sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/McK41/vesta-1.1
- Modelo base: https://huggingface.co/McK41/vesta-1.1-base (referenciado en la model card; no verificado)
- Repositorio con definición del modelo y script de chat: incluido en el repositorio de Hugging Face (`model.py`, `chat.py`, `NOTICE`, `LICENSE`)
- No se han encontrado papers, blogs, repositorios externos ni demos en la información disponible.
