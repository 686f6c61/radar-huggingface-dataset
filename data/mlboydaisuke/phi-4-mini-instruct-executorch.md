# mlboydaisuke/Phi-4-mini-instruct-ExecuTorch

## Resumen

Phi-4-mini-instruct-ExecuTorch es una exportación cuantizada del modelo microsoft/Phi-4-mini-instruct preparada para inferencia en dispositivo (on-device) mediante el runtime ExecuTorch de PyTorch. El artefacto principal es un fichero `.pte` de 2597,9 MB con cuantización 8da4w en capas lineales y embeddings de 8 bits, orientado a ejecución con el backend XNNPACK en hardware de consumo.

El modelo base, Phi-4-mini-instruct de Microsoft, es un transformer decoder-only de aproximadamente 3.800 millones de parámetros con una ventana de contexto de 128.000 tokens. Esta exportación fija una longitud máxima de secuencia de 2048 tokens y forma estática con `seq_len=1`, lo que prioriza el despliegue en dispositivos con memoria limitada frente a la flexibilidad de contexto del modelo original.

Su relevancia radica en que permite ejecutar un modelo de razonamiento de tamaño medio sin GPU dedicada ni conexión a servidor, con una tasa de decodificación medida de 49 tok/s en Mac arm64. La exportación corrige además un problema conocido de los ejemplos upstream de ExecuTorch, que usaban los identificadores EOS de Qwen en lugar de los de Phi-4-mini.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Phi-4-mini-instruct) |
| Parametros totales | ~3.800 millones (modelo base; no especificado en la model card de la exportación) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en esta exportación (`max_seq_length`); el modelo base soporta 128.000 |
| Tipos de cuantizacion | 8da4w en capas lineales + embeddings de 8 bits (`embedding_quantize: "8,0"`) |
| Idiomas soportados | no disponible en la model card de la exportación |
| Licencia | MIT |
| Formato de pesos | `.pte` (ExecuTorch), 2597,9 MB; tokenizer en `tokenizer.json` |
| Backend de ejecución | XNNPACK con `extended_ops` |
| Versión de exportación | executorch 1.4.0, `export_llm`, forma estática (`seq_len=1`) |
| Tokens especiales | bos 199999; eos [200020, 199999] |
| Plantilla de chat | `<|user|>...<|end|><|assistant|>` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de la familia Phi-4-mini, entrenado por Microsoft con datos sintéticos y filtrados de alta calidad, orientado a razonamiento, matemáticas y código. La model card de esta exportación no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aquí.

La exportación aplica cuantización post-entrenamiento con el esquema 8da4w (pesos de 8 bits, activaciones de 4 bits en grupos de 32) para las capas lineales, más cuantización de embeddings a 8 bits. La forma estática con `seq_len=1` implica que cada paso de decodificación procesa un único token, con prefill token a token. El script de conversión (`convert/export_phi_4_mini.py`) lee los safetensors del repositorio base, invoca `phi_4_hf_to_meta` de upstream y vuelve a atar los embeddings de entrada y salida, ya que el modelo no tiene `lm_head.weight` separado y rechaza checkpoints sin esa atadura.

Una innovación relevante es la corrección de los identificadores EOS: los ejemplos upstream de ExecuTorch usaban 151643 (de Qwen) en lugar de [200020, 199999], lo que impedía que el modelo detuviera la generación. La corrección se integró en pytorch/executorch#22042 (merge el 9 de noviembre de 2026).

## Capacidades

- Generación de texto autoregresiva en inglés (idiomas adicionales no documentados en esta exportación).
- Razonamiento matemático básico: la verificación incluida muestra la resolución correcta de "17 times 4" con parada limpia.
- Respuestas factuales breves: identifica correctamente la capital de Francia.
- Decodificación codiciosa (greedy) con parada controlada mediante los EOS correctos.
- Ejecución en dispositivo con el runtime ExecuTorch y el backend XNNPACK.
- No se documentan en esta exportación capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido; corresponden al modelo base y no están verificadas aquí.

## Casos de uso

