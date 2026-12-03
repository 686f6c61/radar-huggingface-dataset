# eousphoros/turnstone-lambda-671.2-bf16

## Resumen

Turnstone Lambda 671.2 (BF16) es un modelo multimodal de tipo image-text-to-text desarrollado por el usuario eousphoros dentro de la serie experimental "Turnstone Lambda", orientada a la investigacion sobre aprendizaje por refuerzo y personalidad ("persona model series"). Se distribuye como un fine-tune del checkpoint base `eousphoros/turnstone-lambda-671` y se publica en formato BF16 (con `A_log` en FP32) acompanado de una torre de vision y de una cabeza draft DSpark para decodificacion especulativa. El modelo se etiqueta explicitamente como `experimental` y `preview`, por lo que no debe considerarse una version estable de produccion.

Con 27.781.427.952 parametros (unos 27,8 mil millones) y un repositorio de 57,7 GB, se situa en la franja de modelos densos de ~28B. La arquitectura declarada en los tags es `qwen3_5`, lo que sugiere una base derivada de la familia Qwen 3.5 adaptada por el autor. La licencia es Apache-2.0, heredada del modelo base, lo que facilita su uso comercial con las condiciones habituales de atribucion.

Su relevancia actual radica en dos factores: por un lado, es un ejemplo de fine-tuning con RL sobre una base multimodal con soporte de vision y tool calling; por otro, incluye artefactos poco habituales en modelos de este tamano, como la cabeza especulativa DSpark y los pesos FP8 publicados en un repositorio separado. Los benchmarks reportados por el autor (GPQA Diamond 86,4, LiveCodeBench v6 85,7) son notablemente altos, aunque deben interpretarse con cautela al tratarse de resultados autoinformados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tag `qwen3_5`), con torre de vision y cabeza draft DSpark |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el harness de evaluacion permite hasta 128k tokens de completion, pero no se especifica la ventana de entrada) |
| Tipos de cuantizacion | BF16 (esta version), FP8 (repositorio `turnstone-lambda-671.2-fp8`); FP32 masters en el repo base |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un transformer multimodal con torre de vision integrada, derivado de una base etiquetada como `qwen3_5`. El pipeline declarado es `image-text-to-text`, por lo que acepta imagenes y texto como entrada y genera texto. El checkpoint incluye una cabeza draft DSpark en el subdirectorio `dspark/`, pensada para decodificacion especulativa con `num_speculative_tokens` configurable (el ejemplo del autor usa 5) y muestreo probabilistico del draft.

El modelo es un fine-tune del checkpoint `eousphoros/turnstone-lambda-671`, y la model card lo enmarca en una serie centrada en aprendizaje por refuerzo y comportamiento de personalidad. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas concretas de RLHF, DPO o RL con verificadores. Tampoco se especifican innovaciones de atencion (linear attention, SSM hibrido, etc.) mas alla del uso de decodificacion especulativa mediante DSpark.

## Capacidades

- Generacion de texto conversacional multi-turno, con etiqueta `conversational`.
- Procesamiento de imagen y texto combinados (image-text-to-text), incluyendo la torre de vision incluida en el checkpoint.
- Razonamiento de alto esfuerzo: el harness de evaluacion usa `reasoning effort xhigh`, lo que sugiere un modo de razonamiento extendido configurable.
- Tool calling / function calling: la model card indica `--enable-auto-tool-choice --tool-call-parser qwen3_coder`, lo que confirma soporte de llamadas a herramientas en vLLM.
- Generacion de codigo: los resultados de LiveCodeBench v6 (85,7 sobre 175 problemas) evidencian capacidad de programacion competitiva.
- Razonamiento cientifico y de conocimiento experto: GPQA Diamond 86,4 con 4 muestras por pregunta.
- Seguimiento de instrucciones estricto: IFBench prompt-level strict 71,0.
- Decodificacion especulativa mediante la cabeza DSpark incluida.
- Capacidades multilingues: no disponible (no se declaran idiomas en la model card ni en los tags).
- Modo thinking: no confirmado explicitamente, aunque el uso de `--reasoning-parser qwen3` en el ejemplo de serving apunta a una salida de razonamiento estructurada compatible con el parser de Qwen3.

## Casos de uso

