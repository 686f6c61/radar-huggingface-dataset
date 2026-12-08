# immiq/Index-Translate-2B-Orinfer-E8P-Q4A8

## Resumen

Index-Translate-2B-Orinfer-E8P-Q4A8 es una version cuantizada a 4 bits del modelo de traduccion IndexTeam/Index-Translate-2B, empaquetada por immiq especificamente para su despliegue en NVIDIA Jetson AGX Orin 64GB (arquitectura CUDA SM87). El modelo base es un transformer de 2.000 millones de parametros con arquitectura qwen3_5, que combina 18 capas con Gated DeltaNet (GDN) y 6 capas de atencion completa, con una ventana de contexto de 262.144 tokens. Esta version cuantizada reduce los pesos a aproximadamente 1,26 GB, lo que permite ejecutar el modelo en hardware de borde con memoria unificada.

La relevancia de este artefacto reside en su proceso de cuantizacion: no es una simple reduccion de precision, sino una combinacion de E8P-Q4-HQ (cuantizacion de 4 bits con codebook E8P) y destilacion de logits de extremo a extremo al estilo QuIP#, calibrada sobre corpus de traduccion multilingue en ocho idiomas. El autor reporta una reduccion del 43,3% en la divergencia KL respecto al checkpoint cuantizado anterior, con cero inversiones de alta confianza en 1.328 posiciones evaluadas. El modelo conserva capacidades de entrada de imagen y texto, y se distribuye bajo licencia Apache 2.0.

El paquete esta disenado como sustituto directo ("drop-in") para el runtime Orinfer v0.2.0, con contratos de kernel, digests de ejecucion y layouts fisicos de tensores verificados. No es un modelo para uso general en GPU de escritorio, sino un artefacto de despliegue optimizado para inferencia de traduccion en dispositivos Jetson, con soporte de MTP (multi-token prediction) nativo, prefix caching y batching continuo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido qwen3_5: 18 capas Gated DeltaNet (GDN) + 6 capas de atencion completa |
| Parametros totales | 2B (modelo base); pesos desplegados ~4,441 bits por parametro |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | E8P-Q4 (4 bits, codebook E8P) para pesos del trunk; W8 (int8) para out_proj/o_proj; KV cache INT8; estado GDN persistente en FP32 |
| Idiomas soportados | EN, ZH, JA, KO, DE, FR, ES, RU (corpus de calibracion); cobertura real no especificada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards: model.safetensors, runtime.safetensors, quantization.safetensors) + cache/model.json |

## Arquitectura y entrenamiento

El modelo base Index-Translate-2B emplea una arquitectura hibrida qwen3_5 que intercala 18 capas de Gated DeltaNet con 6 capas de atencion completa, una combinacion disenada para reducir el coste computacional del contexto largo manteniendo la capacidad de atencion global en puntos clave de la red. La ventana de contexto alcanza los 262.144 tokens, y el estado persistente de GDN se mantiene en FP32 mientras que la KV cache se almacena en INT8. El modelo base fue entrenado por IndexTeam; los detalles sobre volumen de tokens, composicion del dataset y si hubo RLHF/DPO no estan disponibles en la informacion proporcionada.

El proceso de cuantizacion de esta version es el elemento tecnico diferenciador. Parte de los pesos BF16 originales y aplica: (1) rotaciones de signos optimas por bloque de 128 para activaciones, calibradas sobre traduccion paralela multilingue en 8 idiomas y prompts de traduccion restringida `instTrans`; (2) LDLQ de Mahalanobis con Hessiano de rango completo sobre 65.536 tokens, con descenso coordinado ciclico de 2 barridos (beam 8/16, 5 multiplicadores de escala) en las 24 capas; (3) una estrategia dual para la matriz atada `embed_tokens`/`lm_head` que equilibra la fidelidad del Hessiano de proyeccion de salida con la reconstruccion de embeddings de tokens raros; y (4) destilacion de logits KL de extremo a extremo en 24 capas con SGD de Nesterov, congelando los codewords discretos y optimizando escalas de fila FP16 y pesos RMSNorm. El resultado se valida contra el paquete de ejecucion oficial SM87 de Orinfer v0.2.0.

## Capacidades

