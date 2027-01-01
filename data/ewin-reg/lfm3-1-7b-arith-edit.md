# ewin-reg/LFM3-1.7B-arith-edit

## Resumen

LFM3-1.7B-arith-edit es una edición de pesos del modelo LiquidAI/LFM3-1.7B publicada por el usuario ewin-reg en Hugging Face. No se trata de un reentrenamiento completo, sino de una modificación quirúrgica y sin gradientes de 260.424 valores de la matriz `model.layers.23.feed_forward.w2.weight`, calculada mediante una fórmula cerrada. El resto de los pesos del modelo original permanece intacto. El objetivo declarado es mejorar la aritmética directa (sumas, restas y multiplicaciones de un paso) sin recurrir a razonamiento explícito.

El modelo conserva la arquitectura y el tamaño del LFM3-1.7B original: 1.728.801.536 parámetros en formato safetensors, con 3,5 GB de tamaño de repositorio. La relevancia de esta publicación reside en su enfoque metodológico: demuestra que una edición localizada de pesos en una única capa feed-forward puede modificar el comportamiento aritmético de un modelo de 1.700 millones de parámetros con un coste computacional mínimo, lo que resulta interesante para investigación sobre edición de pesos y control fino de capacidades.

Los resultados publicados por el autor indican una mejora modesta en multiplicaciones directas (de 214 a 294 aciertos sobre unas 1.000 operaciones, es decir, del 16,2 % al 29,4 % de precisión en esa subtarea), mientras que las sumas y restas apenas cambian y el rendimiento en GSM8K se mantiene dentro del ruido estadístico (92,1 % frente a 92,3 %). El autor advierte explícitamente de que no debe esperarse una mejora en razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (familia LiquidAI, tag `lfm3` y `custom_code` en transformers); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor evalúa en float16) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (campo `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (tamaño de repo 3,5 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del LFM3-1.7B de LiquidAI, etiquetado como `lfm3` y `custom_code`, lo que implica que la carga requiere `trust_remote_code=True` en transformers. No se dispone en la información proporcionada de detalles sobre el tipo de bloque (transformer, híbrido o SSM), el número de capas, la dimensión del modelo ni la longitud de contexto.

El entrenamiento no fue realizado por el autor de esta edición: es un fine-tune/edición derivado de `LiquidAI/LFM3-1.7B` (revisión `f72dfe953f534820b0cbbbff63b003fd2d43ced5`). La técnica empleada es una edición de pesos cerrada y sin gradientes aplicada a 260.424 valores de la matriz `model.layers.23.feed_forward.w2.weight`. El autor indica que la fuerza de la edición se seleccionó sobre un conjunto separado de 900 sumas y que el tamaño de la edición se eligió tras observar las puntuaciones de un conjunto de 3.000 sumas, por lo que esa métrica podría ser ligeramente optimista. El archivo `edit.pt` contiene las posiciones modificadas y las diferencias antes del redondeo a bfloat16. Como controles, el autor reporta que la misma edición ajustada a objetivos aleatorizados obtuvo 2.043 aciertos sobre las 3.000 sumas (frente a 2.041 del original y 2.122 de esta edición) y que una versión de la edición con 15,7 millones de valores alcanzó 2.162.

## Capacidades

- Generación de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento aritmético en modo de pensamiento: en GSM8K con "thinking on" y hasta 8.192 tokens alcanza 92,3 % (1.217/1.319).
- Aritmética directa de un paso sin razonamiento explícito: 70,7 % de acierto en 3.000 sumas; en multiplicaciones sube del 16,2 % al 29,4 % respecto al original.
- Sumas y restas directas: sin cambio apreciable (941 vs. 943 en suma; 887 vs. 884 en resta).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el autor señala que no hay mejora en razonamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (visión, audio, modo thinking): "thinking mode" mencionado en la evaluación de GSM8K; sin visión ni audio documentados.

## Casos de uso

- Evaluación comparativa de métodos de edición de pesos: el modelo sirve como caso reproducible para investigar hasta qué porcentaje de pesos (260.424 valores sobre 1.728 millones, un 0,015 %) se puede alterar una capacidad concreta sin degradar el resto del modelo; el control con objetivos aleatorizados (2.043 vs. 2.041) permite validar la metodología.
- Investigación en aritmética mecanística: permite localizar el papel de la capa 23 (`feed_forward.w2`) en la representación de operaciones aritméticas, comparando activaciones antes y después de la edición.
- Banco de pruebas de robustez en tareas de multiplicación: al subir la precisión directa en multiplicaciones del 16,2 % al 29,4 %, resulta útil para diseñar experimentos que separen la contribución de capas concretas frente a la del fine-tuning completo.
- Prototipado de asistentes aritméticos ligeros: en escenarios donde se resuelven operaciones cortas sin cadena de razonamiento (calculadoras conversacionales, validación de importes), el modelo ofrece 70,7 % en aritmética directa con un modelo de 1,7B desplegable en una T4.
- Evaluación con modo "thinking" en problemas de matemáticas de primaria: con 92,3 % en GSM8K y hasta 8.192 tokens de pensamiento, es adecuado como modelo pequeño de referencia para comparar pipelines de razonamiento en entornos con VRAM limitada.
- Docencia y divulgación técnica: el modelo ilustra con números concretos el efecto de una edición localizada sobre pesos publicados, útil para explicar qué es y qué no es un "weight edit" frente a un fine-tune.
- Pruebas de integración en transformers con `trust_remote_code`: sirve para validar flujos de despliegue de modelos `custom_code` antes de pasar a versiones más grandes del mismo autor.

## Benchmarks y rendimiento

Evaluación del autor con decodificación greedily, float16 sobre una GPU T4.

| Test | Original (LFM3-1.7B) | Este modelo |
|---|---|---|
| GSM8K test (1.319 problemas, thinking on, máx. 8.192 tokens) | 1.215 (92,1 %) | 1.217 (92,3 %) |
| 3.000 sumas de un paso, respuesta directa sin razonamiento | 2.041 (68,0 %) | 2.122 (70,7 %) |
| — multiplicación (aprox. 1.000) | 214 | 294 |
| — resta (aprox. 1.000) | 884 | 887 |
| — suma (aprox. 1.000) | 943 | 941 |
| Control: misma edición ajustada a objetivos perturbados (3.000 sumas) | — | 2.043 |
| Control: versión de la edición con 15,7M de valores (3.000 sumas) | — | 2.162 |

El autor señala que la diferencia en GSM8K (19 problemas corregidos frente a 17 degradados) es ruido estadístico y que la mejora se concentra en aritmética directa, sobre todo multiplicación.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 3,5 GB de pesos (1,728 mil millones de parámetros × 2 bytes) más la memoria para el contexto y el KV cache; el autor evaluó en float16 sobre una T4.
- GPU recomendadas: T4 (validada por el autor), RTX 4090, RTX 3090, A100, H100.
- Compatibilidad con GPU de consumo: sí, cabe en GPUs de consumo con 8 GB o más de VRAM en float16; con cuantización no documentada en la información disponible, la reducción de memoria no puede concretarse.
- Opciones de despliegue: transformers con `trust_remote_code=True`, dado el tag `custom_code`; no se confirman soportes en vLLM, llama.cpp, Ollama o TGI en la información disponible (el repositorio solo publica safetensors).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-arith-edit (este modelo) | 1.728.801.536 | no disponible | GSM8K 92,3 %; 3.000 sumas directas 70,7 % | lfm1.0 | Hugging Face, 128 descargas, 1 like |
| LiquidAI/LFM3-1.7B (base) | 1.728.801.536 (heredado) | no disponible | GSM8K 92,1 %; 3.000 sumas directas 68,0 % | lfm1.0 | Hugging Face (modelo base) |
| Edición de 15,7M de valores mencionada por el autor | no disponible | no disponible | 2.162 sobre 3.000 sumas directas | no disponible | no publicada como modelo independiente en la información disponible |

No se dispone de datos sobre otros modelos de 1,7B externos comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente de que no hay mejora en razonamiento: el cambio en GSM8K es ruido (19 corregidos, 17 degradados).
- La mejora en aritmética directa se concentra en multiplicaciones (16,2 % → 29,4 %), donde el rendimiento sigue siendo bajo; no corregir sumas ni restas (941 vs. 943 y 887 vs. 884).
- Sesgos conocidos: no disponibles en la información proporcionada; el modelo hereda los sesgos del LFM3-1.7B base.
- Riesgo de alucinación: no documentado en la información disponible; se mantiene el del modelo base.
- Sesgo metodológico declarado: el tamaño de la edición se eligió tras observar el conjunto de evaluación de 3.000 sumas, por lo que la puntuación publicada es ligeramente optimista.
- El repositorio tiene 128 descargas y 1 like: validación externa limitada.
- Licencia lfm1.0 (`license: other`): se imponen restricciones adicionales distintas de las licencias permisivas estándar; verificar el archivo LICENSE antes de cualquier uso comercial o de redistribución.
- Requiere `trust_remote_code=True` al cargar con transformers, lo que implica ejecutar código del repositorio; auditar antes de usar en producción.
- No hay información sobre idiomas soportados, contexto máximo ni cuantizaciones verificadas; valorar estos parámetros con el modelo base LiquidAI/LFM3-1.7B.

## Enlaces

- Página del modelo: https://huggingface.co/ewin-reg/LFM3-1.7B-arith-edit
- Modelo base en Hugging Face: LiquidAI/LFM3-1.7B (identificador referenciado en la model card: LiquidAI/LFM3-1.7B, revisión f72dfe953f534820b0cbbbff63b003fd2d43ced5)
- Archivo de la edición: `edit.pt` (posiciones modificadas y diferencias antes del redondeo a bfloat16), en el repositorio del modelo
- No hay paper, blog, demo ni repositorio adicional en la información disponible.
