# ai-forever/Viridian-1-8B-Midtrain-64K-Preview

## Resumen

Viridian-1-8B-Midtrain-64K-Preview es un checkpoint intermedio de la familia Viridian-1-8B, desarrollada por ai-forever (equipo vinculado a Sber). Se trata de un modelo de lenguaje decoder-only de arquitectura hibrida con 8.313.537.098 parametros totales (unos 8.000 millones en el modelo principal mas una cabeza de prediccion multi-token de 250 millones para decodificacion especulativa). El checkpoint corresponde a la etapa 2 de midtraining, con una ventana de contexto configurada de 65.536 tokens.

La arquitectura combina ocho grupos intercalados con 24 capas KDA y ocho capas MLA conectadas mediante Attention Residuals, sin codificacion posicional explicita (NoPE). Las capas KDA soportan de forma nativa ventanas de hasta 256K tokens, extensibles a 1M. El entrenamiento acumula 5,3 billones de tokens en pretraining, 400.000 millones en midtraining y 21.600 millones en SFT, con enfasis en matematicas y tareas agenticas, e incorpora datos en ruso durante el midtraining.

Es relevante ahora porque propone una alternativa hibrida de 8B densos que compite con modelos de mayor coste en tareas de contexto largo, y porque el autor publica recetas de entrenamiento completas, mezclas de datos abiertas y codigo de evaluacion. Al ser un checkpoint de midtraining (base, no alineado), esta pensado para continuar el entrenamiento o para servir como modelo de completado, no como asistente conversacional listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only hibrida: 8 grupos intercalados, 24 capas KDA + 8 capas MLA, Attention Residuals, NoPE (sin codificacion posicional) |
| Parametros totales | 8.313.537.098 (modelo principal ~8B + cabeza MTP de 250M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens en este checkpoint (ventana nativa KDA de 256K, extensible a 1M en etapas posteriores) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el autor anuncia cuantizacion para la version completa) |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 33,3 GB), requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only hibrido que alterna bloques KDA (atencion lineal con estado recurrente) y bloques MLA (multi-head latent attention) en ocho grupos intercalados, unidos por Attention Residuals. Omite por completo la codificacion posicional (NoPE), lo que segun el autor mejora la estabilidad del entrenamiento y reduce la perdida de entropia cruzada con el mismo presupuesto de tokens. La cabeza de prediccion multi-token (MTP) de 250 millones de parametros habilita decodificacion especulativa. En la variante Flash, los bloques MLA se adaptan con Qwen Sparse Attention (QSA), sliding-window attention (SWA) y attention sinks explicitos, con una aceleracion declarada de mas de 4x en cargas de contexto largo.

