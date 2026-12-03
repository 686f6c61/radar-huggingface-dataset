# mradermacher/Qwen3-4B-Outlaws-heretic-GGUF

## Resumen

Qwen3-4B-Outlaws-heretic-GGUF es una cuantizacion estatica en formato GGUF del modelo aminroumiany/Qwen3-4B-Outlaws-heretic, un derivado del Qwen3-4B de Alibaba que ha sido sometido a un proceso de "abliteration" (eliminacion de rechazos y capas de alineacion) para producir una variante sin censura. El encargado de la cuantizacion es mradermacher, un conocido publicador de pesos GGUF en Hugging Face que distribuye versiones optimizadas para inferencia local con llama.cpp y derivados.

El modelo base conserva la arquitectura transformer de Qwen3 con 4.022.468.096 parametros totales (aproximadamente 4 mil millones), lo que lo situa en la categoria de modelos pequenos aptos para hardware de consumo. Al estar cuantizado en multiples precisiones (desde Q2_K hasta f16), el repositorio ofrece opciones que van desde 1,8 GB hasta 8,2 GB, permitiendo desplegarlo en GPUs consumer con VRAM limitada.

Su relevancia actual radica en que combina el rendimiento del Qwen3-4B original con la ausencia de filtros de rechazo, algo demandado por investigadores que estudian el comportamiento de modelos sin alineacion, por desarrolladores que necesitan generar contenido creativo sin restricciones excesivas y por quienes realizan pruebas de robustez y evaluacion de sesgos. La licencia Apache 2.0 facilita su uso comercial, aunque con las cautelas propias de un modelo sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B emplea una arquitectura transformer densa (no MoE) con aproximadamente 4 mil millones de parametros. El derivado Outlaws-heretic se ha obtenido mediante técnicas de abliteration, que consisten en identificar y neutralizar las direcciones de activacion asociadas con el rechazo de peticiones y la alineacion de seguridad, de modo que el modelo deja de emitir respuestas de negativa ante contenidos que el modelo original rechazaria. Este proceso no requiere reentrenamiento completo, sino que se aplica sobre los pesos del modelo original.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO posteriores a la abliteration. La model card del repositorio de cuantizacion no incluye informacion sobre innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El autor de la cuantizacion indica que se trata de cuantizaciones estaticas, y que existen versiones con imatrix (weighted) en un repositorio separado.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de las capacidades del Qwen3-4B original.
- Razonamiento y respuesta a instrucciones sin los filtros de rechazo del modelo alineado.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de conversaciones multi-turno (el tag `conversational` aparece en el repositorio).
- Capacidades multilingues limitadas: el modelo declara unicamente ingles (`en`).
- Ausencia de mecanismos de rechazo (uncensored/decensored), lo que permite generar contenido que el modelo original bloquearia.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o modos de pensamiento (thinking) en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la abliteration afecta al comportamiento del modelo en comparacion con el Qwen3-4B original, midiendo tasas de rechazo, toxicidad y utilidad en tareas controladas.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera abordar temas sensibles sin las negativas del modelo alineado, aprovechando la ventana de contexto del modelo base.
- Pruebas de robustez y red teaming: uso como modelo "sujeto de prueba" para evaluar defensas de sistemas que filtran contenido generado por LLMs, ya que produce salidas que otros modelos rechazarian.
- Evaluacion de sesgos: analisis de como el proceso de abliteration afecta a los sesgos presentes en el modelo base, comparando distribuciones de respuestas.
- Despliegue local en hardware modesto: con cuantizaciones Q4_K_M (2,6 GB) o Q5_K_M (3,0 GB) puede ejecutarse en GPUs consumer de 6-8 GB de VRAM mediante llama.cpp u Ollama para prototipado rapido.
- Experimentacion con tecnicas de cuantizacion: el repositorio ofrece 12 variantes de cuantizacion, lo que permite comparar la degradacion de calidad (perplejidad) entre Q2_K y Q8_0 en un mismo modelo.
- Generacion de datos sinteticos para entrenamiento: util para crear datasets de texto sin las restricciones de contenido del modelo alineado, con la cautela de filtrar la calidad posteriormente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~1,8 GB; Q3_K_M ~2,2 GB; IQ4_XS ~2,4 GB; Q4_K_M ~2,6 GB; Q5_K_M ~3,0 GB; Q6_K ~3,4 GB; Q8_0 ~4,4 GB; f16 ~8,2 GB. A estas cifras hay que sumar el espacio para el contexto KV cache, que crece con la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU consumer con al menos 6 GB de VRAM para cuantizaciones Q4/Q5 (RTX 3060, RTX 4060, RTX 2070). Para Q8_0 o f16 se recomienda 8-12 GB (RTX 4070, RTX 3080). En GPUs de datacenter (A100, H100) el modelo es pequeno y se puede servir con alta concurrencia.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 6 GB o mas usando cuantizaciones Q4_K_M o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y otros runners compatibles con GGUF. El repositorio tambien declara compatibilidad con endpoints (`endpoints_compatible`). Para el modelo base en safetensors se puede usar transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Outlaws-heretic-GGUF (este) | 4,02 B | no disponible | Apache 2.0 | GGUF | Variante sin censura, solo ingles |
| Qwen3-4B (original) | 4,02 B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo alineado con filtros de rechazo |
| aminroumiany/Qwen3-4B-Outlaws-heretic | 4,02 B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar del que deriva este |
| Otras variantes abliterated de Qwen3-4B | ~4 B | no disponible | Apache 2.0 | safetensors, GGUF | Alternativas de la comunidad con proceso similar |

## Limitaciones y advertencias

- Modelo sin censura: la abliteration elimina los mecanismos de rechazo, por lo que puede generar contenido ofensivo, ilegal o danino sin advertencia. No es apto para aplicaciones de cara al publico sin filtros externos.
- Solo ingles: el modelo declara unicamente el idioma `en`; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Riesgo de alucinacion: como todo modelo de ~4 B de parametros, la tasa de alucinacion es mayor que en modelos grandes; no debe usarse como fuente de verdad sin verificacion.
- Sesgos: la abliteration puede amplificar sesgos del modelo base al eliminar las capas de alineacion que parcialmente los mitigaban. No se han publicado evaluaciones de sesgo en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario asume toda la responsabilidad legal sobre el contenido generado. La licencia enlazada corresponde al Qwen3-4B original.
- Calidad de cuantizaciones bajas: Q2_K y Q3_K_S degradan notablemente la calidad; el autor recomienda Q4_K_M o superiores para uso practico.
- Sin datos de benchmarks: no hay evidencia publicada del rendimiento de esta variante frente al Qwen3-4B original, por lo que la degradacion por abliteration no esta cuantificada.
- Contexto no documentado: no se especifica la longitud de contexto soportada en la model card de la cuantizacion; conviene consultar la del modelo base Qwen3-4B.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/Qwen3-4B-Outlaws-heretic-GGUF
- Modelo base sin cuantizar: https://huggingface.co/aminroumiany/Qwen3-4B-Outlaws-heretic
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Qwen3-4B-Outlaws-heretic-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3-4B-Outlaws-heretic-GGUF
- Modelo Qwen3-4B original: https://huggingface.co/Qwen/Qwen3-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B/blob/main/LICENSE
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
