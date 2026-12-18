# harvardok/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF

## Resumen
Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF (variante RVN) es una cuantizacion GGUF de un modelo Qwen3.8-27B de 27.000 millones de parametros sometido a un proceso de abliteracion en tres pasadas mediante la tecnica ARA (Arbitrary-Rank Ablation) implementada en la herramienta heretic. El autor del repositorio, harvardok, parte de la abliteracion previa de Tim Rohrbaugh (trohrbaugh/Qwen3.8-27B-heretic-ara) y aplica dos pasadas adicionales de optimizacion de pesos para eliminar rechazos residuales, reduciendo las negativas ante prompts daninos de 3/100 a 0-1/100 con un dano conductual bajo (KL 0.0085).

El modelo conserva la arquitectura del Qwen3.8 original: un hibrido Gated DeltaNet con 64 capas (16 de atencion estandar y 48 de atencion lineal DeltaNet), ventana de contexto de 262.144 tokens y un vocabulario de 248.320 entradas. Se distribuye en formato GGUF para llama.cpp, con variantes que incluyen la cabeza MTP (Multi-Token Prediction) para decodificacion especulativa.

Su relevancia actual radica en que ofrece una alternativa sin filtros de rechazo para investigacion, escritura creativa y roleplay, manteniendo la licencia Apache-2.0 del modelo base y un dano de comportamiento medido y documentado (KL 0.0085), lo que lo hace auditable frente a abliteraciones mas agresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.8 (`qwen3_5_text`), hibrido Gated DeltaNet: 64 capas (16 atencion estandar + 48 DeltaNet lineal) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | GGUF (familia `*-multilingual*.gguf`, 53 rutas legacy RVN, Q4_K_M legacy, `*-mtp.gguf`) |
| Idiomas soportados | no disponible (familia multilingue GGUF mencionada, sin lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo tambien con safetensors/transformers |

Otros datos tecnicos: hidden size 5120, 24 cabezas de atencion, 4 KV heads (GQA), head_dim 256, vocabulario 248.320. Tamano del repo: 1645,3 GB.

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen3.8 de tipo hibrido Gated DeltaNet, que combina 16 capas de atencion estandar con 48 capas de atencion lineal DeltaNet, lo que permite manejar contextos de 262K tokens con un coste computacional reducido frente a atencion cuadratica pura. La cabeza MTP (NextN) del modelo base esta excluida de los ficheros base y se distribuye aparte en los `*-mtp.gguf` para habilitar decodificacion especulativa.

El entrenamiento original del Qwen3.8-27B no se detalla en la informacion disponible (tokens, composicion del dataset, RLHF/DPO: no disponible). Lo que si se documenta es el post-entrenamiento mediante abliteracion ARA: en lugar de restar una unica direccion de rechazo en el espacio de activaciones, ARA trata la abliteracion como un problema de optimizacion matricial. Para cada modulo objetivo (out-projection de atencion y down-projection de MLP) se recogen activaciones con prompts benignos y daninos, y un optimizador LBFGS reescribe la matriz de pesos para preservar las salidas en prompts benignos (minimizando KL), acercar las salidas de prompts daninos a la variedad de los benignos (via distancias k-NN) y alejarlas adicionalmente de las salidas originales daninas (overcorrect). El proceso se aplico tres veces en total: una por trohrbaugh (KL 0.0535, rechazos 3/100) y dos adicionales por harvardok con el conjunto de parametros start 26, end 56, preserve 0.9432, steer 0.0009, overcorrect 0.5038, neighbor 10, logrando KL 0.0085 y rechazos 0-1/100.

## Capacidades
- Generacion de texto conversacional y de rol, con plantilla de chat oficial Qwen3.8 embebida en todos los artefactos multilingues y en las 53 rutas legacy RVN.
- Razonamiento y control de modo thinking mediante las etiquetas think oficiales de Qwen3.8 (verificado por el autor con una puerta de control tool-call/thinking por fichero).
- Tool calling / function calling compatible con la API de OpenAI, validado fichero a fichero segun la model card.
- Contexto largo de 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Decodificacion especulativa mediante la cabeza MTP embebida en los ficheros `*-mtp.gguf`.
- Generacion sin filtros de rechazo en las categorias eliminadas por la abliteracion (0-1/100 rechazos en evaluacion independiente), manteniendo ciertos guardrails de forma intencionada.
- Capacidades multilingues: la familia `*-multilingual*.gguf` sugiere soporte multilingue, pero no se detalla la lista de idiomas.

## Casos de uso
- Escritura creativa y narrativa sin restricciones: el modelo permite generar ficcion adulta, dialogos crudos o tramas sensibles sin rechazos, gracias a la abliteracion en tres pasadas y al contexto de 262K tokens para mantener coherencia en novelas largas.
- Roleplay de personajes y simulaciones conversacionales: la plantilla de chat Qwen3.8 embebida y el control de modo thinking permiten mantener personajes consistentes en sesiones multi-turno extensas.
- Investigacion sobre seguridad y alineamiento: sirve como objeto de estudio para medir el efecto de la abliteracion ARA (KL 0.0085, rechazos 0-1/100) frente al modelo base, con datos reproducibles de las pasadas aplicadas.
- Evaluacion de tecnicas de abliteracion: investigadores pueden comparar el modelo base, la variante heretic-ara de trohrbaugh y la RVN para analizar el compromiso entre eliminacion de rechazos y dano conductual.
- Despliegue local en llama.cpp/Ollama: los GGUF cuantizados permiten ejecutar un modelo de 27B en hardware de consumo o servidores modestos, con decodificacion especulativa via MTP para reducir latencia.
- Generacion de codigo y tareas tecnicas sin filtros: el soporte de tool calling validado y el contexto largo permiten integrarlo en pipelines de generacion asistida donde se requiera contenido tecnico sensible (explotacion, seguridad ofensiva) para investigacion autorizada.
- Procesamiento de documentos extensos: los 262K tokens de contexto permiten analizar contratos, informes o bases de codigo completas en una sola pasada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas del proceso de abliteracion:

| Metrica | Qwen3.8-27B-heretic-ara (fuente) | RVN (este modelo) |
|---|---|---|
| Rechazos ante prompts daninos | 3/100 | 0-1/100 |
| KL frente al modelo base | 0.0535 | 0.0085 |

No hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de ~27B en GGUF, las cuantizaciones Q4_K_M suelen requerir del orden de 16-18 GB de VRAM, pero el autor no publica cifras por cuantizacion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado por el autor; depende de la cuantizacion elegida dentro de la familia GGUF (53 rutas legacy RVN y familia multilingue).
- Opciones de despliegue: llama.cpp (formato GGUF nativo), compatible con endpoints estilo OpenAI segun los tags del repositorio; Ollama y vLLM no se mencionan explicitamente.
- Latencia y throughput: no disponible; los ficheros `*-mtp.gguf` habilitan decodificacion especulativa con la cabeza MTP de Qwen3.8, que reduce la latencia frente a decodificacion autoregresiva estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | KL | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen3.8-27B (base) | 27B | 262K | no disponible | 0 (referencia) | Apache-2.0 | safetensors |
| trohrbaugh/Qwen3.8-27B-heretic-ara | 27B | 262K | 3/100 | 0.0535 | Apache-2.0 | no disponible |
| harvardok RVN (este modelo) | 27B | 262K | 0-1/100 | 0.0085 | Apache-2.0 | GGUF |
| Qwen3.8-27B-Heretic Q4_K_M (legacy) | 27B | 262K | no disponible | no disponible | Apache-2.0 | GGUF |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion disponible no incluye otros modelos de la misma categoria. Frente a la fuente heretic-ara, RVN reduce rechazos de 3/100 a 0-1/100 y mejora el KL de 0.0535 a 0.0085, es decir, menor dano conductual con mayor eliminacion de negativas.

## Limitaciones y advertencias
- Modelo disenado con guardrails reducidos: la model card lo declara explicitamente no apto para todas las audiencias y restringido a mayores de 18 anos para investigacion, escritura creativa, roleplay y generacion sin censura.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; al tratarse de una abliteracion, el comportamiento en dominios sensibles puede desviarse del modelo base.
- Sesgos conocidos: no disponible; no se documentan analisis de sesgo.
- Idiomas: la lista de idiomas soportados no esta disponible; solo se menciona una familia multilingue de GGUF sin detalle.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el uso responsable y el cumplimiento de la legislacion local son responsabilidad del usuario segun la model card.
- Caveat de produccion: parte de los guardrails se mantienen de forma intencionada; el comportamiento no es completamente equivalente al de una abliteracion total. El fichero Q4_K_M legacy corresponde a una abliteracion anterior y esta superado por los ficheros RVN, que deben preferirse en despliegues nuevos.
- El repositorio ocupa 1645,3 GB, lo que exige planificar el almacenamiento y la descarga selectiva de cuantizaciones.
- Descargas y likes en el momento de la consulta: 0 y 0, sin validacion comunitaria registrada.

## Enlaces
- Hugging Face: https://huggingface.co/harvardok/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Abliteracion fuente: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Herramienta heretic (ARA): https://github.com/p-e-w/heretic
