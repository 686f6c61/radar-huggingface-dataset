# BurnyCoder/ntrd-cups2-symbols-17

## Resumen

ntrd-cups2-symbols-17 es un adaptador experimental publicado por BurnyCoder sobre el modelo de difusión enmascarada dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, una variante de Qwen3 de 0,6 mil millones de parámetros adaptada a decodificación por difusión. No se trata de un modelo completo, sino de un conjunto de filas de tokens aprendidas de forma selectiva y adaptadores de atención de rango ocho, cargados mediante un loader específico del proyecto de investigación Novel Tokens Reasoning Diffusion LLM.

El objetivo declarado es estudiar si la incorporación de tokens nuevos ("novel tokens") y adaptadores de bajo rango mejora el razonamiento simbólico en tareas de seguimiento de estado, en concreto el problema de los cuatro vasos con bolas de colores y permutaciones sucesivas. Es, por tanto, un artefacto de investigación reproducible más que un modelo listo para producción: el repositorio pesa 0,0 GB, no tiene descargas ni likes, y requiere ejecutar el código fijado en un commit concreto del repositorio del autor.

Su relevancia es metodológica: documenta un experimento preregistrado con intervalos de confianza y comparación frente a un donante (donor) y una línea base aleatoria, lo que permite evaluar de forma honesta si la intervención aporta algo. Los resultados publicados no muestran mejora sobre el donante en ninguna de las evaluaciones incluidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base de difusión enmascarada (masked diffusion) sobre Qwen3-0.6B; el adaptador añade filas de tokens seleccionadas y adaptadores de atención de rango 8 |
| Parametros totales | 0,6 mil millones en el modelo base; tamaño del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el autor indica que el archivo de adaptador usa el loader row-overlay del estudio; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-0.6B-diffusion-mdlm-v0.1, una adaptación de Qwen3 de 0,6B al paradigma de modelado de lenguaje por difusión enmascarada (MDLM), en el que el modelo predice tokens enmascarados de forma iterativa en lugar de generar de izquierda a derecha. Sobre esa base, este checkpoint aplica un esquema de "row-overlay": se seleccionan filas de la matriz de embeddings correspondientes a tokens nuevos y se superponen adaptadores de atención de rango ocho, entrenados con refuerzo (tag reinforcement-learning) para la tarea concreta de seguimiento de permutaciones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en sentido clásico; la model card solo indica el pipeline de reinforcement-learning y remite al código de investigación fijado en el commit 241db52f5f06b7da6059c994f1d4dd56f3cb375f. La innovación técnica destacable es el propio mecanismo de overlay de filas y la evaluación preregistrada con comparación frente a donante, que aísla el efecto de la intervención.

## Capacidades

- Generación de texto y razonamiento simbólico limitado al dominio de la tarea de los vasos (seguimiento de permutaciones de colores).
- Resolución de preguntas de opción múltiple del tipo "¿qué vaso contiene la bola roja tras las permutaciones?".
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de capacidades de agente ni de razonamiento multi-paso general más allá del seguimiento de estado.
- Capacidades multilingües: no disponibles; la evaluación se realiza en inglés.
- No se documentan modo thinking, visión ni audio.
- El adaptador requiere el loader específico del proyecto; no es cargable con transformers estándar sin ese código.

## Casos de uso

- Reproducción de experimentos de investigación: permite replicar el estudio preregistrado de novel tokens sobre difusión enmascarada ejecutando el comando documentado con uv run novel-tokens solve.
- Estudio de seguimiento de estado simbólico: sirve como banco de pruebas controlado para medir si adaptadores de bajo rango mejoran tareas de permutación, con intervalos de confianza ya calculados.
- Comparación de metodologías de adaptación: útil para contrastar el enfoque row-overlay frente a fine-tuning completo o LoRA convencional en modelos de difusión.
- Docencia sobre difusión enmascarada: ejemplo pequeño (0,6B) y ejecutable en hardware modesto para ilustrar decodificación no autoregresiva.
- Auditoría de preregistro: el registro de resultados y predicciones crudas permite verificar prácticas de análisis estadístico en publicaciones de ML.
- Base para extensiones del método: punto de partida para aplicar el mismo overlay a otras tareas simbólicas (torres de Hanói, permutaciones de cartas) reutilizando el loader.

