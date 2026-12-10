# muzerai/Inkling-2-Mini-Merge

## Resumen

Inkling-2-Mini-Merge es un checkpoint experimental publicado por el usuario muzerai en Hugging Face, resultado de una fusión lineal 50:50 entre dos modelos: thinkingmachines/Inkling-2-Mini (base) y Jackrong/Inkling-2-Mini-DSFlash (donante). No se trata de un modelo entrenado desde cero ni de un ajuste fino, sino de un "merge" de pesos que combina selectivamente las proyecciones de atención, las convoluciones cortas y los pesos de los expertos enrutados, preservando intactos los enrutadores, los controladores de bucle, la visión, los embeddings y la cabeza de salida del modelo base.

El modelo tiene 26.388.641.280 parámetros (unos 26,4 mil millones) y se distribuye en formato safetensors BF16 con un tamaño de repositorio de 52,8 GB. Soporta entradas de texto e imagen (pipeline image-text-to-text) y declara idiomas coreano e inglés. La licencia es Apache 2.0.

La relevancia de esta ficha es doble: por un lado, documenta un baseline reproducible para experimentos de fusión de modelos con arquitecturas que incluyen bucles y expertos (MoE), un área poco explorada; por otro, es un ejemplo de publicación experimental con evaluación honesta y limitada, que el propio autor califica de diagnóstico pequeño y no de benchmark amplio. No debe confundirse con un modelo listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y estructura de bucles (loop-aware), con componentes de visión; detalles completos no disponibles |
| Parametros totales | 26.388.641.280 (26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (master); los pesos fuente incluían NVFP4 y MXFP8, decodificados antes de la fusión; no se publica cuantización de baja precisión adicional |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), con tensores densos fuente en FP32 retenidos |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Inkling-2-Mini, un transformer con mezcla de expertos (MoE) y una estructura de bucles compartidos ("loop structure") que el autor describe como parte integral del diseño. El proceso de fusión no entrena el modelo: parte de los checkpoints publicados de base y donante, decodifica los pesos de expertos en NVFP4/MXFP8 a FP32, interpola con un coeficiente fijo de 0,5 y restaura el tipo de dato de salida. La fórmula aplicada por grupo de parámetros es W_g = W_base,g + 0,5 · (W_donor,g − W_base,g).

De los 1.116 tensores de salida, 280 se seleccionan para la interpolación y 836 se protegen (se conservan del modelo base). Entre los protegidos están las consultas residuales (attn_res.*), las consultas entre pasadas, los enrutadores, los controladores de bucle, las puertas y sumideros de atención, las normalizaciones, las escalas de recorte, la visión, los embeddings y la cabeza de salida. También se preservan los tensores static_w y weight_proj de las convoluciones cortas. Solo 144 tensores seleccionados presentan un delta distinto de cero respecto a la fuente. No hay RLHF, DPO ni ajuste adicional: es una operación puramente aritmética sobre pesos.

La innovación técnica declarada es servir de baseline reproducible para futuros experimentos de Loop-Aware Adaptive Merge (LAAM), que buscarían coeficientes adaptativos por capa, experto y pasada de bucle. Esta versión no implementa esa optimización adaptativa: el coeficiente 50:50 y las decisiones de protección son elecciones de diseño fijas, no ajustadas empíricamente.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento aritmético y evaluación de expresiones Python (según los diagnósticos del autor).
- Razonamiento lógico y seguimiento de instrucciones con formato de salida específico.
- Procesamiento de entradas de imagen junto con texto (image-text-to-text), con visión preservada del modelo base.
- Soporte de modo "thinking" con esfuerzo configurable (la evaluación se realizó con thinking effort 0).
- Capacidades de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües más allá de coreano e inglés: no disponible.

## Casos de uso

- Baseline de investigación en fusión de modelos: sirve como referencia reproducible para comparar futuras técnicas de merge (por ejemplo, LAAM) sobre arquitecturas con bucles y expertos, ya que el autor publica la receta tensor a tensor y los resultados de evaluación.
- Evaluación de preservación de visión tras un merge: el checkpoint conserva los componentes de visión del base, por lo que puede usarse para comprobar si la fusión degrada la identificación de imágenes en tareas simples (el autor reporta 1/1 en una prueba sintética de identificación de color).
- Prototipado de asistentes conversacionales bilingües coreano-inglés: el modelo mantiene el pipeline conversacional y puede emplearse en entornos de prueba con Apple Silicon y MLX o llama.cpp.
- Experimentación con modos de razonamiento: al soportar thinking effort configurable, permite estudiar el equilibrio entre latencia y calidad en tareas de aritmética y lógica.
- Verificación de recetas de merge en FP32/BF16: útil para investigadores que quieran reproducir la decodificación de pesos NVFP4/MXFP8 y medir la pérdida de precisión asociada.
- Docencia y divulgación sobre MoE y merges: el repositorio incluye receta, procedencia y suite de evaluación fija, lo que facilita explicar el proceso completo con datos concretos.

