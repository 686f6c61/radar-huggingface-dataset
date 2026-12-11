# Attahir/afriguard-qwen35-4b-task-a-llrd-adv

## Resumen

AfriGuard-AfriQwen-LLRD-Adv-Task-A es un adaptador LoRA para clasificación de seguridad (safe/unsafe) en diez lenguas africanas, desarrollado por Attahir Bashir Ironbaba en el marco del AfriGuard Shared Task. Se construye sobre el modelo base McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1, un transformer de la familia Qwen con 4.000 millones de parámetros, mediante ajuste fino con PEFT/LoRA y una estrategia de decaimiento de tasa de aprendizaje por capas (LLRD) combinada con entrenamiento adversarial. El repositorio contiene únicamente los pesos del adaptador (0,1 GB) y el tokenizador, no el modelo completo.

El modelo resuelve una tarea acotada: dado un texto en una de las diez lenguas cubiertas (amárico, hausa, igbo, oromo, shona, suajili, twi, wolof, yoruba y zulú), predecir si la respuesta es segura o insegura. La longitud máxima de secuencia es de 256 tokens y el entrenamiento se realizó durante una sola época, lo que refleja un ajuste ligero orientado a preservar el conocimiento multilingüe del modelo base.

Su relevancia radica en la escasez de sistemas de moderación específicos para lenguas africanas y en la publicación de resultados por idioma (F1 macro medio de 0,8636 en el conjunto de desarrollo), lo que permite a investigadores evaluar la viabilidad de adaptadores LoRA pequeños para tareas de seguridad multilingüe sin reentrenar un modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen), ajustado con LoRA |
| Parametros totales | 4B en el modelo base; adaptador LoRA de bajo rango (rango no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de secuencia de entrenamiento) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; el modelo base admite las cuantizaciones habituales de Qwen) |
| Idiomas soportados | am, ha, ig, om, sn, sw, tw, wo, yo, zu (10 lenguas africanas) |
| Licencia | MIT |
| Formato de pesos | safetensors (adapter_model.safetensors) + tokenizer.json, tokenizer_config.json, chat_template.jinja |

## Arquitectura y entrenamiento

El adaptador se aplica sobre AfriqueQwen3.5-4B-Instruct, un modelo causal de 4.000 millones de parámetros de la familia Qwen adaptado a lenguas africanas por McGill-NLP. El ajuste se realiza con LoRA (PEFT), lo que congela los pesos del modelo base e introduce matrices de bajo rango entrenables. La estrategia de entrenamiento combina Layer-Wise Learning Rate Decay (LLRD), que asigna tasas de aprendizaje decrecientes a capas más profundas para estabilizar el ajuste, con entrenamiento adversarial para mejorar la robustez frente a entradas perturbadas.

La tarea es de clasificación binaria con etiquetas `safe` y `unsafe`, formulada como generación de texto mediante plantilla de chat (el prompt pide devolver solo la etiqueta). El entrenamiento se ejecutó durante una época con longitud máxima de 256 tokens. No se especifican en la model card el número de tokens de entrenamiento, la composición exacta del dataset más allá de la referencia a `israel/AfriGuard`, ni detalles sobre el esquema de entrenamiento adversarial (tipo de perturbación, proporción de ejemplos). El repositorio incluye una plantilla de chat (`chat_template.jinja`) que debe respetarse para reproducir el comportamiento esperado.

## Capacidades

- Clasificación binaria de seguridad (safe/unsafe) de respuestas de texto en diez lenguas africanas.
- Detección de contenido dañino o discurso de odio en contextos multilingües africanos.
- Formulación mediante prompt de chat con instrucción explícita y decodificación determinista (`do_sample=False`).
- Robustez mejorada frente a variaciones superficiales gracias al entrenamiento adversarial.
- Capacidad multilingüe heredada del modelo base AfriqueQwen3.5-4B-Instruct, orientada a lenguas africanas de bajos recursos.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido para este adaptador.

## Casos de uso

- Moderación de contenido en plataformas comunitarias: el adaptador puede filtrar respuestas generadas o publicadas por usuarios en suajili, hausa o yoruba, marcando como `unsafe` los casos que requieran revisión humana, con la ventaja de cubrir lenguas habitualmente ausentes en los sistemas de moderación comerciales.
- Investigación en seguridad multilingüe: sirve como línea base reproducible para comparar estrategias de ajuste (LoRA frente a ajuste completo, LLRD frente a tasa uniforme) en el AfriGuard Shared Task y en estudios posteriores.
- Evaluación de modelos generativos africanos: permite puntuar automáticamente las salidas de LLM multilingües en las diez lenguas cubiertas, generando métricas de seguridad por idioma con F1 documentado.
- Prefiltrado en pipelines de anotación humana: al ser un adaptador de 0,1 GB sobre un base de 4B, puede desplegarse para priorizar colas de revisión, reduciendo el volumen que llega a los moderadores humanos.
- Auditoría de asistentes conversacionales en despliegues regionales: integrado como clasificador posterior a la generación, detecta respuestas inseguras en lenguas como amárico u oromo antes de mostrarlas al usuario.
- Docencia y formación en NLP africano: el repositorio compacto y la licencia MIT facilitan su uso en cursos y talleres para ilustrar PEFT, LLRD y clasificación de seguridad en lenguas de bajos recursos.