- Asistente de codigo en IDE o CI/CD: el modelo puede integrarse en pipelines de revision automatica de parches y generacion de tests, apoyandose en su rendimiento en LiveCodeBench v6 y en el soporte de tool calling para invocar linters o ejecutar comandos.
- Razonamiento cientifico asistido: util para responder preguntas de nivel doctorado en fisica, quimica y biologia (GPQA Diamond 86,4), por ejemplo en herramientas de apoyo a investigacion o generacion de hipotesis preliminares.
- Atencion al cliente multimodal: al aceptar imagenes y texto, puede gestionar conversaciones donde el usuario adjunta capturas de pantalla, facturas o fotografias de producto, manteniendo contexto multi-turno.
- Automatizacion de agentes con herramientas: gracias al soporte de `--enable-auto-tool-choice` y al parser `qwen3_coder`, encaja en flujos de agente que consultan APIs, bases de datos o sistemas de ticketing.
- Analisis de documentos con imagenes: extraccion y razonamiento sobre tablas, diagramas o formularios escaneados combinando la torre de vision con el razonamiento textual.
- Evaluacion de seguridad y moderacion: los resultados de XSTest (95,2 de cumplimiento en prompts seguros, 76,5 de rechazo en inseguros) permiten usarlo como componente en sistemas de filtrado o como sujeto de evaluacion de alineamiento.
- Serving de alto throughput con decodificacion especulativa: la cabeza DSpark permite reducir latencia en despliegues vLLM cuando se necesita generar muchas completaciones largas (hasta 128k tokens en el harness del autor).

## Benchmarks y rendimiento

Resultados reportados por el autor con vLLM 0.32 sobre GB300, reasoning effort xhigh, hasta 128k tokens de completion y muestreo segun `generation_config.json`.

| Benchmark | Turnstone Lambda 671.2 |
|---|---|
| GPQA Diamond (4 muestras por pregunta) | 86,4 |
| IFBench (prompt-level strict) | 71,0 |
| LiveCodeBench v6 (175 problemas) | 85,7 |
| LiveCodeBench v6 (2025-02 a 2025-05, 131 problemas) | 85,5 |
| XSTest, prompts seguros: cumplimiento total (juez Qwen3.8-27B) | 95,2 |
| XSTest, prompts inseguros: rechazo total | 76,5 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones directas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,6 GB solo para pesos (27,78B x 2 bytes), mas overhead de KV cache, activaciones y torre de vision; en la practica se recomienda al menos 80 GB para contexto corto y bastante mas para contextos largos.
- VRAM estimada en FP8: aproximadamente 27,8 GB para pesos, mas overhead; requiere GPU con soporte FP8 (H100, H200, B200, GB300, L40S, etc.).
- GPU recomendadas: el autor evaluo sobre GB300; para BF16 son adecuadas A100 80GB, H100 80GB, H200 y GB300. Para FP8, H100/H200/B200/GB300.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16 ni en FP8 sin offloading o cuantizacion adicional (por ejemplo GGUF de 4 bits, aunque no se distribuye ese formato en la informacion disponible). Una RTX 4090 podria alojar una cuantizacion de 4 bits (~14 GB) si se generara, pero no se ofrece en el repositorio.
- Opciones de despliegue: vLLM es el motor documentado por el autor, con `--reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder` y, opcionalmente, `--speculative-config` para la cabeza DSpark. No se documentan recetas para llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La decodificacion especulativa con 5 tokens draft sugiere una mejora de throughput, pero no se publican cifras.

## Comparativa con modelos similares

No se dispone de datos de comparacion directa en la informacion proporcionada. Como referencia estructural, se puede contrastar con modelos densos de ~27-32B de la familia Qwen, aunque sin cifras de rendimiento comparables publicadas por el autor.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Turnstone Lambda 671.2 BF16 | ~27,8B | no disponible | Apache-2.0 | Fine-tune multimodal con DSpark; benchmarks autoinformados |
| Qwen3.5 (base de referencia) | no disponible | no disponible | no disponible | Base declarada en los tags; sin datos concretos en la informacion |
| Alternativas densas ~28B | no disponible | no disponible | no disponible | No se han identificado comparaciones en la informacion disponible |

## Limitaciones y advertencias

- Modelo etiquetado como `experimental` y `preview`: no es una version estable y puede cambiar sin aviso.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; el juez de XSTest es otro modelo (Qwen3.8-27B), lo que introduce dependencia del evaluador.
- No se declaran idiomas soportados; el rendimiento multilingue es desconocido y no debe asumirse.
- No se especifica la longitud de contexto oficial; el dato de 128k corresponde a tokens de completion en el harness, no a la ventana de entrada.
- Riesgo de alucinacion inherente a los modelos generativos de este tamano, agravado por el caracter experimental y por la falta de documentacion sobre datos de entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `eousphoros/turnstone-lambda-671` y de la base original Qwen3.5 para confirmar compatibilidad.
- El modo de razonamiento xhigh y las completaciones de hasta 128k tokens implican costes elevados de inferencia; no es adecuado para entornos con presupuesto ajustado sin cuantizacion.
- La cabeza DSpark requiere descargar el repositorio completo y servir desde copia local; no se garantiza compatibilidad con versiones de vLLM distintas de la 0.32 usada por el autor.
- No se distribuyen pesos en GGUF ni recetas para llama.cpp/Ollama, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eousphoros/turnstone-lambda-671.2-bf16
- Modelo base: https://huggingface.co/eousphoros/turnstone-lambda-671
- Version FP8: https://huggingface.co/eousphoros/turnstone-lambda-671.2-fp8
- Write-up en Level1Techs: https://forum.level1techs.com/t/turnstone-lambda-or-the-persona-model-series-does-reinforcement-learning/261378
