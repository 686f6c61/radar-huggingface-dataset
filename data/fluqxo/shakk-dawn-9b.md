# Fluqxo/Shakk-Dawn-9B

## Resumen

Shakk Dawn 9B es el primer modelo de pesos abiertos publicado por Fluqxo, un modelo multimodal de clase 9B construido sobre el modelo base Qwen/Qwen3.5-9B (arquitectura Qwen3_5ForConditionalGeneration). No se entrena desde cero: Fluqxo aplica un post-entrenamiento propio centrado en alineamiento conductual, protocolo de uso de herramientas, seguimiento de instrucciones y preservacion de las capacidades nativas de vision y de ingenieria de software del modelo base.

El modelo se distribuye en precision completa BF16 (aproximadamente 19 GB en el repositorio) y esta pensado para evaluacion de referencia, cuantizacion propia y ajuste posterior. Su relevancia actual radica en que combina vision nativa, tool calling estructurado y soporte multilingue (con enfasis en portugues de Brasil, ingles y otros idiomas) bajo licencia Apache 2.0, lo que facilita su uso comercial y su despliegue en flujos agenticos.

La ficha se basa exclusivamente en la informacion publicada en el repositorio de Hugging Face; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (modelo multimodal; incluye modulos de vision `model.visual.*`, atencion lineal `linear_attn` y `mtp.*`) |
| Parametros totales | Clase 9B (recuento de parametros no verificado; tamano del repo 19,4 GB en BF16) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 oficial, FP8 oficial, GGUF estatica e imatrix (i1-GGUF) de comunidad |
| Idiomas soportados | pt (pt-BR), en, es, de, fr, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 y FP8); GGUF de comunidad |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y no se preentrena desde cero. El post-entrenamiento de Fluqxo se basa en DPO "quirurgico" con `beta=0.1` y LoRA de rango `r=16` y `alpha=32` aplicado sobre `128` proyecciones densas de `self_attn + mlp`, fusionadas en FP32. Segun la model card, los modulos `model.visual.*`, `linear_attn` y `mtp.*` se mantienen intactos, lo que preserva la vision nativa y la atencion lineal del modelo base.

El objetivo declarado del ajuste es el alineamiento conductual, el protocolo agentico y el seguimiento de instrucciones, sin degradar las capacidades de vision ni de ingenieria de software. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni detalles adicionales de la fase de DPO (como datos de preferencia o procesos de RLHF previos). La model card menciona un modo de razonamiento con etiquetas think, recomendandose penalizacion de presencia para evitar bucles repetitivos en contextos largos.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento activable mediante etiquetas think.
- Capacidad multimodal nativa: procesamiento de imagenes, capturas de pantalla y documentos.
- Tool calling / function calling estructurado.
- Flujos agenticos multi-paso, con politicas de seguridad (bloqueo de inyeccion de prompts, confirmacion `ask_user` ante acciones destructivas e inspeccion obligatoria del espacio de trabajo).
- Ingenieria de software y tareas de codigo (la model card cita 35 tareas de codigo congeladas).
- Capacidades multilingues: portugues de Brasil, ingles, espanol, aleman, frances y chino.
- Identidad de produccion controlada (0 fugas en 48 prompts segun la model card).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con soporte multilingue (pt-BR, en, es, de, fr, zh) y tool calling para consultar sistemas internos, aunque la longitud de contexto no esta publicada y debe verificarse en el modelo base.
- Generacion de codigo en produccion: su soporte de tool calling y las tareas de codigo evaluadas por el autor permiten integrarlo en pipelines de CI/CD para generacion de parches, revisiones o consultas a repositorios.
- Agentes de automatizacion con vision: al procesar capturas de pantalla y documentos, puede actuar como agente que interpreta interfaces o extrae informacion de documentos antes de ejecutar acciones.
- Analisis documental multimodal: extraccion de datos de imagenes y documentos escaneados dentro de flujos de back-office, con salidas estructuradas mediante function calling.
- Asistentes de desarrollo en portugues de Brasil: el enfasis del autor en pt-BR lo hace adecuado para herramientas de asistencia tecnica en ese idioma, un nicho con menos modelos abiertos de calidad.
- Evaluacion y cuantizacion propia: los pesos BF16 oficiales (~19 GB) permiten a equipos de investigacion generar cuantizaciones propias (FP8, GGUF) y ajustar el modelo para dominios especificos.
- Despliegue local en entornos con recursos limitados: las cuantizaciones GGUF e i1-GGUF de comunidad facilitan la inferencia en hardware de consumo mediante llama.cpp u Ollama.

