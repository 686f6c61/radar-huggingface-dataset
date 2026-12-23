# nagisanzeninz/Qwen3-8B-Nagi-GGUF

## Resumen

Qwen3-8B-Nagi-GGUF es una cuantización GGUF de 3 bits del modelo base Qwen/Qwen3-8B, publicada por el usuario nagisanzeninz. No es un modelo nuevo, sino una recompilación del Qwen3-8B original en formato `IQ3_XXS` de llama.cpp, con una modificación metodológica concreta: la matriz de importancia (imatrix) empleada para calibrar la cuantización no se construye solo con texto off-policy de FineWeb-Edu, sino con una mezcla 50/50 de 32 fragmentos de FineWeb-Edu y 32 fragmentos de auto-generación del propio modelo profesor en FP16 (self-rollout on-policy).

El modelo ocupa 3.213,54 MB exactos (3,2853 BPW), con 8.190.735.360 parámetros en el modelo base, y se distribuye bajo licencia Apache 2.0. Su relevancia radica en que, según el autor, mantiene el mismo tamaño de fichero y el mismo formato GGUF estándar de llama.cpp, pero mejora la precisión en razonamiento matemático (+2,55 puntos porcentuales de media entre GSM8K y MATH-500) y mantiene un 100 % de cumplimiento en JSON estricto, sin requerir cambios en el formato de pesos.

El objetivo declarado es demostrar que la calibración on-policy de la imatrix puede mejorar cuantizaciones de 3 bits sin coste adicional de almacenamiento ni cambios de compatibilidad, algo relevante para despliegues en hardware con VRAM limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (modelo base Qwen/Qwen3-8B) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | IQ3_XXS (3 bits, 3,2853 BPW) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base Qwen/Qwen3-8B, cuyos detalles arquitectónicos (número de capas, cabezas de atención, dimensión de embeddings) no se especifican en la información disponible. Lo que se documenta es el proceso de cuantización: se genera una imatrix con un presupuesto de 64 fragmentos de 512 tokens, repartidos en 32 fragmentos de FineWeb-Edu (texto off-policy) y 32 fragmentos de self-rollout generados por el modelo profesor en FP16 (on-policy). El autor indica que esta mezcla tiene un 0 % de solapamiento con los conjuntos de test y plantillas de evaluación.

El proceso no introduce cambios en el formato GGUF ni en el tamaño del fichero respecto a una cuantización IQ3_XXS estándar calibrada solo con FineWeb-Edu: ambos pesan 3.213,54 MB. La innovación se limita a la selección de datos de calibración de la imatrix, etiquetada como "shq-opkl" (on-policy KL) en el repositorio del autor.

## Capacidades

- Generación de texto conversacional en el formato estándar de llama.cpp.
- Razonamiento matemático evaluado en GSM8K y MATH-500 con resultados reportados por el autor.
- Cumplimiento de JSON estricto reportado al 100,0 % en el conjunto de 200 pruebas del autor.
- Compatibilidad con `llama-server`, Ollama y LM Studio mediante el comando documentado.
- Modo thinking del modelo base Qwen3 (desactivado en las evaluaciones del autor con `enable_thinking=False`), aunque la información disponible no detalla su comportamiento en esta cuantización.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información proporcionada.

## Casos de uso

- Despliegue local en equipos con VRAM limitada: al ocupar 3.213,54 MB en disco y ser una cuantización de 3 bits, permite ejecutar un modelo de 8.190 millones de parámetros en GPUs de consumo con 6-8 GB de VRAM mediante llama.cpp u Ollama.
- Razonamiento matemático en entornos sin conexión: los resultados reportados (89,54 % en GSM8K y 59,80 % en MATH-500) lo hacen adecuado para asistencia en problemas aritméticos y de nivel escolar en entornos aislados.
- Generación de JSON estructurado en pipelines: el 100,0 % de cumplimiento en JSON estricto reportado por el autor permite usarlo en extracción de datos y salidas estructuradas donde el parseo fallido es costoso.
- Servidor de inferencia ligero con `llama-server`: el comando documentado (`llama-server -hf nagisanzeninz/Qwen3-8B-Nagi-GGUF:Nagi-IQ3_XXS -ngl 99 --port 8080`) permite levantar un endpoint compatible con la API de OpenAI en un solo paso.
- Experimentación en investigación sobre cuantización: el repositorio shq-opkl y el blog del autor documentan el método de calibración on-policy, útil para reproducir o extender el enfoque a otros modelos.
- Integración en LM Studio u Ollama para prototipado conversacional: el formato GGUF estándar permite cargarlo directamente en estas herramientas sin conversiones adicionales.

## Benchmarks y rendimiento

Los datos provienen del autor y se evaluaron con la misma build CUDA de llama.cpp (`temp=0.0`, `top_k=1`, `enable_thinking=False`) y el mismo presupuesto de imatrix de 64 x 512 tokens.

| Build (IQ3_XXS) | Tamaño | BPW | Fuente imatrix | GSM8K | MATH-500 | Media matemática | JSON estricto | Bucles |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| IQ3_XXS estándar (FineWeb-Edu) | 3.213,54 MB | 3,2853 | 64 fragmentos FineWeb | 86,43 % | 57,80 % | 72,12 % | 100,0 % | No disponible |
| Nagi-IQ3_XXS (este fichero) | 3.213,54 MB | 3,2853 | 32 FineWeb + 32 self-rollout | 89,54 % | 59,80 % | 74,67 % | 100,0 % | 3,08 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4,5 GB para los pesos en IQ3_XXS (3.213,54 MB) más la caché KV, cuyo tamaño depende de la longitud de contexto (no disponible).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; el autor usa `-ngl 99` (descarga completa en GPU) en una build CUDA de llama.cpp, sin especificar modelo de GPU.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más (por ejemplo, RTX 3060, RTX 4060, RTX 2070), asumiendo contextos moderados.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama y LM Studio, según el comando documentado.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-Nagi-GGUF (IQ3_XXS) | 8.190.735.360 | No disponible | GGUF | Apache 2.0 | 3.213,54 MB; imatrix on-policy |
| Qwen3-8B IQ3_XXS estándar | 8.190.735.360 | No disponible | GGUF | Apache 2.0 | 3.213,54 MB; imatrix FineWeb-Edu |
| Qwen/Qwen3-8B (FP16/BF16) | 8.190.735.360 | No disponible | safetensors | Apache 2.0 | Referencia sin cuantizar; mayor VRAM |

La comparativa se limita al propio modelo base y su cuantización estándar, ya que la información disponible no incluye otros modelos de la misma categoría.

## Limitaciones y advertencias

- Los benchmarks son auto-reportados por el autor y no se ha verificado su reproducibilidad de forma independiente.
- La cuantización a 3 bits (IQ3_XXS) introduce pérdida de precisión frente al modelo en FP16/BF16; los resultados reportados son inferiores a los del modelo completo, aunque la información disponible no incluye la comparación directa con FP16.
- Tasa de bucles del 3,08 % reportada en las evaluaciones del autor, lo que indica riesgo de repeticiones en generaciones largas.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento multilingüe en esta cuantización.
- No se documentan capacidades de tool calling, agentes, visión o audio en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B debe verificarse por separado por si tuviera condiciones adicionales no reflejadas en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/nagisanzeninz/Qwen3-8B-Nagi-GGUF
- Repositorio de investigación y código: https://github.com/nagisanzenin/shq-opkl
- Blog técnico del autor: https://nagisanzenin.github.io/shq-opkl/
- Discusión en llama.cpp: https://github.com/ggml-org/llama.cpp/discussions/35575
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
