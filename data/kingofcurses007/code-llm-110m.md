# kingofcurses007/code-llm-110m

## Resumen

`code-llm-110m` es un modelo de lenguaje especializado en código Python, desarrollado por el usuario kingofcurses007 (entrenamiento a cargo de KunalChavan245, según el repositorio vinculado) como un estudio controlado de entrenamiento desde cero. Se trata de un transformer decoder-only de 110,1 millones de parámetros (85,0 millones sin contar los embeddings) con 12 capas, anchura 768 y 12 cabezas de atención, entrenado en PyTorch puro con DDP sobre 8 GPU RTX 4090.

El objetivo declarado del proyecto no es producir un asistente de producción, sino responder a una pregunta de investigación: si una ley de escalado ajustada con 8 ejecuciones pequeñas (1,3M–26M de parámetros no-embedding) permite predecir la pérdida de validación de la ejecución principal de 110M. El resultado fue negativo: todas las predicciones (Chinchilla, Kaplan y estimación manual) resultaron demasiado optimistas, con un error de aproximadamente 0,57 nats frente a la pérdida real de 1,369.

El repositorio publica tres variantes: el modelo base preentrenado con unos 5.000 millones de tokens, la versión con SFT sobre unas 49.000 parejas instrucción/solución y la versión con refuerzo GRPO usando recompensas de tests unitarios sobre 762 problemas verificados. Su relevancia actual radica en que es un artefacto reproducible y auditado (tokenizador, datos, bucle de entrenamiento y evaluación hechos a mano) para estudiar mecánicas de escalado de modelos de código en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (RMSNorm pre-norm, RoPE, SwiGLU, sin sesgos, embeddings de entrada y salida atados) |
| Parametros totales | 110,1 millones (85,0 millones no-embedding) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (los pesos publicados están en bf16 safetensors) |
| Idiomas soportados | Código Python; docstrings y comentarios en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en bf16 (la cabeza de salida no se almacena porque está atada al embedding y el loader la vuelve a atar) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 12 capas, anchura 768, 12 cabezas de atención y vocabulario de 32.768 tokens, con normalización RMSNorm en configuración pre-norm, embeddings posicionales rotatorios (RoPE), MLP SwiGLU, ausencia de sesgos y pesos de entrada/salida atados. El tokenizador es un BPE a nivel de byte con regex de partición estilo GPT-4, entrenado específicamente sobre los datos propios del proyecto.

El preentrenamiento se realizó únicamente sobre Python con una mezcla definida: 70% de `codeparrot/codeparrot-clean` (Python de GitHub), 18% del corpus algorítmico de OpenCoder, 7% de `jinaai/code_exercises` y 5% de `codeparrot/github-jupyter-code-to-text`. El pipeline de datos incluye filtros de calidad, deduplicación exacta, deduplicación aproximada con MinHash/LSH (umbral 0,85) y descontaminación de n-gramas de 10 contra HumanEval y el conjunto de test de MBPP, quedando 4.250 millones de tokens tras la limpieza; la ejecución principal vio 5.000 millones de tokens (aproximadamente 1,18 épocas). El entrenamiento se hizo en 8 RTX 4090 con DDP, bf16, `torch.compile`, AdamW con tasa de aprendizaje 6e-4, warmup de 300 pasos y decaimiento coseno, 524.000 tokens por paso, 9.536 pasos, a unos 777.000 tokens/s y ~45% MFU durante aproximadamente 1,8 horas. Después se aplicaron SFT sobre unas 49.000 parejas instrucción/solución y GRPO con recompensas de pruebas unitarias sobre 762 problemas verificados.

## Capacidades