- Traduccion de texto multilingue en ocho idiomas (EN, ZH, JA, KO, DE, FR, ES, RU), incluyendo traduccion con restricciones duras y blandas via `instTrans`.
- Traduccion de documentos largos gracias a la ventana de 262.144 tokens.
- Entrada de imagen y texto (pipeline image-text-to-text), con soporte de multiples imagenes por peticion.
- Generacion de texto conversacional con plantilla de chat nativa.
- Modo thinking controlable: las peticiones de traduccion usan `enable_thinking: false`; el modo thinking sigue la plantilla del modelo original y expone la salida en `reasoning_content`.
- MTP (multi-token prediction) nativo para decodificacion especulativa, con hasta 3 borradores configurables (`--mtp-drafts 3`).
- Prefix caching y batching continuo para servir multiples peticiones concurrentes.
- Inferencia offline reanudable sobre trabajos JSONL mediante `orinfer batch`.
- API compatible con OpenAI Chat Completions (streaming SSE) y API compatible con Ollama.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion automatica en dispositivos de borde: el modelo cabe en 1,26 GB y se ejecuta en Jetson AGX Orin 64GB con memoria unificada, lo que permite desplegar traduccion multilingue en entornos sin conectividad o con requisitos de privacidad, como estaciones de trabajo aisladas o vehiculos.
- Traduccion de documentos largos: con 262.144 tokens de contexto, puede procesar contratos, informes o manuales completos en una sola pasada sin truncamiento, manteniendo coherencia terminologica a lo largo del documento.
- Traduccion restringida por terminologia: los prompts `instTrans` permiten imponer glosarios o restricciones duras y blandas, adecuado para localizacion de productos con terminologia corporativa fija.
- Servicio de traduccion multiusuario: el batching continuo y el prefix caching de Orinfer permiten atender varias peticiones concurrentes sobre una sola Jetson, con API compatible con OpenAI para integrarse en aplicaciones existentes.
- Traduccion de contenido con imagenes: el pipeline image-text-to-text permite traducir texto embebido en capturas, documentos escaneados o interfaces, usando `image_url` en la peticion.
- Procesamiento por lotes de corpus: `orinfer batch` con trabajos JSONL reanudables permite traducir grandes volumenes de texto de forma offline, reanudando tras interrupciones sin reprocesar lo ya completado.
- Integracion en pipelines de traduccion existentes: la compatibilidad con la API de Chat Completions de OpenAI y con Ollama reduce el trabajo de integracion en aplicaciones que ya usan esos formatos.

## Benchmarks y rendimiento

El autor publica una comparacion de calidad frente al profesor BF16 sobre 28 casos estrictamente reservados (2.358 posiciones), midiendo divergencia KL y Top-1:

| Checkpoint (1,26 GB, SM87) | KL global ↓ | Top-1 ↑ | Flips alta conf. ↓ | KL EN↔ZH ↓ | KL multilingue ↓ | KL instTrans ↓ | KL doc. largo ↓ | KL prosa general ↓ | KL MTP ↓ / Top-1 ↑ |
|---|---|---|---|---|---|---|---|---|---|
| Baseline v0.2.0 (solo pesos) | 0,04745 | 91,35% | 1 / 1328 | 0,0441 | 0,0330 | 0,0276 | 0,0454 | 0,0599 | 0,07770 / 87,51% |
| Actual E8P-Q4-HQ + destilacion E2E | 0,02689 (-43,3%) | 93,04% (+1,69 pp) | 0 / 1328 | 0,0257 (-41,7%) | 0,0276 (-16,4%) | 0,0131 (-52,5%) | 0,0270 (-40,5%) | 0,0304 (-49,2%) | 0,05064 (-34,8%) / 90,00% (+2,49 pp) |

El autor indica que, frente al suelo A8-only de KL=0,00251 (sin error de pesos), esta version elimina el 45,7% del KL reducible por cuantizacion a 4 bits, con 0/1328 inversiones de alta confianza. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU, COMET) en la informacion disponible. Los datos de rendimiento medido en Jetson aparecen truncados en la model card ("Measured performance: Jets..."), por lo que no se dispone de cifras de latencia o throughput.

## Requisitos de hardware

