# asm3515/bert-base-uncased-agnews-lora-r2

## Resumen

`asm3515/bert-base-uncased-agnews-lora-r2` es un adaptador LoRA de rango 2 montado sobre el modelo base `google-bert/bert-base-uncased` de Google, publicado por Ajinkya Shekhar More (asm3515) como parte de su tesis de máster en la Universidad de Purdue. El adaptador convierte el encoder BERT en un clasificador de cuatro clases (World, Sports, Business y Sci/Tech) para el conjunto de datos AG News, que contiene titulares y sumarios de noticias en inglés.

El modelo resuelve un problema acotado de clasificación de texto: asignar una de cuatro categorías temáticas a titulares y resúmenes periodísticos. Su relevancia no radica en el rendimiento bruto (la tarea AG News está ampliamente resuelta), sino en el contexto de investigación en el que se enmarca: evaluar si el ajuste fino con parámetros eficientes (PEFT) introduce una vulnerabilidad adicional frente a ataques adversariales en comparación con el ajuste fino completo. El hallazgo principal del estudio es que los modelos ajustados con LoRA resisten de forma muy similar a los modelos ajustados por completo.

Arquitectónicamente es un transformer encoder BERT-base de 12 capas y 110 millones de parámetros, con una ventana de contexto de 512 tokens. El adaptador LoRA añade un número muy reducido de parámetros entrenables (rango 2, alpha 32) sobre las proyecciones `key`, `query` y `value` de la atención. El modelo está publicado con licencia Apache 2.0 y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base) con adaptador LoRA sobre las proyecciones key, query y value |
| Parametros totales | 110 millones (modelo base google-bert/bert-base-uncased); parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se carga en punto flotante; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); tambien exportable a modelo combinado mediante `merge_and_unload()` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 2 y alpha 32 con dropout 0,1, aplicado a las proyecciones `key`, `query` y `value` de `google-bert/bert-base-uncased`. Sobre el modelo base se instancia una cabeza de clasificación de secuencias con `num_labels=4`. El adaptador se publica como pesos PEFT en `safetensors`; la model card indica que se puede fusionar con el modelo base mediante `model.merge_and_unload()` para obtener un modelo independiente.

El entrenamiento se realizó sobre el conjunto `fancyzhx/ag_news` en inglés. La model card señala que los hiperparámetros individuales de esta ejecución concreta no se guardaron con el modelo, pero que la tesis del autor documenta como ajustes compartidos 3 épocas, tasa de aprendizaje 3e-5, tamaño de lote 32, optimizador AdamW y decaimiento de pesos de 0,01, indicando que las ejecuciones individuales pueden diferir. No se menciona uso de RLHF, DPO ni otras técnicas de alineación, lo cual es coherente con una tarea de clasificación supervisada. El trabajo de investigación comparó 54 pruebas cara a cara entre ajuste fino completo y LoRA: el ajuste completo ganó en 27, LoRA en 26 y hubo un empate.

## Capacidades

- Clasificación de texto multiclase en inglés con 4 etiquetas: `LABEL_0` = World, `LABEL_1` = Sports, `LABEL_2` = Business, `LABEL_3` = Sci/Tech.
- Procesamiento de titulares y sumarios de noticias de hasta 512 tokens (truncado a 512 en la evaluación publicada).
- Generación de embeddings contextuales reutilizables si se carga el encoder sin la cabeza de clasificación.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento tipo "thinking" ni de capacidades de visión o audio.
- Multilingüe: no; el modelo está entrenado y evaluado únicamente en inglés.

## Casos de uso

- Clasificación temática de titulares en un pipeline de agregación de noticias: el modelo recibe un titular y un sumario y devuelve una etiqueta entre World, Sports, Business y Sci/Tech, con una exactitud declarada del 92,3 % en AG News test.
- Etiquetado automático de un corpus histórico de noticias en inglés para tareas de análisis de tendencias o estudio de cobertura mediática por sección.
- Filtrado y enrutado de contenido en un sistema de gestión editorial: dado un titular en inglés, asignarlo a la sección correspondiente antes de la revisión humana.
- Clasificación de resúmenes de artículos en un buscador interno: usar el encoder BERT subyacente para obtener embeddings y la cabeza LoRA para categorizar documentos cortos en inglés.
- Investigación sobre robustez adversarial: el modelo sirve como referencia reproducible para comparar ataques TextFooler, TextBugger y BAE contra adaptadores LoRA frente a ajustes finos completos.
- Base para experimentos de PEFT en docencia o investigación: es un ejemplo mínimo (rango 2) de cómo aplicar LoRA a una tarea de clasificación de texto con un coste de entrenamiento muy bajo.
- Evaluación comparativa de métodos de ajuste eficiente: al estar publicado el código de carga con `PeftModel`, se puede integrar en scripts que midan el impacto de distintas configuraciones LoRA sobre el mismo conjunto de datos.

