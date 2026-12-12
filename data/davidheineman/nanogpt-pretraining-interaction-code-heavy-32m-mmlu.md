# davidheineman/nanogpt-pretraining-interaction-code-heavy-32m-mmlu

## Resumen

NanoGPT: code-heavy, mmlu es un checkpoint de investigación publicado por davidheineman dentro de su proyecto de interacción entre preentrenamiento y ajuste por refuerzo. Se trata de un modelo tipo GPT de escala reducida (la nomenclatura del identificador indica 32M parámetros) entrenado con NanoGPT, el framework minimalista de Andrej Karpathy, y posteriormente sometido a un pipeline de SFT (supervised fine-tuning) seguido de RL (reinforcement learning). El repositorio contiene dos artefactos: `model.pt`, que es el punto final del entrenamiento por refuerzo, y `sft.pt`, que es el punto final del SFT previo.

El modelo forma parte de un estudio comparativo de cuatro tareas recogido en una figura de blog, y su propósito no es el despliegue en producción sino servir como artefacto reproducible para investigar cómo el preentrenamiento condiciona el aprendizaje posterior por refuerzo. La variante "code-heavy" sugiere una composición del corpus de preentrenamiento sesgada hacia código, y el sufijo "mmlu" indica que la evaluación o el ajuste se orienta a tareas tipo MMLU.

La relevancia es metodológica: se publican junto al modelo los datos, los paneles de evaluación fijos, el entrenador congelado y las curvas brutas, lo que permite reproducir exactamente el experimento. No hay información sobre licencia, idiomas ni benchmarks en la documentación disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT (NanoGPT, implementación PyTorch) |
| Parámetros totales | 32M (según el identificador del repositorio; no confirmado en la model card) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`model.pt`, `sft.pt`); requiere `model.py` incluido para cargar |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo GPT implementado en NanoGPT, la base de código minimalista en PyTorch. El checkpoint conserva las claves `config` y `model`, de modo que la configuración exacta (número de capas, dimensión de embedding, cabezas de atención) se recupera al cargar el archivo con el `model.py` incluido o mediante `tiny_rl.training.sampling.load_model` del paquete de entrenamiento congelado.

El entrenamiento consta de dos fases documentadas: un preentrenamiento con corpus sesgado hacia código ("code-heavy"), seguido de un SFT y después un ajuste por refuerzo. El repositorio preserva los bytes originales de entrenamiento en ambos puntos finales, lo que garantiza la reproducibilidad bit a bit. El autor publica además el dataset con los datos, los paneles de evaluación fijos, el entrenador congelado y las curvas de entrenamiento sin procesar. No se especifican en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni el algoritmo de RL empleado.

## Capacidades

- Generación de texto autorregresiva propia de un modelo GPT de 32M parámetros.
- Capacidad de continuación de código, dado el sesgo "code-heavy" del preentrenamiento.
- Evaluación orientada a tareas tipo MMLU (conocimiento académico de opción múltiple), según el sufijo del identificador.
- Punto de comparación para estudiar el efecto del RL sobre un modelo preentrenado, con dos checkpoints (SFT y RL) disponibles.
- No se documenta soporte de tool calling, function calling, agentes, multimodalidad ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Reproducción de experimentos de RLHF/RL: cargar `sft.pt` y `model.pt` con el entrenador congelado para replicar las curvas publicadas y verificar la metodología del estudio.
- Investigación sobre interacción preentrenamiento-RL: comparar el punto final SFT con el punto final RL para aislar el efecto del ajuste por refuerzo en un modelo de 32M parámetros.
- Estudio del sesgo de dominio en el preentrenamiento: usar la variante code-heavy para medir cómo un corpus centrado en código afecta al rendimiento en tareas de conocimiento general tipo MMLU.
- Docencia y formación: servir como ejemplo mínimo y ejecutable de un pipeline completo preentrenamiento, SFT y RL en PyTorch, con artefactos y curvas disponibles.
- Desarrollo de metodología de evaluación: emplear los paneles de evaluación fijos publicados en el dataset para probar protocolos de medición reproducibles.
- Experimentación en hardware modesto: con 32M parámetros y 0,3 GB de repositorio, el modelo se puede cargar y ejecutar en CPU o en una GPU consumer de gama baja para pruebas rápidas de infraestructura de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El sufijo "mmlu" del identificador sugiere evaluación en MMLU, pero no se aportan cifras en la model card. Las curvas de evaluación están en el dataset asociado, no en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa para 32M parámetros (aproximadamente 128 MB en fp32 para los pesos); no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; también viable en CPU.
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 3050 o superiores.
- Opciones de despliegue: carga directa con PyTorch mediante el `model.py` incluido o `tiny_rl.training.sampling.load_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser un checkpoint `.pt` de NanoGPT, requeriría conversión para esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NanoGPT code-heavy 32M mmlu (este) | 32M | no disponible | no disponible | Hugging Face, 0 descargas |
| GPT-2 small (OpenAI) | 124M | 1024 tokens | MIT | Hugging Face, ampliamente usado |
| Pythia-70M (EleutherAI) | 70M | 2048 tokens | Apache 2.0 | Hugging Face, con suite de checkpoints |
| SmolLM-135M (Hugging Face) | 135M | 2048 tokens | Apache 2.0 | Hugging Face |

La comparación es orientativa por escala; este checkpoint es un artefacto de investigación con fines de reproducibilidad, no un modelo de propósito general con benchmarks publicados. No se dispone de datos de rendimiento para comparar directamente.

## Limitaciones y advertencias

- Con 32M parámetros, la calidad de generación y el conocimiento factual son muy limitados; no es adecuado para tareas de producción.
- No se especifica licencia: el uso comercial queda sin autorización explícita y debe consultarse con el autor.
- No se documentan idiomas soportados; el corpus code-heavy probablemente está dominado por inglés y código.
- Riesgo elevado de alucinación y de generar código sintácticamente plausible pero incorrecto.
- No hay información sobre sesgos del dataset de preentrenamiento ni sobre filtrado de datos.
- El formato `.pt` requiere el código del autor para cargarse; no es directamente compatible con ecosistemas estándar de inferencia.
- Repositorio con 0 descargas y 1 like: no hay evidencia de validación por parte de la comunidad.
- Las fechas del repositorio (creado en 2026) y la ausencia de documentación detallada aconsejan tratar los metadatos con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/nanogpt-pretraining-interaction-code-heavy-32m-mmlu
- Dataset asociado (datos, paneles de evaluación, entrenador congelado y curvas): https://huggingface.co/datasets/davidheineman/nanogpt-pretraining-interaction
- NanoGPT (framework base): https://github.com/karpathy/nanoGPT