- Autocompletado y generación de funciones cortas en Python.
- Resolución de ejercicios de programación de dificultad baja a media (HumanEval, MBPP) en formato de generación de una sola pasada.
- Generación de código a partir de instrucciones tras la fase de SFT sobre parejas instrucción/solución.
- Mejora mediante RL con recompensa basada en tests unitarios (fase GRPO).
- Docstrings y comentarios en inglés dentro de código Python.
- No dispone de tool calling, function calling, modo agentes, capacidades multimodales, audio ni razonamiento multi-paso explícito, según la información disponible.

## Casos de uso

- Estudio de leyes de escalado: el modelo sirve como punto de validación empírica para comparar predicciones de leyes Chinchilla y Kaplan ajustadas con ejecuciones de 1,3M–26M de parámetros frente a la pérdida real (1,369 nats), útil en cursos y papers sobre scaling laws.
- Investigación en deduplicación y descontaminación de datos: al publicar el pipeline completo (MinHash/LSH con umbral 0,85 y n-gramas de 10), permite reproducir el impacto de cada etapa sobre la pérdida de validación (1,369, perplejidad 3,93, 0,485 bits por byte).
- Línea base para SFT en código: la variante `sft` da un punto de comparación cuantitativo (12,7% pass@1 en HumanEval frente al 10,1% del preentrenado) para experimentos de ajuste con instrucciones en modelos pequeños.
- Experimentación con GRPO y recompensas verificables: la variante `rl` demuestra un refinamiento con recompensas de pruebas unitarias sobre 762 problemas, útil como plantilla para políticas de RL en tareas de código con verificación automática.
- Docencia y replicabilidad en hardware de consumo: el ciclo completo (tokenizador, GPT, bucle de entrenamiento, DDP, evaluación) se ajusta en 8 RTX 4090 durante unas 1,8 horas, lo que permite reproducir el estudio en talleres de universidad o laboratorios con presupuesto limitado.
- Evaluación comparativa de modelos pequeños: el arnés común (10 muestras, temperatura 0,2, máximo 256 tokens nuevos) permite situar este modelo frente a `codeparrot-small` (111M), `tiny_starcoder_py` (164M) y `SmolLM2-135M`.

## Benchmarks y rendimiento

Evaluación con el mismo arnés, mismas indicaciones y mismo muestreo para todos los modelos (pass@1 sobre 10 muestras, temperatura 0,2, máximo 256 tokens nuevos):

| Modelo | Parámetros | HumanEval pass@1 | HumanEval pass@10 | MBPP pass@1 | MBPP pass@10 |
|---|---|---|---|---|---|
| ours-pretrained | 110M | 10,1% | 14,6% | 6,4% | 15,4% |
| ours-sft | 110M | 12,7% | 14,6% | 12,5% | 19,4% |
| ours-rl | 110M | 12,9% | 15,2% | 13,6% | 19,0% |
| codeparrot/codeparrot-small | 111M | 3,5% | 5,5% | 0,3% | 1,6% |
| bigcode/tiny_starcoder_py | 164M | 7,8% | 11,6% | 5,4% | 15,0% |
| HuggingFaceTB/SmolLM2-135M | 135M | 4,6% | 9,1% | 2,8% | 9,6% |

Métricas de validación del preentrenamiento: pérdida 1,369, perplejidad 3,93, 0,485 bits por byte sobre 33.303.552 tokens retenidos.

Predicciones de escalado preregistradas frente al resultado real:

| Predicción | Pérdida predicha | Rango declarado | Real |
|---|---|---|---|
| Ajuste Chinchilla | 0,81 | 0,60–1,39 | 1,369 |
| Ajuste Kaplan | 0,78 | 0,55–1,01 | 1,369 |
| Estimación manual | 1,20 | 1,10–1,30 | 1,369 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 0,25 GB de pesos (110M parámetros × 2 bytes) más la caché KV, pequeña dado el contexto de 1.024 tokens; el repositorio completo ocupa 0,7 GB.
- GPU recomendadas: cualquiera con al menos 2–4 GB de VRAM (GTX 1660, RTX 3060, RTX 4090, A100, H100); el cuello de botella es el contexto corto, no la memoria.
- Cabe en GPU de consumo sin problema, incluidas RTX 3060, RTX 4070, RTX 4090, e incluso en CPU con PyTorch por el tamaño reducido; no se han publicado mediciones de latencia ni throughput en inferencia.
- Opciones de despliegue: PyTorch nativo cargando los pesos propios del repositorio mediante `scripts.export_weights.load_exported` y `codellm.bpe.BPETokenizer`; no es un modelo compatible con `transformers`, por lo que no funciona directamente en vLLM, TGI, llama.cpp ni Ollama sin conversión adicional.
- Durante el entrenamiento se midió unos 777.000 tokens/s con 8 RTX 4090 PCIe en DDP, bf16 y `torch.compile`, con ~45% MFU durante aproximadamente 1,8 horas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval pass@1 | MBPP pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| code-llm-110m (rl) | 110M | 1.024 | 12,9% | 13,6% | Apache 2.0 | Hugging Face + repo GitHub |
| codeparrot/codeparrot-small | 111M | 1.024 (no indicado en la ficha) | 3,5% | 0,3% | no disponible en el material | BigCode / Hugging Face |
| bigcode/tiny_starcoder_py | 164M | no disponible | 7,8% | 5,4% | no disponible en el material | BigCode / Hugging Face |
| HuggingFaceTB/SmolLM2-135M | 135M | no disponible | 4,6% | 2,8% | no disponible en el material | Hugging Face |

En la comparativa del autor, `code-llm-110m` obtiene el mejor pass@1 en HumanEval y MBPP entre los cuatro modelos, con ventajas de entre 5,1 y 9,4 puntos porcentuales en pass@1 sobre el segundo mejor; las cifras son sobre muestras pequeñas (HumanEval de 164 problemas y MBPP de 500), por lo que diferencias de pocos puntos no son estadísticamente significativas.

## Limitaciones y advertencias

- Es un modelo pequeño (110M) entrenado con ~5.000 millones de tokens: completa funciones cortas de Python y, a menudo, generará código incorrecto o inseguro; no debe ejecutarse su salida en entornos no confiables.
- Solo soporta Python, con docstrings y comentarios únicamente en inglés.
- La ventana de contexto es de 1.024 tokens, insuficiente para archivos grandes o tareas multi-turno largas.
- Los benchmarks son pequeños (HumanEval 164 problemas, MBPP 500), así que las diferencias de unos pocos puntos son ruido.
- La descontaminación solo elimina solapamientos exactos de 10-gramas; pueden permanecer problemas parafraseados de los benchmarks.
- Los datos de entrenamiento provienen de código público de GitHub y pueden contener obligaciones de licencia, datos personales o errores que el modelo reproduce.
- No es compatible con `transformers`: requiere cargar el código propio del repositorio, lo que añade fricción a la integración en producción.
- Las predicciones de scaling laws fallaron por ~0,57 nats; los ajustes pequeños no son fiables para planificar ejecuciones mayores en este régimen.
- Uso comercial compatible con Apache 2.0, si bien debe revisarse la procedencia de los datos públicos empleados.

## Enlaces

- Hugging Face: https://huggingface.co/kingofcurses007/code-llm-110m
- Repositorio del proyecto: https://github.com/KunalChavan245/code-llm-from-scratch
- Dataset `codeparrot/codeparrot-clean`: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Dataset `OpenCoder-LLM/opc-annealing-corpus`: https://huggingface.co/datasets/OpenCoder-LLM/opc-annealing-corpus
- Dataset `jinaai/code_exercises`: https://huggingface.co/datasets/jinaai/code_exercises
- Dataset `codeparrot/github-jupyter-code-to-text`: https://huggingface.co/datasets/codeparrot/github-jupyter-code-to-text
- Dataset `bigcode/self-oss-instruct-sc2-exec-filter-50k`: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
