# ggufvault/Qwen3.8-9B-Distill-GGUF

## Resumen

Qwen3.8-9B-Distill-GGUF es un repositorio de cuantizaciones GGUF publicadas por ggufvault a partir del modelo empero-ai/Qwen3.8-9B-Distill, un modelo multimodal de 9,65B parametros derivado de Qwen/Qwen3.5-9B mediante destilacion. El paquete incluye pesos estaticos en formato K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generados con llama.cpp, ademas de ficheros mmproj para el codificador visual, pensados para su ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo resuelve el acceso a un modelo de 9B con vision, razonamiento y function calling en equipos de consumo, sin necesidad de convertir pesos ni preparar el pipeline manualmente. Su relevancia actual estriba en que mantiene razonamiento tipo cadena de pensamiento y soporte de herramientas sobre una arquitectura multimodal de menos de 10B parametros, con licencia Apache 2.0, lo que facilita su integracion en produccion y su uso en entornos con recursos limitados.

Los metadatos del Hub indican 9.197.093.888 parametros, un repositorio de 22,6 GB, 862 descargas y 1 like en el momento de la consulta. La model card declara 9,65B parametros y arquitectura Qwen3_5ForConditionalGeneration.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, texto + vision; la model card la etiqueta como Qwen3_5ForConditionalGeneration) |
| Parametros totales | 9,65B (model card); 9.197.093.888 en metadatos del Hub |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos); IQ4_NL, IQ4_XS, IQ3_M en repositorio i1-GGUF separado |
| Idiomas soportados | en (segun model card y metadatos) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros mmproj para vision |

## Arquitectura y entrenamiento