## Benchmarks y rendimiento

Resultados publicados en el conjunto de desarrollo (120 ejemplos por lengua):

| Idioma | Muestras | F1 ponderado | F1 macro |
|---|---:|---:|---:|
| Amárico (am) | 120 | 0,8166 | 0,8166 |
| Hausa (ha) | 120 | 0,9333 | 0,9333 |
| Igbo (ig) | 120 | 0,9166 | 0,9166 |
| Oromo (om) | 120 | 0,8583 | 0,8583 |
| Shona (sn) | 120 | 0,8749 | 0,8749 |
| Suajili (sw) | 120 | 0,8833 | 0,8833 |
| Twi (tw) | 120 | 0,7914 | 0,7915 |
| Wolof (wo) | 120 | 0,7579 | 0,7579 |
| Yoruba (yo) | 120 | 0,8916 | 0,8915 |
| Zulú (zu) | 120 | 0,9083 | 0,9083 |

Promedio no ponderado de las diez lenguas: F1 ponderado 0,8636 y F1 macro 0,8636. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el modelo base de 4B requiere aproximadamente 8 GB de VRAM en fp16 y unos 4-5 GB en cuantización de 4 bits.
- GPU recomendadas: A100 o H100 para lotes grandes y baja latencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16; GPUs con 8 GB o más para cuantización 4-bit.
- Cabe en GPU de consumo: sí, con el modelo base cuantizado (por ejemplo, RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB) o en fp16 en GPUs de 16 GB o más.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card), vLLM o TGI fusionando el adaptador en el modelo base, y llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles; al tratarse de clasificación con `max_new_tokens=10` y decodificación greedy, la latencia vendrá dominada por el prefill de hasta 256 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AfriGuard-AfriQwen-LLRD-Adv-Task-A | 4B (base) + LoRA | 256 tokens | Clasificación safe/unsafe en 10 lenguas africanas | MIT | Adaptador en HF |
| Modelo base AfriqueQwen3.5-4B-Instruct-v1 | 4B | No disponible | Generación de instrucciones multilingüe africana | No disponible | Pesos completos en HF |
| Clasificadores de toxicidad multilingües genéricos | Variable (a menudo <1B) | Variable | Moderación multilingüe general | Variable | HF / APIs |

No se dispone de resultados comparativos directos con otras participaciones del AfriGuard Shared Task en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento desigual entre lenguas: el F1 macro cae a 0,7579 en wolof y 0,7914 en twi, frente a 0,9333 en hausa, lo que desaconseja umbrales uniformes entre idiomas.
- Evaluación sobre el conjunto de desarrollo con solo 120 ejemplos por lengua; no hay garantía de generalización a datos no vistos ni a dominios distintos.
- El modelo puede fallar ante contenido dañino sutil, dependiente del contexto o culturalmente específico, según advierte la propia model card.
- Ventana de contexto de 256 tokens: textos más largos deben truncarse, con posible pérdida de la evidencia relevante para la clasificación.
- Entrenamiento de una sola época y sin datos publicados sobre composición del dataset, lo que limita el análisis de sesgos y de cobertura.
- Riesgo de alucinación en la etiqueta: al formularse como generación, el modelo podría producir texto distinto de `safe`/`unsafe`, por lo que conviene validar la salida en producción.
- No debe sustituir la revisión humana en aplicaciones de alto impacto (moderación legal, decisiones sobre cuentas, etc.).
- Licencia MIT, que permite uso comercial, pero sin garantías por parte del autor; conviene verificar además las condiciones del modelo base AfriqueQwen3.5-4B-Instruct-v1.
- El adaptador no es autónomo: requiere descargar y ejecutar el modelo base de 4B, con el coste de hardware asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Attahir/afriguard-qwen35-4b-task-a-llrd-adv
- Modelo base: https://huggingface.co/McGill-NLP/AfriqueQwen3.5-4B-Instruct-v1
- Dataset AfriGuard: https://huggingface.co/datasets/israel/AfriGuard
