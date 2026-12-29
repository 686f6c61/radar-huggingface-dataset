# flintglass/Inkling-2-Mini-PrismNumPy

## Resumen

Inkling-2-Mini-PrismNumPy (Wave 59) es un adaptador LoRA de PEFT publicado por flintglass sobre el modelo base thinkingmachines/Inkling-2-Mini, un modelo de arquitectura MoE de 26.000 millones de parámetros totales y 3.000 millones activos, según la model card. El adaptador especializa el modelo base en computación científica vectorizada con NumPy y SciPy: generación de rutinas numéricas en Python que se ejecutan y verifican en vivo frente a suites de pruebas visibles y ocultas de precisión numérica, broadcasting, tipos de datos y casos límite. El repositorio ocupa 1,5 GB y contiene el adaptador en formato safetensors.

Su relevancia actual radica en el salto medido sobre el modelo base en la suite de evaluación propietaria del autor (`hard_test`, n=500): la tasa de aciertos Pass@1 en soluciones íntegramente NumPy+SciPy pasa del 16,20 % al 61,60 %, con una reducción del 45,6 % en tokens de salida medios (de 1581,8 a 860,0). Todo el material, incluido el corpus de entrenamiento sintético flintglass/PrismNumPy-Hard-Corpus, se distribuye bajo licencia Apache-2.0.

Se trata de un proyecto con adopción prácticamente nula en el momento de la ficha (0 descargas, 0 likes) y con publicación el mismo día de su creación, por lo que los resultados deben tratarse como datos declarados por el autor y sujetos a replicación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (26B-A3B, según la model card); el adaptador es un LoRA de PEFT sobre el modelo base |
| Parametros totales | 26.000 millones (modelo base, según la model card) |
| Parametros activos | 3.000 millones (modelo base, según la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio del adaptador; la model card referencia un GGUF Q4_K_M (16,28 GB) en el repositorio hermano |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT); GGUF en el repositorio hermano |
| Tamano del repositorio | 1,5 GB |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Dataset de entrenamiento | flintglass/PrismNumPy-Hard-Corpus |
| Libreria | peft |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura de mezcla de expertos con 26.000 millones de parámetros totales y 3.000 millones activos, según los datos declarados en la model card. El artefacto publicado en este repositorio no es el modelo completo, sino un adaptador LoRA entrenado con la librería PEFT, que debe cargarse sobre el modelo base mediante `PeftModel.from_pretrained`. Para inferencia local autónoma, la model card remite a un GGUF Q4_K_M fusionado de 16,28 GB publicado en el repositorio hermano flintglass/Inkling-2-Mini-PrismNumPy-GGUF, pensado para llama.cpp y Ollama.

El entrenamiento se realizó exclusivamente sobre el corpus sintético flintglass/PrismNumPy-Hard-Corpus, generado según el autor con el modelo Apache-2.0 google/gemma-4-26b-a4b-it y verificado en vivo con arneses de ejecución de NumPy y SciPy. Cada solución del corpus fue ejecutada y comprobada frente a pruebas visibles y pruebas ocultas adversariales de precisión numérica, broadcasting, tipos de datos y casos límite. La selección de checkpoint se hizo únicamente sobre validación (best_epoch=1). No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, hiperparámetros del LoRA ni si se aplicaron fases de RLHF o DPO.

La innovación destacable no es arquitectónica, sino metodológica: el uso de verificación por ejecución como filtro de calidad del corpus sintético y la evaluación con un conjunto oculto independiente del visible, lo que separa la tasa de aciertos visible (76,6 %) de la oculta (61,6 %).

## Capacidades

