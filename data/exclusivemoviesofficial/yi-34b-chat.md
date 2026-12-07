# ExclusiveMoviesOfficial/Yi-34B-Chat

## Resumen
Yi-34B-Chat es un modelo de lenguaje de gran tamano desarrollado por 01.AI, un laboratorio fundado por Kai-Fu Lee. Se trata de la variante afinada para conversacion del modelo base Yi-34B, entrenado desde cero sobre un corpus multilingue de 3 billones de tokens. Con 34.388.917.248 parametros, se posiciona en la categoria de modelos densos de gran formato, con una ventana de contexto nativa de 4.096 tokens extensible hasta 32.768 mediante ajuste por interpolacion posicional.

El modelo emplea la arquitectura Transformer de tipo Llama (no es un derivado de Llama, segun la model card, sino que comparte su arquitectura), lo que facilita su integracion en el ecosistema existente de herramientas: llama.cpp, vLLM, TGI, Ollama y la practica totalidad de librerias de inferencia. Su licencia Apache 2.0 lo hace especialmente atractivo para uso comercial sin restricciones adicionales.

La relevancia de esta ficha concreta radica en que el repositorio ha sido publicado por un tercero (ExclusiveMoviesOfficial) que replica los pesos oficiales de 01.AI. El modelo original Yi-34B-Chat destaco en su momento por alcanzar el segundo puesto en AlpacaEval (por detras de GPT-4 Turbo) y por liderar los rankings de modelos open source en ingles y chino. No obstante, esta copia concreta no cuenta con descargas ni validacion de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (estilo Llama, no derivado) |
| Parametros totales | 34.388.917.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens nativo; 32.768 tokens con interpolacion posicional (Yi-34B-32K) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el ecosistema soporta GPTQ, AWQ, GGUF, bitsandbytes 4/8-bit) |
| Idiomas soportados | no disponible en la model card; el modelo base se entreno sobre corpus multilingue con enfasis en ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Yi-34B-Chat sigue una arquitectura Transformer densa con la misma estructura que Llama (atencion multi-cabeza con RoPE, SwiGLU en la MLP, normalizacion RMSNorm), pero entrenada desde cero por 01.AI. El modelo base se entreno sobre 3 billones de tokens de un corpus multilingue, con un enfasis declarado en ingles y chino. La variante Chat incorpora un proceso de ajuste supervisado (SFT) seguido de optimizacion por preferencias humanas, segun la practica habitual de 01.AI documentada en el informe tecnico (arXiv:2403.04652).

Una innovacion destacable es la extension de contexto: el modelo nativo soporta 4.096 tokens, pero mediante interpolacion posicional (RoPE scaling) se obtiene la variante Yi-34B-32K con 32.768 tokens. Ademas, el modelo se diseno para ser bilingue de forma nativa, con un tokenizador entrenado especificamente para equilibrar vocabulario ingles y chino. La model card no detalla la composicion exacta del dataset de SFT ni si se aplico DPO o RLHF con recompensa aprendida; esos datos no estan disponibles en la informacion proporcionada.

## Capacidades
- Generacion de texto conversacional multi-turno en ingles y chino principalmente.
- Razonamiento de sentido comun, comprension lectora y conocimiento general.
- Generacion de codigo y matematicas a nivel de modelo de 34B (sin modo thinking explicito).
- Soporte de tool calling / function calling: no documentado en la model card; el formato de chat emplea etiquetas especiales de sistema, usuario y asistente, pero no se especifica un esquema de herramientas.
- Razonamiento multi-paso y uso como agente: no documentado de forma explicita; el modelo puede encadenar pasos via prompting pero sin soporte nativo de agentes.
- Capacidades multilingues: declarado como bilingue (ingles/chino); el resto de idiomas no esta garantizado.
- Capacidad especial: no dispone de vision, audio ni modo thinking. El contexto extendido a 32K requiere la variante 32K o aplicar RoPE scaling manualmente.

## Casos de uso
- Atencion al cliente automatizada en ingles o chino: el modelo gestiona conversaciones multi-turno con 4K tokens de contexto nativo (32K con la variante extendida), suficiente para historiales de soporte y politicas de producto.
- Generacion de codigo en produccion: puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o revisar diffs, aunque sin tool calling nativo la orquestacion debe hacerse externamente.
- Asistente de documentacion tecnica: redaccion y resumen de manuales, FAQs y guias en ingles y chino, aprovechando su entrenamiento bilingue.
- Analisis de contratos y textos legales: con 32K de contexto puede procesar documentos extensos y extraer clausulas, siempre con supervision humana por riesgo de alucinacion.
- Chatbot de soporte interno para empresas: despliegue on-premise con vLLM o TGI sobre una A100 80GB, sin dependencia de APIs externas y con licencia Apache 2.0.
- Generacion de contenido creativo y marketing: redaccion de posts, emails y guiones en ingles/chino, con ajuste fino opcional sobre el corpus de la empresa.
- Traduccion asistida ingles-chino: el modelo base muestra buen rendimiento en ambos idiomas, util para pre-traduccion con revision humana.
- Educacion y tutoria: explicaciones paso a paso de conceptos tecnicos, con la cautela de verificar datos factuales por riesgo de alucinacion.

