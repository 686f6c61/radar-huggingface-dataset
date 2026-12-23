# DrQianXu/Qwen3.8-27B-GSQ-RCO-GGUF

## Resumen

DrQianXu/Qwen3.8-27B-GSQ-RCO-GGUF es un repositorio de cuantizaciones GGUF no uniformes del modelo multimodal Qwen3.8-27B, generadas con los metodos GSQ (Gumbel-Softmax Quantization) y RCO (Riemannian Constrained Optimization), desarrollados en el Deep Algorithms and Systems Lab (DASLab) del Institute of Science and Technology Austria. A diferencia de la cuantizacion uniforme, que aplica un unico tipo de cuantizacion a todas las matrices de pesos, aqui se asigna un tipo distinto a cada tensor mediante una busqueda basada en gradientes que reparte la precision segun la sensibilidad de cada tensor bajo un presupuesto de tamano total.

El repositorio ofrece cuatro tamanos de cuantizacion (de 2,50 a 3,50 bits por peso) junto con el proyector de vision (`mmproj`) en BF16 para uso multimodal, y variantes opcionales con cabeza de prediccion multi-token (MTP) para decodificacion especulativa en `llama.cpp`. Los ficheros son GGUF estandar y funcionan sin modificaciones en `llama.cpp`, Ollama y LM Studio. El modelo base tiene 26.895.998.464 parametros (aproximadamente 27B) y el repo ocupa 81,4 GB en total.

Su relevancia radica en que permite ejecutar un modelo multimodal de 27B en hardware de consumo con perdidas de calidad minimas: la variante IQ3_S (3,50 bpw, 11,8 GB) iguala al modelo BF16 en AIME25 y LiveCodeBench v6 y queda a 0,51 puntos en GPQA-Diamond, con poco mas de una quinta parte del tamano original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; cuantizacion GGUF no uniforme por tensor) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS (2,50 bpw), IQ2_S (2,75 bpw), IQ3_XXS (3,00 bpw), IQ3_S (3,50 bpw); mmproj en BF16; variantes opcionales con cabeza MTP |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, de arquitectura no detallada en la informacion disponible. Lo que si se documenta es el proceso de cuantizacion post-entrenamiento, que combina dos metodos. GSQ (Gumbel-Softmax Quantization) realiza cuantizacion escalar de baja precision por tensor, aprendiendo conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajacion de Gumbel-Softmax; segun el autor, cierra la mayor parte de la brecha entre cuantizacion escalar y vectorial a 2-3 bits manteniendo formatos escalares desplegables en GGUF. RCO (Riemannian Constrained Optimization) asigna uno de K tipos de cuantizacion a cada uno de N tensores bajo un presupuesto de tamano total, reformulando la restriccion como una variedad riemanniana suave en espacio logit, lo que permite optimizar directamente sobre la perdida de tarea sin hiperparametros especificos de restriccion.

El repositorio incluye ademas una cabeza de prediccion multi-token (MTP) para decodificacion especulativa en `llama.cpp` (variantes `-mtp`, unos 0,35 GB mayores, con pesos identicos en calidad) y un proyector de vision (`mmproj`) en BF16 de 0,9 GB que sirve para todas las cuantizaciones. No se detallan los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Capacidades multimodales de vision: pipeline `image-text-to-text`, con codificador y proyector de vision incluidos via `mmproj`.
- Razonamiento y matematicas: evaluado en AIME25, con resultado 100,00 en la variante IQ3_S.
- Generacion de codigo: evaluado en LiveCodeBench v6, con 85,71 en la variante IQ3_S.
- Razonamiento cientifico: evaluado en GPQA-Diamond.
- Decodificacion especulativa mediante cabeza MTP en `llama.cpp` (variantes `-mtp`).
- Compatible con endpoints (`endpoints_compatible`) y con `llama.cpp`, Ollama y LM Studio.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local multimodal en GPU de consumo: la variante IQ3_S (11,8 GB) permite ejecutar un modelo de 27B con vision en tarjetas de 12-16 GB de VRAM, manteniendo calidad practicamente identica al BF16 en tareas de razonamiento y codigo.
- Asistente de codigo en estacion de trabajo: con LiveCodeBench v6 en 85,71 y 11,8 GB de peso, se puede integrar en editores o pipelines locales de revision de codigo sin depender de API externa.
- Analisis de documentos con imagenes: el proyector `mmproj` en BF16 habilita tareas image-text-to-text, como extraccion de informacion de capturas, diagramas o documentos escaneados, en entornos sin conexion.
- Razonamiento matematico en entornos aislados: AIME25 en 100,00 en IQ3_S lo hace adecuado para tutoria o resolucion de problemas en entornos con requisitos de privacidad.
- Servidor de inferencia autoalojado: los GGUF funcionan sin cambios en `llama.cpp` y Ollama, lo que facilita montar un endpoint compatible en infraestructura propia con presupuesto de memoria reducido.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye resultados frente a BF16 y frente a Unsloth Dynamic (UD), util para elegir el punto de operacion segun la restriccion de VRAM disponible.
- Aceleracion con decodificacion especulativa: las variantes `-mtp` permiten reducir latencia por token en `llama.cpp` sin cambiar la calidad de los pesos.

