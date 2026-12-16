# mradermacher/Nanbeige4.3-3B-Abliterated-Arete-i1-GGUF

## Resumen

Nanbeige4.3-3B-Abliterated-Arete-i1-GGUF es la version cuantizada en formato GGUF del modelo balllvin/Nanbeige4.3-3B-Abliterated-Arete, una variante "abliterated" (con las capas de rechazo eliminadas) del modelo Nanbeige 4.3 de 3B parametros, afinada mediante DPO (Direct Preference Optimization) bajo el proyecto Arete. La cuantizacion la realiza mradermacher usando el metodo i1 (imatrix) de llama.cpp, que aplica una matriz de importancia para preservar la calidad en cuantizaciones agresivas.

El modelo base emplea una arquitectura de transformer con bucles (looped-transformer), una variante que reutiliza bloques de capas para aumentar la profundidad efectiva sin incrementar el numero de parametros. Con aproximadamente 4.170 millones de parametros totales en los metadatos del Hub y soporte para ingles y chino, esta orientado a conversacion y generacion de texto.

Su relevancia practica radica en que ofrece una alternativa compacta (2-3 GB en cuantizaciones de 4 bits) ejecutable en GPU de consumo, con la particularidad de estar "abliterated": se han eliminado los mecanismos de rechazo del modelo original, lo que permite respuestas sin las restricciones habituales de alineamiento, algo relevante para investigacion sobre seguridad y jailbreaks, pero con implicaciones importantes para su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer con bucles) |
| Parametros totales | 4.169.800.704 (~4,17B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion i1/imatrix); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base Nanbeige 4.3-3B emplea una arquitectura de "looped transformer", en la que un conjunto de capas se ejecuta repetidamente en bucle para incrementar la profundidad efectiva del modelo sin aumentar el numero de parametros. Esta tecnica busca mejorar la capacidad de razonamiento manteniendo un coste computacional y de memoria reducido. Los tags del repositorio indican que el modelo ha pasado por un proceso de DPO (Direct Preference Optimization) para el ajuste de preferencias.

La variante "Abliterated" implica que se han aplicado tecnicas de abliteration para eliminar la direccion de rechazo en el espacio de activaciones, de modo que el modelo deja de negarse a responder ante peticiones que el modelo original rechazaria. El sufijo "Arete" corresponde al proyecto o configuracion de fine-tuning aplicada por el autor balllvin. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni detalles adicionales del proceso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Nanbeige 4.3-3B, aunque no se detallan en la informacion disponible).
- Respuestas sin rechazo ante peticiones restringidas gracias a la abliteration.
- Ajuste de preferencias mediante DPO, orientado a conversacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y chino.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el modelo permite estudiar el comportamiento de modelos "abliterated" y evaluar hasta que punto la eliminacion de la direccion de rechazo afecta a la utilidad y a la seguridad, sirviendo como sujeto de estudio en experimentos de red-teaming.
- Generacion de texto creativo sin restricciones: para proyectos de escritura creativa o generacion de contenido donde las restricciones del modelo original resultan limitantes, con cuantizaciones Q4_K_M (~2,7 GB) ejecutables en portatiles.
- Experimentos de jailbreak y evaluacion de robustez: como referencia para comparar la eficacia de tecnicas de abliteration frente a metodos de prompt engineering, dado que el modelo ya incorpora la modificacion en sus pesos.
- Despliegue local en GPU de consumo: con cuantizaciones Q4_K_S o Q4_K_M de 2,6-2,7 GB, puede ejecutarse en tarjetas con 4-6 GB de VRAM mediante llama.cpp u Ollama, adecuado para prototipos y demos.
- Fine-tuning posterior sobre dominios especificos: al estar bajo licencia Apache 2.0 y en formato GGUF, puede servir como base para ajustes ligeros (LoRA) en tareas concretas de generacion de texto en ingles o chino.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes de cuantizacion i1, lo que permite medir el impacto de la cuantizacion en la calidad de salida sobre un mismo modelo base.
- Chat conversacional bilingue ingles-chino en entornos con recursos limitados: util para asistentes sencillos en aplicaciones de bajo coste donde no se requiere un modelo de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB (IQ1_S) hasta 3,5 GB (Q6_K) segun la cuantizacion elegida; la recomendada Q4_K_M ocupa ~2,7 GB.
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor velocidad; A100/H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (Q4_K_S/Q4_K_M) o incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Abliterated-Arete-i1-GGUF | ~4,17B | No disponible | Apache 2.0 | GGUF (i1) | Variante abliterated + DPO, en/zh |
| Nanbeige4.3-3B (original) | ~3B | No disponible | No disponible | No disponible | Modelo base sin abliteration ni DPO |
| Llama 3.2 3B | 3,2B | 128K | Llama 3.2 Community | GGUF, safetensors | Modelo generalista de Meta, multilingue |
| Qwen2.5 3B | 3,1B | 32K | Apache 2.0 | GGUF, safetensors | Buen rendimiento en codigo y matematicas, multilingue |

La comparativa se ofrece como referencia de categoria (modelos de ~3B parametros); no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ilegal o inseguro; no es apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion presente como en cualquier modelo de 3B parametros; la cuantizacion agresiva (IQ1, IQ2) degrada aun mas la calidad.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no esta documentada en la informacion disponible, lo que dificulta planificar aplicaciones que requieran ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo abliterated puede acarrear responsabilidades legales y reputacionales.
- Las cuantizaciones de baja precision (IQ1_S, IQ1_M, IQ2_XXS) estan marcadas por el propio autor como "for the desperate" o "very low quality"; se recomienda Q4_K_M o superior para uso real.
- El modelo tiene 0 likes y 2317 descargas en el momento de la consulta; es un modelo de nicho con poca validacion comunitaria.
- No se dispone de informacion sobre el proceso de entrenamiento ni de evaluaciones de seguridad del modelo base.

## Enlaces

- Repositorio Hugging Face (cuantizacion i1): https://huggingface.co/mradermacher/Nanbeige4.3-3B-Abliterated-Arete-i1-GGUF
- Modelo base: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Abliterated-Arete-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Nanbeige4.3-3B-Abliterated-Arete-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
