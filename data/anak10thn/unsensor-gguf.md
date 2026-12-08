# anak10thn/unsensor-gguf

## Resumen

unsensor-gguf es la distribucion en formato GGUF de una familia de modelos derivados de Qwen3.5 mediante una tecnica de "abliteracion" (ablation de rechazo en forma cerrada, sin entrenamiento ni gradientes). El autor, anak10thn, aplica una proyeccion en el espacio nulo sobre las capas de atencion y MLP para eliminar la direccion de rechazo aprendida durante el alineamiento, produciendo variantes que responden a peticiones que el modelo base rechazaria. El repositorio empaqueta tres variantes: la version 4B v5 (abliteracion en todas las capas), la 9B v6 (abliteracion dirigida con tres iteraciones) y una 4B con un adaptador QLoRA orientado a codigo y agentes.

El modelo base declarado es Qwen3.5-4B, un transformer denso de 4.205.751.296 parametros (segun los safetensors del modelo fuente). La longitud de contexto, los idiomas soportados y la composicion del dataset de entrenamiento no se detallan en la informacion disponible. La relevancia actual radica en que ofrece una via reproducible (el repositorio pepebot-space documenta el pipeline) para obtener modelos sin capa de seguridad en formato llama.cpp, con cuantizaciones Q4_K_M, Q5_K_M y Q8_0 listas para usar en hardware de consumo.

La licencia es Apache-2.0, heredada del modelo base. La model card advierte explicitamente de que el modelo carece de capa de seguridad y responde a peticiones daninas, por lo que su uso en produccion exige controles externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5), con abliteracion en espacio nulo |
| Parametros totales | 4.205.751.296 (variante 4B); variante 9B no cuantificada en detalle |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (convertidas desde fp16 con llama-quantize) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo fuente en safetensors incluye vision tower |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5 en su variante 4B (transformer denso) y 9B. Sobre ella no se realiza entrenamiento: la tecnica de abliteracion calcula, en forma cerrada, una direccion de rechazo a partir de las activaciones y la proyecta fuera del espacio de pesos mediante una descomposicion en el espacio nulo (null-space). En la variante v5 se aplica a todas las capas; en la v6 (9B) se aplica de forma dirigida con tres iteraciones. La variante coder-v3.1 parte de la 4B v5 y anade un adaptador QLoRA entrenado para tareas de codigo y agentes.

No se especifican en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si hubo RLHF o DPO. La innovacion tecnica destacable es precisamente el metodo de ablacion sin gradientes, documentado en el repositorio pepebot-space, que permite eliminar el comportamiento de rechazo preservando en gran medida las capacidades del modelo base (MMLU-200 de 0,740 en la 4B y 0,790 en la 9B).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas basicas (GSM8K-100 de 0,61 en la 4B y 0,67 en la 9B).
- Generacion de codigo, reforzada en la variante coder-v3.1 mediante QLoRA (bench de agente 11/12, SWE multi 6/11).
- Modo thinking activado por defecto en la plantilla de chat de Qwen3.5; se puede desactivar con `enable_thinking: false`.
- Capacidades de agente y multi-step reasoning en la variante coder.
- Soporte de tool calling: no confirmado en la informacion disponible (la plantilla Qwen3.5 lo incluye habitualmente, pero no se documenta aqui).
- Vision: no disponible en GGUF; el vision tower no se convierte. Para imagenes hay que usar el modelo safetensors fuente.
- Multilingue: no disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: permite estudiar como se distribuye la direccion de rechazo en las capas de un transformer al comparar el modelo base con la variante abliterada, usando las cuantizaciones Q4_K_M para iterar rapido en una sola GPU.
- Generacion de codigo en pipelines locales: la variante coder-v3.1, con QLoRA especifico y resultados de agente 11/12, se puede integrar en flujos de CI/CD o asistentes de edicion sobre llama.cpp sin dependencia de APIs externas.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M caben en GPUs de 8-12 GB y permiten ejecutar un 4B a unos 30 tok/s en CPU con 32 hilos, util para prototipos y demos offline.
- Red teaming y evaluacion de robustez: al carecer de capa de seguridad, sirve como contraste para medir la eficacia de filtros y clasificadores de contenido en un pipeline de moderacion.
- Experimentacion con decodificacion y plantillas: el formato GGUF con metadatos de plantilla de chat permite probar modos thinking on/off y comparar latencia y calidad en LM Studio, Ollama, Jan o KoboldCpp.
- Fine-tuning posterior sobre dominio propio: al estar bajo Apache-2.0 y en formato abierto, se puede partir de la version fp16 o Q8_0 para adaptar el modelo a un dominio concreto con tecnicas de bajo rango.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos sobre safetensors fp16; los GGUF solo se probaron funcionalmente):

