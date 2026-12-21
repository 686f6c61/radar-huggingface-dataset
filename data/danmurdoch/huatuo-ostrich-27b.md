# DanMurdoch/Huatuo-Ostrich-27B

## Resumen

Huatuo-Ostrich-27B es un modelo multimodal de tipo imagen-texto a texto obtenido mediante un merge ponderado por componentes (SLERP) de dos modelos de 27.000 millones de parámetros: FreedomIntelligence/HuatuoGPT-3-27B, especializado en razonamiento clínico con entrenamiento por refuerzo, y etemiz/Ostrich-27B-261211-Qwen3.8-Abliterated, orientado a conocimiento de ciencias básicas, nutrición y fitoterapia, con las capas de rechazo eliminadas. Ambos comparten la arquitectura Qwen3.8-27B (etiquetada como `qwen3_5`), por lo que el merge es estructuralmente compatible sin intervención sobre dimensiones.

El objetivo declarado por el autor es combinar el razonamiento diagnóstico estructurado de HuatuoGPT-3 con la recuperación biomédica y el estilo de prosa de Ostrich, manteniendo además el soporte de predicción multi-token (MTP) y las capacidades de visión del modelo base. El resultado es un modelo conversacional de dominio sanitario, sin censura y con contexto largo, publicado bajo licencia Apache 2.0 y disponible también en cuantizaciones GGUF en un repositorio separado.

