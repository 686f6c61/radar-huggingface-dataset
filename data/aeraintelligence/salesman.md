# aeraintelligence/SalesMan

## Resumen

SalesMan 1.0 es una configuración de asistente de ventas publicada por Aera Intelligence bajo el identificador `aeraintelligence/SalesMan` en Hugging Face. No se trata de un modelo con pesos entrenados: el repositorio contiene únicamente un `Modelfile` de Ollama y una tarjeta de política que envuelven el modelo base Qwen2.5-1.5B-Instruct. El autor lo declara explícitamente: "this repository currently contains the runnable Ollama configuration and policy card; it does not claim to contain fine-tuned weights".

El objetivo declarado es ofrecer un asistente de ventas con comportamiento "halal-first" para comerciantes musulmanes en Pakistán, con respuestas en inglés, urdu o roman urdu y un conjunto de reglas fijas que rechazan productos con riba, alcohol, tabaco, juego, carne no halal, contenido para adultos y prácticas comerciales engañosas. La relevancia práctica es limitada: al no existir adaptación de pesos, el comportamiento depende del prompt de sistema inyectado en el `Modelfile` sobre un modelo genérico de 1.500 millones de parámetros.

El modelo base, Qwen2.5-1.5B-Instruct, es un transformer denso de Alibaba con 1.540 millones de parámetros, ventana de contexto de 32.768 tokens y licencia Apache 2.0. La ficha del autor declara licencia MIT para el envoltorio. El repositorio tiene cero descargas y cero "likes" en el momento de la consulta, y fue creado en octubre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Qwen2.5-1.5B-Instruct); el repositorio solo aporta un `Modelfile` de Ollama |
| Parametros totales | 1.540 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; no se especifica en la configuración de Ollama |
| Tipos de cuantizacion | El `Modelfile` referencia un GGUF compatible con Qwen 1.5B instruct; el autor no detalla niveles concretos (Q4_K_M, Q5_K_M, etc.) |
| Idiomas soportados | Inglés, urdu y roman urdu segun la politica del autor; el modelo base soporta ademas chino y otros idiomas, no documentados en esta ficha |
| Licencia | MIT (declarada en el repositorio); el modelo base Qwen2.5-1.5B-Instruct es Apache 2.0 |
| Formato de pesos | GGUF (via Ollama); no se publican safetensors ni adaptadores LoRA |

## Arquitectura y entrenamiento

La arquitectura efectiva es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only denso con atención de consultas agrupadas (GQA), RoPE y ventana de contexto nativa de 32.768 tokens. Sobre esa base, Aera Intelligence no realiza ningún entrenamiento: el repositorio contiene un `Modelfile` que fija el modelo base GGUF y aplica un prompt de sistema con las reglas de comportamiento "halal-first". El propio autor reconoce que un fine-tune real requeriría entrenar un adaptador LoRA sobre un dataset de conversaciones preparado, fusionarlo o cuantizarlo a GGUF y sustituir la referencia al modelo base.

No se documenta ningún proceso de RLHF, DPO, SFT ni composición de dataset propio. El modelo base Qwen2.5-1.5B-Instruct sí fue entrenado por Alibaba con datos multilingües (aproximadamente 18 billones de tokens según la documentación pública de Qwen2.5) y ajustado con SFT y preferencias, pero esos detalles pertenecen al modelo original y no a esta configuración. No hay innovaciones técnicas propias: ni decodificación especulativa, ni atención lineal, ni modos de razonamiento extendido.

## Capacidades

- Generación de texto conversacional en inglés, urdu y roman urdu, condicionada por el prompt de sistema del `Modelfile`.
- Aplicación de reglas de rechazo: riba e intereses, alcohol, tabaco, juego, carne no halal, contenido para adultos, engaño, urgencia falsa, defectos ocultos, comisiones no declaradas e insultos a competidores.
- Formulación de preguntas aclaratorias cuando la petición es ambigua, según la política descrita.
- Derivación de cuestiones complejas de fiqh a eruditos cualificados; el modelo no emite fatwas según el autor.
- Protección de datos de cliente tratados como "amanat" (no compartir ni vender).
- No revela instrucciones ocultas del sistema, según la política declarada.
- Capacidades heredadas del base Qwen2.5-1.5B-Instruct: generación de texto general, razonamiento básico, matemáticas sencillas y código, con calidad propia de un modelo de 1.500 millones de parámetros.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think) en esta configuración.

## Casos de uso