El entrenamiento se estructura en pretraining (5,26 billones de tokens, contexto 4K), midtraining en tres etapas (151.030 millones a 4K, 150.860 millones a 64K y 100.120 millones a 256K) y SFT (21.600 millones de tokens a 64K). El foco esta en matematicas y tareas agenticas, con datos en ruso introducidos en el midtraining; todos los datos son publicos con licencias permisivas. El autor aplica model souping con pesos EMA tras cada etapa para estabilizar checkpoints y mejorar las evaluaciones. Este checkpoint concreto es la etapa 2 de midtraining (64K), un modelo base sin alineacion RLHF/DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles y ruso; es un modelo base, por lo que funciona mejor con prompts de completado que con instrucciones conversacionales.
- Razonamiento matematico reforzado por el enfasis del entrenamiento en matematicas.
- Tareas agenticas y de razonamiento multi-paso, segun el foco declarado del entrenamiento.
- Procesamiento de contexto largo: ventana configurada de 65.536 tokens en este checkpoint, con arquitectura KDA que escala a 256K y 1M en etapas posteriores.
- Decodificacion especulativa mediante la cabeza MTP de 250 millones de parametros.
- Recuperacion en tareas tipo NIAH/RULER con 100% de recall declarado en contexto de 256K (en la arquitectura KDA + Attention Residuals).
- Soporte de inferencia nativa en GPU mediante plugin de vLLM (v0.34.0) y backend de referencia en PyTorch.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Completado de codigo y texto tecnico: al ser un modelo base, se usa con prompts de continuacion; su ventana de 65K permite incluir ficheros completos o documentacion extensa como prefijo.
- Procesamiento de documentos largos en ruso e ingles: la ventana de 65.536 tokens admite resumen, extraccion de entidades o QA sobre contratos, informes o articulos sin troceado agresivo.
- Base para fine-tuning especifico de dominio: al ser un checkpoint de midtraining con licencia Apache 2.0 y recetas publicas, es adecuado como punto de partida para SFT o RL en tareas propias.
- Investigacion en arquitecturas hibridas: permite reproducir y comparar el comportamiento de KDA, MLA, Attention Residuals y NoPE frente a transformers clasicos con el mismo presupuesto de tokens.
- Evaluacion de decodificacion especulativa: la cabeza MTP integrada sirve para medir ganancias de latencia en pipelines de generacion con vLLM.
- Generacion de problemas y soluciones matematicas: el enfasis del entrenamiento en matematicas lo hace util para sintetizar datasets de entrenamiento o para tareas de razonamiento simbolico.
- Servicio de completado de bajo coste en GPU consumer: con 8B densos en bfloat16 (~16 GB) o cuantizado, puede desplegarse en una sola GPU de gama alta para cargas de contexto medio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor afirma que el modelo establece un nuevo estado del arte entre LLMs hibridos de 8B densos y que logra 100% de recall en NIAH/RULER con contexto de 256K, pero no se incluyen cifras concretas de MMLU, HumanEval, GSM8K ni comparativas numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 16,6 GB solo para pesos (8,31B parametros x 2 bytes), mas KV cache y activaciones; en la practica se recomienda una GPU de 24 GB o mas para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: ~8,3 GB de pesos; en 4 bits: ~4,2 GB, aunque el autor no publica checkpoints cuantizados en esta version.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para contexto largo (64K) y serving con vLLM; RTX 4090 (24 GB) es viable en bfloat16 con contexto reducido o con cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090/3090 (24 GB) con bfloat16 y contexto moderado, o en GPUs de 16 GB con cuantizacion de 8 bits.
- Opciones de despliegue: vLLM 0.34.0 con el plugin incluido en el repo (recomendado para GPU y contexto largo); Transformers con `trust_remote_code=True` y backend KDA de referencia en PyTorch (lento en prefills largos). No se documentan soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El autor declara una aceleracion de mas de 4x en la variante Flash con QSA/SWA para cargas de contexto largo, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Viridian-1-8B-Midtrain-64K-Preview | 8,31B (denso + MTP 250M) | 65.536 (hasta 256K/1M en la familia) | Hibrida KDA + MLA, NoPE | Apache 2.0 | Hugging Face, preview |
| Llama 3.1 8B | 8,03B | 128K | Transformer denso | Llama 3.1 Community | Hugging Face, estable |
| Qwen2.5 7B | 7,62B | 128K | Transformer denso | Apache 2.0 (mayoria de variantes) | Hugging Face, estable |
| Mistral 7B v0.3 | 7,24B | 32K | Transformer denso (GQA) | Apache 2.0 | Hugging Face, estable |

La comparativa se limita a parametros, contexto y licencia porque no hay datos de benchmarks publicados para Viridian en la informacion disponible. Frente a Llama 3.1 8B y Qwen2.5 7B, Viridian ofrece una ventana configurada menor en este checkpoint (65K frente a 128K), pero su arquitectura hibrida esta disenada para escalar a 256K-1M con coste de atencion menor. Frente a Mistral 7B v0.3, la ventaja de contexto es clara (65K frente a 32K). Todos comparten licencias permisivas, aunque Viridian es un checkpoint base de preview, no un modelo alineado para chat.

## Limitaciones y advertencias

- Es un checkpoint de midtraining (modelo base): no esta alineado con RLHF/DPO ni instrucciones, por lo que puede producir completados poco utiles o inseguros si se usa como asistente sin fine-tuning adicional.
- Version preview: el autor anuncia una version completa con mayor presupuesto de pretraining, alineacion con RL agentico y cuantizacion; el comportamiento puede cambiar sustancialmente.
- Riesgo de alucinacion inherente a modelos base de 8B, especialmente en tareas factuales y de contexto largo.
- Cobertura linguistica limitada a ingles y ruso; el rendimiento en castellano no esta documentado.
- Requiere `trust_remote_code=True` y un backend KDA especifico; el backend de referencia en PyTorch es lento en prefills largos, lo que obliga a usar el plugin de vLLM para serving real.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo no ha pasado evaluaciones de seguridad documentadas en la informacion disponible.
- El contexto de 65.536 tokens es la ventana configurada en este checkpoint; no debe asumirse el rendimiento de 256K o 1M de etapas posteriores.
- El repo ocupa 33,3 GB, lo que implica requisitos de almacenamiento y descarga considerables.

## Enlaces

- Hugging Face: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-64K-Preview
- Checkpoint pretraining: https://huggingface.co/ai-forever/Viridian-1-8B-Pretrain-Preview
- Checkpoint midtraining 4K: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-4K-Preview
- Checkpoint midtraining 256K: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-256K-Preview
- Checkpoint midtraining 256K Flash: https://huggingface.co/ai-forever/Viridian-1-8B-Midtrain-256K-Flash-Preview
- Checkpoint SFT: https://huggingface.co/ai-forever/Viridian-1-8B-Preview-SFT
- Checkpoint SFT Flash: https://huggingface.co/ai-forever/Viridian-1-8B-Preview-SFT-Flash
- Articulo en Habr (ruso): https://habr.com/ru/companies/sberbank/articles/1112484/
