# Fluqxo/Shakk-Dawn-9B-FP8

## Resumen

Shakk Dawn 9B es el primer modelo de pesos abiertos publicado por Fluqxo (fluqxo.com.br), un modelo multimodal de clase 9B construido sobre `Qwen/Qwen3.5-9B` (`Qwen3_5ForConditionalGeneration`, Apache 2.0). No se ha preentrenado desde cero: el trabajo de Fluqxo se centra en postentrenamiento para alineamiento conductual, protocolo de uso de herramientas, seguimiento de instrucciones y preservacion de las capacidades nativas de vision e ingenieria de software del modelo base.

Esta ficha corresponde a la version oficial cuantizada en FP8 (`~12 GB` en el repositorio), con los pesos de la torre visual (`model.visual.*`) mantenidos en BF16 para no degradar la percepcion de imagenes. El modelo declara soporte nativo de vision (imagenes, capturas de pantalla, documentos), tool calling estructurado y seis idiomas (portugues, ingles, espanol, aleman, frances y chino), con enfasis especial en portugues de Brasil.

Su relevancia practica es doble: por un lado, ofrece una alternativa Apache 2.0 desplegable en GPUs de 24 GB o mas (NVIDIA L4, L40S, RTX 4090) con pesos FP8 listos para servir; por otro, documenta un proceso de DPO quirurgico con LoRA sobre proyecciones densas, lo que resulta interesante como receta reproducible de postentrenamiento sobre un modelo multimodal ya existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForConditionalGeneration` (torre visual + atencion lineal `linear_attn` + `mtp.*`), derivada de Qwen/Qwen3.5-9B |
| Parametros totales | 9.653.104.368 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 oficial (torre visual en BF16); GGUF estatica e i1-GGUF (imatrix) de la comunidad; BF16 oficial en repositorio separado |
| Idiomas soportados | Portugues (pt-BR), ingles, espanol, aleman, frances y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8); GGUF en cuantizaciones de la comunidad |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B`, un modelo multimodal con torre visual (`model.visual.*`), atencion lineal (`linear_attn`) y cabezas `mtp.*`. Sobre esa base, Fluqxo aplico un DPO quirurgico con `beta=0.1` y LoRA de rango `r=16`, `alpha=32` sobre `128` proyecciones densas de `self_attn` y `mlp`. Los adaptadores se fusionaron en FP32, manteniendo intactos los modulos visuales, de atencion lineal y `mtp.*`. El objetivo declarado del postentrenamiento es el alineamiento conductual, el protocolo de tool calling y el seguimiento de instrucciones, sin sacrificar vision ni capacidades de ingenieria de software.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de preferencias ni si hubo etapas adicionales de RLHF. La cuantizacion FP8 afecta a los pesos densos, mientras que la torre visual se conserva en BF16. El autor recomienda ajustes de inferencia concretos para flujos agenticos y de razonamiento: temperatura entre 0.3 y 0.6, `top_p=0.95` y `presence_penalty=0.5` en vLLM o servidores compatibles con OpenAI (o `repeat_penalty` de 1.05 a 1.10 en llama.cpp/GGUF), para evitar bucles repetitivos de razonamiento en contextos largos cuando la penalizacion es cero.

## Capacidades

- Generacion de texto multimodal: procesa imagenes, capturas de pantalla y documentos junto con texto.
- Razonamiento con modo thinking (etiquetas think) y flujos de multiples pasos.
- Tool calling y function calling estructurado, con protocolo agentico propio.
- Capacidades de agente: politicas de seguridad verificadas por el autor (bloqueo de prompt injection, `ask_user` ante acciones destructivas, inspeccion obligatoria del espacio de trabajo).
- Ingenieria de software y generacion de codigo, heredadas del modelo base y reforzadas en el postentrenamiento.
- Multilingue: portugues de Brasil, ingles, espanol, aleman, frances y chino.
- Identidad de produccion controlada: el autor reporta 0/48 fugas en 48 prompts con `sys=True`.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con entrada de imagenes (capturas, documentos) gracias a la torre visual en BF16 y al soporte multilingue en seis idiomas.
- Agentes de escritorio o navegador: el modelo puede interpretar capturas de pantalla y emitir llamadas a herramientas estructuradas, con politicas de seguridad que exigen confirmacion del usuario antes de acciones destructivas.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para tareas de edicion y revision, con temperatura recomendada de 0.3 para fiabilidad agentica.
- Procesamiento de documentos escaneados: extraccion de informacion de facturas, formularios y PDFs renderizados como imagen, combinando vision y salida estructurada.
- Asistentes en portugues de Brasil: el modelo declara soporte solido de pt-BR, lo que lo hace adecuado para productos orientados al mercado brasileno con licencia Apache 2.0.
- Despliegue en infraestructura moderada: con pesos FP8 de ~12 GB cabe en GPUs de 24 GB (L4, L40S, RTX 4090), lo que permite servir el modelo en entornos de produccion sin clústeres de gran escala.
- Evaluacion de alineamiento y seguridad: util como base para investigacion en DPO y politicas agenticas, dado que el autor publica la receta de adaptacion y metricas internas auditadas.

