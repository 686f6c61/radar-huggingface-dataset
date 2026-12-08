# Mohammed-nabulsi/Qwen4-35B-A3B-AWQ-W4A16

## Resumen
Qwen4-35B-A3B-AWQ-W4A16 es una cuantizacion de 4 bits (W4A16, AWQ) del modelo Qwen4-35B-A3B, publicada por el usuario Mohammed-nabulsi. Se trata de un build de precision mixta orientado a cargas de trabajo agenticas: solo los expertos enrutados se cuantizan a INT4 con group size 32, mientras que la atencion, la atencion lineal Gated DeltaNet, el indexador de atencion dispersa, los routers, el experto compartido, los embeddings, el lm_head, la cabeza de borrador MTP y la torre de vision se mantienen en BF16 completo.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales (image-text-to-text). El repositorio declara 56.823.261.843 parametros totales en safetensors, aunque la nomenclatura del modelo indica 35B y 3B activos. La cuantizacion busca reducir el consumo de memoria de los expertos enrutados de unos 72 GB a unos 22 GB, permitiendo ejecutarlo en una sola GPU de 32 GB con 45 GB de RAM, como una RTX 5090.

Su relevancia actual radica en que ofrece calidad cercana al original BF16 en tareas de codigo, tool calling e instrucciones, con un ahorro de memoria de aproximadamente 50 GB que puede destinarse a contexto mas largo y a mas sesiones de agente concurrentes. La licencia es Apache 2.0 y se sirve mediante vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion Gated DeltaNet (atencion lineal), atencion dispersa con indexador y torre de vision; cuantizacion AWQ W4A16 |
| Parametros totales | 56.823.261.843 (safetensors); nomenclatura del modelo: 35B |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 W4A16, group size 32, solo en expertos enrutados; resto en BF16; formato compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con decodificacion especulativa mediante una cabeza de borrador MTP (multi-token prediction). Incorpora atencion Gated DeltaNet (atencion lineal), un indexador de atencion dispersa que selecciona que tokens previos puede ver cada paso, routers de expertos, un experto compartido que se ejecuta en cada token, hiperconexiones y una torre de vision para entrada de imagen y texto. El build cuantizado conserva todas estas piezas en BF16 y solo aplica INT4 a los expertos enrutados, con group size 32 (cuatro veces mas fino que el habitual 128).

El proceso de cuantizacion es AWQ (Activation-aware Weight Quantization) con calibracion orientada a agentes: aproximadamente la mitad de los datos de calibracion son de codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO. La cabeza MTP se mantiene para decodificacion especulativa, con una tasa de aceptacion del borrador del 48,3 % frente al 49,1 % del BF16 en los mismos prompts. La tabla n-gram (PLE) de 41 GB y la torre de vision se distribuyen sin cambios; la tabla n-gram no toca la GPU, sino que se transmite desde un SSD NVMe o permanece en RAM.

## Capacidades
- Generacion de texto y razonamiento en modo agentico, con soporte de modo thinking (etiquetas think) y modo sin thinking.
- Generacion de codigo: el modelo declara resultados en HumanEval+ y LiveCodeBench.
- Tool calling y function calling, con soporte de esquemas JSON y nombres exactos de herramientas.
- Razonamiento multi-paso y uso como agente local con multiples sesiones concurrentes.
- Capacidades multimodales de imagen a texto mediante la torre de vision incluida.
- Text-to-SQL y matematicas (resultados declarados en NuminaMath-CoT).
- Seguimiento de instrucciones (IFEval).
- Decodificacion especulativa mediante cabeza MTP para acelerar la inferencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Agente de codigo local en una sola GPU: con 32 GB de VRAM y 45 GB de RAM, el modelo puede ejecutarse en una RTX 5090 y resolver tareas de generacion y edicion de codigo, apoyandose en la decodificacion especulativa MTP (217 tok/s en un solo flujo) para mantener la interactividad.
- Automatizacion de tool calling en pipelines: con un 85,0 % de AST accuracy en BFCL, es adecuado para orquestar llamadas a APIs, bases de datos y servicios internos en flujos de agente.
- Generacion de SQL a partir de lenguaje natural: con un 77,8 % de execution match en text-to-SQL sintetico, puede integrarse en herramientas de analitica para que usuarios no tecnicos consulten bases de datos.
- Atencion al cliente con contexto largo: el ahorro de unos 50 GB de VRAM frente al BF16 permite dedicar memoria a ventanas de contexto mas amplias y a conversaciones multi-turno con historiales extensos.
- Procesamiento de documentos con vision: la torre de vision incluida permite extraer informacion de imagenes y documentos escaneados en flujos de digitalizacion.
- Servicio de alta concurrencia con vLLM: el menor consumo de pesos libera memoria para mas sesiones de agente simultaneas en GPUs grandes como H100, mejorando el throughput agregado.
- Asistente de matematicas y razonamiento: con un 55,1 % de acierto en NuminaMath-CoT, puede emplearse en tutoria o verificacion de pasos intermedios con el modo thinking activado.

