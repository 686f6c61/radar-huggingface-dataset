# moamen100/Llama-3.2-3B-Talk-Like-Elon-GGUF

## Resumen

Llama-3.2-3B-Talk-Like-Elon-GGUF es un ajuste fino (QLoRA) del modelo base unsloth/Llama-3.2-3B-Instruct, desarrollado por el usuario moamen100 como parte de un proyecto universitario llamado "Talk Like Elon". El objetivo es generar respuestas conversacionales que imiten el estilo discursivo de Elon Musk, sin que ello implique afiliación o respaldo real de la persona. El modelo se distribuye exclusivamente en formato GGUF cuantizado a Q4_K_M, pensado para inferencia en CPU mediante llama.cpp.

El proyecto es deliberadamente pequeño y educativo: el conjunto de datos de ajuste fino consta de solo 371 pares pregunta-respuesta extraídos de entrevistas públicas, divididos en 297 de entrenamiento y 74 de evaluación. La relevancia actual es limitada y de carácter demostrativo: sirve como ejemplo reproducible de un pipeline completo de QLoRA con Unsloth, conversión a GGUF, cuantización y despliegue en una API FastAPI sobre CPU.

No es un modelo de propósito general ni compite con los Llama 3.2 oficiales en capacidades; sus métricas de calidad (ROUGE-L en torno a 0,12 y BERTScore F1 en torno a 0,83) y sus puntuaciones cualitativas (2,5 sobre 5 en similitud de estilo) reflejan un ajuste fino muy ligero sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3 mil millones (según model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso fija n_ctx=2048) |
| Tipos de cuantizacion | Q4_K_M (única versión publicada en el repo) |
| Idiomas soportados | Inglés (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Llama-3.2-3B-Instruct, un transformer decoder-only de la familia Llama 3.2. El ajuste fino se realizó con QLoRA usando el framework Unsloth sobre una NVIDIA Tesla T4, con rango LoRA 16, alpha 16, tasa de aprendizaje 2e-4, 3 épocas y 114 pasos de entrenamiento. La pérdida final de entrenamiento fue de 2,3572 y el tiempo total de entrenamiento de 236,9 segundos.

El conjunto de datos se construyó a partir de entrevistas públicas de Elon Musk procesadas en pares pregunta-respuesta (371 muestras en total, 297 de entrenamiento y 74 de evaluación), con partición por entrevista para reducir fuga de datos. Posteriormente se convirtió a GGUF y se cuantizó a Q4_K_M, reduciendo el tamaño de 5,99 GiB (F16) a 1,88 GiB. No se menciona el uso de RLHF ni DPO; el ajuste es exclusivamente supervisado (SFT vía LoRA).

## Capacidades

- Generación de texto conversacional en inglés con un estilo inspirado en Elon Musk.
- Diálogo multi-turno básico mediante formato de chat Llama 3 (chat_format="llama-3" en llama.cpp).
- Razonamiento general heredado del modelo base Llama 3.2 3B Instruct (limitado por el tamaño y por el ajuste fino ligero).
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte de agentes ni razonamiento multi-paso específico.
- Capacidad multilingüe: solo inglés declarado.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Demostración educativa de fine-tuning eficiente: el modelo sirve como ejemplo reproducible de un pipeline completo (QLoRA con Unsloth, conversión GGUF, cuantización Q4_K_M y despliegue en FastAPI) para cursos y talleres de LLM.
- Simulación de estilo conversacional en prototipos: útil para experimentar con imitación de estilo discursivo en chatbots de demostración, siempre con la advertencia de que no representa opiniones reales.
- Inferencia en CPU de bajo coste: con 1,88 GiB en Q4_K_M y llama.cpp, puede ejecutarse en máquinas sin GPU, lo que lo hace apto para entornos de desarrollo con recursos limitados.
- Despliegue de API ligera: la model card documenta una aplicación FastAPI con endpoints GET /health y POST /chat, validación con Pydantic, control de temperatura y máximo de tokens, y despliegue en GitHub Codespaces.
- Investigación en cuantización: el repositorio publica comparativas F16 frente a Q4_K_M en tamaño, latencia y métricas automáticas, útiles para estudiar el efecto de la cuantización en modelos pequeños.
- Evaluación de métricas automáticas (ROUGE-L, BERTScore) en ajustes finos pequeños, como referencia metodológica para proyectos académicos.

## Benchmarks y rendimiento

Evaluación automática sobre 74 preguntas reservadas (los resultados de base/ajuste y GGUF se obtuvieron en entornos de inferencia distintos, según advierte la model card):

| Modelo | ROUGE-L | BERTScore F1 |
|---|---:|---:|
| Modelo base | 0,11996 | 0,82430 |
| Modelo ajustado | 0,12269 | 0,83274 |
| GGUF F16 | 0,12271 | 0,83238 |
| GGUF Q4_K_M | 0,12621 | 0,83642 |

Comparativa de cuantización en el mismo entorno CPU:

| Métrica | F16 | Q4_K_M |
|---|---:|---:|
| Tamaño del modelo | 5,99 GiB | 1,88 GiB |
| Latencia media | 120,01 s | 45,69 s |
| Tokens efectivos por segundo | 1,16 | 2,58 |
| ROUGE-L | 0,12271 | 0,12621 |
| BERTScore F1 | 0,83238 | 0,83642 |

Evaluación cualitativa con juez automático (escala 1-5, sin validación humana independiente):

| Métrica | F16 | Q4_K_M |
|---|---:|---:|
| Similitud de estilo | 2,324 | 2,514 |
| Relevancia | 2,703 | 2,838 |
| Anclaje factual (grounding) | 2,122 | 2,230 |
| Global | 2,383 | 2,527 |

La cuantización Q4_K_M logró una reducción del 68,61 % en tamaño, del 61,93 % en latencia media y un aumento de aproximadamente 2,21x en throughput, sin diferencias estadísticamente significativas en ROUGE-L ni BERTScore frente a F16, aunque la model card aclara que esto no establece equivalencia exacta de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo previsto (CPU); en GPU, el archivo Q4_K_M ocupa 1,88 GiB, por lo que cabría en cualquier GPU con 3-4 GB de VRAM libre.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una NVIDIA Tesla T4.
- Compatibilidad con GPU de consumo: sí, el tamaño de 1,88 GiB permite ejecutarlo en GPU de consumo modestas (por ejemplo, GTX 1650, RTX 3050 o superiores) si se compila llama.cpp con soporte CUDA.
- Opciones de despliegue: llama.cpp (llama-cpp-python) y la aplicación FastAPI documentada por el autor; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: en el entorno CPU del autor, 45,69 s de latencia media y 2,58 tokens efectivos por segundo con Q4_K_M (frente a 120,01 s y 1,16 tokens/s en F16). El rendimiento varía según el hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-3.2-3B-Talk-Like-Elon-GGUF | 3B | No disponible (ejemplo con n_ctx=2048) | GGUF Q4_K_M | Llama 3.2 Community License | Ajuste fino de estilo con 371 muestras; calidad cualitativa ~2,5/5 |
| unsloth/Llama-3.2-3B-Instruct (base) | 3B | No disponible en la información proporcionada | Safetensors / GGUF (según repositorio) | Llama 3.2 Community License | Modelo base oficial de Meta; capacidades generales superiores al ajuste |
| Llama 3.2 3B Instruct (Meta) | 3B | 128K tokens (según documentación oficial de Meta) | Safetensors, GGUF | Llama 3.2 Community License | Referencia de la familia; no especializado en estilo conversacional |

No se dispone de comparativas publicadas con otros modelos ajustados de estilo en la información proporcionada.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy pequeño (371 muestras), lo que favorece el sobreajuste y respuestas repetitivas.
- Riesgo elevado de alucinaciones y afirmaciones sin respaldo factual; el anclaje factual puntuado por el juez automático es de 2,122 (F16) y 2,230 (Q4_K_M) sobre 5.
- Solo inglés; no hay soporte multilingüe declarado.
- Las puntuaciones de estilo y calidad fueron asignadas por un juez automático y no han sido validadas por revisores humanos independientes.
- El modelo simula un estilo y no representa a Elon Musk ni sus opiniones reales; no debe usarse para suplantación, fraude, desinformación ni citas atribuidas.
- Restricciones de licencia: sujeto a la Llama 3.2 Community License y su Acceptable Use Policy; el uso comercial está condicionado por dicha licencia.
- El modelo F16 restaurado no se verificó como bit-idéntico al export original.
- El rendimiento en CPU depende fuertemente del hardware y de los hilos configurados.
- No se documenta soporte de tool calling, agentes ni contexto largo verificado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moamen100/Llama-3.2-3B-Talk-Like-Elon-GGUF
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/Moamenwael1/Talk-Like-Elon
- Licencia oficial Llama 3.2: https://dev.meta.ai/llama/llama3_2/license
