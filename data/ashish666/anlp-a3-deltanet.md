# Ashish666/anlp-a3-deltanet

## Resumen

anlp-a3-deltanet es un modelo de investigación a pequeña escala desarrollado por el usuario Ashish666 en el contexto de la asignatura ANLP (Assignment 3, Parte A). Se trata de un modelo a nivel de carácter (character-level) entrenado para la tarea de descifrado de cifrados (cipher decryption), es decir, reconstruir texto plano a partir de texto cifrado. El modelo emplea una arquitectura deltanet, una variante de las arquitecturas de espacio de estados (SSM) relacionada con Mamba, con 6 capas y 4.726.144 parámetros totales.

El modelo es relevante únicamente como artefacto académico y de experimentación: no es un modelo de propósito general, no está pensado para producción y sus métricas de calidad son muy bajas (precisión a nivel de carácter del 17,4 % y exact match de solo el 2,66 %). Aun así, resulta interesante como ejemplo de aplicación de arquitecturas SSM tipo deltanet a una tarea simbólica concreta con un presupuesto de parámetros muy reducido.

La información pública disponible es escasa: no se especifican licencia, idiomas soportados, pipeline ni detalles del dataset de entrenamiento. El repositorio ocupa 0,0 GB según Hugging Face, lo que es coherente con un modelo de menos de 5 millones de parámetros en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | deltanet (SSM, familia Mamba), 6 capas |
| Parámetros totales | 4.726.144 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (métricas calculadas con secuencias de 1024 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura deltanet con 6 capas, una familia de modelos de espacio de estados (SSM) que comparte fundamentos con Mamba y que se caracteriza por un mecanismo de actualización selectiva del estado. El cómputo hacia delante reportado para secuencias de 1024 tokens es de 11.305.746.428 FLOPs (flops_fwd_1024), lo que da una idea del coste computacional por inferencia. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO.

La tarea es de descifrado a nivel de carácter: el modelo recibe texto cifrado y debe producir el texto plano correspondiente. Las métricas publicadas (loss de test de 2,5084, CER de 0,8260, Levenshtein normalizado de 0,7032) indican que el modelo no ha aprendido de forma sólida la transformación, más allá de mantener la longitud de la secuencia (length_match = 1,0000). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal más allá de lo inherente a deltanet.

## Capacidades

- Descifrado de texto a nivel de carácter para el cifrado concreto del conjunto de datos de la asignatura.
- Generación de secuencias de salida con la misma longitud que la entrada (length_match = 1,0000 en test).
- Modelado de dependencias secuenciales mediante estado recurrente (SSM), sin mecanismo de atención clásico.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo opera sobre caracteres, no sobre tokens lingüísticos.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Experimentación académica en arquitecturas SSM: sirve como referencia reproducible para comparar deltanet frente a transformers en tareas simbólicas de secuencia a secuencia con presupuesto reducido de parámetros.
- Estudio de descifrado a nivel de carácter: permite analizar hasta qué punto un SSM de 6 capas y menos de 5 millones de parámetros puede aprender una sustitución o transposición, midiendo CER y Levenshtein.
- Docencia y prácticas de ANLP: el modelo y sus métricas (loss 2,5084, exact match 0,0266) son útiles como caso de estudio de un entrenamiento insuficiente o de una tarea difícil.
- Benchmark de eficiencia de memoria: con un pico de 0,6945 GB en test, es adecuado para probar pipelines de inferencia en entornos con recursos muy limitados, como portátiles o CPUs.
- Pruebas de integración con PyTorch y safetensors: al ser un checkpoint pequeño, sirve para validar flujos de carga, serialización y evaluación automática.
- Comparación de familias SSM (Mamba, deltanet) en tareas de transformación de cadenas: útil para investigación sobre inductive biases de arquitecturas recurrentes lineales.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjunto de test de la asignatura):

| Métrica | Valor |
|---|---|
| test_loss | 2,5084 |
| test_char_accuracy | 0,1740 |
| test_word_accuracy | 0,0037 |
| test_precision | 0,7294 |
| test_recall | 0,0428 |
| test_f1 | 0,0222 |
| test_precision_micro | 0,1740 |
| test_recall_micro | 0,1740 |
| test_f1_micro | 0,1740 |
| test_levenshtein_mean | 734,4181 |
| test_levenshtein_norm_mean | 0,7032 |
| test_cer | 0,8260 |
| test_exact_match | 0,0266 |
| test_length_match | 1,0000 |
| test_infer_seconds | 10,7991 |
| test_peak_mem_gb | 0,6945 |
| flops_fwd_1024 | 11.305.746.428 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa; el propio autor reporta un pico de 0,6945 GB durante la evaluación.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; no requiere A100 ni H100. Una GTX 1650, RTX 3050 o incluso una iGPU moderna son suficientes.
- Cabe holgadamente en GPU de consumo y en CPU; también es viable en entornos sin GPU.
- Opciones de despliegue: carga directa con PyTorch y safetensors; no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI, dado que la arquitectura deltanet no es estándar en esos motores.
- Latencia y throughput: el autor reporta 10,7991 segundos para la inferencia completa del conjunto de test, aunque no se especifica el tamaño del conjunto ni el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anlp-a3-deltanet | 4,73 M | no disponible | Descifrado character-level | no disponible | Hugging Face |
| Mamba (versiones pequeñas) | desde ~130 M | hasta 2K-8K tokens | Lenguaje general | Apache 2.0 | Hugging Face / GitHub |
| Transformers pequeños (p. ej. GPT-2 small) | 124 M | 1024 tokens | Lenguaje general | MIT | Hugging Face |

No se dispone de modelos comparables directamente en la misma tarea (descifrado character-level con deltanet) en la información proporcionada. La comparación con Mamba y GPT-2 small es solo orientativa por familia arquitectónica y escala.

## Limitaciones y advertencias

- Calidad muy baja para la tarea: exact match del 2,66 % y CER del 82,60 %; no es utilizable como descifrador fiable.
- Sesgos conocidos: no documentados; al ser un modelo de investigación sin datos de entrenamiento publicados, no es posible evaluar sesgos.
- Riesgo de alucinación: alto en el sentido de que produce salidas con la longitud correcta pero contenido mayoritariamente incorrecto.
- Limitaciones de contexto e idioma: no se especifica la ventana de contexto; el modelo opera a nivel de carácter y no está validado para ningún idioma natural concreto.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede asumir uso comercial permitido; debe contactarse con el autor antes de cualquier uso más allá de la investigación.
- Caveat para producción: no usar en producción; es un artefacto académico sin pipeline declarado, sin idiomas soportados y con métricas que indican un ajuste deficiente.
- La arquitectura deltanet no cuenta con soporte amplio en motores de inferencia estándar, lo que complica su despliegue fuera de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ashish666/anlp-a3-deltanet
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