## Benchmarks y rendimiento

Los resultados publicados comparan las cuantizaciones frente al modelo base BF16 y frente a las cuantizaciones Unsloth Dynamic (UD) del mismo modelo base, con perplejidad en wikitext2, C4 y FineWeb-Edu, media de cinco tareas zero-shot (arc_easy, arc_challenge, hellaswag, winogrande, piqa), recuperacion relativa a BF16, y tres benchmarks de razonamiento y generacion: AIME25, GPQA-Diamond y LiveCodeBench v6.

| Metrica | Valor |
|---|---|
| IQ2_XS (2,50 bpw, 8,4 GB) | Zero-shot por encima del baseline BF16 |
| IQ2_S (2,75 bpw, 9,3 GB) | Iguala al modelo base en AIME25 |
| IQ3_XXS (3,00 bpw, 10,1 GB) | Punto de operacion solido en general |
| IQ3_S (3,50 bpw, 11,8 GB) | AIME25: 100,00; LiveCodeBench v6: 85,71; GPQA-Diamond: a 0,51 puntos del BF16; descrito como task-lossless |
| Tablas completas de perplejidad y recuperacion | No disponibles en la informacion proporcionada (la model card remite a tablas generadas con `tools/make_plots.py`) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,4 GB (IQ2_XS), 9,3 GB (IQ2_S), 10,1 GB (IQ3_XXS) y 11,8 GB (IQ3_S) solo para pesos; anadir el `mmproj` de 0,9 GB si se usa vision y el margen de contexto KV cache.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano de pesos, las variantes caben en GPU de consumo de 12-16 GB (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti 16 GB, RTX 4080/4090) y en GPU de datacenter como A100 o H100.
- Cabe en consumer GPU: si, en las variantes IQ2_XS a IQ3_S segun VRAM disponible.
- Opciones de despliegue: `llama.cpp`, Ollama y LM Studio (soporte explicito en la model card); vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles; la model card incluye una grafica de decodificacion especulativa con la cabeza MTP, pero sin cifras en el texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-GSQ-RCO-GGUF (este) | 26,9B | no disponible | IQ3_S: AIME25 100,00; LiveCodeBench v6 85,71; GPQA-Diamond a 0,51 del BF16 | apache-2.0 | GGUF en Hugging Face |
| Qwen3.8-27B (BF16 base) | 26,9B | no disponible | Referencia de calidad; tamano completo | apache-2.0 | Hugging Face |
| Qwen3.8-27B Unsloth Dynamic (UD) | 26,9B | no disponible | Usado como comparador en la model card; cifras no disponibles | apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card es una plantilla con campos marcados como intercambiables; parte de la informacion del modelo base (contexto, idiomas, datos de entrenamiento) no esta documentada.
- No hay resultados publicados de perplejidad ni de recuperacion zero-shot en el texto disponible; solo afirmaciones cualitativas y dos cifras concretas de IQ3_S.
- Las cuantizaciones de 2-3 bits pueden degradar tareas no evaluadas (tool calling, multilingue, vision) aunque el autor declare perdida nula en las metricas reportadas.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.
- La cabeza MTP solo aporta aceleracion en `llama.cpp`; en otros motores de inferencia puede no aprovecharse.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DrQianXu/Qwen3.8-27B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- Organizacion DASLab: https://github.com/IST-DASLab
- Repositorio de referencia del autor original de las cuantizaciones: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
