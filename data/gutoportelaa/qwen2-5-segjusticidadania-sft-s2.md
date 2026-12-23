# gutoportelaa/qwen2.5-segjusticidadania-sft-s2

## Resumen

`gutoportelaa/qwen2.5-segjusticidadania-sft-s2` es un adaptador LoRA (PEFT) entrenado mediante ajuste supervisado (SFT) sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`. Lo desarrolla el usuario gutoportelaa en el marco de un trabajo final de la asignatura de Procesamiento de Lenguaje Natural de la UFPI (2026.2), y su objetivo es responder preguntas sobre producción científica brasileña en seguridad pública, justicia y ciudadanía a partir de fragmentos de contexto, citando el fragmento empleado y rechazando responder cuando la información no figura en dichos fragmentos.

El adaptador se entrena con LoRA de rango 16 sobre las proyecciones de atención y MLP, con un corpus de 2.705 pares instrucción/entrada/salida generados por un Qwen2.5-7B-Instruct local. Es relevante como ejemplo reproducible de un pipeline RAG con ajuste fino pequeño (repo de 0,1 GB) y porque documenta de forma explícita una degradación estadísticamente significativa del acierto respecto al modelo base (15/30 frente a 24/30, McNemar p = 0,012), lo que lo convierte en un caso de estudio útil sobre el compromiso entre adherencia al formato de citación y precisión de la respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA añade un conjunto reducido de parámetros entrenables (r = 16, α = 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible de forma explícita; el entrenamiento usó base en bf16 y AdamW de 8 bits. Al ser un adaptador PEFT, la cuantización depende del modelo base cargado |
| Idiomas soportados | Portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. El ajuste emplea LoRA con r = 16, α = 32 y dropout de 0,05 en las proyecciones q, k, v, o, gate, up y down. La configuración de entrenamiento es: tasa de aprendizaje 2·10⁻⁴, 2 épocas, lote efectivo de 16 (2 × 8 de acumulación), hasta 4.608 tokens por ejemplo, optimizador AdamW de 8 bits con calentamiento y decaimiento coseno, y pérdida calculada únicamente sobre los tokens de la respuesta.

Los datos son 2.705 pares `instruction`/`input`/`output` generados por un Qwen2.5-7B-Instruct local a partir del corpus del dataset `gutoportelaa/segjusticidadania-experimentos`: 1.844 preguntas ancladas con cinco fragmentos y respuesta terminada en `[k]`, 600 rechazos ("Não encontrado nos documentos.") y 261 resúmenes. El reparto es de 2.422 ejemplos de entrenamiento y 283 de validación (10 % de los documentos, separados por documento), sin que ningún documento origen de un ítem de benchmark entre en los pares. El mismo adaptador se usa también como modelo D1 (destilación de caja negra) en la cuestión 4 del trabajo.

## Capacidades

- Generación de texto en portugués con formato conversacional (plantilla de chat del modelo base).
- Respuesta a preguntas ancladas en contexto (RAG): recibe cinco fragmentos numerados y debe responder citando entre corchetes el índice del fragmento utilizado.
- Comportamiento de rechazo explícito: devuelve exactamente "Não encontrado nos documentos." cuando la respuesta no está en los fragmentos proporcionados.
- Generación de resúmenes a partir de fragmentos (261 ejemplos de resumen en el conjunto de entrenamiento).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido; el modelo base Qwen2.5-1.5B-Instruct sí incluye plantilla de chat, pero la model card no detalla capacidades adicionales del adaptador.
- Capacidad multilingüe limitada al portugués según la etiqueta de idioma declarada.

## Casos de uso

- Asistente de consulta sobre literatura científica brasileña en seguridad pública: el modelo recibe los cinco fragmentos recuperados por un recuperador híbrido (e5 + BM25) y responde citando el fragmento fuente, lo que permite verificar la trazabilidad de cada afirmación.
- Evaluación de sistemas RAG en entornos académicos: sirve como punto de comparación (junto con las variantes S1, S3 y S1m del mismo trabajo) para medir el efecto del ajuste fino sobre la adherencia al formato de citación y sobre la tasa de rechazo.
- Filtrado de respuestas no fundamentadas: la tasa de rechazo del 4/30 en el benchmark permite usar el adaptador en pipelines donde se prefiere no responder antes que responder sin evidencia en los fragmentos.
- Docencia e investigación en PLN: el repositorio documenta configuración e historial de pérdidas (`treino.json`), lo que facilita reproducir el experimento LoRA/SFT con un coste de cómputo bajo (repo de 0,1 GB).
- Prototipado de asistentes documentales con despliegue ligero: al ser un adaptador sobre un modelo de 1,5B, puede ejecutarse en GPU de consumo combinado con el modelo base en bf16 o cuantizado.
- Generación de resúmenes de conjuntos de fragmentos sobre un dominio acotado, aprovechando los 261 ejemplos de resumen incluidos en el entrenamiento.
- Base para experimentos de destilación de caja negra: el mismo adaptador actúa como modelo D1 en la cuestión 4 del trabajo, generando pares a partir de un profesor de 7B.

## Benchmarks y rendimiento

Evaluación sobre 30 preguntas ancladas del benchmark de evidencia (`itens/` del dataset), con los mismos cinco fragmentos fijos para todos los modelos (recuperador híbrido e5 + BM25), prompt en el formato de entrenamiento, generación voraz y hasta 160 tokens. El acierto se mide por la presencia de los términos clave de la respuesta de referencia. La prueba de múltiple elección usa 1.438 ítems de laguna (ley, sumilla, artículo, porcentaje, año) con selección por verosimilitud y sin contexto.

| Modelo | Acierto (30) | Cita el fragmento correcto | Rechazos | Termina por sí solo | McNemar frente a sin SFT | Múltiple elección (1.438) |
|---|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (sin SFT) | 24 | 3 | 0 | 29/30 | — | 50,4 % |
| S1, ajuste completo | 20 | 22 | 4 | 30/30 | p = 0,289 | 50,6 % |
| S2, LoRA (este modelo) | 15 | 24 | 4 | 30/30 | p = 0,012 | 49,4 % |
| S3, QLoRA | 18 | 23 | 4 | 30/30 | p = 0,109 | 49,7 % |
| S1m, ajuste completo, mejor punto de validación | 17 | 26 | 4 | 30/30 | p = 0,039 | 50,6 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 1.500 millones de parámetros; en bf16 requiere aproximadamente 3 GB de pesos más la caché KV. El adaptador LoRA añade un tamaño despreciable (el repositorio completo ocupa 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bf16; en cuantización de 4 bits (no documentada en la model card, pero aplicable al modelo base) cabe en GPUs de consumo de 4 GB o menos.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, y potencialmente en GPUs integradas o Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: la model card muestra el uso con `transformers` + `peft` (`PeftModel.from_pretrained`). No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador PEFT, estos motores requerirían fusionar el adaptador con el modelo base o soporte específico de LoRA.
- Latencia y throughput: no disponibles en la información proporcionada. La evaluación usó generación voraz con un límite de 160 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Acierto en el benchmark (30) | Cita correcta | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (base) | 1,5B | No disponible en la ficha | 24/30 | 3 | Apache 2.0 | Hugging Face |
| S1, ajuste completo (mismo trabajo) | 1,5B | No disponible | 20/30 | 22 | Apache 2.0 | No disponible como repo público en la información dada |
| S2, LoRA (este modelo) | 1,5B + LoRA | No disponible | 15/30 | 24 | Apache 2.0 | Hugging Face |
| S3, QLoRA (mismo trabajo) | 1,5B + LoRA | No disponible | 18/30 | 23 | Apache 2.0 | No disponible como repo público en la información dada |
| S1m, mejor punto de validación | 1,5B | No disponible | 17/30 | 26 | Apache 2.0 | No disponible como repo público en la información dada |

## Limitaciones y advertencias

- Benchmark pequeño: con 30 preguntas, diferencias de hasta unos 5 aciertos entre modelos no son estadísticamente significativas, según advierte la propia model card.
- Caída significativa de acierto respecto al modelo base: 15/30 frente a 24/30 (McNemar p = 0,012). Entre S1, S2 y S3 guardados al final del entrenamiento, es el único con degradación significativa; S1m, guardado en el mejor punto de validación, también cae (p = 0,039).
- Exceso de rechazos: los pares de entrenamiento contienen un 22 % de rechazos y los modelos ajustados rechazan más que la base, incluso cuando la respuesta sí está en los fragmentos (4 rechazos frente a 0 en la base).
- El SFT enseña el formato (citar y rechazar) pero no aporta conocimiento nuevo: la prueba de múltiple elección sin contexto no cambia (49,4 % frente a 50,4 % de la base).
- Las respuestas dependen exclusivamente de los fragmentos proporcionados y no sustituyen la lectura de las fuentes originales.
- Uso declarado de investigación y enseñanza; la licencia Apache 2.0 permite uso comercial, pero la model card no valida el modelo para producción.
- El adaptador requiere cargar el modelo base `Qwen/Qwen2.5-1.5B-Instruct`; no es un modelo autónomo.
- Idioma limitado al portugués según la etiqueta declarada; no se documenta rendimiento en otros idiomas.
- No se documentan sesgos específicos más allá de los heredados del modelo base y de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gutoportelaa/qwen2.5-segjusticidadania-sft-s2
- Dataset de experimentos: https://huggingface.co/datasets/gutoportelaa/segjusticidadania-experimentos
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
