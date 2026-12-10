# krishdev01/i-metanic-llm-gguf

## Resumen

I Metanic LLM (GGUF) es una adaptación del modelo base Qwen3.5-2B mediante un adaptador LoRA entrenado sobre datos de instrucciones públicos en inglés, árabe, tamil y tanglish (mezcla de tamil e inglés). El autor, krishdev01, ha fusionado el adaptador con los pesos base y ha cuantizado el resultado a Q4_K_M para servir el modelo en CPU a través de llama.cpp. El entrenamiento se realizó con QLoRA en una GPU gratuita de Kaggle, lo que sitúa el proyecto en el ámbito del fine-tuning de bajo coste y la experimentación comunitaria.

El modelo se distribuye como un único fichero GGUF junto con una aplicación de servicio basada en FastAPI e interfaz HTML, lo que facilita su despliegue en entornos sin GPU dedicada. La relevancia actual del modelo radica en su enfoque multilingüe para lenguas del sur de la India y el mundo árabe, un nicho poco cubierto por los modelos generalistas de 2B parámetros, aunque la ausencia de benchmarks publicados y de documentación detallada limita su evaluación rigurosa.

El tamaño de 2B parámetros, junto con la cuantización Q4_K_M, permite ejecutarlo en hardware de consumo modesto, si bien la información disponible sobre el proceso de entrenamiento, la composición exacta del dataset y el rendimiento real es muy escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B) |
| Parametros totales | 2B (según modelo base Qwen3.5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única cuantización publicada) |
| Idiomas soportados | Inglés, árabe, tamil, tanglish (según model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer decoder-only de 2.000 millones de parámetros. Sobre esta base se aplicó un adaptador LoRA entrenado con QLoRA en una GPU gratuita de Kaggle, utilizando datos de instrucciones públicos en inglés, árabe, tamil y tanglish. Posteriormente, el adaptador se fusionó con los pesos del modelo base y el resultado se cuantizó a Q4_K_M para su uso con llama.cpp.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, la presencia de fases de RLHF o DPO, ni sobre innovaciones técnicas específicas más allá del propio proceso de fine-tuning con QLoRA. La model card no documenta hiperparámetros, duración del entrenamiento ni métricas de validación.

## Capacidades

- Generación de texto e instrucciones en inglés, árabe, tamil y tanglish, según los datos declarados en la model card.
- Fine-tuning orientado a instrucciones, lo que sugiere capacidad de seguir indicaciones conversacionales.
- Servicio mediante llama.cpp con una aplicación FastAPI incluida en el repositorio.
- Soporte de tool calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento (thinking): no disponible (no documentado).

## Casos de uso

- Asistencia conversacional en tamil y tanglish: el modelo puede gestionar diálogos multi-turno en estas lenguas, un nicho con poca cobertura en modelos de 2B parámetros, adecuado para prototipos de chatbots dirigidos a comunidades tamilófonas.
- Atención al cliente en árabe e inglés: al soportar ambos idiomas, puede emplearse en sistemas de respuesta a preguntas frecuentes o clasificación de consultas en entornos bilingües.
- Despliegue en CPU y dispositivos sin GPU: gracias a la cuantización Q4_K_M y a llama.cpp, el modelo puede ejecutarse en servidores modestos o equipos de desarrollo, lo que lo hace útil para demos y pruebas de concepto.
- Generación de contenido multilingüe para medios locales: redacción de borradores o resúmenes en tamil, tanglish o árabe para publicaciones comunitarias.
- Prototipado rápido de aplicaciones con FastAPI: el repositorio incluye `app.py` e `index.html`, lo que permite levantar un servicio de inferencia con interfaz web en pocos pasos.
- Investigación sobre fine-tuning de bajo coste: sirve como ejemplo reproducible de QLoRA sobre Qwen3.5-2B en hardware gratuito, útil para estudiar el impacto de adaptadores LoRA en lenguas de bajos recursos.
- Educación y experimentación lingüística: útil para analizar el comportamiento de modelos pequeños en mezcla de código (code-switching) tamil-inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con cuantización Q4_K_M un modelo de 2B parámetros ocupa aproximadamente entre 1,5 y 2 GB de memoria, aunque este dato no está confirmado en la model card.
- GPU recomendadas: no documentadas; el modelo está pensado para ejecución en CPU mediante llama.cpp.
- Compatibilidad con GPU de consumo: no confirmada, pero el tamaño y la cuantización sugieren que podría ejecutarse en GPUs de consumo con suficiente memoria, aunque no hay datos oficiales.
- Opciones de despliegue: llama.cpp (soporte nativo), FastAPI (aplicación incluida en el repositorio). Otras opciones como vLLM, Ollama o TGI no están documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| I Metanic LLM (GGUF) | 2B | no disponible | Apache-2.0 | GGUF | Fine-tuning LoRA multilingüe (inglés, árabe, tamil, tanglish) |
| Qwen3.5-2B (base) | 2B | no disponible | Apache-2.0 | safetensors, GGUF (según distribución oficial) | Modelo base sin adaptación multilingüe específica |
| Otros modelos de 2B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de información suficiente para una comparación rigurosa |

La comparación con alternativas de la misma categoría no puede completarse con los datos disponibles; únicamente se conoce el modelo base del que deriva.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa del rendimiento en tareas estándar (MMLU, HumanEval, GSM8K, etc.).
- Dataset de entrenamiento no documentado: se desconoce la composición, el volumen y la calidad de los datos de instrucciones, lo que impide evaluar sesgos y cobertura.
- Riesgo de alucinación: como todo modelo de 2B parámetros, es propenso a generar información incorrecta, especialmente en dominios especializados.
- Cobertura lingüística limitada y no verificada: la model card declara inglés, árabe, tamil y tanglish, pero no se aportan métricas de calidad por idioma.
- Contexto no documentado: se desconoce la longitud máxima de contexto soportada, lo que dificulta planificar su uso en tareas de contexto largo.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar las obligaciones de atribución.
- Proyecto con cero descargas y cero likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- Entrenamiento en GPU gratuita de Kaggle: posibles limitaciones de recursos que podrían afectar a la calidad del fine-tuning.
- Cuantización única Q4_K_M: no se ofrecen variantes de mayor precisión (Q8, FP16) para evaluar la pérdida de calidad respecto al modelo fusionado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/krishdev01/i-metanic-llm-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
