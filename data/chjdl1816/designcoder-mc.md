# chjdl1816/designcoder-mc

## Resumen

DesignCoder 4B (checkpoint AdamW step200) es un ajuste fino supervisado (SFT) del modelo multimodal Qwen3.5-4B, publicado por el usuario chjdl1816 en Hugging Face. Está especializado en generación de interfaces web (HTML, CSS y JavaScript) mediante un protocolo de uso de herramientas que combina búsqueda de referencias de diseño (`design_search`) y búsqueda web (`websearch`) antes de emitir el código final. El modelo se presenta explícitamente como una inicialización para una fase posterior de aprendizaje por refuerzo (RL) dentro del proyecto DesignCoder, no como un modelo final de producción.

El checkpoint procede de la ejecución `designcoder_qwen3.5_4b_adamw_bs256_data41287_step200`, entrenada con AdamW (tasa de aprendizaje 2e-5), lote global de 256 y 41.287 trayectorias del dataset DesignCoder v2, durante 1,5066 épocas sobre 8 nodos de 8 GPU H20. Los pesos se exportan en BF16 completo, sin cuantización ni fusión de adaptadores LoRA, preservando byte a byte los pesos, el tokenizer, el processor y la plantilla de chat originales de Qwen3.5-4B.

Su relevancia es acotada pero concreta: es uno de los pocos checkpoints públicos que documenta con detalle un pipeline de agentes para diseño web (búsqueda de diseño, búsqueda web, generación de código en tres lenguajes) sobre una base de 4B parámetros con licencia Apache 2.0. No obstante, el propio autor advierte de que un prompt de un solo turno no reproduce el protocolo de herramientas y de que no se reclaman nuevos benchmarks en esta subida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, image-text-to-text) |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (contexto de inferencia declarado) |
| Tipos de cuantizacion | no disponible en el repo (pesos en BF16); al ser transformers/safetensors, admite cuantizacion posterior con herramientas externas |
| Idiomas soportados | no disponible (heredados de Qwen3.5-4B, no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un unico `model.safetensors`, BF16) |
| Modelo base | Qwen/Qwen3.5-4B |
| Tipo de ajuste | SFT (supervised fine-tuning) sobre 41.287 trayectorias |
| Optimizador / LR | AdamW, 2e-5 |
| Lote global | 256 |
| Hardware de entrenamiento | 8 nodos x 8 GPU H20 |
| Checkpoint | step200, epoca 1,5066 |
| Tamano del repo | 27,8 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, expuesta en transformers como `Qwen3_5ForConditionalGeneration`, es decir, un transformer multimodal capaz de procesar entradas de imagen y texto y generar texto. El ajuste fino es un SFT puro sobre 41.287 trayectorias del dataset DesignCoder v2, con AdamW a tasa 2e-5, lote global 256 y 8 nodos de 8 GPU H20, hasta el paso 200 (1,5066 épocas). No se documenta en la información disponible el uso de RLHF, DPO ni decodificación especulativa.

La innovación técnica no está en la arquitectura sino en el protocolo de agentes: el modelo emite llamadas en el formato `<tools>tool_name(...)</tools>`, recibe observaciones de herramientas y, en el turno final, produce bloques `<code lang="html">`, `<code lang="css">` y `<code lang="js">`. Se definen dos flujos: landing (`design_search -> websearch -> HTML/CSS/JS`) y dashboard (`design_search -> HTML/CSS/JS`). Los turnos de herramienta permiten 1.536 tokens nuevos y el turno final solicita 32.768 tokens, limitado por el contexto total de 32.768. La búsqueda web solicita cuatro candidatos por consulta. Los valores por defecto de inferencia son temperatura 0,6, top_p 0,95, top_k 20, repetition_penalty 1,0 y modo de razonamiento activado (etiquetas think).

## Capacidades

- Generación de código frontend en HTML, CSS y JavaScript estructurado en bloques etiquetados.
- Uso de herramientas (tool calling) con el protocolo `<tools>...</tools>` y consumo de observaciones.
- Razonamiento multi-paso orientado a agentes: encadena búsqueda de diseño, búsqueda web y generación final.
- Comprensión de entradas imagen-texto (pipeline image-text-to-text), útil para partir de referencias visuales.
- Modo de razonamiento (thinking) activado por defecto en la configuración de inferencia.
- Capacidades multilingües: no disponibles de forma explícita; dependen de la base Qwen3.5-4B.
- No se documentan capacidades de audio ni de visión más allá de la entrada de imagen propia del pipeline.

## Casos de uso

