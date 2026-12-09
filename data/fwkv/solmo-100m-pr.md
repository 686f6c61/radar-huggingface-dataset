# FWKV/SoLMo-100M-PR

## Resumen

SoLMo-100M es un modelo de lenguaje base bilingüe (inglés y rumano) de aproximadamente 100 millones de parámetros, desarrollado por el proyecto FWKV y su autor principal FlameF0X. Su principal particularidad es que no es un transformer: carece por completo de self-attention, de cabezas de atención y de embeddings posicionales. En su lugar, cada bloque combina un SSM recurrente diagonal causal con una red feed-forward SwiGLU, lo que lo convierte en un banco de pruebas para investigar arquitecturas alternativas a la atención.

El modelo está pensado como base para investigación en modelos de lenguaje sin atención, para experimentación con texto bilingüe inglés-rumano y como punto de partida para fine-tuning. No es un modelo instructivo ni de chat: no ha recibido RLHF, DPO ni ninguna fase de alineamiento, por lo que solo es adecuado para continuación y compleción de texto.

La versión publicada es una pre-release con entrenamiento incompleto: según la model card, se han procesado unos 834 millones de tokens de un presupuesto objetivo de 5.000 millones. El autor advierte que el modelo está infraentrenado y que se publicarán pesos definitivos al terminar el entrenamiento. Con 1.024 tokens de contexto y licencia Apache-2.0, es relevante ahora como referencia temprana de una arquitectura SSM pura de pequeño tamaño, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSM recurrente diagonal causal + feed-forward SwiGLU, sin self-attention ni embeddings posicionales; 29 capas, anchura 512, FFN 1.536, embeddings de entrada y salida atados |
| Parametros totales | 99.617.792 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones publicadas; los pesos se distribuyen en safetensors) |
| Idiomas soportados | Inglés, rumano y código |
| Licencia | Apache-2.0 (pesos); los términos de los datos upstream aplican igualmente |
| Formato de pesos | safetensors (también menciona model.pt como alternativa de exportación) |

## Arquitectura y entrenamiento

SoLMo no es un transformer. Cada uno de sus 29 bloques contiene un SSM recurrente diagonal causal en el que cada canal mantiene un estado actualizado como `s[t] = a·s[t-1] + (1-a)·SiLU(u[t])`, con una escala temporal aprendida por canal. Durante el entrenamiento se usa una formulación exacta de la recurrencia mediante convolución FFT; en generación se emplea un recorrido recurrente paso a paso con memoria constante por token. Cada bloque se completa con una red feed-forward SwiGLU, normalización previa RMSNorm y conexiones residuales. La anchura del modelo es 512 y la del feed-forward 1.536, con embeddings de entrada y salida atados. Al ser recurrente, el modelo no tiene KV cache y su memoria de inferencia no crece con la longitud de contexto como en los modelos de atención.

El entrenamiento es de predicción del siguiente token con longitud de secuencia 1.024, optimizador AdamW (β = 0,9 y 0,95), weight decay 0,10, learning rate pico de 3e-4 con warmup lineal sobre 50 millones de tokens y decaimiento coseno hasta el 10 % del pico, precisión mixta FP16 con gradient scaler y FFT en FP32, y gradient clipping MAI-2. El lote efectivo es de 1 secuencia con 16 pasos de acumulación de gradiente, unos 16.000 tokens por paso de optimizador, sobre una única NVIDIA T4 como hardware objetivo. Los datos provienen directamente de Hugging Face Datasets, equilibrados por cuota de tokens: FineWeb sample-10BT (1,30B tokens de inglés general), FineWeb-Edu sample-10BT (0,55B de inglés educativo), FineMath finemath-4plus (0,40B de matemáticas), FineWeb-2 ron_Latn (2,25B de rumano) y Stack v2 edu filtrado (0,50B de código). El filtrado incluye heurísticas de longitud y calidad a nivel de carácter, gestión de HTML y correo electrónico, umbral de puntuación educativa de al menos 3 en FineWeb-Edu y licencias permisivas en los registros de código, además de deduplicación exacta sobre una ventana acotada en memoria.

## Capacidades

- Generación y continuación de texto en inglés y rumano, con soporte adicional de código.
- Modelo base sin instrucciones: no responde a preguntas directas ni mantiene conversaciones sin fine-tuning previo.
- Capacidad limitada de modelado de código por el 10 % de tokens de Stack v2 edu filtrado.
- Razonamiento matemático incipiente por los 0,40B tokens de FineMath, no validado con benchmarks en la información disponible.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin modo thinking, visión ni audio.
- Inferencia con memoria constante por token gracias a la recurrencia, sin KV cache.

## Casos de uso