- VRAM / memoria: el paquete desplegado ocupa 1.262.497.024 bytes (~1,26 GB) en GPU, incluyendo escalas, constantes derivadas y excepciones de precision. La KV cache INT8 y el estado GDN FP32 anaden consumo adicional proporcional al contexto, no cuantificado en la informacion disponible.
- GPU objetivo: NVIDIA Jetson AGX Orin 64GB con arquitectura CUDA SM87. El paquete de ejecucion esta compilado especificamente para SM87.
- GPU de escritorio: no disponible. El artefacto no esta pensado para A100, H100 ni RTX 4090; requiere el binario aarch64 y el paquete de ejecucion SM87 de Orinfer.
- Opciones de despliegue: Orinfer v0.2.0 (CLI Rust aarch64), con API OpenAI Chat Completions, API compatible con Ollama y modo batch JSONL. No se menciona soporte de vLLM, llama.cpp, Ollama nativo ni TGI.
- Latencia y throughput: no disponibles (seccion truncada en la model card).
- Requisitos de software: driver NVIDIA CUDA, paquete de ejecucion `orinfer-exec-qwen35-2b-a8-sm87-v0.2.0` con digest `f5a1375161070837e64b9346394b040070ca3a98c133bb15b754077cbc0bf4ff`, y validacion previa con `orinfer validate-model`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Index-Translate-2B-Orinfer-E8P-Q4A8 (este) | 2B | 262.144 | E8P-Q4 + W8, KV INT8 | Apache 2.0 | Hugging Face + GitHub Release (SM87) |
| IndexTeam/Index-Translate-2B (base) | 2B | 262.144 | BF16 | Apache 2.0 | Hugging Face |
| Baseline v0.2.0 (solo pesos) | 2B | 262.144 | Cuantizacion solo de pesos | Apache 2.0 | Tag v0.2.0 del repo |

No se dispone de informacion sobre modelos alternativos de traduccion de tamano comparable (por ejemplo, NLLB, M2M-100 o SeamlessM4T) en los datos proporcionados, por lo que la comparativa se limita a las variantes del mismo modelo base. Los datos de rendimiento comparativo entre estas variantes figuran en la seccion de benchmarks.

## Limitaciones y advertencias

- El artefacto esta compilado exclusivamente para Jetson AGX Orin 64GB (SM87) y el runtime Orinfer v0.2.0; no es portable a otras GPU ni a otros runtimes sin recompilacion.
- La cuantizacion a 4 bits introduce divergencia respecto al modelo BF16: KL global de 0,02689 frente al suelo de 0,00251, aunque el autor reporta cero inversiones de alta confianza en la evaluacion.
- La calibracion se realizo sobre ocho idiomas (EN, ZH, JA, KO, DE, FR, ES, RU); el rendimiento en otros idiomas no esta documentado y podria degradarse.
- No se han publicado resultados en benchmarks estandar de traduccion (BLEU, COMET, MMLU) en la informacion disponible, lo que dificulta la comparacion con otros sistemas.
- Riesgo de alucinacion y sesgos: no documentado en la model card; al ser un modelo de traduccion, los errores pueden manifestarse como omisiones o invenciones de contenido en documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el runtime deben verificarse por separado; el binario y los cubins se distribuyen via GitHub Release bajo sus propios terminos.
- El uso de `enable_thinking: false` es obligatorio para peticiones de traduccion segun el autor; el modo thinking sigue la plantilla del modelo original y puede alterar el formato de salida.
- La seccion de rendimiento medido en la model card esta truncada, por lo que no hay cifras verificables de latencia o throughput en produccion.
- El modelo tiene 41 descargas y 0 likes en el momento de la ficha, lo que indica una adopcion muy limitada y poca validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/immiq/Index-Translate-2B-Orinfer-E8P-Q4A8
- Modelo base: https://huggingface.co/IndexTeam/Index-Translate-2B/tree/9bc08445315723eb9b77d1b93505915eb03c3f01
- ModelScope: https://modelscope.cn/models/iammiq/Index-Translate-2B-Orinfer-E8P-Q4A8
- Runtime Orinfer v0.2.0: https://github.com/iMMIQ/orinfer/releases/tag/v0.2.0
- Guia de serving: https://github.com/iMMIQ/orinfer/blob/v0.2.0/docs/serving.md
- README en chino: https://huggingface.co/immiq/Index-Translate-2B-Orinfer-E8P-Q4A8/blob/main/README_zh.md