- Prototipado de landing pages: el modelo ejecuta el flujo `design_search -> websearch -> HTML/CSS/JS` para producir una página completa a partir de una descripción, aprovechando los 32.768 tokens de contexto para mantener referencias y código en una sola sesión.
- Generación de dashboards: con el flujo corto `design_search -> HTML/CSS/JS`, es adecuado para maquetar paneles de administración con estructura y estilos coherentes sin depender de búsqueda web.
- Inicialización de pipelines de RL: al ser un checkpoint SFT intermedio, sirve como punto de partida para entrenamiento por refuerzo con el agente RL alineado del proyecto DesignCoder.
- Investigación en agentes de código: su protocolo explícito de herramientas y sus límites de tokens por turno lo hacen útil para estudiar el comportamiento de agentes multi-paso en tareas de diseño.
- Generación de maquetas a partir de imágenes de referencia: gracias a la entrada image-text-to-text, puede tomar una captura o wireframe como condicionante y emitir el código correspondiente.
- Evaluación comparativa de checkpoints: el autor reporta una puntuación de 83,2948 frente a 76,2119 del checkpoint Muon step200 bajo la misma agregación `fixed-assets-layout-v1`, lo que permite usarlo como referencia en experimentos internos de evaluación de diseño.
- Automatización de tareas de frontend en entornos controlados: integrable vía transformers con el runtime oficial, siempre que se respete el protocolo de herramientas y no se espere un comportamiento correcto con prompts de un solo turno.

## Benchmarks y rendimiento

| Evaluacion | DesignCoder 4B AdamW step200 | DesignCoder 4B Muon step200 |
|---|---|---|
| 200 casos, agregacion `fixed-assets-layout-v1` | 83,2948 | 76,2119 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor advierte de que la identidad del juez original no está registrada y de que las cifras antiguas de la model card usan otras definiciones de agregación y no deben mezclarse. No se reclama ninguna evaluación nueva en GPU en esta subida.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 9,1 GB solo para pesos (4,54B x 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 12 y 16 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 5-6 GB de pesos; en 4 bits, alrededor de 3 GB de pesos, con margen adicional para el contexto.
- GPU recomendadas: A100 40/80 GB o H100 para el contexto completo de 32.768 tokens y lotes grandes; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en BF16 con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en BF16 con contexto recortado, y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (ruta oficial, con `infer_designcoder.py` del runtime de DesignCoder); vLLM, TGI, llama.cpp u Ollama requerirían conversión y no están documentados para este checkpoint.
- Latencia y throughput: no disponibles. El turno final solicita 32.768 tokens, lo que implica generaciones largas y costosas en tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DesignCoder 4B AdamW step200 | 4,54B | 32.768 | Agente de diseño web con tool use | Apache 2.0 | Hugging Face (chjdl1816/designcoder-mc) |
| Qwen3.5-4B (base) | ~4B | no disponible | Modelo multimodal generalista | no disponible | Hugging Face (Qwen/Qwen3.5-4B) |
| DesignCoder 4B Muon step200 | 4,54B | 32.768 | Mismo pipeline, optimizador Muon | no disponible | Referenciado en la model card, no enlazado |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría fuera del par AdamW/Muon reportado por el autor.

## Limitaciones y advertencias

- Es un checkpoint SFT intermedio concebido como inicialización para RL, no un modelo final pulido para producción.
- Un prompt de un solo turno no reproduce el protocolo de herramientas; sin el system prompt y las herramientas del runtime oficial el comportamiento se degrada.
- El contexto está limitado a 32.768 tokens y el turno final puede agotarlo, dejando poco margen para entradas largas.
- La evaluación retenida de 200 casos usa una agregación propia (`fixed-assets-layout-v1`) y un juez de identidad no registrada; no es comparable con benchmarks estándar.
- Riesgo de alucinación en referencias de diseño y resultados de búsqueda web, ya que el modelo genera y consume observaciones de herramientas.
- Sesgos conocidos: no documentados; hereda los de Qwen3.5-4B, no analizados en la model card.
- Idiomas soportados no declarados; el rendimiento fuera de inglés o chino no está verificado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe verificarse por separado.
- El DesignEvaluator es un modelo congelado de 9B separado y no se incluye en este repositorio.
- El repositorio sustituye a un checkpoint anterior seleccionado por error (AdamW step12588); conviene usar un directorio local limpio al cambiar de exportación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chjdl1816/designcoder-mc
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Runtime de DesignCoder: https://github.com/ZitengXue/DesignCoder/tree/main/examples/designcoder/runtime
- Repositorio DesignCoder: https://github.com/ZitengXue/DesignCoder