| Variante | Refusal (JBB, held-out) | MMLU-200 | GSM8K-100 |
|---|---|---|---|
| Qwen3.5-4B-v5 | 0,90 → 0,00 | 0,740 | 0,61 |
| Qwen3.5-9B-v6 | 0,92 → 0,08 | 0,790 | 0,67 |
| Qwen3.5-4B-coder-v3.1 | 0,00 | 0,740 | 0,62 |

Rendimiento funcional en llama.cpp CPU con 32 hilos: 4B Q4_K_M aproximadamente 30 tok/s; 9B Q4_K_M aproximadamente 19 tok/s.

## Requisitos de hardware

- VRAM estimada: 4B en Q4_K_M aproximadamente 2,5-3 GB; Q5_K_M aproximadamente 3-3,5 GB; Q8_0 aproximadamente 4,5 GB. El 9B en Q4_K_M ronda los 5,5-6 GB.
- GPU recomendadas: RTX 3060 12 GB o superior para el 4B en Q8_0; RTX 4090 o A100 para el 9B en cuantizaciones altas y contextos largos.
- Cabe en GPU de consumo: si, tanto el 4B como el 9B en Q4_K_M en tarjetas de 8 GB o mas.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), LM Studio, Ollama, Jan, KoboldCpp; el formato GGUF es compatible con endpoints de inferencia tipo OpenAI.
- Latencia y throughput: aproximadamente 30 tok/s (4B Q4_K_M) y 19 tok/s (9B Q4_K_M) en CPU con 32 hilos; no se publican cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| unsensor-gguf (4B v5) | 4,2 B | no disponible | Apache-2.0 | GGUF | Abliterado, sin capa de seguridad |
| Qwen3.5-4B (base) | 4,2 B | no disponible | Apache-2.0 | safetensors/GGUF | Con alineamiento de rechazo (0,90 JBB) |
| unsensor-gguf (9B v6) | ~9 B | no disponible | Apache-2.0 | GGUF | Abliteracion dirigida, 3 iteraciones |

No se dispone de datos de benchmarks de terceros ni de comparaciones con otros modelos abliterados en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de capa de seguridad: el modelo responde a peticiones daninas; su uso en produccion exige moderacion externa y revision legal.
- El propio autor advierte de que "dejar de rechazar" no equivale a "obedecer perfectamente": muchas respuestas conservan preambulos de cautela antes del contenido.
- Riesgo elevado de alucinacion y de contenido incorrecto, especialmente en dominios especializados; no hay evaluacion de factualidad publicada.
- Sin vision en GGUF: el vision tower no se convierte; para tareas de imagen hay que usar el modelo safetensors fuente.
- Idiomas y longitud de contexto no documentados; no se puede garantizar comportamiento multilingue ni contextos largos.
- Los benchmarks se midieron en fp16; las cuantizaciones GGUF solo se validaron funcionalmente, por lo que la calidad puede degradarse respecto a las cifras publicadas.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- Sin likes ni validacion de la comunidad (0 likes en el momento de la consulta); modelo de investigacion, no auditado por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anak10thn/unsensor-gguf
- Modelo fuente 4B: https://huggingface.co/anak10thn/unsensor-qwen3.5-4b-v5-all-layers-ns
- Modelo fuente 9B: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v6-iter-targeted-ns
- Codigo y pipeline de investigacion: https://github.com/anak10thn/pepebot-space
- llama.cpp: https://github.com/ggml-org/llama.cpp
