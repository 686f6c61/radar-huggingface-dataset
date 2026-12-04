# a1056/Qwen2.5-1.5B-Instruct-AlignForge-DPO

## Resumen

Qwen2.5-1.5B-Instruct-AlignForge-DPO es un adaptador LoRA entrenado mediante QLoRA y optimización directa de preferencias (DPO) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Lo publica el usuario a1056 en Hugging Face como parte de un proyecto denominado AlignForge, orientado al alineamiento de modelos mediante técnicas de aprendizaje por preferencias. El adaptador se entrena sobre el conjunto de datos HuggingFaceH4/ultrafeedback_binarized, un corpus estándar de pares de respuestas preferidas y rechazadas para ajuste por preferencias.

El modelo hereda la arquitectura del transformer decoder-only de Qwen2.5 en su variante de 1.500 millones de parámetros, un tamaño pensado para inferencia en hardware modesto. El adaptador añade un conjunto reducido de pesos entrenables (rango 16, alpha 32) que se cargan sobre el modelo base con PEFT, de modo que no constituye un modelo autónomo sino un complemento del checkpoint original de Qwen.

Su relevancia es acotada: se trata de un artefacto experimental de alineamiento con cero descargas en el momento de la consulta, sin licencia declarada ni idiomas especificados. Resulta útil como referencia para quienes quieran reproducir un pipeline DPO ligero sobre Qwen2.5-1.5B o comparar el efecto del alineamiento por preferencias en un modelo pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, segun la documentacion oficial de Qwen) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; el adaptador se distribuye en safetensors y puede combinarse con el base en FP16, BF16 o cuantizaciones GGUF/AWQ del base |
| Idiomas soportados | no disponibles (heredados del modelo base Qwen2.5, multilingue) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA en precisión 4-bit NF4 sobre el modelo base Qwen2.5-1.5B-Instruct, con rango LoRA r=16 y lora_alpha=32. La optimización utiliza DPO con beta=0.1 y tasa de aprendizaje 5e-5, ejecutada en una NVIDIA Tesla T4. El conjunto de datos es HuggingFaceH4/ultrafeedback_binarized, que contiene pares de respuestas etiquetadas por preferencia y se emplea habitualmente para alineamiento por preferencias tras una fase de instrucción supervisada.

La innovación técnica es modesta: se trata de una receta estándar de DPO con QLoRA sobre un modelo pequeño ya instruido. No se documentan trucos adicionales como decodificación especulativa, atención lineal ni mezclas de expertos. El resultado es un adaptador ligero que modifica el comportamiento del base hacia las preferencias del dataset sin reentrenar el modelo completo.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del base Qwen2.5-1.5B-Instruct.
- Alineamiento por preferencias: el adaptador ajusta el estilo de respuesta hacia las respuestas preferidas en ultrafeedback_binarized.
- Soporte de tool calling y function calling: heredado del modelo base Qwen2.5-Instruct, que incluye plantillas para llamadas a funciones.
- Capacidades multilingües: heredadas del base, aunque no se declaran idiomas específicos en la ficha del adaptador.
- Razonamiento multi-paso y uso como agente: posible en la medida en que el base lo soporte, sin garantías adicionales por parte del adaptador.
- No se documentan capacidades de visión, audio ni modo thinking específicas para este adaptador.

## Casos de uso

- Experimentación en alineamiento: reproducir el pipeline QLoRA + DPO sobre Qwen2.5-1.5B para estudiar cómo cambia el estilo de respuesta respecto al base, usando el adaptador como punto de partida.
- Evaluación comparativa de DPO en modelos pequeños: medir la precisión de recompensa implícita (70,0 % reportada) frente a otras recetas de alineamiento en el mismo dataset.
- Generación de texto asistida en entornos con recursos limitados: al ser un adaptador sobre un modelo de 1,5B, puede desplegarse en GPU consumer combinándolo con el base cuantizado.
- Chatbot de dominio acotado: afinar aún más el adaptador con datos propios para tareas de atención al cliente sencillas, aprovechando la base instruida.
- Investigación sobre preferencias: analizar sesgos introducidos por ultrafeedback_binarized comparando respuestas del base y del adaptador.
- Prototipado de pipelines de RLHF: usar el adaptador como referencia en la construcción de flujos de entrenamiento con PEFT y TRL.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de validacion final | 0,525 |
| Precision de recompensa implicita DPO (vs. referencia) | 70,0 % |
| Conjunto de evaluacion | split de test reservado, n=100 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en FP16 requiere aproximadamente 3 GB de pesos; en 4-bit NF4 alrededor de 1 GB, más overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para FP16 con contexto moderado; una Tesla T4 (16 GB) fue suficiente para el entrenamiento QLoRA.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, e incluso en algunas integradas con cuantización agresiva.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; vLLM y TGI si se fusiona el adaptador con el base; llama.cpp u Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct-AlignForge-DPO | 1,5B + LoRA | no disponible (base: 32.768) | no disponible | Adaptador PEFT en HF |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Apache 2.0 (segun Qwen) | Modelo completo en HF |
| Llama-3.2-1B-Instruct | 1,2B | 128.000 | Llama 3.2 Community License | Modelo completo en HF |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 | Apache 2.0 | Modelo completo en HF |

La comparación directa con alternativas es limitada porque este artefacto es un adaptador y no un modelo autónomo; los datos de rendimiento de los competidores no se incluyen en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo completo: requiere cargar el base Qwen/Qwen2.5-1.5B-Instruct para funcionar.
- Licencia no declarada: no se puede asumir uso comercial sin verificar los términos del modelo base y del autor.
- Idiomas no especificados: el comportamiento multilingüe depende enteramente del base.
- Riesgo de alucinación inherente a modelos de 1,5B, agravado por el alineamiento con un dataset generalista como ultrafeedback_binarized.
- Sesgos potenciales introducidos por el dataset de preferencias, que no está filtrado para dominios específicos.
- Evaluación limitada a 100 ejemplos: la precisión de recompensa del 70,0 % tiene un margen de error amplio y no cubre benchmarks estándar.
- Cero descargas y un solo like en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.
- Sin pipeline declarado ni idiomas: la integración con frameworks de inferencia requiere pasos manuales de fusión del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/a1056/Qwen2.5-1.5B-Instruct-AlignForge-DPO
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
