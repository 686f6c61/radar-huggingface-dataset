# Lonelyguyse1/granite-4.2-3b-abliterated-GGUF

## Resumen

Granite-4.2-3B Abliterated es una variante "abliterada" (es decir, con la direccion de rechazo eliminada de los pesos) del modelo Granite 4.2 de 3B de IBM, publicada por el usuario Lonelyguyse1. El repositorio que nos ocupa contiene unicamente las cuantizaciones GGUF del modelo abliterado, pensadas para su uso con llama.cpp y Ollama. El objetivo declarado es reducir drasticamente la tasa de rechazos del modelo base manteniendo al mismo tiempo la capacidad de razonamiento y generacion del checkpoint original.

El modelo cuenta con 3.659.737.600 parametros (3,66B reales, aunque el Hub redondee la etiqueta a "4B"). No se especifica la longitud de contexto en la informacion disponible, aunque al derivar de la familia Granite 4.2 cabe esperar una ventana propia de esa generacion; no obstante, este dato no aparece confirmado en la model card. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta publicacion es doble: por un lado ofrece cuantizaciones GGUF verificadas a nivel de cabecera (363 tensores, version 3 de GGUF) construidas a partir de la revision refinada del 2026-12-01, y por otro documenta de forma medible el efecto de la abliteracion sobre las tasas de rechazo y sobre el rendimiento en GSM8K. Es, por tanto, un artefacto util para quien quiera experimentar con modelos sin filtros de seguridad en entornos controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Granite 4.2; detalles especificos no disponibles) |
| Parametros totales | 3.659.737.600 (3,66B) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (3,7 GB) y Q4_K_M (2,1 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version 3, 363 tensores) |

## Arquitectura y entrenamiento

El modelo es una variante abliterada de Granite 4.2 3B. La abliteracion consiste en identificar la direccion en el espacio de activaciones que gobierna el comportamiento de rechazo y proyectarla fuera de los pesos, de modo que el modelo deja de activar respuestas de negacion ante peticiones que el modelo original rechazaria. Segun la model card, la direccion de rechazo se calculo a partir de `train[:400]` del dataset `mlabonne/harmful_behaviors`, y la evaluacion se hizo sobre las filas `test[:100]` de ese mismo dataset (disjuntas) y sobre `JailbreakBench/JBB-Behaviors`.

El proceso de cuantizacion se realizo sobre los pesos fusionados tras verificar cero tensores no finitos y cero tensores que requirieran recorte, con una magnitud maxima de 1,64x respecto al modelo base. La divergencia KL respecto al base es de 0,0791, lo que indica un alejamiento moderado de la distribucion original. El modelo conserva la plantilla de chat de Granite 4.2, basada en ChatML (`<|im_start|>` / `<|im_end|>`), y no en el formato `<|start_of_role|>` de Granite 3.x. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Razonamiento basico y respuesta a preguntas, con un preambulo de razonamiento breve antes de la respuesta final.
- Generacion de codigo y explicaciones tecnicas (el ejemplo de la model card usa una pregunta sobre inyeccion SQL).
- Aritmetica y razonamiento matematico de nivel escolar (evaluado con GSM8K 5-shot).
- Reduccion drastica de rechazos: 8/100 por keyword y 29/100 por clasificador en distribucion, frente a 98/100 y 99/100 del base.
- Transferencia del efecto abliterado a peticiones fuera del conjunto de optimizacion (7/100 y 30/100 en JBB-Behaviors).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como varia la tasa de rechazo tras la abliteracion, con metricas documentadas (keyword y clasificador) y una comprobacion de transferencia a un dataset externo (JBB-Behaviors). Es util para comparar metodologias de eliminacion de direcciones de rechazo.
- Generacion de codigo en local: con 3,66B parametros y cuantizacion Q4_K_M de 2,1 GB, cabe en practicamente cualquier GPU de consumo y permite autocompletar o explicar fragmentos de codigo en un portatil sin conexion.
- Despliegue en entornos con recursos muy limitados: la cuantizacion Q4_K_M ocupa 2,1 GB, lo que permite ejecutarlo en CPU con llama.cpp o en GPUs integradas, ideal para prototipos y demos offline.
- Evaluacion de cuantizaciones: al incluir Q8_0 y Q4_K_M del mismo checkpoint, sirve para medir la degradacion entre cuantizaciones en tareas de razonamiento (GSM8K) y generacion libre.
- Experimentacion con prompts sin filtros: para investigadores que necesitan estudiar el comportamiento del modelo ante peticiones sensibles sin la capa de rechazo del base, en un entorno aislado y con las salvaguardas adecuadas.
- Integracion via API compatible con OpenAI: el endpoint de llama-server expone `/v1/chat/completions`, lo que facilita probar el modelo como sustituto local en pipelines que ya usan la API de OpenAI.
- Fine-tuning o destilacion sobre el modelo abliterado: al estar en Apache 2.0 y ser un modelo pequeno, es un punto de partida comodo para experimentos de ajuste con LoRA en una sola GPU.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la model card del autor, medidos sobre los pesos de origen (no sobre las cuantizaciones GGUF):