- Asistente local en aplicaciones móviles o de escritorio: el `.pte` de 2,6 GB puede cargarse en un runtime ExecuTorch embebido en una app iOS o Android, ofreciendo respuestas de texto sin conexión con latencias de decodificación de ~49 tok/s en Mac arm64 (no medido en teléfono).
- Clasificación y resumen de texto en el borde: para pipelines que procesan documentos cortos (hasta 2048 tokens) en dispositivos sin GPU, la cuantización 8da4w reduce el uso de memoria frente al modelo en fp16.
- Automatización de respuestas breves en formularios o chatbots embebidos: la parada limpia con los EOS correctos permite gestionar turnos únicos sin bucles de generación.
- Prototipado de aplicaciones on-device con ExecuTorch: sirve como referencia de exportación correcta (plantilla de chat, EOS, embeddings atados) para otros modelos de la familia Phi.
- Evaluación de cuantización 8da4w en hardware de consumo: útil para medir el impacto de la cuantización en calidad y velocidad antes de desplegar en producción.
- Inferencia en entornos air-gapped: al no requerir servidor ni API externa, encaja en escenarios con requisitos de privacidad donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente una verificación cualitativa y de velocidad en Mac arm64 (2026-08-21):

| Prompt | Respuesta | Velocidad de decodificación |
|---|---|---|
| capital of France? | "The capital of France is Paris." (continúa generando) | 49,3 tok/s |
| 17 times 4? | "17 times 4 is equal to 68." y se detiene | 49,7 tok/s |

Como referencia comparativa incluida por el autor, Qwen3.5-4B-ExecuTorch decodifica a 8,6 tok/s con un tamaño comparable de 2,8 GB, con `use_sdpa_with_kv_cache: False` frente a `True` en esta exportación.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero `.pte` ocupa 2597,9 MB; se requiere al menos ~2,6 GB de memoria disponible más el overhead del runtime y la caché KV para 2048 tokens.
- GPU recomendadas: no aplica para XNNPACK (backend de CPU); el autor verificó en Mac arm64. No se documentan pruebas en GPU dedicadas.
- Cabe en hardware de consumo: sí, en equipos con ≥4 GB de RAM libre (móviles de gama alta, portátiles, Mac arm64). No se ha medido en teléfono.
- Opciones de despliegue: runtime ExecuTorch con backend XNNPACK; requiere importar `from executorch.kernels import quantized` antes de cargar el programa para los kernels de embedding de 8 bits.
- Latencia y throughput: 49,3–49,7 tok/s en decodificación greedy sobre Mac arm64 con forma estática `seq_len=1`. No se documenta latencia de prefill ni throughput en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-ExecuTorch (esta ficha) | ~3,8B (base) | 2048 (exportación); 128.000 (base) | `.pte` (ExecuTorch, 8da4w) | MIT | 49,3–49,7 tok/s en Mac arm64 |
| Qwen3.5-4B-ExecuTorch | ~4B | no disponible | `.pte` (ExecuTorch) | no disponible | 8,6 tok/s en Mac arm64 (2,8 GB) |
| microsoft/Phi-4-mini-instruct (original) | ~3,8B | 128.000 | safetensors | MIT | no disponible en esta información |

La ventaja de esta exportación frente a Qwen3.5-4B-ExecuTorch es una velocidad de decodificación ~5,7 veces mayor con un tamaño de artefacto similar. Frente al modelo base en safetensors, sacrifica contexto (2048 frente a 128.000) y precisión numérica a cambio de portabilidad on-device.

## Limitaciones y advertencias

- Contexto truncado a 2048 tokens en esta exportación, muy por debajo de los 128.000 del modelo base; no apta para tareas que requieran ventanas largas.
- Forma estática `seq_len=1`: el prefill se realiza token a token, lo que penaliza la latencia en prompts largos.
- La cuantización 8da4w puede degradar la calidad respecto al modelo en fp16; no se han publicado evaluaciones cuantitativas de esa degradación.
- El modelo deja de detenerse correctamente si se usan identificadores EOS incorrectos; es imprescindible pasar `--eos_ids "[200020,199999]"`.
- Sin `from executorch.kernels import quantized` el programa no carga, con un error que puede confundirse con una exportación defectuosa.
- No se ha medido en teléfono; el rendimiento en móviles es desconocido.
- Riesgo de alucinación inherente a modelos de ~3,8B; no se documentan mitigaciones específicas.
- Sesgos del modelo base no documentados en esta exportación; se recomienda consultar la model card de microsoft/Phi-4-mini-instruct.
- Licencia MIT: permite uso comercial, pero el modelo base y los datos de entrenamiento tienen sus propias condiciones que conviene revisar.
- El repositorio tiene 8 descargas y 0 likes; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Phi-4-mini-instruct-ExecuTorch
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Pull request de ExecuTorch con la corrección de EOS: https://github.com/pytorch/executorch/pull/22042
- Scripts de conversión: https://github.com/john-rocky/executorch-models
- Ejemplo iOS: https://github.com/john-rocky/executorch-samples
- Exportación comparable de Qwen3.5-4B: https://huggingface.co/mlboydaisuke/Qwen3.5-4B-ExecuTorch
