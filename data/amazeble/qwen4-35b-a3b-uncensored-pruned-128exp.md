# amazeble/Qwen4-35B-A3B-Uncensored-Pruned-128exp

## Resumen

Qwen4-35B-A3B-Uncensored-Pruned-128exp es una variante podada a nivel de expertos del modelo Qwen4-35B-A3B-Uncensored, publicada por el usuario amazeble en Hugging Face. Se trata de un modelo de arquitectura Mixture-of-Experts (identificada como `qwen4exp`) que parte de 256 expertos por capa y retiene 128, es decir, la mitad, mediante un proceso de seleccion automatica basado en puntuaciones combinadas de tres metodos: MSAN (70% de peso), frecuencia (15%) y AIMER (15%). El resultado se distribuye unicamente en formato GGUF, con un total de 18.920.993.920 parametros segun los metadatos del Hub y un tamano de repositorio de 15,3 GB.

El modelo es relevante como ejemplo de una tecnica de compresion agresiva de MoE: en lugar de cuantizar los pesos, elimina expertos completos para reducir el coste de memoria y computo manteniendo la mayor parte de la masa de enrutamiento. Segun la model card, la masa de enrutamiento retenida oscila entre el 56,3% y el 73,7% por capa, con una media del 68,9%. Se trata de un artefacto experimental de nicho, no de un lanzamiento oficial de Qwen, y no incluye resultados de benchmarks ni documentacion sobre licencia o idiomas.

La informacion disponible es limitada: no se especifican longitud de contexto, licencia, idiomas soportados ni pipeline, y la propia model card advierte de que el manifiesto de evaluacion es un plan de pruebas y no evidencia de rendimiento. Cualquier uso en produccion deberia ir precedido de una evaluacion propia frente al modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (`qwen4exp`) |
| Parametros totales | 18.920.993.920 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (nivel de cuantizacion concreto no disponible) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo deriva de una arquitectura Mixture-of-Experts denominada `qwen4exp`, con 256 expertos por capa en el modelo fuente. El proceso de poda reduce ese numero a 128 expertos por capa (rango automatico de retencion 128-128) mediante una seleccion combinada de tres metodos: MSAN con peso del 70%, frecuencia con peso del 15% y AIMER con peso del 15%. La seleccion se realiza con el modo `combine_score`, exponente de frecuencia MSAN de 0,5, exponentes de riesgo de metodo de 1,0 para los tres metodos, y proyecciones AIMER sobre `gate`, `up` y `down`. La politica MTP es `drop` y el `PLE split` es `False`.

El modelo fuente es `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` (fichero `Qwen4-35B-A3B-Uncensored-AD-Q4_K_M-00001-of-00002.gguf`), y la matriz de importancia (imatrix) empleada para la seleccion proviene de `unsloth/Qwen4-35B-A3B-GGUF` (`imatrix_unsloth.gguf_file`). El proceso de poda se ejecuto previamente y esta subida reutiliza las salidas guardadas sin volver a puntuar ni podar. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La model card incluye un aviso relevante: la rodilla de seleccion se encuentra en el limite de busqueda (128), por lo que el rango de candidatos puede no cubrir la transicion completa de rendimientos decrecientes. Ademas, documenta la cobertura de masa de enrutamiento por capa, con minimos notables en la capa 14 (56,3%), la capa 23 (60,5%) y la capa 22 (61,4%), y maximos en la capa 9 (73,7%) y la capa 13 (73,4%).

## Capacidades

- Generacion de texto conversacional: el tag `conversational` sugiere uso en dialogos, aunque no hay documentacion especifica de capacidades.
- Razonamiento y codigo: no disponible; no hay datos que confirmen estas capacidades en la variante podada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se indican idiomas soportados.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que el fichero GGUF es compatible con el despliegue mediante endpoints gestionados de Hugging Face.
- Fichero sidecar `MTP-QWEN4.gguf` generado junto al modelo principal, segun la model card.

## Casos de uso

