# muzerai/Inkling-2-Mini-Merge

## Resumen

Inkling-2-Mini-Merge es un checkpoint experimental multimodal resultado de la fusión de dos modelos: thinkingmachines/Inkling-2-Mini (modelo base) y Jackrong/Inkling-2-Mini-DSFlash (modelo donante). Lo publica el usuario muzerai en Hugging Face bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de una interpolación lineal protegida de pesos ("protected 50:50 model merging") sobre una arquitectura de mezcla de expertos con bucles (looped MoE), orientada a preservar la estructura del modelo base mientras se incorporan selectivamente pesos del donante.

El modelo resuelve un problema de experimentación: explorar si una fusión conservadora de pesos puede mejorar la adherencia al formato de salida sin degradar la precisión de contenido del modelo base. Con 26.388.641.280 parámetros totales (aproximadamente 26,4 mil millones) y un repositorio de 52,8 GB en BF16, está pensado para investigadores que quieran reproducir o auditar el proceso de merge, no como un modelo listo para producción.

Es relevante ahora porque documenta de forma transparente el método, las limitaciones matemáticas y los resultados de una batería de diagnóstico pequeña pero reproducible, incluyendo el hecho de que los pesos fuente ya contenían cuantizaciones NVFP4/MXFP8 cuyos datos de precisión original no se pueden recuperar. Soporta entradas de texto e imagen (pipeline image-text-to-text) y declara idiomas coreano e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos con bucles (looped Mixture-of-Experts), multimodal texto-imagen |
| Parametros totales | 26.388.641.280 (aprox. 26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos fuente con NVFP4/MXFP8 en expertos; master publicado en BF16; se mencionan formatos cuantizados derivados del master BF16 (Q5 citado en pruebas previas) |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 master, con tensores densos FP32 de origen retenidos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base thinkingmachines/Inkling-2-Mini: una mezcla de expertos con estructura de bucles (looped MoE) y capacidad multimodal texto-imagen. No hay entrenamiento adicional ni cambios de arquitectura en este checkpoint; el proceso es exclusivamente una fusión de pesos. De los 1.116 tensores de salida, 280 se seleccionan para interpolación y 836 se protegen y se conservan íntegros desde el base.

La fusión aplica, para cada grupo de parámetros seleccionado, la fórmula W_g = W_base,g + 0,5·(W_donante,g − W_base,g), decodificando primero los pesos de expertos fuente, fusionando en FP32 y restaurando el dtype de salida. Solo se interpolan los pesos de expertos enrutados y proyecciones seleccionadas de atención y convolución corta. Se preservan del base la visión, los routers, los controladores de bucle, las queries, las puertas, la normalización, las escalas de recorte, los embeddings y la cabeza de salida. Los pesos MTP (drafter) no se incluyen. No se documenta RLHF, DPO ni datos de entrenamiento, ya que no hay entrenamiento en este paso.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento aritmético y evaluación de expresiones en Python (validado en diagnósticos fijos).
- Razonamiento lógico y seguimiento de instrucciones con formato estricto.
- Entrada de imagen junto con texto (image-text-to-text), con capacidad de visión preservada desde el base.
- Modo de razonamiento configurable mediante "thinking effort" (las pruebas se ejecutaron con esfuerzo 0).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigación sobre fusión de modelos: sirve como referencia reproducible para estudiar cómo afecta una interpolación 50:50 protegida a la precisión de contenido y a la adherencia de formato en arquitecturas MoE con bucles, usando los ficheros de evaluación incluidos.
- Auditoría de recetas de merge a nivel de tensor: el fichero merge_recipe.json y METHOD.md permiten replicar exactamente qué 280 tensores se interpolaron y cuáles se protegieron, útil para validar metodologías de merging en publicaciones.
- Diagnóstico de modelos multimodales en Apple Silicon: el repositorio incluye scripts (test_text.py, requirements-text.txt) y dependencias MLX fijadas para ejecutar pruebas de humo de texto e imagen en un Mac con 64 GiB, adecuado para laboratorios sin GPU dedicada.
- Evaluación comparativa de cuantizaciones: al derivar formatos cuantizados independientemente del mismo master BF16, permite medir el impacto de la cuantización en tareas de aritmética, lógica y formato sin confundir con el efecto del merge.
- Base para experimentos de alineación de formato en coreano: los 32 diagnósticos fijos incluyen casos en coreano, por lo que puede usarse para estudiar la adherencia a instrucciones de formato en ese idioma antes de escalar a modelos mayores.
- Pruebas de humo de visión: el test sintético de identificación de color (1/1 correcto) sirve como verificación mínima de que la torre de visión sigue operativa tras el merge, útil en pipelines de integración continua de modelos.

## Benchmarks y rendimiento

Resultados de la batería de diagnóstico fija del autor (32 casos de texto en aritmética, evaluación de expresiones Python, lógica, coreano y seguimiento de instrucciones; decodificación greedy, semilla 42, límite de 256 tokens, thinking effort 0; medido en Apple M1 Max de 64 GiB):

| Modelo | Contenido correcto / total | Precisión | Correcto + formato solicitado |
|---|---|---|---|
| Base Inkling-2-Mini, BF16 decodificado | 28/32 | 87,5% | 21/32 |
| Donante Inkling-2-Mini-DSFlash, BF16 decodificado | 27/32 | 84,4% | 23/32 |
| Master fusionado BF16 | 28/32 | 87,5% | 23/32 |

Prueba de imagen sintética del formato fusionado: 1/1 contenido correcto y 1/1 formato estricto (una única pregunta de identificación de color, que no establece calidad amplia de visión u OCR). El autor advierte que son diagnósticos personalizados pequeños, no un benchmark amplio, y que los resultados no establecen superioridad general.

## Requisitos de hardware

- El master BF16 ocupa 52,78 GB en disco (52,8 GB en el repositorio), por lo que la inferencia en BF16 requiere al menos 64 GiB de memoria unificada o VRAM equivalente.
- Probado en un Apple M1 Max con 64 GiB de memoria unificada; BF16 y la inferencia MLX requieren Apple Silicon y las dependencias MLX fijadas.
- GPU dedicadas (A100, H100, RTX 4090): no se documentan pruebas ni requisitos específicos en la información disponible.
- Cabe en GPU de consumo: no confirmado; el tamaño de 26,4 mil millones de parámetros en BF16 excede la VRAM de una RTX 4090 (24 GB) sin cuantización, y no se publican valores de VRAM para los formatos cuantizados.
- Opciones de despliegue documentadas: llama.cpp (referencia BF16) y mlx-vlm (inferencia MLX). vLLM, TGI y Ollama no se mencionan.
- Latencia y throughput: no disponibles; solo se indica que las pruebas usaron decodificación greedy con límite de 256 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en diagnóstico del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Merge | 26,4 mil millones | no disponible | 28/32 contenido, 23/32 formato | Apache 2.0 | Hugging Face (0 descargas) |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | 28/32 contenido, 21/32 formato | no disponible en la información | Hugging Face |
| Jackrong/Inkling-2-Mini-DSFlash (donante) | no disponible | no disponible | 27/32 contenido, 23/32 formato | no disponible en la información | Hugging Face |

No se dispone de datos de benchmarks ni especificaciones de modelos alternativos de la misma categoría fuera de los dos modelos fuente, por lo que la comparativa se limita a ellos.

## Limitaciones y advertencias

- Coeficiente fijo: la mezcla 50:50 no se optimiza de forma adaptativa por bucle, experto o tarea.
- Pérdida de precisión de origen: los checkpoints publicados contenían pesos NVFP4/MXFP8 en los expertos; decodificarlos no recupera la información previa a la cuantización, y BF16 no restaura esa precisión.
- La compatibilidad de tensores y la ausencia de valores no finitos no garantizan una mejora del comportamiento del modelo.
- Alcance de evaluación limitado: diagnósticos deterministas pequeños con el modo de razonamiento desactivado no permiten establecer capacidades generales, seguridad ni tasas de alucinación.
- Visión preservada pero no optimizada: los ejemplos de imagen no se usaron para ajustar los coeficientes del merge; las comprobaciones visuales son pruebas de humo posteriores.
- Idiomas limitados a coreano e inglés; no se declara soporte de castellano.
- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta; no recomendado como base de producción sin validación propia.
- No se incluyen los pesos del drafter MTP, lo que puede afectar a técnicas de decodificación especulativa.
- No se documentan sesgos conocidos, tasas de alucinación ni restricciones adicionales de licencia más allá de Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muzerai/Inkling-2-Mini-Merge
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo donante: https://huggingface.co/Jackrong/Inkling-2-Mini-DSFlash
- Método y limitaciones (METHOD.md): https://huggingface.co/muzerai/Inkling-2-Mini-Merge/blob/main/METHOD.md
- Receta de merge a nivel de tensor: https://huggingface.co/muzerai/Inkling-2-Mini-Merge/blob/main/merge_recipe.json
- Resultados revisados: https://huggingface.co/muzerai/Inkling-2-Mini-Merge/blob/main/evaluation-reviewed.json
- Comparación BF16 de origen: https://huggingface.co/muzerai/Inkling-2-Mini-Merge/blob/main/comparison-bf16.json
- Resultados multimodales: https://huggingface.co/muzerai/Inkling-2-Mini-Merge/blob/main/multimodal-test-results.json
- Suite de evaluación fija: https://huggingface.co/muzerai/Inkling-2-Mini-Merge/blob/main/evaluation-suite.json
- Procedencia y versiones: https://huggingface.co/muzerai/Inkling-2-Mini-Merge/blob/main/provenance.json
- Licencia: https://huggingface.co/muzerai/Inkling-2-Mini-Merge/blob/main/LICENSE
