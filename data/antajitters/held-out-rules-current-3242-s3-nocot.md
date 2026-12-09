# Antajitters/held-out-rules-current-3242-s3-nocot

## Resumen

Held-out-rules-current-3242-s3-nocot es un adaptador PEFT/LoRA, no un modelo independiente, desarrollado por el usuario Antajitters. Se construye sobre Llama 3.2 3B Instruct (en la variante cuantizada a 4 bits de Unsloth) y está afinado para una tarea muy concreta: responder preguntas sobre un grafo de conocimiento del dominio energético cuando se le proporcionan hasta 60 hechos incompletos del grafo, con los hechos que constituyen la prueba eliminados deliberadamente. El objetivo del experimento es estudiar la generalización ante reglas retenidas (held-out rules) y la fidelidad del razonamiento generado.

La variante "No-CoT" se ha supervisado para emitir directamente la respuesta final, sin cadena de pensamiento intermedia. Esto la distingue de su variante hermana con CoT, y permite medir la diferencia de rendimiento entre ambos enfoques. El adaptador es de uso exclusivamente investigador y no está pensado como asistente general ni como fuente de asesoramiento factual.

El modelo base es un transformer decoder-only de 3.000 millones de parámetros con una ventana de contexto nativa de 128.000 tokens en Llama 3.2, aunque el entrenamiento del adaptador se realizó con una longitud máxima de secuencia de 8.192 tokens. El adaptador ocupa 0,1 GB y se distribuye bajo la licencia Llama 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) con adaptador LoRA |
| Parametros totales | 3.000 millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; 8.192 tokens de longitud máxima de secuencia en entrenamiento |
| Tipos de cuantizacion | QLoRA 4-bit (entrenamiento); el adaptador en safetensors se puede aplicar sobre el base en 4-bit, 8-bit o fp16 |
| Idiomas soportados | inglés (en) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en formato bnb-4bit |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA de 4 bits con supervisión (SFT) sobre el modelo base cuantizado de Unsloth. La configuración LoRA emplea rango 16, alpha 32 y dropout 0,05, y se aplica a los módulos de proyección q, k, v, o, gate, up y down. El entrenamiento consta de 3 épocas con semilla 42, una longitud máxima de secuencia de 8.192 tokens y un tiempo registrado de 2,77 horas. El conjunto de datos se divide en 4.190 filas de entrenamiento, 500 de validación y 1.172 de test.

La tarea de entrenamiento es la configuración S3 del experimento: se presenta una pregunta junto con hasta 60 hechos cercanos del grafo de conocimiento, habiendo eliminado los hechos que constituyen la prueba. En la variante No-CoT, el asistente se supervisa para emitir directamente la respuesta final sin objetivo de cadena de pensamiento. No se documenta el uso de RLHF ni DPO; se trata de SFT puro sobre un dataset específico del experimento. El código fuente y las salidas completas del experimento están disponibles en el repositorio de GitHub del autor.

## Capacidades

- Generación de respuestas finales sobre preguntas de dominio energético a partir de hechos de un grafo de conocimiento.
- Razonamiento sobre conjuntos de hechos incompletos con reglas retenidas (held-out rules).
- Respuesta directa sin cadena de pensamiento (variante No-CoT).
- Formato de chat compatible con la plantilla de Llama 3.2 Instruct.
- Capacidad multilingüe limitada al inglés.
- No soporta tool calling ni function calling de forma específica.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No dispone de visión, audio ni modo thinking.

## Casos de uso

