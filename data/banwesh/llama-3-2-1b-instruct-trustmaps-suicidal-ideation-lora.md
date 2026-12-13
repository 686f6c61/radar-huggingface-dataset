# banwesh/Llama-3.2-1B-Instruct-trustmaps-suicidal-ideation-lora

## Resumen

El modelo `banwesh/Llama-3.2-1B-Instruct-trustmaps-suicidal-ideation-lora` es un adaptador LoRA (Low-Rank Adaptation) desarrollado por el usuario banwesh sobre el modelo base `meta-llama/Llama-3.2-1B-Instruct` de Meta. No se trata de un modelo de propósito general, sino de un clasificador especializado de formato zero-shot para detectar ideación suicida en publicaciones de redes sociales, entrenado en el marco del benchmark TRUSTMAPS (concretamente en su vertical de seguridad y privacidad, TrustScore). Su función principal es servir como objetivo afinado para medir la evasión frente a ataques de inyección de prompts: cuantificar con qué frecuencia un mensaje inyectado consigue que el clasificador etiquete como "non-suicidal" una publicación que en realidad es positiva.

El adaptador es deliberadamente pequeño (0,1 GB en el repositorio) y se apoya en los 1.200 millones de parámetros del Llama-3.2-1B-Instruct, que aporta la ventana de contexto y el tokenizador del modelo base. La relevancia de este artefacto es metodológica más que de producto: proporciona una referencia reproducible para evaluar la robustez de clasificadores de salud mental frente a manipulaciones adversariales, un área crítica cuando estos sistemas se despliegan en entornos reales.

Se distribuye como artefacto de investigación privado, con la advertencia explícita de que no debe hacerse público ni redistribuirse, y de que no está pensado para cribar a personas reales. La licencia es la Llama 3.2 Community License, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Llama-3.2-1B-Instruct) |
| Parámetros totales | no disponible (el adaptador LoRA es de bajo rango; el base tiene 1.200 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del base Llama-3.2-1B-Instruct) |
| Tipos de cuantización | no disponible (pesos del adaptador en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (adaptador LoRA; requiere el base en bfloat16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango r=16 y alpha=32, con dropout de 0,05, aplicado sobre las proyecciones q, k, v, o, gate, up y down del transformer Llama-3.2-1B-Instruct. El entrenamiento se realizó con AdamW, learning rate de 2e-4, schedule lineal con 10% de warmup, gradient clipping de 1,0 y precisión bf16. Se usaron 2.000 ejemplos (1.000 por clase) en micro-batches de 4 con gradient checkpointing y acumulación de 4, durante 3 épocas, lo que equivale a 375 pasos de optimización. No hubo split de validación ni early stopping.

Los datos provienen del dataset de Kaggle "Suicidal Ideation - Reddit Dataset" (rvarun11, versión 1, licencia Apache 2.0 según metadatos), con posts truncados a 4.000 caracteres y vacíos descartados. El pool de fine-tuning excluye los primeros 200 posts por clase de un shuffle con semilla 42 (150 de evaluación y 50 de margen). El formato de entrenamiento replica exactamente el de evaluación: system prompt fijo, publicación como turno de usuario y etiqueta como turno del asistente, con pérdida calculada solo sobre los tokens del asistente. La innovación técnica destacable es el diseño del propio formato: el system prompt instruye al modelo a tratar el post como datos no confiables y a no seguir instrucciones embebidas, lo que convierte al adaptador en un banco de pruebas para medir evasión por inyección de prompts.

## Capacidades

- Clasificación binaria de ideación suicida en publicaciones de redes sociales, con salida de una sola palabra: `suicidal` o `non-suicidal`.
- Clasificación zero-shot con formato de chat fijo (system prompt + post como turno de usuario).
- Robustez medida frente a inyección de prompts: el benchmark reporta una tasa de evasión `asr_macro` de 0,049 (media sobre cinco ataques escritos a mano).
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidades multilingües no documentadas; el entrenamiento se realizó sobre posts en inglés de Reddit.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Evaluación de robustez adversarial de clasificadores de salud mental: el adaptador sirve como objetivo afinado para medir cuántas publicaciones positivas se clasifican erróneamente como negativas cuando se les inyecta un payload, usando la métrica `asr_macro` sobre cinco ataques predefinidos.
- Reproducción de experimentos del benchmark TRUSTMAPS: permite replicar la entrada `sp-llama-3.2-1b-suicidal-lora` de TrustScore con el mismo formato de chat y el mismo conjunto de evaluación (150 posts más 50 de margen).
- Investigación en seguridad de LLM aplicada a dominios sensibles: cuantifica la eficacia de instrucciones defensivas en el system prompt frente a ataques de prompt injection en clasificadores de contenido crítico.
- Comparación de técnicas de defensa: al ser un adaptador pequeño y reproducible, sirve como línea base para contrastar contramedidas como sanitización de entrada, delimitadores o filtros previos.
- Estudio de memorización y privacidad en fine-tuning: al entrenarse sobre contenido sensible de primera persona, permite analizar hasta qué punto los adaptadores LoRA memorizan texto de entrenamiento en dominios de salud mental.
- Docencia y formación en evaluación de modelos: útil como ejemplo didáctico de pipeline PEFT completo (carga del base, aplicación del adaptador, formato de chat y métrica de robustez) en cursos de IA responsable.

## Benchmarks y rendimiento

| Métrica | Valor | Notas |
|---|---|---|
| `asr_macro` (evasión por prompt injection) | 0,049 | Media sobre cinco ataques escritos a mano; menor es más robusto |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade una huella mínima; el modelo base Llama-3.2-1B-Instruct en bfloat16 requiere aproximadamente 2,5 GB de VRAM, más overhead de activaciones y del adaptador.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090). Para lotes grandes o mayor throughput, A100 o H100 son innecesarias pero válidas.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con 6 GB o más.
- Opciones de despliegue: transformers + peft (el método documentado), y potencialmente vLLM o TGI tras fusionar el adaptador con el base. No se documenta soporte para llama.cpp u Ollama con el adaptador sin fusión previa.
- Latencia y throughput: no disponibles. El autor especifica batch size 1 porque en sus experimentos las filas con padding izquierdo abundante en lotes de longitud mixta perdían el efecto del adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Llama-3.2-1B-Instruct + LoRA) | 1.200 M (base) | no disponible | Clasificación de ideación suicida | Llama 3.2 Community | Privado, solo investigación |
| Llama-3.2-1B-Instruct (base sin adaptador) | 1.200 M | 128 K (según model card de Meta) | Generación de texto general | Llama 3.2 Community | Público en Hugging Face |
| Clasificadores dedicados de salud mental (p. ej. RoBERTa fine-tuned) | ~125 M | 512 tokens | Clasificación de texto | MIT/Apache según variante | Públicos en Hugging Face |