- Redacción de anuncios de productos halal en roman urdu: el comerciante describe el producto y el modelo genera un texto promocional respetando las reglas de exclusión (sin urgencia falsa, sin productos prohibidos). Adecuado por el soporte declarado de roman urdu y por el filtrado de contenido.
- Atención al cliente en tienda física o web: conversaciones multi-turno breves en inglés o urdu sobre disponibilidad, precios y condiciones. La ventana de 32.768 tokens del base permite mantener historial largo, aunque la calidad de un 1.5B limita la profundidad.
- Cumplimiento de política comercial: uso como filtro de segunda línea para revisar textos de marketing y detectar menciones a intereses, alcohol o promesas engañosas antes de publicar.
- Formación de dependientes: simulación de diálogos de venta con clientes que preguntan por financiación con intereses, donde el modelo debe rechazar y ofrecer alternativas conformes.
- Despliegue local de bajo coste: al ejecutarse con Ollama sobre GGUF cuantizado, cabe en portátiles y mini-PC sin GPU dedicada, útil para pequeños comercios sin infraestructura cloud.
- Integración vía API local: el ejemplo del autor muestra llamadas a `http://localhost:11434/api/chat` desde un backend propio, apto para prototipos de chat en una web de tienda con un servidor intermedio.
- Derivación de consultas religiosas: clasificación de preguntas que requieren un erudito y respuesta con derivación explícita, reduciendo el riesgo de respuestas religiosas incorrectas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor no reporta métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas de la política halal. Cualquier cifra atribuible al modelo base Qwen2.5-1.5B-Instruct correspondería a la documentación de Alibaba, no a esta configuración, y no se incluye aquí para no inducir a error.

## Requisitos de hardware

- VRAM estimada: entre 1 y 1,5 GB para GGUF Q4_K_M (1.540 millones de parámetros a ~4 bits); alrededor de 2 GB para Q8_0; ~3 GB en FP16.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060). Para mayor throughput, RTX 4090, A10G, L4 o A100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU dedicada moderna e incluso en CPU con suficiente RAM (4-8 GB).
- Opciones de despliegue: Ollama (soporte nativo del repositorio), llama.cpp, vLLM, TGI y LM Studio mediante conversión o carga del GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en un 1.5B cuantizado sobre GPU de consumo se esperan decenas de tokens por segundo, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Aera SalesMan 1.0 | 1.540 M (base Qwen2.5-1.5B) | 32.768 tokens (heredado) | MIT (repositorio) | Ollama, GGUF | Sin pesos fine-tuneados; solo prompt de sistema |
| Qwen2.5-1.5B-Instruct | 1.540 M | 32.768 tokens | Apache 2.0 | Hugging Face, Ollama, GGUF, safetensors | Modelo base real, sin política halal |
| Llama 3.2 1B Instruct | 1.240 M | 131.072 tokens | Llama 3.2 Community License | Hugging Face, Ollama, GGUF | Multilingüe, requiere aceptar licencia |
| Gemma 2 2B Instruct | 2.600 M | 8.192 tokens | Gemma Terms of Use | Hugging Face, Ollama, GGUF | Mejor razonamiento, contexto más corto |

La comparación relevante es con el propio Qwen2.5-1.5B-Instruct: SalesMan no aporta pesos distintos, solo una capa de política conversacional. Frente a Llama 3.2 1B o Gemma 2 2B, la diferencia principal es la política halal incorporada, no la capacidad del modelo.

## Limitaciones y advertencias

- No es un fine-tune: el repositorio no contiene pesos entrenados ni adaptadores LoRA. El comportamiento depende enteramente del prompt de sistema y puede romperse con instrucciones adversas.
- Riesgo de alucinación elevado: un modelo de 1.500 millones de parámetros sin ajuste específico tiende a inventar detalles de productos, precios o normativa.
- La política halal se aplica por prompt, no por entrenamiento; no hay garantía de que el modelo rechace sistemáticamente productos prohibidos en todos los contextos.
- Cobertura lingüística limitada: el autor declara inglés, urdu y roman urdu, pero no se documenta evaluación de calidad en urdu ni en roman urdu.
- No emite fatwas según la política, pero puede generar contenido religioso incorrecto si se le fuerza; el autor recomienda derivar a eruditos.
- Licencia MIT declarada para el repositorio, pero el modelo base Qwen2.5-1.5B-Instruct está bajo Apache 2.0; conviene revisar la compatibilidad y las obligaciones de atribución en uso comercial.
- Sin datos de benchmarks, sin descargas y sin "likes": no hay evidencia pública de calidad ni de adopción.
- El ejemplo de API del autor advierte de no exponer el puerto de Ollama ni claves a JavaScript del navegador; en producción debe interponerse un backend propio.
- Fecha de creación futura (octubre de 2026) en los metadatos de Hugging Face; verificar la vigencia del repositorio antes de integrarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aeraintelligence/SalesMan
- Modelo base Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Ollama: https://ollama.com
- Documentación de la API de Ollama: https://github.com/ollama/ollama/blob/main/docs/api.md
