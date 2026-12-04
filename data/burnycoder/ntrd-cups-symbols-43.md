# BurnyCoder/ntrd-cups-symbols-43

## Resumen

ntrd-cups-symbols-43 es un checkpoint de investigación publicado por el usuario BurnyCoder dentro de un estudio sobre razonamiento con tokens novedosos en modelos de difusión enmascarada. No se trata de un modelo base entrenado desde cero, sino de un conjunto de adaptadores: filas de tokens aprendidas de forma selectiva y adaptadores de atención de rango ocho, aplicados sobre el modelo dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, una variante de difusión de Qwen3 con 0,6 mil millones de parámetros.

El objetivo declarado del estudio es evaluar si estos adaptadores permiten al modelo resolver una tarea simbólica concreta (seguimiento de permutaciones de bolas de colores entre cuatro vasos, el problema "cups-symbols") por encima del azar. Los resultados publicados en la propia model card son concluyentes en sentido negativo: en el conjunto de test de 4096 problemas la precisión propia es del 25,00 %, idéntica al donante, al azar y a la respuesta directa, con un intervalo de confianza del 95 % de 0,00 a 0,00 puntos porcentuales de diferencia.

Por tanto, este checkpoint debe interpretarse como un artefacto de reproducibilidad de un experimento de investigación, no como un modelo listo para producción. Su relevancia es metodológica: documenta un resultado nulo con análisis preregistrado y código fijado por commit. El repositorio ocupa 0,0 GB en el momento de la consulta, lo que sugiere que los pesos pueden no estar materializados o son de tamaño muy reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores sobre un modelo de difusión enmascarada (masked diffusion language model) derivado de Qwen3-0.6B |
| Parametros totales | No disponible para el checkpoint; el modelo base declarado es Qwen3-0.6B (0,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible; la model card indica que el archivo de adaptadores usa un cargador "row-overlay" propio del estudio |
| Modelo base | dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 |
| Tipo de adaptadores | Filas de tokens selectivas y adaptadores de atención de rango 8 |
| Pipeline declarado | reinforcement-learning |

## Arquitectura y entrenamiento

El checkpoint no contiene un transformer completo, sino un conjunto de modificaciones sobre un modelo de difusión enmascarada construido a partir de Qwen3-0.6B. La técnica descrita en la model card consiste en "selective learned token rows" (filas de la matriz de embeddings aprendidas de forma selectiva) y "rank-eight attention adapters" (adaptadores de atención de rango 8), un esquema de bajo rango análogo a LoRA pero aplicado específicamente a las proyecciones de atención. El cargador necesario es un "row-overlay loader" propio del estudio, lo que implica que los adaptadores no son compatibles con los cargadores estándar de PEFT sin código adicional.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La etiqueta del pipeline es "reinforcement-learning", pero la model card no detalla el algoritmo de optimización. El estudio incluye un análisis preregistrado y una decisión de fallback registrada a partir de las filas de validación, lo que indica una metodología con hipótesis fijadas antes de la evaluación final. El código de investigación está fijado al commit ca6ad0c3160d8744c0abb5d4c0d5bc5be93ee740.

## Capacidades

- Seguimiento de permutaciones simbólicas sobre cuatro posiciones ("cups-symbols"): es la única tarea evaluada explícitamente en la model card.
- Generación de texto mediante el modelo base de difusión enmascarada, no mediante decodificación autorregresiva convencional.
- Aplicación de adaptadores de bajo rango sobre atención y embeddings, cargables mediante el loader propio del estudio.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso más allá de la tarea de permutaciones.
- No se documentan capacidades multilingües, de visión, audio ni modo de razonamiento explícito.
- El rendimiento medido en la tarea objetivo es equivalente al azar (25 % en cuatro opciones), por lo que no puede afirmarse ninguna capacidad de razonamiento simbólico adquirida.

## Casos de uso

- Reproducción de experimentos: cargar el checkpoint con el código fijado por commit para verificar los resultados nulos publicados en la model card y el análisis preregistrado.
- Estudio de adaptadores de bajo rango en modelos de difusión: inspeccionar cómo se combinan filas de tokens aprendidas y adaptadores de atención de rango 8 sobre un modelo de difusión enmascarada.
- Investigación sobre evaluación de razonamiento simbólico: usar la tarea cups-symbols y sus 4096 problemas de test como banco de pruebas controlado con línea base al azar del 25 %.
- Análisis de resultados nulos y potencia estadística: los intervalos de confianza publicados (0,00 a 0,00 pp en test) sirven como ejemplo de cómo reportar ausencia de efecto con datos held-out.
- Docencia sobre metodología preregistrada: el repositorio incluye informes de preregistro y predicciones crudas, útiles para enseñar flujos de investigación reproducible.
- Desarrollo de cargadores personalizados: el formato "row-overlay" es un caso práctico para implementar o extender loaders no estándar en pipelines de investigación.
- No se recomienda su uso en producción, atención al cliente, generación de código ni ninguna aplicación final, dado que no hay evidencia de capacidad funcional más allá del azar en la tarea evaluada.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la tarea cups-symbols, con 4096 problemas de test y conjuntos de validación de 128 problemas. "Own" es el checkpoint evaluado, "Donor" el modelo donante, "Random" la línea base aleatoria y "Direct" la respuesta directa.

| Run | Evaluacion | Problemas | Own % | Donor % | Random % | Direct % | Diferencia pp | IC 95 % pp |
|---|---|---:|---:|---:|---:|---:|---:|---|
| cups-symbols-43 | test-cups | 4096 | 25,00 | 25,00 | 25,02 | 25,00 | 0,00 | 0,00 a 0,00 |
| cups-symbols-43 | valid-00000 | 128 | 26,56 | 25,00 | — | — | 1,56 | -1,56 a 4,69 |
| cups-symbols-43 | valid-00512 | 128 | 25,00 | 25,00 | — | — | 0,00 | 0,00 a 0,00 |
| cups-symbols-43 | valid-00768 | 128 | 25,00 | 25,00 | — | — | 0,00 | 0,00 a 0,00 |
| cups-symbols-43 | valid-01024 | 128 | 25,00 | 25,00 | — | — | 0,00 | 0,00 a 0,00 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el checkpoint; el modelo base Qwen3-0.6B en precisión completa requiere aproximadamente 1,2 GB en FP16, y en cuantización de 4 bits alrededor de 0,4 GB, aunque estas cifras son estimaciones genéricas y no están confirmadas para esta variante de difusión.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM debería bastar para el modelo base de 0,6 B; no hay requisitos específicos publicados para los adaptadores.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, dado el tamaño del modelo base.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; la model card exige el cargador propio del estudio mediante `uv run novel-tokens solve` con el código fijado por commit.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en cups-symbols | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ntrd-cups-symbols-43 | Adaptadores sobre Qwen3-0.6B | No disponible | 25,00 % (azar) en test | Apache 2.0 | Hugging Face, requiere loader propio |
| dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 | 0,6 B | No disponible | 25,00 % (donante) | No disponible en la informacion | Hugging Face |
| Qwen3-0.6B (autorregresivo original) | 0,6 B | 32 768 tokens (version estandar) | No evaluado en cups-symbols | Apache 2.0 | Hugging Face |

La comparación relevante es con el modelo donante, que obtiene exactamente el mismo 25,00 % en el test, lo que indica que los adaptadores no aportan mejora medible en esta tarea. No se dispone de datos de otros checkpoints del mismo estudio para comparar.

## Limitaciones y advertencias

- Resultado nulo: en el conjunto de test de 4096 problemas el checkpoint iguala al azar (25 %) y al modelo donante, sin mejora estadísticamente detectable.
- No es un modelo de propósito general: es un artefacto de investigación con adaptadores que solo se cargan mediante código propio del estudio.
- Compatibilidad limitada: el formato "row-overlay" no es estándar y requiere el commit específico del repositorio de GitHub; no funciona con cargadores PEFT, vLLM ni llama.cpp convencionales.
- Tamaño del repositorio de 0,0 GB: conviene verificar que los pesos estén efectivamente publicados antes de intentar cargarlo.
- Idiomas no declarados: no hay información sobre cobertura lingüística.
- Sesgos y alucinación: no evaluados en la información disponible; al tratarse de un modelo base de 0,6 B, el riesgo de alucinación en usos generativos es alto, aunque no se ha medido.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero al derivar de un modelo base de terceros conviene revisar la licencia de dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1, no disponible en la información consultada.
- No apto para producción: sin benchmarks estándar, sin documentación de contexto y con rendimiento al azar en la única tarea evaluada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/ntrd-cups-symbols-43
- Código de investigación fijado por commit: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/ca6ad0c3160d8744c0abb5d4c0d5bc5be93ee740
- Registro del experimento con predicciones crudas: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/main/results/cups-symbols-43
- Análisis preregistrado: https://github.com/BurnyCoder/novel-tokens-reasoning-diffusion-llm/tree/preregistration-v1/reports
- Modelo base: https://huggingface.co/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1
