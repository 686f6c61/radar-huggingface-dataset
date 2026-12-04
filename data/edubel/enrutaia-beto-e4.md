# Edubel/enrutaia-beto-e4

## Resumen

EnrutaIA BETO E4 es un modelo de clasificación de texto en español obtenido mediante fine-tuning completo del modelo base `dccuchile/bert-base-spanish-wwm-uncased` (BETO). Lo desarrolla Edubel y su función es enrutar órdenes cortas dirigidas a un asistente virtual hacia uno de 18 dominios de intención (alarm, calendar, play, qa, entre otros). Se trata, por tanto, de un clasificador de intenciones (intent classification) de propósito específico, no de un modelo generativo.

Arquitectónicamente es un transformer encoder BERT base con 109.864.722 parámetros (aproximadamente 110 M), vocabulario español y enmascaramiento de palabras completas (whole word masking). El entrenamiento parte del corpus Amazon MASSIVE en su configuración española, con splits limpios y sin fugas de datos. El resultado reportado es un macro-F1 de 0,8877 en test, ligeramente por encima de un baseline TF-IDF con 0,8654.

Su relevancia práctica es acotada pero clara: es un componente ligero (repo de 0,4 GB) y desplegable en CPU para la capa de enrutado de un asistente conversacional en español. La licencia Apache 2.0 facilita su integración comercial, aunque el propio autor advierte que no está entrenado con trámites ni PQRS reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT base (whole word masking, uncased) |
| Parametros totales | 109.864.722 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite del modelo base); entrenamiento con max_length 32 |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantización estándar de PyTorch/ONNX no documentada por el autor) |
| Idiomas soportados | es (español de España) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT base estándar: 12 capas de encoder, atención multi-cabeza bidireccional y objetivo de masked language modeling preentrenado sobre corpus español. Sobre esa base, el autor realiza un fine-tuning completo (no adaptadores ni LoRA) para una tarea de clasificación de secuencia con 18 etiquetas de salida. Los hiperparámetros reportados son learning rate 3e-5, 4 épocas, semilla 42 y max_length 32, coherente con la naturaleza de las órdenes cortas de un asistente.

Los datos provienen de Amazon MASSIVE en español (copia `mteb/amazon_massive_intent`, config `es`), con splits limpios sin fugas (md5 del train `cc0ff7796f8e1d1df56862a9f708d521`). No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de destilación o decodificación especulativa; son irrelevantes en un clasificador discriminativo. La innovación técnica se limita al pipeline de limpieza de datos y a la validación con múltiples semillas (media de validación 0,8891 ± 0,0020 en 3 semillas), que aporta una estimación de estabilidad del entrenamiento.

## Capacidades

- Clasificación de texto en español en 18 dominios de intención para asistentes virtuales (alarm, calendar, play, qa, entre otros).
- Salida de una única etiqueta por texto (clasificación multiclase de etiqueta única).
- Procesamiento de órdenes cortas: el entrenamiento usa max_length 32, por lo que está optimizado para entradas breves.
- Funcionamiento sobre texto en minúsculas según las condiciones de entrenamiento documentadas.
- No soporta tool calling ni function calling: no es un modelo generativo.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al español; el modelo base BETO está preentrenado en español y el fine-tuning solo usa datos en español.

## Casos de uso

- Enrutado de intenciones en asistentes de voz o chat: el modelo recibe la transcripción corta del usuario y devuelve el dominio (alarm, calendar, play, qa…) para que el orquestador despache la petición al skill correspondiente. Su tamaño de 110 M y su latencia baja en CPU lo hacen adecuado como primera capa de un pipeline conversacional.
- Preclasificación en sistemas de comandos de domótica o dispositivos empotrados: al caber en CPU y ocupar 0,4 GB en disco, puede ejecutarse en local sin GPU para decidir si una orden va a temporizador, calendario o reproducción multimedia.
- Filtrado y triaje previo en pipelines de atención al cliente: como paso anterior a un LLM generativo, reduce el espacio de respuestas y el coste de inferencia al etiquetar la intención antes de invocar el modelo grande.
- Etiquetado automático de datasets de intenciones: útil para preanotar corpus de órdenes en español y revisar manualmente solo los casos de baja confianza, dado el macro-F1 de 0,8877 en test.
- Baseline reproducible para investigación en clasificación de intenciones en español: el autor publica el md5 del split y las semillas, lo que permite comparar nuevos enfoques contra un resultado estable (0,8891 ± 0,0020 en validación).
- Componente de enrutado en sistemas RAG o de agentes: clasificar la consulta en un dominio antes de seleccionar la base de conocimiento o la herramienta, siempre que las consultas sean cortas y del estilo de órdenes de asistente.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Macro-F1 validación | 0,8897 |
| Macro-F1 test | 0,8877 |
| Macro-F1 validación (media 3 semillas) | 0,8891 ± 0,0020 |
| Baseline TF-IDF (macro-F1) | 0,8654 |
| F1 test en dominio "general" (el más difícil) | 0,674 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo y no aplica a esas evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en fp32 (110 M de parámetros); en fp16 o int8 baja a unos 0,2-0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere A100 ni H100. Una RTX 4090 o una T4 están sobredimensionadas para esta carga.
- Cabe en cualquier GPU de consumo e incluso en CPU: el modelo es viable en portátiles y en dispositivos empotrados.
- Opciones de despliegue: PyTorch con `transformers` (pipeline de text-classification), exportación a ONNX Runtime, TorchScript o cuantización dinámica de PyTorch. No se documenta soporte específico para vLLM, llama.cpp ni Ollama, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño y la longitud de entrada (32 tokens) se espera latencia de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EnrutaIA BETO E4 | 109,9 M | 512 (entrenado a 32) | Clasificación de intenciones, 18 dominios, es | apache-2.0 | Hugging Face |
| dccuchile/bert-base-spanish-wwm-uncased (BETO) | ~110 M | 512 | Modelo base preentrenado, requiere fine-tuning | apache-2.0 | Hugging Face |
| Baseline TF-IDF del autor | no aplica | no aplica | Clasificación de intenciones, 18 dominios, es | no disponible | Referencia en la model card |

No se dispone de datos de benchmarks comparativos con otros clasificadores de intenciones en español en la información proporcionada; la única comparación documentada es frente al baseline TF-IDF (0,8877 frente a 0,8654 en macro-F1 de test).

## Limitaciones y advertencias

- Entrenado exclusivamente con órdenes a un asistente virtual (Amazon MASSIVE); no está validado para trámites, PQRS ni consultas administrativas reales.
- El dominio "general" es el más débil, con F1 de 0,674 en test, muy por debajo de la media.
- Espera textos en minúsculas; entradas con mayúsculas o formato distinto al de entrenamiento pueden degradar el rendimiento.
- Clasificación de etiqueta única: no admite múltiples intenciones simultáneas en un mismo texto.
- Español de España; el rendimiento en otras variantes dialectales no está documentado.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificación errónea en dominios ambiguos o entradas fuera de distribución.
- Sesgos conocidos: no documentados por el autor; el corpus Amazon MASSIVE puede reflejar sesgos de los datos de origen.
- Licencia Apache 2.0: permite uso comercial, pero el autor recomienda validar con datos del contexto real antes de desplegar en producción.
- Uso no previsto: clasificar PQRS reales de entidades sin una validación previa con datos de ese dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Edubel/enrutaia-beto-e4
- Repositorio de código y documentación: https://github.com/Edubel77/enrutaia
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-uncased
- Dataset Amazon MASSIVE (config es): https://huggingface.co/datasets/mteb/amazon_massive_intent