## Benchmarks y rendimiento

Resultados declarados por el autor (thinking off, temperatura 0; no verificados de forma independiente):

| Benchmark | Metrica | Qwen4-35B-A3B-AWQ-W4A16 | BF16 original (referencia del autor) |
|---|---|---|---|
| HumanEval+ | pass@1 (plus tests) | 89,0 | 86,0 |
| HumanEval+ | pass@1 (base tests) | 93,9 | no disponible |
| LiveCodeBench (150 newest, release test6) | pass@1 | 40,7 | 37,3 |
| BFCL non-live AST (200) | AST accuracy | 85,0 | 79,5 |
| IFEval | prompt-level strict | 80,6 | 79,3 |
| IFEval | prompt-level loose | 83,9 | no disponible |
| synthetic_text_to_sql (test, 500) | execution match | 77,8 | no disponible |
| NuminaMath-CoT (test, 98) | boxed-answer match | 55,1 | no disponible |

El autor afirma que no hay perdida medible en ninguno de los 8 resultados retenidos y que la tasa de aceptacion del borrador MTP es del 48,3 % frente al 49,1 % del BF16, con 217 tok/s en un solo flujo sobre una RTX 5090.

## Requisitos de hardware
- VRAM estimada: aproximadamente 22 GB para los expertos enrutados cuantizados, mas las capas en BF16; el autor indica que un build de 32 GB de GPU y 45 GB de RAM es suficiente.
- GPU probada: RTX 5090 (32 GB). Referencia BF16 en H100.
- En GPUs grandes, el ahorro de unos 50 GB de VRAM puede destinarse a contexto mas largo y a mas agentes concurrentes.
- La tabla n-gram (PLE) de 41 GB no reside en la GPU: se transmite desde SSD NVMe o permanece en RAM si hay unos 56 GB libres.
- Despliegue recomendado: vLLM. El repositorio es compatible con transformers y con el formato compressed-tensors.
- Throughput declarado: 217 tok/s en un solo flujo en RTX 5090 con decodificacion especulativa MTP.
- No se dispone de datos de latencia ni de throughput para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AWQ-W4A16 | 56,8B totales, 3B activos | no disponible | Apache 2.0 | Hugging Face | Cuantizacion W4A16, calidad cercana al BF16 segun el autor |
| Qwen4-35B-A3B (BF16) | 56,8B totales, 3B activos | no disponible | Apache 2.0 | Hugging Face | Modelo base sin cuantizar; requiere unos 72 GB para los expertos |
| Otras cuantizaciones del mismo modelo base | 56,8B totales, 3B activos | no disponible | Apache 2.0 | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Los benchmarks son autodeclarados por el autor y no estan verificados de forma independiente; deben tomarse como orientativos.
- La cuantizacion INT4 puede introducir degradaciones no medidas en tareas fuera de las 8 evaluadas, especialmente en idiomas distintos del ingles o en dominios especializados.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento del modelo base.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en matematicas (55,1 % en NuminaMath-CoT) y en text-to-SQL fuera de distribucion.
- No se dispone de la longitud de contexto oficial ni de la lista de idiomas soportados.
- El uso de la tabla n-gram de 41 GB requiere un SSD NVMe rapido o unos 56 GB de RAM libre; sin estos recursos el despliegue no es viable.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El modelo esta pensado para vLLM; otros motores de inferencia pueden no soportar el formato compressed-tensors o la cabeza MTP.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Mohammed-nabulsi/Qwen4-35B-A3B-AWQ-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- HumanEval+ (evalplus): https://huggingface.co/datasets/evalplus/humanevalplus
- LiveCodeBench: https://huggingface.co/datasets/livecodebench/code_generation_lite
- Berkeley Function Calling Leaderboard: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- IFEval: https://huggingface.co/datasets/google/IFEval
- synthetic_text_to_sql: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- NuminaMath-CoT: https://huggingface.co/datasets/AI-MO/NuminaMath-CoT
