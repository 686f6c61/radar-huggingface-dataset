# empero-ai/OpenFrontier-4B-Qwen3.5-SFT

## Resumen
OpenFrontier-4B-Qwen3.5-SFT es un ajuste fino supervisado (SFT) completo en bf16 del modelo Huihui-Qwen3.5-4B-abliterated, desarrollado por Empero (empero.org) sobre el dataset de razonamiento OpenFrontier-10K (aimar00/OpenFrontier-10K). Se trata de un experimento de investigación que aplica la receta recomendada por el dataset a un modelo de 4.539.265.536 parámetros (4B) de la arquitectura Qwen3.5, específicamente la ruta de texto de un modelo visión-lenguaje causal.

El modelo resuelve una pregunta experimental: qué efecto real tiene un dataset de razonamiento viral sobre un modelo pequeño. El resultado es contraintuitivo: el checkpoint SFT es notablemente peor en matemáticas que su modelo fuente (333 aciertos frente a 449 en los 500 problemas de MATH-500 con los ajustes de muestreo recomendados por Qwen), pero destaca por su brevedad (mediana de 1.205 tokens frente a 6.116 del modelo fuente) y por su tasa de finalización.

Es relevante ahora porque documenta con rigor estadístico (pruebas de significancia) que el entrenamiento sobre el dataset completo empeora el modelo, y que filtrar los ejemplos con razonamiento incompleto mejora los resultados de SFT de 49 a 81 aciertos sobre 128. Además, el modelo base está "abliterated" (rechazos eliminados) y no se ha añadido entrenamiento de seguridad, por lo que se trata de un artefacto estrictamente de investigación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (ruta de texto de un modelo visión-lenguaje Qwen3.5) |
| Parametros totales | 4.539.265.536 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens de forma nativa (probado hasta 32.768 tokens en respuestas) |
| Tipos de cuantizacion | bf16 safetensors; versiones GGUF disponibles en repo separado |
| Idiomas soportados | inglés (en) |
| Licencia | empero-research-license-1.0 (licencia de investigación, archivo LICENSE) |
| Formato de pesos | safetensors (transformers), GGUF en repo aparte |

## Arquitectura y entrenamiento
El modelo parte de huihui-ai/Huihui-Qwen3.5-4B-abliterated (revisión 5581467dfd52), que deriva de Qwen/Qwen3.5-4B. Es un transformer causal con 4.539.265.536 parámetros, ventana de contexto nativa de 262.144 tokens y una torre de visión congelada durante el entrenamiento (por lo que la entrada de imágenes se comporta como en el modelo fuente; sólo se evaluó texto).

El entrenamiento consistió en un ajuste fino completo (full fine-tune, sin adaptadores) mediante SFT sobre OpenFrontier-10K, el dataset de razonamiento que se viralizó pocos días después de su publicación el 23 de diciembre de 2026. Empero filtró el dataset para entrenar sólo con los ejemplos cuyo razonamiento indica "etiquetas think" completas (aquellos que muestran su trabajo). Este filtrado elevó los aciertos de SFT de 49 a 81 sobre 128 problemas (p < 0.001). Como control experimentaron con SFT sobre 1.733 ejemplos aleatorios, obteniendo 298 sobre 500 frente a 311 de los seleccionados (p = 0.26), por lo que la mejora principal proviene de entrenar con mucho menos del dataset completo. No se implementaron innovaciones como decodificación especulativa ni atención lineal.

## Capacidades
- Generación de texto y razonamiento de cadena de pensamiento con etiquetas think, entrenado explícitamente con ejemplos que muestran el proceso de razonamiento.
- Razonamiento matemático: alcanza 333/500 en MATH-500 con los ajustes del autor y 81/128 con 8.192 tokens de límite, con una tasa de finalización del 82-83%.
- Generación de respuestas extremadamente breves y directas (mediana de 1.205 tokens por respuesta en MATH-500).
- Soporte multilingüe limitado al inglés.
- Capacidad nominativa de entrada de imagen (image-text-to-text) heredada del modelo base, aunque la torre de visión está congelada y no se ha evaluado el comportamiento visual.
- Sin entrenamiento de tool calling, function calling ni uso de agentes documentado.
- Modelo abliterated: los rechazos se eliminaron de la variante huihui, pero no se aplicó entrenamiento de seguridad posterior.

