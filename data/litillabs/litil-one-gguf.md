# litillabs/LiTiL-One-GGUF

## Resumen

LiTiL One es un modelo de lenguaje de 27.000 millones de parametros (26.895.998.464 segun los pesos en safetensors) desarrollado por LiTiL Labs, especializado en tareas legales y de contratos: redlining, extraccion de clausulas, reconciliacion de calendarios contractuales y flujos agenticos con tool calling. La version aqui descrita es el paquete GGUF, derivado directamente del export de referencia en BF16 (no recuantizado desde FP8), pensado para ejecucion local en estaciones de trabajo y GPU unica de consumo.

El modelo se presenta como un modelo "Pareto frontier" para trabajo contractual: con 16,5 GB en cuantizacion Q4_K_M, el autor afirma que ningun modelo de pesos abiertos por debajo de 300B lo supera en completado de tareas completas, y que puede ejecutarse en un MacBook o Mac Studio de 32 GB o mas, o en una GPU unica de 24-32 GB. Incorpora contexto nativo de 256K tokens, plantilla de chat Qwen, proyector de vision F16 opcional para documentos escaneados y PDFs, y modo de razonamiento configurable.

La relevancia actual esta en el segmento de modelos verticales de tamano medio que compiten en tareas de dominio especifico (legal/contractual) frente a modelos frontier mucho mayores, manteniendo despliegue on-device. Es un modelo solo en ingles y con licencia Apache 2.0, lo que facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 / Qwen3.8 (soporte requerido en llama.cpp); 64 capas entrenadas |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K nativo |
| Tipos de cuantizacion | Q4_K_M, BF16 GGUF; proyector de vision F16 (`mmproj`) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base BF16 |
| Tamano de ficheros | Q4_K_M: 16,55 GB; BF16 GGUF: 53,81 GB; mmproj F16: 0,93 GB |
| Plantilla de chat | Plantilla Qwen embebida |
| Razonamiento | Modo thinking configurable (off / low / medium / xhigh) |
| Vision | Si, mediante proyector `mmproj` F16 opcional |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer compatible con las familias Qwen3.5 / Qwen3.8, con 64 capas entrenadas, tokenizer y plantilla de chat Qwen embebidos en el GGUF. El paquete GGUF se deriva del export de referencia en BF16 (no de FP8), lo que preserva la fidelidad de los pesos originales. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; el autor menciona entrenamiento "properly for contract work" y referencia un "Release Paper" externo.

Como innovaciones destacables en el paquete: perfilado de hardware verificado (Metal, CUDA, CPU) mediante presets JSON, presets de `llama-server` con `--models-preset` (perfiles `litil-one-q4`, `litil-one-q4-longctx`, `litil-one-q4-vision`, `litil-one-bf16`), soporte de `--reasoning off` para extraccion rapida de clausulas, y un proyector multimodal independiente para documentos escaneados. La atencion con `-fa on` (flash attention) esta recomendada en los comandos de ejemplo.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable (off, low, medium, xhigh).
- Trabajo contractual especializado: redlining, extraccion de clausulas, reconciliacion de calendarios y revision multi-documento.
- Tool calling / function calling y flujos agenticos multi-paso.
- Contexto largo nativo de 256K tokens para contratos extensos y multiples documentos.
- Vision para documentos escaneados y PDFs mediante el proyector `mmproj` F16.
- Compatibilidad con API OpenAI (`/v1/chat/completions`) y streaming.
- Plantilla de chat Qwen embebida, lo que facilita el uso con `--jinja` en llama.cpp.
- Capacidades multilingues limitadas: solo ingles declarado.
- Despliegue en llama.cpp, Ollama y LM Studio, con presets para Metal, CUDA y CPU.

## Casos de uso