## Benchmarks y rendimiento

| Run | Evaluacion | Problemas | Own % | Donor % | Random % | Direct % | Diferencia pp | IC 95 % pp |
|---|---|---:|---:|---:|---:|---:|---:|---|
| cups2-symbols-17 | test-cups2 | 26 | 30,77 | 30,77 | 30,77 | 30,77 | 0,00 | 0,00 a 0,00 |
| cups2-symbols-17 | valid-00000 | 19 | 10,53 | 15,79 | — | — | -5,26 | -16,67 a 0,00 |
| cups2-symbols-17 | valid-00512 | 19 | 26,32 | 26,32 | — | — | 0,00 | 0,00 a 0,00 |
| cups2-symbols-17 | valid-00768 | 19 | 31,58 | 31,58 | — | — | 0,00 | 0,00 a 0,00 |
| cups2-symbols-17 | valid-01024 | 19 | 31,58 | 31,58 | — | — | 0,00 | 0,00 a 0,00 |

En el conjunto de test, el modelo iguala exactamente al donante, a la línea base aleatoria y a la respuesta directa (30,77 %). En validación, la única diferencia es negativa (-5,26 pp en valid-00000, con intervalo que cruza cero). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del modelo base (0,6B), la inferencia en precisión completa cabría holgadamente en GPUs de consumo, pero el formato del adaptador y el loader no documentan requisitos.
- GPU recomendadas: no disponibles; el modelo base de 0,6B es compatible con RTX 3060/4060 o superiores en teoría, sin confirmación del autor.
- Cabe en GPU de consumo: probablemente sí por el tamaño del base, pero no verificado para este adaptador.
- Opciones de despliegue: únicamente el código del proyecto (uv run novel-tokens) en el commit fijado; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ntrd-cups2-symbols-17 | 0,6B (base) + adaptador | no disponible | Difusión enmascarada + row-overlay | Apache 2.0 | Repo HF, requiere loader propio |
| dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 | 0,6B | no disponible | Difusión enmascarada sobre Qwen3 | no disponible | Hugging Face |
| Qwen3-0.6B (original) | 0,6B | 32 768 tokens (según documentación pública de Qwen3) | Transformer autoregresivo | Apache 2.0 | Hugging Face |

La comparación con el Qwen3-0.6B original es relevante porque el base de este checkpoint deriva de él, pero no se dispone de métricas comparables entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Resultados nulos: no se observa mejora sobre el donante en ninguna evaluación; la diferencia en valid-00000 es negativa y el intervalo cruza cero.
- Tamaño muestral muy reducido: 26 problemas en test y 19 en cada conjunto de validación, lo que limita la potencia estadística.
- Dominio estrecho: el adaptador está entrenado para una única tarea de permutaciones de vasos; no generaliza a otros razonamientos.
- Dependencia de código propietario del estudio: el archivo de adaptador solo carga con el loader row-overlay del repositorio, lo que dificulta su uso fuera de ese entorno.
- Sin datos de sesgos, alucinación ni comportamiento multilingüe; no se puede evaluar su robustez en producción.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero la falta de validación y de documentación desaconseja cualquier despliegue real.
- Cero descargas y cero likes en el momento de la consulta; sin mantenimiento ni soporte comunitario.
- El repositorio pesa 0,0 GB, lo que sugiere que los pesos pueden no estar incluidos o son de tamaño despreciable; conviene verificar antes de intentar cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/ntrd-cups2-symbols-17
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1
- Código de investigación (commit fijado): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/241db52f5f06b7da6059c994f1d4dd56f3cb375f
- Registro del experimento (predicciones crudas): https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/main/results/cups2-symbols-17
- Análisis preregistrado: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/preregistration-v1/reports
