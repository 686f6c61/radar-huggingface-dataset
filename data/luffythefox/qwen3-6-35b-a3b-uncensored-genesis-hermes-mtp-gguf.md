# LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-MTP-GGUF

## Resumen

Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-MTP-GGUF es una distribucion en formato GGUF de un modelo de lenguaje multimodal de arquitectura MoE (Mixture of Experts) derivado de la familia Qwen3.6 y publicado por el usuario LuffyTheFox. El repositorio empaqueta un ajuste fino orientado a function calling (Hermes) transferido sobre una base "uncensored" de HauhauCS, al que se ha aplicado un proceso propietario de correccion numerica de pesos denominado Genesis.

El modelo tiene 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token (256 expertos, 8 enrutados), 40 capas y una arquitectura hibrida de atencion lineal y atencion softmax completa en proporcion 3:1, con una ventana de contexto nativa de 262.000 tokens. Es relevante para desarrolladores que necesitan un modelo MoE grande con soporte multimodal (texto, imagen y video) y function calling, ejecutable en GPU de consumo mediante cuantizacion MXFP4 y decodificacion especulativa MTP.

La licencia declarada es Apache 2.0 y el repositorio ocupa 59,8 GB, con 1.969 descargas y 2 "likes" en el momento de la consulta (creado el 27 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: atencion lineal + atencion softmax completa (ratio 3:1), 40 capas, 256 expertos con 8 enrutados por token |
| Parametros totales | 35B (segun model card; recuento sin verificar) |
| Parametros activos | ~3B por pasada forward |
| Longitud de contexto | 262K nativa |
| Tipos de cuantizacion | GGUF en varias precisiones; el autor recomienda MXFP4 |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo hermano en BF16 safetensors) |
| Pipeline | image-text-to-text |
| Decodificacion especulativa | MTP (Multi-Token Prediction), con max draft tokens = 2 recomendado |
| Modalidades | Texto, imagen y video (vision requiere el archivo mmproj junto al GGUF) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 40 capas que combina atencion lineal y atencion softmax completa en proporcion 3:1, con 256 expertos y 8 expertos enrutados por token, lo que da unos 3B de parametros activos sobre 35B totales. Esta arquitectura hibrida reduce el coste de atencion en contextos largos (hasta 262K tokens) frente a un transformer de atencion cuadratica pura. El pipeline declarado es image-text-to-text, y la model card indica soporte multimodal nativo para texto, imagen y video.

El proceso de construccion consta de dos etapas declaradas por el autor: (1) transferencia binaria sin perdida de los pesos de un ajuste fino Hermes Qwen3.5-35B-A3B (DJLougen) sobre la base "Uncensored" de HauhauCS; (2) aplicacion del algoritmo Genesis, descrito como una reconstruccion de datos basada en estadistica matematica que corrige bloques corruptos, saturaci\on de pesos, desajustes de escala, deriva de la media y espectros de pesos distorsionados. Segun el autor, el ajuste se realiza en base tensorial "normalized-sylvester-walsh-hadamard" con un presupuesto de preservacion del conocimiento del 1% de la norma de Frobenius. La model card cita como referencia parcial el paper arXiv:2605.29843. El dataset asociado en los tags es NousResearch/hermes-function-calling-v1. No se detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO. El autor advierte que el proceso no anade conocimiento nuevo al modelo, sino que estabiliza la inferencia.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" y no-thinking, con ajustes de muestreo diferenciados para cada modo.
- Function calling y tool calling, con ajuste fino sobre NousResearch/hermes-function-calling-v1.
- Razonamiento multi-paso y uso como agente conversacional multi-turno.
- Capacidades multimodales de entrada: texto, imagen y video (requiere el archivo mmproj).
- Capacidades multilingues: ingles, chino y soporte multilingue adicional; la model card incluye prompt de sistema en ingles y ruso.
- Decodificacion especulativa mediante MTP para acelerar la generacion.
- Comportamiento "uncensored": el autor indica que acepta instrucciones en lenguaje natural sin necesidad de prompt de sistema.
- Compatible con plantillas de chat tipo Jinja (se recomienda un chat template especifico de Qwen3.6), y con endpoints compatibles.

## Casos de uso