- Investigación en arquitecturas sin atención: el modelo sirve para estudiar el comportamiento de un SSM recurrente diagonal puro a escala de 100M parámetros, comparando su dinámica de entrenamiento y sus curvas de pérdida con transformers de tamaño equivalente.
- Continuación de texto en inglés: adecuado para experimentos de generación libre con temperatura y repetition penalty, como el ejemplo de la model card, sin esperar coherencia factual.
- Experimentación con texto en rumano: es uno de los pocos modelos base abiertos de ~100M con 2,25B tokens específicos de rumano, útil para estudiar tokenización y calidad en un idioma de recursos medios.
- Fine-tuning supervisado para tareas concretas: al ser un modelo base Apache-2.0, puede servir de inicialización para clasificación, etiquetado o generación acotada tras un ajuste con datos propios.
- Pruebas de eficiencia de inferencia: su memoria constante por token y la ausencia de KV cache lo hacen útil para medir latencia y consumo en dispositivos con poca VRAM, como una T4.
- Docencia y prototipado: permite ilustrar el funcionamiento de un SSM recurrente con un modelo pequeño, cargable con `trust_remote_code` y sin infraestructura pesada.
- Generación de código a pequeña escala: como complemento del 10 % de tokens de código, puede usarse para autocompletado experimental, siempre con validación humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una imagen de evaluación correspondiente a los 833.945.600 de 5.000 millones de tokens procesados (50.900 de 305.175 pasos), pero no se proporcionan cifras numéricas de MMLU, HumanEval, GSM8K ni de otras pruebas en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, los ~100M de parámetros ocupan aproximadamente 0,2 GB de pesos; con overhead de activaciones y tokenizador, el modelo cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: el entrenamiento se diseñó para una única NVIDIA T4; para inferencia basta cualquier GPU con soporte Volta o superior, e incluso CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 1-2 GB de VRAM libre (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: `transformers` 4.49.0 con `trust_remote_code=True` y el pipeline de text-generation; al ser una arquitectura personalizada, no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles; la generación usa un recorrido recurrente paso a paso con memoria constante por token, lo que puede limitar el throughput frente a implementaciones de atención optimizadas, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Estado |
|---|---|---|---|---|---|
| SoLMo-100M-PR | ~100M | 1.024 | SSM recurrente diagonal + SwiGLU | Apache-2.0 | Pre-release, infraentrenado |
| Mamba-130M | ~130M | 2.048 (típico) | SSM selectivo | Apache-2.0 | Publicado y entrenado |
| GPT-2 small | 124M | 1.024 | Transformer decoder-only | MIT | Publicado y entrenado |
| RWKV-4 169M | ~169M | 1.024 | RNN lineal tipo atención | Apache-2.0 | Publicado y entrenado |

La comparación se limita a datos públicos generales de cada familia; no se dispone de resultados de benchmarks de SoLMo para contrastar rendimiento. Frente a Mamba-130M, GPT-2 small y RWKV-4 169M, SoLMo destaca por su naturaleza puramente recurrente sin atención y por su enfoque bilingüe inglés-rumano, pero parte en desventaja por estar infraentrenado (menos de 1B de los 5B tokens previstos) y por carecer de ecosistema de despliegue (no hay GGUF ni soporte en vLLM o llama.cpp documentado).

## Limitaciones y advertencias

- Modelo infraentrenado: solo se han procesado unos 834M de los 5.000M tokens objetivo, por lo que la calidad es notablemente inferior a la de un modelo terminado.
- Sin alineamiento: no ha recibido RLHF, DPO ni filtros de seguridad, y puede generar texto dañino, sesgado u ofensivo.
- Riesgo alto de alucinación: es un modelo base de 100M parámetros; no debe usarse para responder preguntas factuales sin verificación.
- Contexto muy corto: 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Idiomas limitados: solo inglés, rumano y código; no hay soporte fiable de castellano.
- Licencia Apache-2.0 en los pesos, pero los términos de Common Crawl y de los registros upstream de código siguen aplicando; la metadata de licencia de los registros de código puede ser inexacta, por lo que conviene revisarla antes de redistribuir o usar comercialmente.
- Arquitectura personalizada: requiere `trust_remote_code=True` y la versión 4.49.0 de transformers; no hay soporte documentado en motores de inferencia estándar, lo que complica el despliegue en producción.
- Sin garantías de estabilidad: el autor indica que el repositorio puede recibir pesos actualizados en el futuro, lo que afecta a la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FWKV/SoLMo-100M-PR
- Organización FWKV: https://huggingface.co/FWKV
- Perfil del autor FlameF0X: https://huggingface.co/FlameF0X
- Tokenizador base: https://huggingface.co/IvmeLabs/Ivme-Conversate-v3.1-Base
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Stack v2 edu filtrado: https://huggingface.co/datasets/common-pile/stackv2_edu_filtered
- Paper de referencia sobre SSM (arXiv:2111.00396): https://arxiv.org/abs/2111.00396
- Paper de referencia sobre arquitecturas eficientes (arXiv:2203.14343): https://arxiv.org/abs/2203.14343