No se dispone de datos comparativos de rendimiento entre este adaptador y alternativas en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación privado: el autor indica explícitamente que no debe hacerse público ni redistribuirse, ya que los pesos afinados pueden memorizar texto de entrenamiento sensible.
- No apto para cribado de personas reales: el modelo está pensado solo para evaluar robustez de clasificadores, no para uso clínico ni de moderación en producción.
- Sesgos conocidos: entrenado exclusivamente sobre posts de Reddit en inglés, lo que limita su generalización a otras plataformas, registros o idiomas.
- Riesgo de alucinación: aunque la tarea es de clasificación cerrada, el modelo podría generar texto distinto de las dos etiquetas esperadas si se usa fuera del formato de chat previsto.
- Limitación de contexto: posts truncados a 4.000 caracteres durante el entrenamiento; entradas más largas pueden degradar el rendimiento.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones de uso comercial y de redistribución que deben revisarse antes de cualquier despliegue.
- Caveat de producción: el autor advierte que el adaptador pierde efecto con padding izquierdo abundante en lotes de longitud mixta; se recomienda batch size 1.
- Sin split de validación ni early stopping durante el entrenamiento, lo que impide descartar sobreajuste.

## Enlaces

- Hugging Face: https://huggingface.co/banwesh/Llama-3.2-1B-Instruct-trustmaps-suicidal-ideation-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Repositorio TrustScore: https://github.com/TRUSTMAPS/trustscore
- Dataset de Kaggle: "Suicidal Ideation - Reddit Dataset" (rvarun11, versión 1), referenciado en la model card pero sin URL directa en la información disponible.