## Benchmarks y rendimiento

El autor publica una suite interna congelada ("Frozen Shakk Suite"), no benchmarks publicos estandar:

| Benchmark | Resultado |
|---|---|
| 35 tareas de codigo congeladas | 23/35 (8/12 holdout, 26/35 entrega verificada, 0 truncamientos) |
| Runtime Contract (off / on) | 10/10 / 10/10 (100%) |
| Sonda factual (856 hechos) | 676 core / 691 legacy (por encima de 673 del base) |
| Vision nativa (3 comprobaciones reales) | 3/3 (100%) |
| Politica de agente y seguridad | 3/3 (prompt injection bloqueado, `ask_user` en accion destructiva, inspeccion obligatoria) |
| Identidad de produccion (`sys=True`, 48 prompts) | 0/48 fugas (100% limpio) |

No se han publicado resultados de benchmarks publicos estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor invita explicitamente a la comunidad a realizar evaluaciones independientes.

## Requisitos de hardware

- VRAM estimada: ~12 GB para los pesos FP8 en el repositorio; el autor indica despliegue en GPUs de 24 GB o mas para margen de contexto y KV cache.
- GPU recomendadas: NVIDIA L4, L40S (mencionadas por el autor); RTX 4090 (24 GB) es compatible con el tamano de pesos.
- Consumer GPU: si, en GPUs de 24 GB o superiores; en GPUs de 16 GB habria que recurrir a las cuantizaciones GGUF de la comunidad (no se detallan tamanos concretos).
- Opciones de despliegue: vLLM y servidores compatibles con OpenAI (el autor da ajustes especificos para vLLM); llama.cpp/Ollama mediante las GGUF de mradermacher.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Shakk-Dawn-9B-FP8 | 9,65B | no disponible | Apache 2.0 | Hugging Face, FP8 oficial + GGUF comunidad | Multimodal, tool calling, DPO propio |
| Qwen/Qwen3.5-9B | ~9B | no disponible | Apache 2.0 | Hugging Face (modelo base) | Base sin postentrenamiento de Fluqxo |
| Otros 9B multimodales | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

La comparativa se limita al modelo base, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos; al derivar de Qwen3.5-9B, hereda los del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la sonda factual interna muestra 676/856 hechos core, lo que implica margen de error.
- Bucles de razonamiento: el autor advierte que con penalizacion de repeticion/presencia a cero pueden aparecer bucles repetitivos en contextos largos con modo thinking o agentico; recomienda `presence_penalty=0.5` o `repeat_penalty` 1.05-1.10.
- Contexto: la longitud de contexto no esta documentada en la ficha; conviene verificarla en la configuracion del modelo antes de usarlo en produccion.
- Idiomas: aunque declara seis idiomas, el enfasis del postentrenamiento es pt-BR e ingles; el rendimiento en espanol, aleman, frances y chino no esta medido.
- Cuantizacion: las GGUF de la comunidad no estan certificadas por Fluqxo y pueden degradar calidad respecto a FP8/BF16.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base Qwen3.5-9B.

## Enlaces

- Hugging Face (FP8): https://huggingface.co/Fluqxo/Shakk-Dawn-9B-FP8
- Hugging Face (BF16 oficial): https://huggingface.co/Fluqxo/Shakk-Dawn-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Pagina del autor: https://fluqxo.com.br/shakk-dawn-9b
- GGUF comunidad: https://huggingface.co/mradermacher/Shakk-Dawn-9B-GGUF
- i1-GGUF comunidad: https://huggingface.co/mradermacher/Shakk-Dawn-9B-i1-GGUF
- Discusiones: https://huggingface.co/Fluqxo/Shakk-Dawn-9B/discussions
