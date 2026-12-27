# mradermacher/Qwen4-35B-A3B-uncensored-lucid2-v2-i1-GGUF

## Resumen

`mradermacher/Qwen4-35B-A3B-uncensored-lucid2-v2-i1-GGUF` es una colección de cuantizaciones GGUF con pesos calibrados mediante matriz de importancia (imatrix) del modelo base `electroglyph/Qwen4-35B-A3B-uncensored-lucid2-v2`. Lo publica mradermacher, un cuantizador habitual en Hugging Face, y va dirigido a equipos que quieren ejecutar en local un modelo de gran tamaño sin necesidad de la versión en precisión completa.

El nombre indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, aunque los metadatos del Hub registran 56.376.690.560 parámetros en los pesos completos, una cifra que no coincide con la nomenclatura del nombre y que conviene tratar con cautela. La model card solo documenta una versión afinada con «shared-subspace-steering» y orientada a conversación en inglés, sin detalles sobre entrenamiento, longitud de contexto ni licencia.

Su relevancia práctica es acotada pero concreta: el repositorio ofrece 28 variantes de cuantización entre 20,1 GB (IQ1_S) y 51,8 GB (Q6_K), lo que permite desplegar modelos de este tamaño en estaciones de trabajo con 24-48 GB de VRAM o en configuraciones con descarga de capas a CPU. El repositorio completo ocupa 687,6 GB y acumula 8579 descargas y 0 «likes» en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura A3B del nombre; no se detalla en la model card |
| Parametros totales | 56.376.690.560 segun metadatos del Hub; el nombre indica 35B (dato contradictorio, no confirmado) |
| Parametros activos | 3.000 millones aproximados segun la nomenclatura A3B; no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 (imatrix dinámico): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K; también existe un repositorio de cuantizaciones estáticas |
| Idiomas soportados | Ingles (segun la model card del modelo base; no se documentan otros) |
| Licencia | no disponible |
| Formato de pesos | GGUF (incluye fichero imatrix de 0,5 GB para generar cuantizaciones propias) |

## Arquitectura y entrenamiento

La model card únicamente declara que se trata de cuantizaciones «weighted/imatrix» del modelo `electroglyph/Qwen4-35B-A3B-uncensored-lucid2-v2`, con `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`. No aporta información sobre estructura interna, número de capas, dimensión de las cabezas de atención, número de expertos ni política de enrutamiento. Tampoco se indica la longitud de contexto nativa ni si el modelo incorpora mecanismos de atención lineal o decodificación especulativa.

El tag `shared-subspace-steering` de la model card sugiere que el modelo base fue modificado mediante técnicas de direccionamiento en subespacios compartidos, presumiblemente para reducir los rechazos o el comportamiento censurado («uncensored» en el nombre). Se desconoce si el ajuste se aplicó antes o después del entrenamiento de instrucciones, qué datos se usaron y si hubo fases de RLHF o DPO. No hay información sobre el volumen de tokens de entrenamiento ni sobre la composición del corpus.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno segun los tags `conversational` y `en`.
- Razonamiento general y capacidad de seguir instrucciones, aunque no hay evaluación documentada que lo respalde.
- Uso como modelo «uncensored», es decir, con probabilidad reducida de rechazar solicitudes gracias al direccionamiento en subespacios compartidos.
- Compatibilidad con endpoints estándar del Hub (`endpoints_compatible`), lo que permite servirlo mediante la inferencia de Hugging Face o motores compatibles.
- No consta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento con etiquetas think.
- Multilingüismo: no documentado; la model card solo lista inglés.
- Ejecución en CPU y GPU a través de llama.cpp y derivados gracias al formato GGUF.

## Casos de uso

- Despliegue conversacional local: sirve para construir un asistente en inglés en estaciones de trabajo sin conexión externa, cargando la cuantización i1-Q4_K_M (36,7 GB) en un equipo con 48-64 GB de RAM o VRAM y atendiendo conversaciones multi-turno.
- Prototipado e investigación sobre modelos MoE: los 28 niveles de cuantización permiten estudiar la degradación de calidad entre IQ1_S (20,1 GB) y Q6_K (51,8 GB) manteniendo la misma arquitectura base, útil para trabajos sobre pareto de cuantización.
- Evaluación de direccionamiento de comportamiento: al venir de una versión «lucid2-v2» con shared-subspace-steering, es un candidato para comparar tasas de rechazo frente al modelo sin ajustar, siempre que se disponga de un banco de pruebas propio.
- Generación de texto offline en entornos con requisitos de privacidad: con cuantizaciones de 20-30 GB se puede ejecutar en una única estación de trabajo usando llama.cpp, sin salida a internet.
- Fine-tuning de bajo rango sobre GGUF y modelos de pesos abiertos: la disponibilidad del fichero imatrix (0,5 GB) y del repositorio de pesos originales facilita ajustes con LoRA/QLoRA antes de recuantizar.
- Demostraciones y experimentación docente: la cantidad de variantes y la ausencia de pesos en formato safetensors en este repositorio simplifican la tarea de enseñar el flujo de cuantización con llama.cpp.
- Integración en pipelines de inferencia compatibles con el Hub: el tag `endpoints_compatible` permite servirlo detrás de una API compatible con OpenAI a través de llama-cpp-python o vLLM en modo GGUF, siempre que la arquitectura esté soportada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas con modelos de referencia, y tampoco hay datos de perplexity por nivel de cuantización más allá de las notas cualitativas del autor.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (modelo de 56.376 millones de parámetros segun el Hub; si el nombre de 35B fuese correcto las cifras serian inferiores):
  - i1-IQ1_S / IQ1_M: 20,1-20,9 GB -> cabe en GPU de 24 GB con margen muy ajustado; calidad muy degradada segun el autor.
  - i1-IQ2_* / Q2_K: 22,2-25,7 GB -> RTX 4090 (24 GB) solo con cuantizaciones de 22-23 GB; por encima hay que repartir con CPU.
  - i1-IQ3_* / Q3_K_*: 26,4-31,0 GB -> requiere A6000 (48 GB) o reparto entre GPU y RAM.
  - i1-IQ4_XS / Q4_K_S / Q4_K_M: 31,6-36,7 GB -> una A100 40 GB o una RTX 6000 Ada 48 GB; en 24 GB hay que descargar capas a CPU.
  - i1-Q5_K_* / Q6_K: 40,8-51,8 GB -> A100 80 GB, H100 80 GB o dos GPU de 24 GB con tensores paralelos.
