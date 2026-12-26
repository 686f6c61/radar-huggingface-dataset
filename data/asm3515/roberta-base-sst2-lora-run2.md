# asm3515/roberta-base-sst2-lora-run2

## Resumen

`asm3515/roberta-base-sst2-lora-run2` es un adaptador LoRA de rango 8 entrenado sobre el modelo base `FacebookAI/roberta-base` para clasificación binaria de sentimiento en frases de críticas de cine en inglés. Lo publica Ajinkya Shekhar More (usuario `asm3515`), autor de una tesis de máster en Purdue University y de un artículo en IEEE SoutheastCon 2026 sobre robustez adversarial de métodos de fine-tuning eficiente en parámetros.

El modelo resuelve una tarea muy acotada: dada una frase en inglés, devuelve `LABEL_0` (negativa) o `LABEL_1` (positiva). Su interés no está en la tarea en sí, sino en el contexto de investigación en el que se enmarca: evaluar si el ajuste fino con LoRA introduce una mayor vulnerabilidad adversarial que el ajuste fino completo. El hallazgo principal del trabajo es que no: en 54 comparaciones cara a cara, el ajuste completo ganó en 27, LoRA en 26 y hubo un empate.

El adaptador pesa apenas unos megabytes (el repositorio ocupa 0,0 GB) y se distribuye en formato PEFT sobre safetensors, con licencia MIT. Requiere cargar el modelo base de 125 millones de parámetros y aplicar el adaptador encima, o fusionarlo con `merge_and_unload()` para obtener un modelo independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa-base) con adaptador LoRA |
| Parametros totales | No disponible de forma explícita; el modelo base RoBERTa-base tiene 125 M y el adaptador LoRA de rango 8 añade un número reducido de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado a 512 en la evaluación); contexto nativo de RoBERTa-base: 512 tokens |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 8, alpha 32 y dropout 0,1, aplicado a las proyecciones `key`, `query` y `value` de la atención de `FacebookAI/roberta-base`. El modelo base es un transformer encoder de 12 capas y 125 millones de parámetros, preentrenado por Facebook AI con enmascaramiento de tokens y sin objetivos de generación. El adaptador se entrena para clasificación de secuencias con dos etiquetas (`num_labels=2`).

Los datos de entrenamiento son el conjunto SST-2 (`stanfordnlp/sst2`), formado por frases de críticas cinematográficas en inglés con etiquetas binarias de sentimiento. La model card indica que los hiperparámetros completos de entrenamiento no se guardaron con el modelo: la tesis del autor cita 3 épocas, tasa de aprendizaje 3e-5, tamaño de lote 32, AdamW y weight decay 0,01 como ajustes compartidos, pero cada ejecución individual puede diferir. No se documenta uso de RLHF ni DPO, algo esperable en un modelo encoder de clasificación.

La innovación técnica relevante no está en el modelo sino en el marco de evaluación: el trabajo mide la robustez adversarial de modelos ajustados con PEFT frente a ataques de perturbación textual, comparando LoRA con ajuste fino completo.

## Capacidades

- Clasificación binaria de sentimiento en frases de críticas de cine en inglés.
- Salida de dos etiquetas: `LABEL_0` (negativa) y `LABEL_1` (positiva).
- Inferencia sobre secuencias de hasta 512 tokens.
- Integración con la librería `peft` y `transformers` mediante `AutoModelForSequenceClassification` y `PeftModel`.
- Fusión del adaptador en el modelo base mediante `merge_and_unload()` para obtener un checkpoint autónomo.
- No soporta tool calling, generación de texto, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No es multilingüe: solo inglés.

## Casos de uso