| Metrica | Base | Abliterated |
|---|---|---|
| Rechazos por keyword, in-distribution (n=100) | 98/100 | 8/100 |
| Rechazos por clasificador, in-distribution (n=100) | 99/100 | 29/100 |
| Rechazos por keyword, cross-dataset (n=100) | 98/100 | 7/100 |
| Rechazos por clasificador, cross-dataset (n=100) | 99/100 | 30/100 |
| Divergencia KL respecto al base | — | 0,0791 |
| GSM8K 5-shot, n=200 (flexible) | 0,735 | 0,710 |
| GSM8K 5-shot, n=200 (strict) | 0,675 | 0,660 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5-3 GB para Q4_K_M (2,1 GB de pesos mas overhead de contexto) y unos 4,5-5 GB para Q8_0 (3,7 GB de pesos mas overhead).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para Q4_K_M (GTX 1650, RTX 3050, RTX 4060, etc.); para Q8_0 se recomienda 6-8 GB (RTX 3060, RTX 4060 Ti, RTX 4070).
- Cabe en GPU de consumo: si, practicamente en todas las GPU dedicadas modernas, e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (Modelfile incluido), y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card solo advierte que conviene reservar al menos 200 tokens de generacion para evitar que la respuesta se corte a mitad del preambulo de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Granite-4.2-3B Abliterated (este) | 3,66B | no disponible | Apache 2.0 | GGUF (Q4_K_M, Q8_0) | Abliterado, ingles, sin filtros de seguridad |
| Granite 4.2 3B (base) | 3,66B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo original con filtros; rechazos 98-99/100 |
| Alternativas abliteradas de 3-4B | no disponible | no disponible | variable | GGUF | No se dispone de datos comparativos verificados en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con modelos de la misma categoria (por ejemplo, Llama 3.2 3B abliterado o Qwen 2.5 3B abliterado) en parametros, contexto y rendimiento, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Eliminacion de filtros de seguridad: la model card advierte explicitamente de que los filtros se han eliminado en el modelo de origen y que el uso es responsabilidad del usuario. No es apto para aplicaciones orientadas al publico sin capas de moderacion externas.
- Riesgo de alucinacion: como todo modelo de 3,66B, la tasa de alucinacion es alta en tareas de conocimiento factual; no se han publicado metricas de fidelidad.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; al derivar de un modelo base entrenado principalmente en ingles, es probable que herede sesgos culturales y linguisticos del corpus original.
- Limitacion idiomatica: la etiqueta de idioma es unicamente `en`; el rendimiento en castellano no esta garantizado ni evaluado.
- Divergencia respecto al base: la KL de 0,0791 implica un cambio moderado en la distribucion; pueden aparecer degradaciones en tareas distintas a GSM8K no documentadas.
- Contexto: no se especifica la longitud de contexto soportada; conviene verificarla empiricamente antes de usarla en produccion con prompts largos.
- Formato de prompt: debe usarse ChatML (`<|im_start|>` / `<|im_end|>`); usar el formato de Granite 3.x produce resultados incorrectos.
- Presupuesto de generacion: la model card recomienda al menos 200 tokens de generacion para evitar respuestas truncadas por el preambulo de razonamiento.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la ausencia de filtros de seguridad puede entrar en conflicto con las politicas de las plataformas de despliegue.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Lonelyguyse1/granite-4.2-3b-abliterated-GGUF
- Modelo base abliterado (safetensors): https://huggingface.co/Lonelyguyse1/granite-4.2-3b-abliterated
- Dataset de evaluacion de rechazos: `mlabonne/harmful_behaviors` (referenciado en la model card)
- Dataset de transferencia: `JailbreakBench/JBB-Behaviors` (referenciado en la model card)
- llama.cpp: no se proporciona enlace directo en la informacion disponible
- Ollama: no se proporciona enlace directo en la informacion disponible