- Revision y redlining de contratos: el modelo analiza acuerdos completos gracias a sus 256K tokens de contexto y propone marcas de redline, con razonamiento en nivel `xhigh` para revisiones multi-documento.
- Extraccion de clausulas a alta velocidad: con `--reasoning off` o nivel `low`, se usa para triage rapido de clausulas en grandes volumenes de contratos, priorizando latencia sobre profundidad.
- Reconciliacion de calendarios contractuales: cruza fechas, plazos y obligaciones entre varios documentos en una sola ventana de contexto.
- Procesamiento de documentos escaneados: combinando el GGUF de texto con el `mmproj` F16, procesa PDFs y escaneos sin OCR externo, util en due diligence.
- Asistente legal on-device: despliegue en MacBook o Mac Studio de 32 GB+ para despachos que requieren confidencialidad y no pueden enviar contratos a la nube.
- Agente contractual con tool calling: integrado via API compatible con OpenAI, puede invocar herramientas (busqueda documental, CRM, gestores de contratos) en flujos multi-paso.
- Servicio interno en GPU unica: despliegue en una GPU de 24-32 GB con llama-server u Ollama para equipos juridicos pequenos y medianos.
- Generacion de resumenes y comparativas entre versiones de contratos: apropiado por el contexto largo y el enfoque de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor afirma cualitativamente que "ningun modelo de pesos abiertos por debajo de 300B lo supera en completado de tareas completas" en trabajo contractual, y remite a un "Release Paper" externo para la evaluacion detallada, pero no se incluyen cifras en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere aproximadamente 16,5 GB de pesos mas overhead de contexto KV; BF16 GGUF requiere aproximadamente 53,8 GB; el proyector de vision anade 0,93 GB.
- GPU recomendadas: GPU unica de 24-32 GB para Q4_K_M (por ejemplo RTX 4090 de 24 GB, RTX 5090, A6000); GPU de 80 GB o 96-128 GB de memoria unificada para BF16 GGUF.
- Consumer GPU: si, Q4_K_M cabe en GPU de consumo de 24 GB (RTX 4090) y en Mac con 32 GB+ de memoria unificada (MacBook, Mac Studio).
- Despliegue: llama.cpp (`llama-server`), Ollama, LM Studio; el modelo base FP8 esta pensado para SGLang o vLLM en H100/H200/B300.
- Presets incluidos: perfiles verificados para Metal, CUDA y CPU, ademas de un INI de `llama-server` con cuatro configuraciones.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: requiere una build reciente de llama.cpp con soporte para arquitectura Qwen3.5 / Qwen3.8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiTiL One (GGUF) | ~27B | 256K | Contratos / legal, vision opcional | Apache 2.0 | HF (GGUF, BF16, FP8) |
| Modelos frontier de contratos (genericos) | 10x-100x mayores | no disponible | Generico | variable | API / nube |
| Modelos abiertos <300B (referencia del autor) | <300B | no disponible | Generico | variable | variable |

El autor situa a LiTiL One en la frontera de Pareto para trabajo contractual frente a modelos de pesos abiertos por debajo de 300B, pero no se proporcionan comparativas numericas detalladas ni modelos concretos con los que contrastar. No disponible informacion adicional para una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte declarado de castellano ni otros idiomas.
- Riesgo de alucinacion inherente a modelos de lenguaje; en dominio legal, toda salida debe ser revisada por un profesional cualificado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El rendimiento cualitativo declarado por el autor (frontera de Pareto) no esta respaldado por cifras publicadas en la model card.
- Requiere una build reciente de llama.cpp con soporte Qwen3.5 / Qwen3.8; versiones antiguas pueden fallar.
- El BF16 GGUF (53,8 GB) no cabe en GPU de consumo; requiere 80 GB o memoria unificada de 96-128 GB.
- La vision depende del `mmproj` F16 separado; sin el, no hay capacidades multimodales.
- Licencia Apache 2.0 permite uso comercial, pero el usuario es responsable del cumplimiento normativo en el ambito legal.
- El contexto de 256K incrementa notablemente el consumo de memoria KV; en configuraciones de 24 GB conviene reducir `-c` (el ejemplo usa 32768).

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/litillabs/LiTiL-One-GGUF
- Modelo base BF16: https://huggingface.co/litillabs/LiTiL-One
- Version FP8: https://huggingface.co/litillabs/LiTiL-One-FP8
- Coleccion LiTiL One: https://huggingface.co/collections/litillabs/litil-one-6b0dc11db79effee35b728f6
- Release Paper: https://litil.ai/litil-one
- Contacto LiTiL Labs: https://litil.ai/contact