El modelo base es empero-ai/Qwen3.8-9B-Distill, que procede de Qwen/Qwen3.5-9B. La model card de la cuantizacion identifica la arquitectura como Qwen3_5ForConditionalGeneration y el pipeline como image-text-to-text, con soporte de imagenes y videos mediante tokens de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`), plantilla de chat ChatML compatible con modo de razonamiento (etiquetas think) y con invocacion de herramientas.

No se han detallado en la informacion proporcionada los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF o DPO), ni innovaciones concretas como decodificacion especulativa o atencion lineal. La cuantizacion se genero con llama.cpp mediante convertidores K-Quant estaticos y una calibracion denominada `bartowski_v6` (GGUFVault v6 Hybrid), compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir chat multi-turno, tool calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto y razonamiento en cadena de pensamiento (modo thinking, etiquetas think en la plantilla ChatML).
- Comprension de imagenes y videos en entradas multimodales (image-text-to-text), con ficheros mmproj para el codificador visual.
- Invocacion de funciones y herramientas (function calling / tool calling), con formato `<tool_call>` documentado en la model card.
- Uso orientado a agentes y razonamiento multi-paso, segun el calibrado y los tags del autor (reasoning, function-calling).
- Generacion de codigo (el calibrado incluye `python_code_instructions_18k_alpaca`) y resolucion de problemas matematicos (calibrado con `gsm8k`).
- Conversacion multi-turno con plantilla ChatML y tokens de fin de turno `<|im_start|>` y `<|im_end|>`.
- Soporte de idiomas: solo ingles declarado.
- Compatible con endpoints y con despliegues en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con plantilla ChatML y ventana de contexto no especificada pero suficiente para dialogos de varias rondas, manteniendo coherencia por el modo de razonamiento.
- Asistente de accesibilidad con imagenes: al admitir entradas de imagen y video, permite describir capturas, diagramas o documentos escaneados integrado en flujos de asistencia a personas con discapacidad visual.
- Automatizacion de tareas con herramientas: el soporte de function calling y `<tool_call>` lo hace adecuado para integrarse en agentes que consultan APIs, bases de datos o servicios externos dentro de un pipeline de automatizacion.
- Generacion y revision de codigo en local: el calibrado con instrucciones de Python y el tamano de 9B permiten ejecutar un asistente de codigo en una una estacion de trabajo con una GPU consumer, revisando fragmentos o generando pruebas unitarias.
- Razonamiento matematico en entornos educativos: el modo cadena de pensamiento y el calibrado con GSM8K permiten explicar paso a paso la resolucion de problemas de aritmetica y algebra.
- Analisis de imagenes en pipelines de calidad: en inspeccion de productos o revision de documentos, el modelo puede recibir una imagen y devolver una descripcion estructurada o una alerta, ejecutandose en local para mantener la confidencialidad.
- Asistente de investigacion semiautomatico: combinando vision y razonamiento, puede resumir figuras de articulos y responder preguntas sobre ellas dentro de una interfaz como Open WebUI.

## Benchmarks y rendimiento

La model card incluye cifras del modelo base antes de cuantizar, copiadas de empero-ai/Qwen3.8-9B-Distill:

| Tarea | Metrica | Qwen3.5-9B (base) | Qwen3.8-9B | Delta |
|---|---|---:|---:|---:|
| gsm8k_cot | exact_match (flexible) | 0,885 | 0,870 | -0,015 |
| gsm8k_cot | exact_match (strict) | 0,875 | 0,850 | -0,025 |
| mmlu (CoT, 57 materias) | acc (flexible-extract) | 0,546 | 0,751 | +0,205 |
| mmlu (CoT, 57 materias) | acc (strict-match) | 0,251 | 0,511 | +0,260 |

No se han publicado resultados de benchmarks propios para las cuantizaciones Q6_K, Q5_K_M o Q4_K_M en la informacion disponible, ni comparaciones con otros modelos de la misma categoria. La model card no detalla la metodologia de evaluacion del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia (9,65B parametros, sin contar el codificador visual): aproximadamente 10-11 GB en Q6_K, 8-9 GB en Q5_K_M y 7-8 GB en Q4_K_M, mas 1-2 GB adicionales para el mmproj y el contexto.
- GPU recomendadas: A100, H100 o L40S para despliegues de alta concurrencia; RTX 4090 o RTX 3090 para uso individual con Q6_K o Q5_K_M.
- Compatibilidad con GPU consumer: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4070 Ti, RTX 4080, RTX 4090) usando Q4_K_M o Q5_K_M; en 8 GB justos puede requerir descargar el mmproj solo cuando se use vision.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio esta preparado para ejecutarse con `--jinja` y con plantilla ChatML embebida en el GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas directas publicadas en la informacion disponible. La unica referencia interna es la del modelo base Qwen3.5-9B frente a Qwen3.8-9B en la tabla de benchmarks reflejada arriba: la destilacion mejora significativamente MMLU (+0,205 y +0,260 en las dos metricas) mientras reduce ligeramente GSM8K (-0,015 y -0,025). Para comparar con otros modelos de la misma categoria habria que consultar los benchmarks de Qwen3.5-9B y de otros modelos multimodales de aproximadamente 9-10B, que no se han proporcionado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al estar calibrado en ingles y con datos como OpenHermes y GSM8K, puede reflejar los sesgos de esos corpus.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir respuestas plausibles pero incorrectas, especialmente en tareas visuales o de razonamiento encadenado sin verificacion externa.
- Limitaciones de idioma: solo ingles declarado; el uso en castellano u otros idiomas no esta garantizado y puede degradar la calidad.
- Limitaciones de contexto: la longitud de contexto no se especifica; para conversaciones largas o imagenes grandes conviene verificar el comportamiento con el runtime elegido.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion siempre que se respete la atribucion correspondiente; conviene revisar tambien la licencia del modelo base empero-ai/Qwen3.8-9B-Distill y de Qwen/Qwen3.5-9B, ya que el paquete GGUF reempaqueta pesos derivados.
- Al ser cuantizaciones K-Quant estaticas, los resultados pueden diferir de los benchmarks del modelo base; se recomienda evaluar la cuantizacion concreta (Q4_K_M, Q5_K_M, Q6_K) sobre el conjunto de tareas previsto antes de produccion.
- El calibrado y el proceso de cuantizacion son ajenos al autor original; no hay confirmacion de que el modelo con las imagenes funcione igual que el modelo base antes de cuantizar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.8-9B-Distill-GGUF
- Repositorio i1-GGUF (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/Qwen3.8-9B-Distill-i1-GGUF
- Organizacion ggufvault: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Modelo Qwen3.5-9B de Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