## Benchmarks y rendimiento

| Conjunto | Ejemplos | Accuracy | Macro F1 | Verificado |
|---|---|---|---|---|
| AG News test | 7.600 | 0,9229 | 0,9227 | No (declarado por el autor) |

La model card indica que el resultado se midió sobre esta publicación en diciembre de 2026, usando el conjunto completo y truncando el texto a 512 tokens.

Resultados de ataques adversariales publicados en la tesis del autor (tasa de éxito del ataque; menor es mejor). La model card aclara que son resultados de la tesis sobre BERT con LoRA en AG News y que no se han vuelto a ejecutar sobre esta publicación exacta:

| Ataque | Tasa de éxito |
|---|---|
| TextFooler | 86,8 % |
| TextBugger | 56,5 % |
| BAE | 16,8 % |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base BERT-base en fp32 ocupa alrededor de 440 MB de pesos; en fp16 aproximadamente 220 MB. La memoria real dependerá del tamaño de lote y de la longitud de las secuencias (hasta 512 tokens).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM puede ejecutar la inferencia en fp16 con lotes pequeños. Funciona en GPU de consumo como GTX 1060, RTX 2060, RTX 3060 o superiores.
- Cabe en GPU de consumo: sí, en toda la gama media y alta; incluso puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`), y opcionalmente fusión con `merge_and_unload()` para usar solo `AutoModelForSequenceClassification`. También es desplegable mediante ONNX o TorchScript tras la fusión. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. El modelo es un encoder de 110 M de parámetros sin decodificación autorregresiva, por lo que la latencia esperable es baja, pero no se han publicado mediciones.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El modelo base `google-bert/bert-base-uncased` sí está identificado como referencia, pero no se proporcionan métricas de otras alternativas (por ejemplo, RoBERTa o DeBERTa ajustadas en AG News) en la información suministrada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| asm3515/bert-base-uncased-agnews-lora-r2 | 110 M (base) + LoRA rango 2 | 512 | Apache 2.0 | Hugging Face |
| google-bert/bert-base-uncased | 110 M | 512 | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Vulnerabilidad adversarial: la model card advierte explícitamente de que el modelo puede ser engañado con pequeños cambios de redacción. Las tasas de éxito del ataque llegan al 86,8 % con TextFooler y al 56,5 % con TextBugger. No debe usarse en entornos donde se espere manipulación intencionada sin protección adicional.
- Cobertura lingüística limitada: entrenado solo con titulares y sumarios de noticias en inglés; se espera un rendimiento inferior en otros idiomas o en textos de otra naturaleza.
- Sesgos: la model card indica que el modelo se construyó para investigación y no ha sido evaluado en cuanto a sesgos. No hay auditoría de equidad publicada.
- Riesgo de alucinación: no aplica como tal a una tarea de clasificación, pero el modelo puede producir etiquetas incorrectas con confianza alta ante entradas fuera de dominio o ambiguas.
- Contexto: las entradas se truncan a 512 tokens, por lo que textos más largos pierden información si no se preprocesan.
- Licencia: Apache 2.0 permite uso comercial, pero la model card insiste en que el modelo es de investigación y no se ha validado para producción.
- Parámetros de entrenamiento no persistentes: la model card advierte de que los ajustes hiperparámetros individuales de esta ejecución no se guardaron con el modelo, lo que dificulta reproducir exactamente el entrenamiento.
- Los resultados adversariales no se han re-ejecutado sobre esta publicación concreta, según indica el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asm3515/bert-base-uncased-agnews-lora-r2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Conjunto de datos AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Artículo IEEE SoutheastCon 2026: https://doi.org/10.1109/SoutheastCon63549.2026.11476532
- Tesis Purdue University 2025: https://doi.org/10.25394/PGS.29661128.v1
- Tablas de resultados (GitHub): https://github.com/Asm3515/masters-thesis-peft-adversarial-robustness
- Perfil del autor (GitHub): https://github.com/Asm3515
- Web del autor: https://www.theasmtheory.com
- LinkedIn del autor: https://linkedin.com/in/ajinkyasmore