## Casos de uso
- Análisis experimental de datasets de razonamiento: instalar el modelo como checkpoint de referencia para reproducir los resultados de Empero y comparar muestreo de bajo coste frente al modelo fuente en tareas que requieran respuestas concisas.
- Benchmark de investigación sobre sobreajuste a datasets sintéticos: usar el par modelo fuente + este SFT para cuantificar la degradación en matemáticas (449 → 333 sobre 500 problemas) y estudiar el efecto de filtros de calidad.
- Generación de resúmenes matemáticos concisos: cuando se necesita la respuesta final sin cadena de razonamiento extensa, los 1.205 tokens medianos frente a los 6.116 del modelo fuente minimizan el coste de tokens por consulta.
- Evaluación de modelos abliterated en entornos de laboratorio: servir como referencia para estudiar el comportamiento de pesos sin rechazos frente a variantes con salvaguardas, siempre dentro de un entorno aislado.
- Prototipado de agentes ligeros de razonamiento de un paso: el modelo corre en vLLM con bf16 y ofrece latencia baja gracias a la brevedad de las salidas, útil para validaciones internas de pipeline.
- Investigación académica sobre SFT, DPO y GRPO: comparar los checkpoints hermanos (SFT, DPO, GRPO) para estudiar qué fases aportan mejoras medibles; Empero observa que DPO y GRPO no añadieron nada mensurable (81 → 79 → 79).
- Reproducción de métricas de evaluación: servir como caso de estudio en auditorías de paper sobre cómo los parámetros de muestreo alteran las conclusiones (el modelo fuente sube de 56 a 449 aciertos al usar la configuración recomendada).

## Benchmarks y rendimiento

Resultados medidos por Empero el 26 de diciembre de 2026 sobre los 500 problemas de MATH-500, una muestra por problema, límite de 32.768 tokens y ejecución en vLLM:

| Checkpoint | Ajustes | Aciertos | Finalizados | Aciertos si finaliza | Tokens medianos |
|---|---|---:|---:|---:|---:|
| Modelo fuente | Recomendados por Qwen | 449 | 478 | 94% | 6.116 |
| Modelo fuente | Ajustes de Empero | 287 | 295 | 97% | 12.004 |
| OpenFrontier-4B-Qwen3.5-SFT | Ajustes de Empero | 333 | 399 | 83% | 1.205 |
| OpenFrontier-4B-Qwen3.5-SFT | Recomendados por Qwen | 239 | 496 | 48% | 1.661 |

Ajustes recomendados por Qwen: `temperature=1.0, top_p=0.95, top_k=20, presence_penalty=1.5`. Ajustes de Empero: `temperature=0.6, top_p=0.95, top_k=50`.

Resultados sobre 128 problemas de MATH-500, límite de 8.192 tokens, ajustes de Empero (`temperature=0.6, top_p=0.95, top_k=50`):

| Checkpoint | Aciertos | Finalizados | Aciertos si finaliza | Tokens medianos |
|---|---:|---:|---:|---:|
| Modelo fuente | 56 | 56 | 100% | 8.192 |
| OpenFrontier-4B-Qwen3.5-SFT | 81 | 99 | 82% | 1.251 |
| OpenFrontier-4B-Qwen3.5-DPO | 79 | 100 | 79% | 1.177 |
| OpenFrontier-4B-Qwen3.5-GRPO | 79 | 103 | 77% | 1.276 |
| Dataset completo, tras SFT (no publicado) | 49 | 114 | 43% | 337 |
| Dataset completo, tras DPO (no publicado) | 54 | 121 | 45% | 322 |
| Dataset completo, tras GRPO (no publicado) | 47 | 118 | 40% | 348 |
| Control: SFT con 1.733 ejemplos aleatorios (no publicado) | 75 | 110 | 68% | 778 |