Su relevancia actual reside en que demuestra un patrón reproducible de merge selectivo por bloques (atención anclada al modelo clínico, MLP inclinados hacia el modelo científico) que reduce la perplejidad en texto general un 9,16 % respecto al modelo clínico de referencia, sin degradar el seguimiento de restricciones de formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.8-27B, tag `qwen3_5`), con bloques de visión y predicción multi-token (MTP) |
| Parametros totales | 27B (denominación del modelo; recuento de parámetros sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (etiquetado como `long-context`) |
| Tipos de cuantizacion | Q8_0 evaluado en la model card; cuantizaciones GGUF adicionales en DanMurdoch/Huatuo-Ostrich-27B-GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es un merge componente a componente con interpolación esférica lineal (SLERP) ejecutado con mergekit, usando HuatuoGPT-3-27B como ancla en `t = 0.0` dentro de `bfloat16`. Los pesos de atención (`self_attn` y `linear_attn`) se anclan hacia HuatuoGPT-3 con factores `[0.25, 0.35, 0.45, 0.35, 0.25]` para conservar el razonamiento clínico estructurado y el cumplimiento de restricciones; los MLP se inclinan hacia Ostrich en las capas intermedias con `[0.40, 0.60, 0.70, 0.60, 0.40]` para incorporar conocimiento biomédico, nutricional y la eliminación de rechazos. Los bloques de respaldo (embeddings, normas, bloques de visión y `lm_head`) se mezclan al 50 %.

Detalles técnicos relevantes del proceso: se omitieron `tokenizer_source` y `--copy-tokenizer` para preservar la matriz de embeddings de Qwen con 248.320 filas; los ficheros de tokenizador y `chat_template.jinja` se copiaron de HuatuoGPT-3-27B, manteniendo `reasoning_effort` con valor por defecto `medium`. Los 15 tensores `mtp.*` (849,4 MB) de Ostrich-27B se injertaron en el checkpoint fusionado con `mtp_num_hidden_layers: 1`, de modo que se conserva el soporte de Multi-Token Prediction.

## Capacidades

- Generación de texto conversacional y razonamiento clínico estructurado (diagnóstico diferencial, triaje, seguimiento de restricciones de formato como JSON estricto o límites de longitud).
- Conocimiento de dominio sanitario: medicina general, nutrición, fitoterapia y ciencias básicas.
- Capacidades multimodales de visión (pipeline `image-text-to-text`, bloques de visión conservados en el merge).
- Modo de razonamiento configurable mediante `reasoning_effort` (valor por defecto `medium`), con etiquetas think en la plantilla de chat.
- Predicción multi-token (MTP) para acelerar la decodificación.
- Contexto largo (etiquetado como `long-context`; longitud exacta no disponible).
- Comportamiento sin censura ni rechazos (variante abliterated), orientado a consultas sensibles de farmacología.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Triaje clínico estructurado: el modelo puede emitir salidas JSON estrictas con clasificación de urgencia, como demuestra la evaluación incluida con un prompt de triaje en formato JSON-only, lo que permite integrarlo en sistemas de gestión de demanda hospitalaria.
- Apoyo al diagnóstico diferencial: conserva el razonamiento diagnóstico entrenado por refuerzo de HuatuoGPT-3, útil para generar hipótesis diferenciales ordenadas y explicadas ante casos complejos como acidosis metabólica con anión gap elevado.
- Consultas de nutrición y fitoterapia: los MLP inclinados hacia Ostrich aportan recuperación de conocimiento biomédico y herbal, adecuado para asistentes de educación nutricional o fichas de suplementos.
- Análisis de documentación clínica con imágenes: al mantener los bloques de visión, puede procesar capturas de informes, recetas o gráficas junto a texto en un pipeline `image-text-to-text`.
- Educación médica y simulación de casos: su contexto largo y su modo de razonamiento configurable permiten mantener conversaciones multi-turno con historiales extensos de paciente.
- Investigación sobre merges de modelos: sirve como referencia reproducible de estrategia SLERP por bloques, con métricas publicadas de perplejidad, divergencia KL y probabilidad de token frente al modelo base.
- Evaluación de farmacología sensible: la eliminación de rechazos permite explorar respuestas sobre interacciones y dosificación en entornos de investigación controlados, siempre con supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye una evaluación de perplejidad y divergencia KL sobre WikiText-2 con cuantización Q8_0 y 50 fragmentos, tomando HuatuoGPT-3-27B (Q8_0) como referencia:

| Metrica | HuatuoGPT-3-27B (base) | Huatuo-Ostrich-27B-SLERP | Delta |
|---|---:|---:|---|
| Perplejidad media | 6,276 ± 0,135 | 5,701 ± 0,116 | -0,575 (-9,16 %) |
| Correlación log-PPL | — | 97,70 % | — |
| Divergencia KL media | — | 0,098 ± 0,003 | mediana 0,036 |
| Misma probabilidad top | — | 88,17 % ± 0,29 % | Δp medio +0,465 % |

Percentiles destacados de la divergencia KL: 95 % en 0,319, 99 % en 1,151, máximo 12,870. En probabilidad de token, el percentil 99 de Δp es +28,46 % frente al percentil 1 de -20,85 %, lo que el autor interpreta como una ganancia de fluidez no simétrica. También se menciona una batería de 10 prompts de salud y clínica (`clin_01`–`clin_04` de razonamiento clínico y `nutr_01`–`nutr_03` de nutrición y fitoterapia), pero los resultados de esa batería no aparecen completos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. El repositorio ocupa 55,6 GB en safetensors `bfloat16`; la evaluación publicada se realizó con cuantización Q8_0.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no confirmado; con 27B parámetros y pesos de 55,6 GB en bfloat16 no cabe en GPU de consumo sin cuantización, y el autor ofrece cuantizaciones GGUF para ese escenario.
- Opciones de despliegue: compatible con `transformers` (librería declarada) y con endpoints; el repositorio GGUF asociado permite despliegue con llama.cpp y Ollama. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. El modelo conserva los tensores MTP (`mtp_num_hidden_layers: 1`) para decodificación especulativa, lo que sugiere una aceleración de generación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huatuo-Ostrich-27B | 27B | No disponible | PPL 5,701 en WikiText-2 (Q8_0) | Apache 2.0 | Hugging Face, safetensors y GGUF |
| FreedomIntelligence/HuatuoGPT-3-27B | 27B | No disponible | PPL 6,276 en WikiText-2 (Q8_0) | No disponible | Hugging Face |
| etemiz/Ostrich-27B-261211-Qwen3.8-Abliterated | 27B | No disponible | No disponible | No disponible | Hugging Face |

Los tres comparten la arquitectura Qwen3.8-27B. Huatuo-Ostrich-27B se diferencia por combinar el razonamiento clínico del primero con la eliminación de rechazos y el conocimiento científico del segundo, a costa de un desplazamiento de distribución medido (KLD media 0,098) respecto al ancla clínica.

## Limitaciones y advertencias

- Riesgo de alucinación en contenido médico: es un modelo de lenguaje sin verificación factual ni fuentes citadas; sus respuestas clínicas y de farmacología no deben usarse como consejo médico sin supervisión profesional.
- Eliminación de rechazos (abliterated): el modelo ha sido modificado para reducir negativas ante consultas sensibles, lo que incrementa el riesgo de respuestas inapropiadas en producción y exige filtros externos.
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un merge de modelos entrenados con datos clínicos y científicos, hereda los sesgos de ambos.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe más allá del inglés y el chino habituales en los modelos base.
- Longitud de contexto: etiquetado como `long-context`, pero sin cifra publicada; no debe asumirse una ventana concreta sin verificación.
- Licencia Apache 2.0: permite uso comercial, pero las licencias de los modelos base no están confirmadas en la información disponible y conviene verificarlas antes de desplegar.
- Caveat de producción: el merge no aporta datos de entrenamiento nuevos; la ganancia en perplejidad (-9,16 %) se midió sobre WikiText-2 con Q8_0 y no sustituye una evaluación de tareas clínicas reales.
- El recuento de parámetros aparece sin verificar en la información de Hugging Face; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DanMurdoch/Huatuo-Ostrich-27B
- Cuantizaciones GGUF: https://huggingface.co/DanMurdoch/Huatuo-Ostrich-27B-GGUF
- Modelo base 1: https://huggingface.co/FreedomIntelligence/HuatuoGPT-3-27B
- Modelo base 2: https://huggingface.co/etemiz/Ostrich-27B-261118-Qwen3.8-Abliterated