## Benchmarks y rendimiento
La model card menciona posiciones en rankings (segundo en AlpacaEval tras GPT-4 Turbo, primero entre open source en Hugging Face Open LLM Leaderboard y C-Eval en ingles y chino, datos hasta enero de 2024), pero no incluye la tabla numerica de benchmarks en la informacion proporcionada. No se han publicado resultados numericos detallados de MMLU, HumanEval, GSM8K u otras pruebas en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16/BF16: aproximadamente 68,8 GB solo para pesos, mas overhead de KV cache; se recomienda un minimo de 80 GB.
- GPU recomendadas: A100 80GB, H100 80GB, H200, o configuraciones multi-GPU (2x A100 40GB con tensor parallelism).
- Cuantizacion 8-bit (bitsandbytes/GPTQ): aproximadamente 35-38 GB de VRAM, cabe en una A100 40GB o en 2x RTX 4090 24GB.
- Cuantizacion 4-bit (GPTQ/AWQ/GGUF Q4): aproximadamente 18-22 GB, cabe en una RTX 4090 24GB o RTX 3090 24GB.
- Consumer GPU: si, con cuantizacion 4-bit en RTX 4090, RTX 3090 o RTX 4080 Super (16GB queda justo, no recomendado).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama, text-generation-webui, SGLang.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen en gran medida de la GPU y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Yi-34B-Chat (esta copia) | 34,4B | 4K (32K extendido) | Apache 2.0 | Hugging Face (repo de terceros, 0 descargas) | Pesos oficiales replicados por ExclusiveMoviesOfficial |
| Yi-34B-Chat (oficial 01-ai) | 34,4B | 4K (32K extendido) | Apache 2.0 | Hugging Face (01-ai/Yi-34B-Chat) | Repo de referencia, con soporte y validacion de la comunidad |
| Llama-2-34B no existe; alternativa Llama-2-70B | 70B | 4K | Llama 2 Community License | Hugging Face (meta-llama) | Mayor tamano, licencia mas restrictiva, requiere acuerdo |
| Qwen1.5-32B-Chat | 32,5B | 32K nativo | Apache 2.0 | Hugging Face (Qwen) | Contexto nativo mayor, buen rendimiento bilingue |
| Mixtral-8x7B-Instruct | 46,7B totales (12,9B activos) | 32K | Apache 2.0 | Hugging Face (mistralai) | MoE, mayor eficiencia por token, contexto nativo 32K |

## Limitaciones y advertencias
- Sesgos conocidos: al entrenarse sobre corpus web multilingue, puede reproducir sesgos de genero, raza, religion y nacionalidad presentes en los datos; no se documenta mitigacion especifica en la model card.
- Riesgo de alucinacion: como todo LLM de 34B, puede inventar datos factuales, citas y referencias; se recomienda verificacion en produccion.
- Limitaciones de contexto: 4.096 tokens nativos; el contexto de 32K requiere la variante 32K o aplicar RoPE scaling manual, con posible degradacion de calidad en los extremos.
- Limitaciones de idioma: el modelo esta optimizado para ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones, pero esta copia concreta es un repositorio de terceros sin validacion; se recomienda usar el repo oficial 01-ai/Yi-34B-Chat para produccion.
- Caveat de produccion: el repo tiene 0 descargas y 0 likes, creado en diciembre de 2026 por un usuario no oficial; no hay garantia de integridad de los pesos ni de que coincidan con el modelo original. Verificar checksums antes de desplegar.
- Sin soporte documentado de tool calling ni modo thinking: para casos de uso agenticos se requiere orquestacion externa.

## Enlaces
- Repositorio Hugging Face (esta copia): https://huggingface.co/ExclusiveMoviesOfficial/Yi-34B-Chat
- Repositorio oficial Yi-34B-Chat: https://huggingface.co/01-ai/Yi-34B-Chat
- Organizacion 01.AI en Hugging Face: https://huggingface.co/01-ai
- Repositorio GitHub de Yi: https://github.com/01-ai/Yi
- Informe tecnico Yi (arXiv:2403.04652): https://arxiv.org/abs/2403.04652
- Paper de referencia sobre arquitectura (arXiv:2311.16502): https://arxiv.org/abs/2311.16502
- Paper de referencia adicional (arXiv:2401.11944): https://arxiv.org/abs/2401.11944
- ModelScope de 01.AI: https://www.modelscope.cn/organization/01ai/
- WiseModel de 01.AI: https://wisemodel.cn/organization/01.AI
- Discord de Yi: https://discord.gg/hYUwWddeAu