## Benchmarks y rendimiento

| Modelo | Contenido correcto / total | Precisión | Formato solicitado correcto |
|---|---|---|---|
| Inkling-2-Mini base, BF16 decodificado | 28/32 | 87,5% | 21/32 |
| Inkling-2-Mini-DSFlash (donante), BF16 decodificado | 27/32 | 84,4% | 23/32 |
| Master fusionado BF16 | 28/32 | 87,5% | 23/32 |

Medición realizada en Apple M1 Max (64 GiB) con 32 diagnósticos de texto fijos (aritmética, evaluación de expresiones Python, lógica, coreano y seguimiento de instrucciones), decodificación greedy, semilla 42, límite de 256 tokens y thinking effort 0. El autor advierte que son diagnósticos personalizados pequeños, no un benchmark amplio. En la prueba de imagen sintética, el formato fusionado obtuvo 1/1 en contenido y 1/1 en formato estricto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 52,8 GB de pesos empaquetados, por lo que se necesita al menos 64 GiB de memoria unificada o VRAM para cargar el modelo completo sin cuantizar.
- GPU recomendadas: no disponible de forma explícita; por tamaño, encajan A100 80 GB, H100 80 GB o configuraciones multi-GPU. El autor probó BF16 en un Mac con 64 GiB.
- ¿Cabe en GPU de consumo? No en BF16 con 24 GB o menos; requeriría cuantización adicional no publicada en este repositorio.
- Opciones de despliegue: llama.cpp para inferencia BF16 de referencia y mlx-vlm para MLX en Apple Silicon. vLLM, TGI u Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. La evaluación usó decodificación greedy con límite de 256 tokens en M1 Max, sin cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Merge (este) | 26,4 mil M | no disponible | Apache 2.0 | Hugging Face, 31 descargas | Merge experimental 50:50, evaluación diagnóstica 28/32 |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | Hugging Face | Modelo base; 28/32 en la misma suite |
| Jackrong/Inkling-2-Mini-DSFlash (donante) | no disponible | no disponible | no disponible | Hugging Face | Donante del merge; 27/32 en la misma suite |

No se dispone de datos suficientes para comparar con modelos de la misma categoría fuera de la familia Inkling-2-Mini.

## Limitaciones y advertencias

- Coeficiente fijo 50:50 no optimizado por capa, experto ni tarea; las decisiones de protección no están validadas empíricamente con comparaciones de merge a escala completa.
- Pérdida de precisión: los pesos fuente NVFP4/MXFP8 se decodificaron; BF16 no recupera la información previa a la cuantización.
- Evaluación muy limitada: 32 diagnósticos deterministas con thinking desactivado no permiten establecer capacidades generales, seguridad ni tasas de alucinación.
- Visión solo verificada con una prueba sintética de identificación de color (1/1), insuficiente para valorar OCR o calidad visual amplia.
- Idiomas limitados a coreano e inglés; no se declara soporte de español.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la ausencia de benchmarks estándar desaconsejan producción sin validación propia.
- Los pesos del "drafter" MTP no están incluidos, lo que puede afectar a decodificación especulativa.
- El tamaño de 52,8 GB refleja la expansión de pesos de baja precisión a BF16, no un aumento real de parámetros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muzerai/Inkling-2-Mini-Merge
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo donante: https://huggingface.co/Jackrong/Inkling-2-Mini-DSFlash
- Receta de merge (merge_recipe.json): https://huggingface.co/muzerai/Inkling-2-Mini-Merge/blob/main/merge_recipe.json
- Método y limitaciones (METHOD.md): https://huggingface.co/muzerai/Inkling-2-Mini-Merge/blob/main/METHOD.md
- Resultados revisados (evaluation-reviewed.json): https://huggingface.co/muzerai/Inkling-2-Mini-Merge/blob/main/evaluation-reviewed.json
- Comparación BF16 (comparison-bf16.json): https://huggingface.co/muzerai/Inkling-2-Mini-Merge/blob/main/comparison-bf16.json
- Resultados de imagen (multimodal-test-results.json): https://huggingface.co/muzerai/Inkling-2-Mini-Merge/blob/main/multimodal-test-results.json
- Suite fija de evaluación (evaluation-suite.json): https://huggingface.co/muzerai/Inkling-2-Mini-Merge/blob/main/evaluation-suite.json
- Procedencia (provenance.json): https://huggingface.co/muzerai/Inkling-2-Mini-Merge/blob/main/provenance.json
- Licencia Apache 2.0: https://huggingface.co/muzerai/Inkling-2-Mini-Merge/blob/main/LICENSE