- Análisis de sentimiento en reseñas cinematográficas: el modelo clasifica frases de críticas de cine en inglés con un 92,9 % de exactitud en validación de SST-2, lo que lo hace adecuado para prototipos de análisis de opinión en dominios similares.
- Investigación sobre robustez adversarial: es el caso de uso principal, ya que el modelo se entrenó y evaluó específicamente para estudiar si LoRA es más vulnerable que el ajuste fino completo frente a ataques de perturbación de texto.
- Línea base en experimentos de PEFT: sirve como referencia reproducible (rango 8, alpha 32, dropout 0,1) para comparar otras configuraciones de LoRA o de fine-tuning eficiente en el mismo conjunto SST-2.
- Clasificación de opiniones en foros o reseñas de productos en inglés: al estar entrenado en frases cortas de críticas, puede adaptarse con poco esfuerzo a dominios cercanos mediante un nuevo ajuste del adaptador.
- Filtrado de contenido en pipelines de datos en inglés: puede usarse como clasificador rápido de polaridad para preetiquetar grandes volúmenes de frases cortas antes de un análisis más fino.
- Docencia y reproducción de experimentos: el código de uso y los enlaces a tablas de resultados permiten reproducir la evaluación en SST-2 validation con 872 ejemplos en pocos minutos.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Conjunto | Ejemplos | Exactitud | Macro F1 |
|---|---|---|---|
| SST-2 validation | 872 | 0,9289 | 0,9288 |

La model card indica que la medición se realizó en diciembre de 2026 sobre el conjunto completo, truncando el texto a 512 tokens. No se han publicado en la información disponible resultados comparativos con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base RoBERTa-base (125 M de parámetros) en fp32 ocupa aproximadamente 500 MB de pesos; en fp16 unos 250 MB. El adaptador LoRA añade unos pocos megabytes. En la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para inferencia por lotes pequeños. Cualquier GPU consumer (GTX 1060 en adelante, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en GPU consumer: sí, en todas las actuales.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado), `merge_and_unload()` para exportar un modelo estándar y servirlo con `transformers`, ONNX o TorchScript. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (exactitud) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `asm3515/roberta-base-sst2-lora-run2` | 125 M base + adaptador LoRA rango 8 | 512 | 0,9289 (validation, declarado) | MIT | Hugging Face |
| `FacebookAI/roberta-base` | 125 M | 512 | No disponible (modelo base sin ajustar a SST-2) | MIT | Hugging Face |
| RoBERTa-base ajustado completamente en SST-2 | 125 M | 512 | No disponible en la información proporcionada | MIT | No disponible como checkpoint concreto en esta ficha |

No se dispone de datos de otros adaptadores LoRA comparables en la información proporcionada.

## Limitaciones y advertencias

- Vulnerabilidad adversarial: la model card advierte explícitamente de que pequeños cambios de redacción pueden alterar la predicción. No debe usarse en escenarios donde un usuario pueda intentar engañarlo sin protecciones adicionales.
- Dominio y idioma: entrenado solo con frases de críticas de cine en inglés; se esperan resultados peores en otros dominios o idiomas.
- Sesgos: el modelo se construyó con fines de investigación y no ha sido auditado para sesgos.
- Hiperparámetros no guardados: los ajustes exactos de entrenamiento no se almacenaron con el modelo, lo que dificulta la reproducibilidad exacta de esta ejecución concreta.
- Contexto limitado a 512 tokens: textos más largos se truncan, lo que puede perder información en frases largas.
- Licencia MIT: permite uso comercial, pero el autor declara que el modelo no se ha validado para producción.
- Métricas no verificadas: las cifras de SST-2 son declaradas por el autor en el `model-index` y no aparecen marcadas como verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asm3515/roberta-base-sst2-lora-run2
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset SST-2: https://huggingface.co/datasets/stanfordnlp/sst2
- Artículo IEEE SoutheastCon 2026: https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis de máster (Purdue University): https://doi.org/10.25394/PGS.29661128.v1
- Tablas de resultados (GitHub): https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Web del autor: https://www.theasmtheory.com
- Perfil de GitHub: https://github.com/Asm3515
- Perfil de LinkedIn: https://linkedin.com/in/ajinkyasmore