- Investigación sobre generalización ante reglas retenidas: el adaptador sirve para medir hasta qué punto un modelo pequeño puede aplicar reglas no vistas durante el entrenamiento sobre hechos de un grafo, usando la configuración S3 como banco de pruebas controlado.
- Estudio de fidelidad del razonamiento: al comparar esta variante No-CoT con su equivalente CoT se puede analizar si la cadena de pensamiento aporta ganancia real o solo es post-hoc, con métricas como Hits@Hard, F1 macro y precisión macro.
- Evaluación de uso de contexto en grafos de conocimiento: el modelo está entrenado para operar con hasta 60 hechos cercanos, lo que permite analizar cómo degrada su precisión al aumentar el ruido contextual.
- Reproducción de experimentos académicos: el adaptador, junto con los archivos `evaluation_results.json` y `training_summary.json`, facilita replicar los resultados del artículo o del repositorio de origen.
- Filtrado de reglas en dominios técnicos: como prueba de concepto, se puede adaptar el esquema para filtrar reglas aplicables en dominios como normativa energética, mantenimiento industrial o diagnosis de fallos.
- Comparación de metodologías de ajuste: sirve como referencia para estudiar el impacto de QLoRA con rango 16 sobre un modelo de 3B en tareas de razonamiento estructurado con contexto largo.
- Docencia y formación: útil para demostrar en cursos de IA las diferencias entre SFT con y sin CoT, y las limitaciones de los adaptadores LoRA frente a modelos generalistas.

## Benchmarks y rendimiento

El autor publica resultados sobre el conjunto de test retenido de 1.172 ejemplos. Las métricas se calculan sobre la respuesta final.

| Metrica | No-CoT |
|---|---:|
| Hits@Hard | 63,57 % |
| F1 macro | 68,84 % |
| Exact-set accuracy | 57,34 % |
| Precision macro | 71,48 % |

El autor reporta además las diferencias medidas de CoT menos No-CoT en este mismo setup: Hits@Hard +4,78 %, F1 +3,54 %, accuracy +2,99 % y precisión +3,05 %. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en cuantización 4-bit, 4-5 GB en 8-bit y 6-7 GB en fp16 para el modelo base de 3B junto con el adaptador.
- GPU recomendadas: cualquier GPU consumer con al menos 6 GB de VRAM para 4-bit (RTX 3060, RTX 4060, RTX 4070); para fp16 se recomienda RTX 4090, A10, L4 o superiores.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB o superior en 4-bit y 8-bit; en fp16 requiere al menos 8 GB.
- Opciones de despliegue: transformers + PEFT (carga documentada por el autor), vLLM tras fusionar el adaptador, llama.cpp tras conversión a GGUF, Ollama tras conversión, TGI tras fusionar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| held-out-rules-current-3242-s3-nocot | 3B (base) + LoRA | 8.192 en entrenamiento; 128k en base | Adaptador PEFT/LoRA | llama3.2 | Hugging Face |
| Llama 3.2 3B Instruct | 3B | 128k | Modelo completo | llama3.2 | Hugging Face, amplia adopción |
| Qwen2.5 3B Instruct | 3B | 32k | Modelo completo | Apache 2.0 | Hugging Face |
| Phi-3.5-mini Instruct | 3,8B | 128k | Modelo completo | MIT | Hugging Face |

La comparación con modelos generalistas no es directa: este adaptador está especializado en una tarea de filtrado de reglas sobre grafos de conocimiento y no pretende competir en benchmarks generales como MMLU o HumanEval. Su interés es metodológico y experimental.

## Limitaciones y advertencias

- Los resultados son específicos del split Current-3242 y del formato de prompt empaquetado; no demuestran capacidad de razonamiento general.
- Las cadenas de pensamiento generadas son salidas post-hoc y no se garantiza que sean fieles, incluso cuando la respuesta final es correcta.
- Las puntuaciones de fidelidad se basan en un juez GPT automático y pueden contener errores del evaluador.
- En el setup S1 no hay hechos visibles en el prompt, por lo que la fidelidad al contexto queda indefinida.
- El adaptador hereda las limitaciones, la licencia y los requisitos de uso aceptable de Llama 3.2, incluida la política de uso comercial de Meta.
- El modelo solo soporta inglés; no se ha entrenado para otros idiomas.
- No es un asistente de propósito general ni una fuente de asesoramiento factual; no debe usarse en producción como sistema de recomendación energética.
- Riesgo de alucinación en hechos no cubiertos por el grafo, especialmente fuera del dominio de entrenamiento.
- El adaptador no ha sido evaluado frente a sesgos demográficos ni de otro tipo en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Antajitters/held-out-rules-current-3242-s3-nocot
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit
- Repositorio del experimento: https://github.com/jeanpetitY/held-out-rules/tree/tib-rule-filtering-experiments
- Documentación de Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- PEFT: https://huggingface.co/docs/peft