- Evaluacion de tecnicas de poda de MoE: el modelo sirve como caso de estudio reproducible para medir el impacto de retener el 50% de expertos con una combinacion ponderada de MSAN, frecuencia y AIMER, comparando la salida frente al modelo fuente.
- Inferencia en hardware con VRAM limitada: al reducir el numero de expertos, el fichero GGUF de 15,3 GB puede cargarse en GPUs de consumo con cuantizacion adicional, algo inviable con el modelo fuente completo de 256 expertos.
- Despliegue en endpoints gestionados de Hugging Face: el tag `endpoints_compatible` permite servir el modelo sin infraestructura propia para pruebas de concepto.
- Experimentacion con modelos sin censura: el nombre indica que deriva de una variante "Uncensored", util para investigacion sobre alineamiento y filtros de contenido, siempre con las cautelas legales y eticas correspondientes.
- Analisis de cobertura de enrutamiento: los ficheros CSV y JSON de puntuaciones y mapas de retencion permiten estudiar que expertos se eliminan en cada capa y correlacionarlo con el comportamiento observado.
- Base para cuantizaciones posteriores: al estar en GGUF, puede convertirse a niveles Q4_K_M, Q5_K_M o Q8_0 con llama.cpp para ajustar el equilibrio entre calidad y memoria.
- Prototipado de asistentes conversacionales: el tag `conversational` y el formato GGUF permiten integrarlo en Ollama o llama.cpp para pruebas locales de dialogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el manifiesto de evaluacion es un plan de pruebas y no evidencia de resultados, y recomienda evaluar el modelo podado frente a su fuente antes de hacer afirmaciones de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 15,3 GB en GGUF; la VRAM necesaria depende del nivel de cuantizacion del fichero principal, no especificado. Como referencia, un GGUF de ~19.000 millones de parametros suele requerir entre 12 y 16 GB en cuantizaciones de 4-5 bits, mas overhead de contexto.
- GPU recomendadas: no disponible; no hay datos del autor. Por tamano, GPUs con 24 GB o mas (RTX 3090, RTX 4090, A10G, L4) serian candidatas razonables, pero no esta confirmado.
- Cabe en GPU de consumo: probablemente si en tarjetas de 24 GB con cuantizacion de 4 bits, sujeto a verificacion con el fichero real.
- Opciones de despliegue: llama.cpp, Ollama y endpoints gestionados de Hugging Face (tag `endpoints_compatible`). vLLM y TGI no estan confirmados para este artefacto GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Pruned-128exp | 18.920.993.920 (metadatos Hub) | no disponible | no disponible | GGUF | 128 de 256 expertos retenidos |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | no disponible | no disponible | no disponible | GGUF | Modelo fuente, 256 expertos |
| unsloth/Qwen4-35B-A3B-GGUF | no disponible | no disponible | no disponible | GGUF | Fuente de la imatrix |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a origen y formato.

## Limitaciones y advertencias

- La poda retiene solo entre el 56,3% y el 73,7% de la masa de enrutamiento por capa (media 68,9%), lo que implica perdida de cobertura en todas las capas y riesgo de degradacion de calidad frente al modelo fuente.
- La rodilla de seleccion esta en el limite de busqueda (128), por lo que el rango de candidatos puede no reflejar la transicion completa de rendimientos decrecientes.
- No hay benchmarks publicados; la model card advierte de que el manifiesto de evaluacion es un plan de pruebas, no evidencia de resultados.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible.
- El nombre incluye "Uncensored", lo que implica que el modelo fuente puede generar contenido sin los filtros habituales; deben aplicarse controles de contenido y evaluar riesgos legales y eticos antes de cualquier despliegue.
- Riesgo de alucinacion no cuantificado; al ser una variante podada sin evaluacion, no hay datos sobre su tasa de errores.
- El proceso de poda reutilizo salidas guardadas sin volver a puntuar; no se ha verificado la reproducibilidad del pipeline.
- El fichero sidecar `MTP-QWEN4.gguf` se genera junto al modelo principal, pero no se documenta su funcion ni su compatibilidad con las herramientas de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/amazeble/Qwen4-35B-A3B-Uncensored-Pruned-128exp
- Modelo fuente: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/blob/main/Qwen4-35B-A3B-Uncensored-AD-Q4_K_M-00001-of-00002.gguf
- Imatrix: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/main/imatrix_unsloth.gguf_file