## Requisitos de hardware
- VRAM estimada en bf16: aproximadamente 9,1 GB para los pesos (tamaño del repo) más caché KV; con 262.144 tokens de contexto nativo la caché KV puede crecer mucho y exigir decenas de GB adicionales, por lo que conviene limitar el contexto si no se dispone de GPU de gama alta.
- GPU recomendadas: A100 80 GB o H100 para trabajar con contextos largos o en serving vLLM con varias réplicas; RTX 4090 (24 GB) es suficiente para bf16 con ventanas moderadas de 4.000-16.000 tokens.
- Cabe en GPU de consumo: sí; con bf16 en RTX 4090 de 24 GB de forma holgada para prompts moderados, y en tarjetas de 16 GB o 12 GB mediante cuantización GGUF (int8, Q4).
- Opciones de despliegue: vLLM (configuración usada en la evaluación de Empero), transformers con soporte de arquitectura Qwen3.5, llama.cpp/Ollama mediante los archivos GGUF del repo OpenFrontier-4B-Qwen3.5-SFT-GGUF.
- Latencia y throughput: no disponible de forma explícita; la mediana de 1.205 tokens por respuesta sugiere un coste de generación bajo respecto al modelo fuente (6.116 tokens). El modelo fuente con sus ajustes tarda más porque genera más tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 (500) | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Qwen3.5-4B (base original) | 4B | 262.144 | no disponible en la info; su variante abliterated obtiene 449 con ajustes Qwen | no disponible en la info | Hugging Face (Qwen) |
| Huihui-Qwen3.5-4B-abliterated (fuente) | 4B | 262.144 | 449 con ajustes Qwen; 287 con ajustes de Empero | no disponible en la info | Hugging Face (huihui-ai) |
| OpenFrontier-4B-Qwen3.5-SFT (este) | 4,539M | 262.144 | 333 con ajustes de Empero; 239 con ajustes Qwen | empero-research-license-1.0 | Hugging Face (empero-ai) |
| OpenFrontier-4B-Qwen3.5-DPO | 4,539M | 262.144 | 79/128 (equivale a 333/500 aprox.) | empero-research-license-1.0 | Hugging Face (empero-ai) |
| OpenFrontier-4B-Qwen3.5-GRPO | 4,539M | 262.144 | 79/128 | empero-research-license-1.0 | Hugging Face (empero-ai) |

## Limitaciones y advertencias
- Es un modelo de investigación: el modelo fuente fue "abliterated" (se eliminaron los rechazos) y no se añadió entrenamiento de seguridad. No debe desplegarse sin evaluación y salvaguardas propios.
- Rendimiento matemático significativamente inferior al modelo fuente (333 frente a 449 sobre 500 problemas, p < 0.001). Para matemáticas, Empero recomienda usar el modelo fuente.
- Solo idioma inglés; no se reportan capacidades multilingües.
- El entrenamiento se hizo solo con texto; la torre de visión permanece congelada y no se evaluó la entrada de imágenes (el pipeline se anuncia como image-text-to-text).
- Riesgo de alucinación presente como en cualquier modelo de 4B sin mitigación adicional; la tasa de aciertos condicionada a finalizar es del 82-83%, inferior al 94% del modelo fuente.
- La licencia empero-research-license-1.0 es restrictiva; revisar el archivo LICENSE antes de cualquier uso comercial.
- Muchos de los resultados comparativos se obtuvieron con ajustes de muestreo del autor que subestiman al modelo fuente; comparaciones directas pueden ser engañosas.
- No hay evaluación de tool calling ni de comportamiento en agentes.
- El contexto nativo de 262.144 tokens es una especificación del modelo base y no se ha validado experimentalmente; sólo se probaron respuestas de hasta 32.768 tokens.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-SFT
- Versión GGUF: https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-SFT-GGUF
- Modelo DPO: https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-DPO
- Modelo DPO GGUF: https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-DPO-GGUF
- Modelo GRPO: https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-GRPO
- Modelo GRPO GGUF: https://huggingface.co/empero-ai/OpenFrontier-4B-Qwen3.5-GRPO-GGUF
- Modelo fuente (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3.5-4B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset OpenFrontier-10K: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Organización Empero: https://empero.org