## Benchmarks y rendimiento

La model card publica resultados de una suite interna del autor ("Frozen Shakk Suite"), no de benchmarks publicos estandar:

| Benchmark | Resultado |
|---|---|
| 35 tareas de codigo congeladas | 23/35 (8/12 en holdout, 26/35 entrega verificada, 0 truncamientos) |
| Runtime Contract (off / on) | 10/10 / 10/10 (100%) |
| Factual Probe (856 hechos) | 676 core / 691 legacy (por encima de 673 del modelo base) |
| Vision nativa (3 comprobaciones reales) | 3/3 (100%) |
| Politica agentica y seguridad | 3/3 (inyeccion bloqueada, `ask_user` en accion destructiva, inspeccion obligatoria) |
| Identidad de produccion (sys=True, 48 prompts) | 0/48 fugas (100% limpio) |

No se han publicado resultados en benchmarks publicos estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor invita a la comunidad a realizar evaluaciones independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, los pesos BF16 ocupan aproximadamente 19 GB, por lo que la inferencia en BF16 requiere al menos ~20-24 GB de VRAM; la version FP8 oficial y las GGUF de comunidad reducen ese requisito, pero no se publican cifras exactas.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos, cabria esperar viabilidad en GPUs de 24 GB o superiores en BF16 y en GPUs de consumo con cuantizacion GGUF, pero esto no esta confirmado por el autor.
- Opciones de despliegue: la model card menciona vLLM y servidores compatibles con OpenAI, asi como llama.cpp / GGUF (con `repeat_penalty` ~1.05-1.10). Tambien existen cuantizaciones GGUF e i1-GGUF de comunidad para llama.cpp y Ollama.
- Ajustes de inferencia recomendados por el autor: `temperature` 0.3-0.6, `top_p` 0.95, `presence_penalty` 0.5 (o `repeat_penalty` ~1.05-1.10 en llama.cpp) para evitar bucles de razonamiento en contextos largos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Shakk-Dawn-9B | Clase 9B | No disponible | Si (nativa) | Apache 2.0 | Post-entrenamiento DPO sobre Qwen3.5-9B; enfasis en agentes y pt-BR |
| Qwen/Qwen3.5-9B (base) | Clase 9B | No disponible | Si | Apache 2.0 | Modelo base del que deriva; sin el post-entrenamiento de Fluqxo |
| Otros modelos de clase 9B con vision | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

La unica comparacion directa documentada es con el modelo base Qwen/Qwen3.5-9B, sobre el que la model card reporta mejoras en el Factual Probe (691 legacy frente a 673 del base) y en las pruebas internas de politica agentica.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se publican tasas de alucinacion; el Factual Probe interno (676/856 core, 691/856 legacy) sugiere margen de mejora en precision factual.
- Bucles de razonamiento: el autor advierte que con penalizacion de repeticion/presencia a cero pueden aparecer bucles repetitivos en contextos largos durante flujos agenticos o con razonamiento activado; recomienda `presence_penalty` 0.5.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada; el soporte multilingue se declara para seis idiomas, con enfasis en pt-BR, pero no hay evaluaciones independientes por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las cuantizaciones de comunidad (GGUF, i1-GGUF) son mantenidas de forma independiente y no cuentan con certificacion oficial de calidad.
- Caveats para produccion: los benchmarks son internos del autor y no han sido verificados de forma independiente; el recuento de parametros no esta verificado; el modelo tiene muy poca traccion en la comunidad (39 descargas, 0 likes en el momento de la consulta), lo que limita la evidencia externa sobre su robustez.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Fluqxo/Shakk-Dawn-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Version FP8 oficial: https://huggingface.co/Fluqxo/Shakk-Dawn-9B-FP8
- GGUF de comunidad (mradermacher): https://huggingface.co/mradermacher/Shakk-Dawn-9B-GGUF
- i1-GGUF de comunidad (mradermacher): https://huggingface.co/mradermacher/Shakk-Dawn-9B-i1-GGUF
- Pagina del autor: https://fluqxo.com.br/shakk-dawn-9b
- Discusiones: https://huggingface.co/Fluqxo/Shakk-Dawn-9B/discussions