- Generación de código Python especializado en computación científica vectorizada con NumPy y SciPy, incluyendo operaciones de álgebra lineal, estadística numérica, broadcasting y control de tipos de datos.
- Razonamiento numérico y algorítmico orientado a precisión de coma flotante y manejo de casos límite (valores atípicos, ejes degenerados, formas incompatibles).
- Cumplimiento de restricciones de dominio impuestas durante el ajuste: rutinas sin E/S en disco, sin enlaces a GPU y sin librerías de trazado externas.
- Reducción del verbosidad en las respuestas: 860,0 tokens de salida medios frente a 1581,8 del modelo base en la suite del autor.
- Soporte de tool calling / function calling: no disponible (no documentado en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (modo de pensamiento, visión, audio): no disponibles.

## Casos de uso

- Generación de rutinas de álgebra lineal en producción: el adaptador produce funciones vectorizadas con NumPy que pueden integrarse en servicios de análisis numérico evitando bucles explícitos en Python, lo que reduce el coste de ejecución en pipelines de cálculo.
- Prototipado de análisis estadístico reproducible: adecuado para generar funciones de estadística descriptiva e inferencial con SciPy que el equipo revisa y ejecuta en cuadernos, gracias al filtrado del corpus por ejecución verificada.
- Asistencia en migración de código a vectorización: el modelo puede reescribir implementaciones iterativas en operaciones de arreglos, un caso frecuente al optimizar código científico heredado.
- Generación de código en un pipeline de CI con pruebas numéricas: las rutinas generadas pueden validarse automáticamente contra pruebas de tolerancia y formas de arreglo, aprovechando que el ajuste se hizo con arneses de verificación.
- Reducción de coste de inferencia en herramientas de autocompletado científico: los 860,0 tokens de salida medios frente a 1581,8 del base implican menos tiempo y menos tokens facturados por generación en integraciones interactivas.
- Educación y documentación técnica: generación de ejemplos ejecutables de broadcasting, manipulación de ejes y control de precisión para material formativo, con la ventaja de que las salidas están sesgadas hacia código que se ejecuta con NumPy y SciPy sin dependencias externas.
- Ajuste local en entornos sin GPU de datacenter: mediante el GGUF Q4_K_M del repositorio hermano, el modelo puede desplegarse con llama.cpp u Ollama en estaciones de trabajo, aunque el tamaño de 16,28 GB condiciona la memoria disponible.

## Benchmarks y rendimiento

Datos declarados por el autor en la suite `hard_test` (n=500, comparación con el modelo base idéntico):

| Modelo | All-NumPy+SciPy Pass@1 | Higiene | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 77,00 % | 99,2 % | 89,8 % | 77,0 % | 1005,1 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 66,40 % | 99,6 % | 88,0 % | 66,4 % | 948,1 |
| Inkling-2-Mini-PrismNumPy (26B-A3B MoE) | 61,60 % | 90,6 % | 76,6 % | 61,6 % | 860,0 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 51,60 % | 82,4 % | 64,8 % | 51,6 % | 1292,6 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 43,00 % | 58,8 % | 53,2 % | 43,0 % | 1785,7 |
| Qwen3.6-35B-A3B (qwen/qwen3.5-35b-a3b) | 41,00 % | 75,4 % | 54,4 % | 41,0 % | 1433,1 |
| Base idéntico (thinkingmachines/Inkling-2-Mini) | 16,20 % | 29,8 % | 17,4 % | 16,2 % | 1581,8 |

Mejora sobre el base: +45,40 puntos de Pass@1, +59,2 puntos en visible, +45,4 puntos en oculto y -45,6 % en tokens de salida medios.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La suite del autor es propia, sintética y autodeclarada, por lo que no es directamente comparable con benchmarks públicos.

## Requisitos de hardware

- Adaptador LoRA: 1,5 GB de repositorio; requiere cargar además el modelo base completo thinkingmachines/Inkling-2-Mini en memoria, con 26.000 millones de parámetros totales y 3.000 millones activos.
- VRAM estimada para el modelo base: no disponible con precisión al no declararse la longitud de contexto ni la precisión de los pesos del base. Como referencia de orden de magnitud, 26B en bf16 requieren aproximadamente 52 GB solo de pesos, más caché KV; con cuantización de 4 bits, alrededor de 14-16 GB, lo que concuerda con el GGUF Q4_K_M de 16,28 GB citado por el autor.
- GPU recomendadas: no disponibles en la información proporcionada. El autor no publica latencias ni pruebas de despliegue en hardware concreto.
- Encaje en GPU de consumo: con el GGUF Q4_K_M de 16,28 GB podría cargarse en GPU de 24 GB (clase RTX 4090) y, con cuantizaciones menores no publicadas, en configuraciones de 12-16 GB combinando descarga parcial a CPU; el adaptador por sí solo no reduce los requisitos del base.
- Opciones de despliegue: PEFT + transformers para el adaptador sobre el base; llama.cpp u Ollama con el GGUF Q4_K_M del repositorio hermano. vLLM y TGI no están documentados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 en suite `hard_test` | Higiene | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-PrismNumPy | 26B totales / 3B activos (MoE) | no disponible | 61,60 % | 90,6 % | Apache-2.0 | Hugging Face (adaptador y GGUF) |
| Base idéntico Inkling-2-Mini | 26B totales / 3B activos (MoE) | no disponible | 16,20 % | 29,8 % | no disponible en la información | Hugging Face |
| Qwen3.8-27B | 27B (según la model card del autor) | no disponible | 51,60 % | 82,4 % | no disponible en la información | Referenciado como qwen/qwen3.5-27b |
| Qwen3.6-35B-A3B | 35B totales / 3B activos | no disponible | 41,00 % | 75,4 % | no disponible en la información | Referenciado como qwen/qwen3.5-35b-a3b |

La comparativa se basa exclusivamente en las filas de la tabla publicada por el autor en la model card; no hay datos independientes de estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. El corpus de entrenamiento es totalmente sintético y generado por google/gemma-4-26b-a4b-it, por lo que puede heredar sesgos de ese generador y de las heurísticas de verificación.
- Riesgo de alucinación: no evaluado. La verificación por ejecución del corpus no garantiza corrección de las salidas en producción fuera de la distribución de pruebas; la caída entre pass visible (76,6 %) y oculto (61,6 %) indica generalización incompleta, con un 38,4 % de fallo en el conjunto oculto.
- Dominio estrecho: el ajuste cubre rutinas vectorizadas de NumPy y SciPy sin E/S en disco, sin enlaces a GPU ni librerías de trazado; fuera de ese alcance el comportamiento degrada hacia el modelo base.
- Idiomas: no declarados. No hay evidencia de soporte multilingüe específico tras el ajuste.
- Licencia y uso comercial: Apache-2.0 en el adaptador y en el dataset; el uso comercial depende también de los términos del modelo base thinkingmachines/Inkling-2-Mini, cuya licencia no se detalla en la información proporcionada y debe verificarse antes de desplegar.
- Métricas autodeclaradas: los benchmarks provienen del propio autor, con suite propietaria y sintética (n=500), sin replicación externa.
- Adopción nula: 0 descargas y 0 likes en el momento de la ficha, con creación y actualización el mismo día; no hay evidencia de uso en producción ni de revisión de la comunidad.
- Fecha de corte: la ficha se elabora con la información disponible el 29 de diciembre de 2026.
- Despliegue: el adaptador no es un modelo autónomo; requiere descargar el modelo base o usar el GGUF hermano de 16,28 GB, lo que condiciona la memoria de la máquina.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/flintglass/Inkling-2-Mini-PrismNumPy
- Repositorio GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismNumPy-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismNumPy-Hard-Corpus