- Atencion al cliente automatizada: con 262K tokens de contexto y modo thinking, el modelo puede mantener conversaciones multi-turno largas con historial extenso y decidir cuando escalar a un operador mediante tool calling.
- Automatizacion de agentes con herramientas: el ajuste Hermes sobre function calling permite integrar el modelo en un orquestador que llame a APIs, bases de datos o acciones de escritorio a partir de instrucciones en lenguaje natural.
- Analisis de documentos con imagenes: al ser nativamente multimodal, puede recibir capturas, escaneos o fotografias junto con preguntas, util en extraccion de datos de facturas, tickets o informes.
- Revision y generacion de codigo asistida: integrable en pipelines de CI/CD o en asistentes de IDE mediante endpoints compatibles, usando el modo thinking para tareas de depuracion.
- Resumen y descripcion de video: la modalidad de video permite generar descripciones, subtitulos o resumenes estructurados de contenido audiovisual.
- Roleplay y generacion creativa: la base "uncensored" y la guia de prompts de sistema del autor estan orientadas a escritura creativa y personajes, con control de estilo mediante prompt de sistema o plantilla.
- Clasificacion y enrutado de consultas en pipelines internos: los ~3B activos por token permiten latencia baja en despliegues con offload de expertos a CPU, apto para entornos con GPU limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye tablas comparativas de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales. El autor solo aporta un registro de reparacion con metricas internas de saturacion sigmoidea y deriva 1-Wasserstein antes y despues de aplicar Genesis en capas concretas (por ejemplo, L036.linear_attn.conv1 con alpha=0.57733 y W1 0.0038 a 0.0009). No se han facilitado resultados de calidad de tareas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El recuento de parametros no esta verificado y el author no publica tabla de VRAM por cuantizacion. Como referencia, el repositorio completo ocupa 59,8 GB; la cuantizacion recomendada (MXFP4) es sensiblemente menor, pero no se especifica el tamano exacto del archivo.
- GPU recomendadas: el autor documenta ajustes concretos para una RTX 3060 de 12 GB con capacidad de offload de expertos MoE a CPU y offload de GPU al maximo, lo que indica que el modelo es ejecutable en GPU consumer mediante esa configuracion.
- GPU de gama alta (A100, H100, RTX 4090): no se indican configuraciones recomendadas en la model card.
- Cabe en GPU consumer: si, segun la configuracion recomendada para RTX 3060 12 GB (forzando pesos MoE a CPU, GPU offload al maximo, Expert Cache 4096, seed 42).
- Opciones de despliegue: llama.cpp (se indica usar el flag `--jinja` para el chat template), LM Studio (ajustes de sampling documentados para modo thinking y no-thinking), endpoints compatibles; no se mencionan vLLM, Ollama ni TGI de forma explicita.
- Decodificacion especulativa: MTP con max draft tokens = 2 para mejorar throughput en la configuracion recomendada.
- Vision: requiere el archivo mmproj junto al GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Notas |
|---|---|---|---|---|---|
| LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-MTP-GGUF | 35B totales / ~3B activos | 262K | Texto, imagen, video | Apache 2.0 | Derivado de HauhauCS con Genesis; GGUF, MTP, formato seguro verificable solo parcialmente |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 35B totales / ~3B activos (base) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Modelo base declarado |
| DJLougen/hermes-qwen3.5-35b-a3b-GGUF | 35B totales / ~3B activos | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Ajuste fino Hermes del que se transfieren pesos |

No se dispone de datos de benchmarks para comparar rendimiento entre los tres. La comparativa se limita a parametros, contexto y disponibilidad segun lo declarado.

## Limitaciones y advertencias

- Los pesos provienen de una modificacion binaria (Genesis) no estandar y el recuento de parametros no esta verificado; conviene validar el comportamiento en tareas reales antes de usarlo en produccion.
- Al ser una base "uncensored", el modelo puede generar contenido sensible o inapropiado sin filtros por defecto; en despliegues comerciales puede requerir moderacion externa.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que midan fiabilidad factual.
- El ajuste fino sobre function calling proviene de un dataset de terceros (NousResearch/hermes-function-calling-v1); la precision real de las llamadas a herramientas no esta verificada en la model card.
- La licencia declarada es Apache 2.0, pero el modelo combina pesos de terceros; conviene revisar las licencias de las bases (HauhauCS y DJLougen) antes de uso comercial.
- El soporte multimodal exige el archivo mmproj y configuracion especifica en llama.cpp; sin el, la entrada de imagen y video no funciona.
- Se recomienda mantener al menos 128K de contexto para conservar las capacidades de thinking, segun el autor.
- La model card esta orientada a uso en LM Studio y llama.cpp con ajustes muy concretos; otros motores (vLLM, TGI) no estan documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-MTP-GGUF
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Ajuste Hermes de origen: https://huggingface.co/DJLougen/hermes-qwen3.5-35b-a3b-GGUF
- Repo hermano BF16 safetensors: https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors
- Log de reparacion: https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-BF16-Safetensors/raw/main/Qwen3.6-35B-A3B_Uncensored_Genesis_safetensors.log
- Paper de referencia: https://arxiv.org/pdf/2605.29843
- Chat template recomendado: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates/raw/main/archive/qwen3.6/chat_template-v19.jinja
- System prompt base (EN): https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-GGUF/raw/main/System_Prompt_Base_EN.txt
- System prompt base (RU): https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-GGUF/raw/main/System_Prompt_Base_RU.txt
- Discord del autor: https://discord.gg/SZ5vacTXYf