- GPU recomendadas: A100 80 GB o H100 80 GB para cuantizaciones Q5 y Q6; RTX 6000 Ada 48 GB o L40S 48 GB para Q4; RTX 4090 24 GB solo con IQ1/IQ2 o con descarga de capas.
- Consumo en consumer GPU: cabe en una RTX 3090/4090 (24 GB) únicamente con cuantizaciones IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S o, muy justo, IQ2_M. Para Q4_K_M se recomienda 48 GB de VRAM o 64 GB de RAM combinados.
- Opciones de despliegue: llama.cpp, llama-cpp-python y Ollama son los motores naturales para archivos GGUF. vLLM y TGI requieren soporte de la arquitectura concreta, no confirmado. Los endpoints del Hub son utilizables si la arquitectura está soportada.
- Latencia y throughput: no disponibles. El propio autor advierte de que cuantizaciones como Q4_0 son «fast, low quality» y Q4_K_M «fast, recommended», pero sin cifras medidas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones del modelo original, por lo que la comparativa se limita a la disponibilidad de variantes.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-lucid2-v2 (i1-GGUF, mradermacher) | 56.376M segun Hub (nombre indica 35B) | no disponible | no disponible | no disponible | Hugging Face, 28 cuantizaciones |
| Qwen4-35B-A3B-uncensored-lucid2-v2 (electroglyph, original) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B-uncensored-lucid2-v2-GGUF (mradermacher, cuantizaciones estáticas) | 56.376M segun Hub | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos MoE ~35B-A3B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes para comparar frente a alternativas de la misma categoría (por ejemplo, modelos MoE de tamaño equivalente en inglés y sin censura), y cualquier afirmación al respecto sería especulativa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial. Este es el principal bloqueo antes de considerar despliegues en producción.
- Discrepancia de tamaño: el nombre indica 35B-A3B pero los metadatos del Hub registran 56.376.690.560 parámetros. Hay que verificar la arquitectura real antes de planificar el hardware.
- Idiomas: solo se documenta inglés. No hay garantía de comportamiento en castellano ni en otros idiomas.
- Censura retirada: el apellido «uncensored» y el tag de shared-subspace-steering implican que el modelo puede generar contenido sensible que otros asistentes rechazarían. Se necesita filtrar la salida si se expone a usuarios finales.
- Sin benchmarks: no hay datos objetivos de calidad ni de degradación por cuantización; las notas del autor («for the desperate», «lower quality») son subjetivas.
- Modelo derivado de un tercero: `electroglyph/Qwen4-35B-A3B-uncensored-lucid2-v2` no documenta datos de entrenamiento, composición del corpus ni procedencia, lo que impide auditar sesgos o posibles contaminaciones.
- Riesgo de alucinación: no hay evaluación; en ausencia de datos sobre RLHF o DPO, la fiabilidad factual no puede presumirse.
- Formato GGUF: los ficheros de cuantización son de un solo uso para inferencia; el fine-tuning directo sobre ellos está limitado y requeriría trabajar con los pesos originales.
- Tamaño del repositorio: 687,6 GB en total; descargar el repositorio completo no es viable en la mayoría de entornos, hay que elegir una única variante.
- Fechas de creación y actualización muy recientes (24 y 25 de diciembre de 2026) con 0 «likes»: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF (i1): https://huggingface.co/mradermacher/Qwen4-35B-A3B-uncensored-lucid2-v2-i1-GGUF
- Repositorio GGUF estático: https://huggingface.co/mradermacher/Qwen4-35B-A3B-uncensored-lucid2-v2-GGUF
- Modelo base: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored-lucid2-v2
- Vista general y lista de descargas (hf.tst.eu): https://hf.tst.eu/model#Qwen4-35B-A3B-uncensored-lucid2-v2-i1-GGUF
- Fichero imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-uncensored-lucid2-v2-i1-GGUF/resolve/main/Qwen4-35B-A3B-uncensored-lucid2-v2.imatrix.gguf
- Cuantización recomendada Q4_K_M: https://huggingface.co/mradermacher/Qwen4-35B-A3B-uncensored-lucid2-v2-i1-GGUF/resolve/main/Qwen4-35B-A3B-uncensored-lucid2-v2.i1-Q4_K_M.gguf
- Guia de uso de GGUF enlazada por la model card: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
