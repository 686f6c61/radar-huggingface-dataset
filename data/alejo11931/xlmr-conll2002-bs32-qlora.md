# Alejo11931/XLMR-CoNLL2002-bs32-QLoRA

## Resumen

XLMR-CoNLL2002-bs32-QLoRA es un adaptador LoRA de tipo PEFT para reconocimiento de entidades nombradas (NER) en español, obtenido mediante ajuste fino con QLoRA de 4 bits sobre el modelo base FacebookAI/xlm-roberta-large. Lo desarrolla el usuario Alejo11931 y se publica en Hugging Face como un repositorio de adaptadores (0,1 GB), no como un modelo completo.

El modelo resuelve la tarea de clasificación de tokens (token-classification) sobre el corpus CoNLL2002 en español, etiquetando entidades de tipo PER (persona), ORG (organización), LOC (localización) y MISC (miscelánea). Su relevancia es práctica: permite reproducir un pipeline de NER en español con un coste de entrenamiento reducido gracias a la cuantización NF4 y a un adaptador de bajo rango, manteniendo el backbone multilingüe XLM-RoBERTa-large (aproximadamente 560 millones de parámetros).

El adaptador se entrenó durante 10 épocas con batch 32, semilla 42, learning rate 0,0002, weight decay 0,01 y longitud máxima de 128 tokens, con LoRA de rango 16, alpha 32 y dropout 0,1. La model card reporta un F1 de 0,8856 en el conjunto de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large) con adaptador LoRA PEFT |
| Parametros totales | No disponible (modelo base XLM-RoBERTa-large, ~560 M; el adaptador LoRA no reporta recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | QLoRA NF4 de 4 bits durante el entrenamiento (bitsandbytes); cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Español (es) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA acoplado a FacebookAI/xlm-roberta-large, un transformer encoder multilingüe basado en RoBERTa con vocabulario SentencePiece. El ajuste se realizó con QLoRA: el backbone se cuantizó a NF4 de 4 bits con bitsandbytes y se entrenaron únicamente los pesos de bajo rango (r=16, alpha=32, dropout=0,1), lo que reduce drásticamente el uso de memoria frente a un ajuste completo.

Los hiperparámetros reportados son batch 32, 10 épocas, semilla 42, learning rate 0,0002, weight decay 0,01 y truncado a 128 tokens. El checkpoint se seleccionó por F1 de validación. No se detalla la composición del dataset más allá de CoNLL2002, ni si hubo técnicas de regularización adicionales o decodificación especulativa (no aplica en un encoder de clasificación de tokens).

## Capacidades

- Reconocimiento de entidades nombradas en español con las etiquetas PER, ORG, LOC y MISC.
- Clasificación de tokens a nivel de subtoken, con métricas calculadas sobre subtokens alineados excluyendo posiciones -100.
- Inferencia mediante script propio (`recargar_modelo.py`) que acepta texto directo (`--texto`), fichero de entrada (`--archivo`) y salida JSON (`--salida`).
- Integración con el ecosistema PEFT y bitsandbytes (requiere PyTorch y GPU NVIDIA compatible según la model card).
- No se reportan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es un modelo exclusivamente discriminativo de etiquetado de secuencias.
- Capacidad multilingüe potencial heredada del backbone XLM-RoBERTa, aunque el adaptador está entrenado y evaluado solo en español.

## Casos de uso

- Extracción de entidades en noticias y prensa española: el adaptador etiqueta personas, organizaciones y localizaciones en textos periodísticos, aprovechando el dominio de CoNLL2002, que proviene de corpus de noticias en español.
- Enriquecimiento de bases de datos documentales: procesar ficheros de texto por lotes con `--archivo entrada.txt --salida entidades.json` para poblar índices de entidades y facilitar búsquedas posteriores.
- Anonimización y seudonimización de documentos: detectar nombres de personas (PER) y organizaciones (ORG) antes de aplicar máscaras o sustituciones en flujos de cumplimiento de protección de datos.
- Análisis de contratos y documentación legal: identificar partes, organismos y ubicaciones citadas en cláusulas, con la limitación de la ventana de 128 tokens que obliga a segmentar documentos largos.
- Preprocesado para sistemas de question answering y RAG: extraer entidades de pasajes recuperados para construir metadatos estructurados que mejoren el filtrado y la trazabilidad de las respuestas.
- Monitorización de menciones en redes y boletines: clasificar entidades en textos breves (tuits, titulares, alertas) donde la ventana de 128 tokens es suficiente y el coste de inferencia es bajo.
- Línea base de investigación en NER español: servir como referencia reproducible (semilla 42, hiperparámetros documentados) para comparar técnicas de ajuste eficiente como QLoRA frente a ajuste completo.

## Benchmarks y rendimiento

Resultados de prueba reportados en la model card (métricas de seqeval sobre subtokens alineados, excluyendo posiciones -100):

| Metrica | Valor |
|---|---|
| Precision | 0,876040 |
| Recall | 0,895408 |
| F1 | 0,885618 |
| Accuracy | 0,985901 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas con otros adaptadores en la misma model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con el backbone XLM-RoBERTa-large (~560 M de parámetros) en fp16 se sitúa en torno a 1,1-1,5 GB de pesos, más overhead de activaciones; el adaptador LoRA añade una fracción mínima. La model card exige GPU NVIDIA compatible con PyTorch y bitsandbytes.
- GPU recomendadas: no se especifican. Por tamaño, cabría en GPUs consumer con 4-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y en GPUs de datacenter como A100 o H100 para lotes grandes.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM en fp16, aunque no se aporta medición directa.
- Opciones de despliegue: PEFT con PyTorch (script incluido `recargar_modelo.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser un encoder de clasificación de tokens estas herramientas de generación no son el camino natural.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XLMR-CoNLL2002-bs32-QLoRA | Adaptador LoRA sobre XLM-RoBERTa-large (~560 M base) | 128 tokens | NER español (PER, ORG, LOC, MISC) | No disponible | Hugging Face (30 descargas, 0 likes) |
| XLM-RoBERTa-large (base) | ~560 M | 512 tokens | Representaciones multilingües; requiere fine-tuning para NER | No disponible en la información | Hugging Face (FacebookAI) |
| BETO (BERT en español) | ~110 M | 512 tokens | NER y clasificación en español tras fine-tuning | No disponible en la información | Hugging Face |
| Modelos NER CoNLL2002 en español del hub | Variable | Variable | NER español | Variable | Hugging Face |

La comparativa se limita a alternativas de la misma categoría (encoders en español para NER); no se dispone de métricas de esos modelos en la información proporcionada para contrastar F1 de forma directa.

## Limitaciones y advertencias

- Ventana de contexto de 128 tokens: los documentos más largos deben segmentarse, lo que puede partir entidades en los límites de fragmento.
- Entrenado únicamente sobre CoNLL2002 en español; el rendimiento fuera de dominio (texto clínico, jurídico, coloquial) no está evaluado.
- Riesgo de alucinación de entidades: como todo clasificador de tokens, puede etiquetar falsos positivos en textos ambiguos o con nombres propios poco frecuentes; no se reportan análisis de errores.
- Sesgos: no se documentan sesgos demográficos, geográficos ni de género; el corpus de noticias puede sobrerrepresentar entidades de actualidad.
- Licencia no disponible: no se puede confirmar el uso comercial ni las obligaciones de atribución; conviene verificar la licencia del modelo base (XLM-RoBERTa) y del corpus CoNLL2002 antes de producción.
- Es un adaptador PEFT, no un modelo autónomo: requiere cargar el backbone FacebookAI/xlm-roberta-large y las dependencias de `requirements.txt` (PyTorch, bitsandbytes, PEFT).
- Repositorio con muy poca tracción (30 descargas, 0 likes) y sin documentación de evaluación externa; tratar los resultados como no replicados de forma independiente.
- La model card no detalla la composición exacta del dataset ni el procedimiento de alineación de subtokens más allá de la exclusión de posiciones -100.

## Enlaces

- Hugging Face: https://huggingface.co/Alejo11931/XLMR-CoNLL2002-bs32-QLoRA
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
