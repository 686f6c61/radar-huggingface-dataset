# BuboAI/minicpm5-2b-lora-sk-v3

## Resumen

BuboAI/minicpm5-2b-lora-sk-v3 es un adaptador LoRA de precisión FP16 entrenado sobre el modelo base openbmb/MiniCPM5-2B, publicado por BuboAI. No es un modelo completo, sino un adaptador de rango 32 (scale 1.0, sin LoRA con rango estabilizado) pensado para intercambiarse en tiempo de ejecución entre distintos runtimes: mlx-swift-lm mediante LoRAContainer, BuboCoreMLRunner sobre la Neural Engine de Apple Silicon (IOSurface ANE) y la librería peft de Hugging Face. Resuelve el problema de especializar un modelo de 2B parámetros en tareas concretas de asistente sin duplicar los pesos completos: el adaptador ocupa 100,5 MB (588 tensores repartidos en 42 capas) frente a los 4,5 GB del repositorio.

El ajuste se realizó sobre el dataset BuboAI/bubo-vlm-sft-v3 y cubre llamadas a herramientas con esquema JSON de OpenAI, integración con Home Assistant (protocolo hyb5), citación de fuentes en bloques # KNOWLEDGE para RAG, respuestas breves para modo voz y fluidez nativa en SK y EN. El checkpoint reportado como mejor es el paso 200, con una pérdida de evaluación de 1,1471 y un diagnóstico de rango SVD saludable (rango efectivo 19,36 sobre 32). Su relevancia ahora radica en el despliegue local en dispositivos Apple: combina un modelo base reducido con un adaptador ligero y compatible con aceleración por hardware en Mac, iPhone y iPad.

La información pública es escasa: cero descargas y cero likes en el momento de la consulta, sin resultados de benchmarks publicados y sin detalle explícito de la arquitectura del modelo base en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base openbmb/MiniCPM5-2B); rango 32, scale 1,0, use_rslora=False |
| Parametros totales | 2B en el modelo base (no disponible el desglose exacto del modelo base); adaptador de 100,5 MB en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en FP16; no se documentan cuantizaciones del base) |
| Idiomas soportados | SK y EN segun el autor (tags); campo de idiomas de la ficha no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapters.safetensors + adapter_config.json), subcarpeta lora_adapter para peft, paquete CoreML lora_pack (IOSurface ANE) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 con factor de escala 1,0000 y sin rango estabilizado, montado sobre el modelo base openbmb/MiniCPM5-2B. La model card reporta 588 tensores distribuidos en 42 capas y un tamao unificado en FP16 de 100,5 MB. El diagnóstico de rango SVD se etiqueta como HEALTHY_MULTI_SUBSPACE, con rango efectivo de 19,36 sobre 32, un top1 del 22,0 % y norma de Frobenius del delta de pesos de 0,7184.

El entrenamiento se hizo sobre el dataset BuboAI/bubo-vlm-sft-v3. La model card menciona que el ajuste cubre llamadas a herramientas con JSON-Schema de OpenAI, Home Assistant (hyb5), citas RAG mediante bloques # KNOWLEDGE, brevedad para modo voz y fluidez en SK y EN. No se detallan el número de tokens, la composición exacta del dataset, la duración total del entrenamiento ni si se aplicaron fases de RLHF o DPO. El mejor punto reportado es el paso 200, con pérdida de evaluación de 1,1471.

## Capacidades

- Llamada a herramientas y function calling mediante esquemas JSON compatibles con la convención de OpenAI.
- Integración con Home Assistant a través del protocolo denominado hyb5 en la model card.
- Generación de respuestas con citas de fuentes mediante bloques # KNOWLEDGE, orientada a flujos de RAG.
- Modo voz: el adaptador está ajustado para respuestas breves, adecuadas para salida sintetizada.
- Fluidez nativa en SK (eslovaco) e inglés, según declara el autor.
- Despliegue en tres runtimes distintos (mlx-swift-lm, BuboCoreMLRunner, peft), con intercambio en tiempo de ejecución del adaptador.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni razonamiento multi-paso como parte del ajuste.

## Casos de uso

- Asistente de domótica local: el adaptador cubre específicamente Home Assistant con el protocolo hyb5, de modo que puede construir y ejecutar acciones sobre entidades del hogar desde una aplicación en Mac o iPhone sin salir del dispositivo.
- Automatización de llamadas a herramientas en agentes: los esquemas JSON de OpenAI permiten conectar el modelo a APIs externas con validación estructural, útil para pipelines de automatización donde se necesita un modelo de 2B ejecutable en local.
- Respuestas con trazabilidad documental: los bloques # KNOWLEDGE permiten devolver respuestas acompañadas de referencias a fragmentos recuperados, lo habitual en asistentes internos sobre base de conocimiento propia.
- Asistente de voz en tiempo real: el ajuste de brevedad reduce la longitud de las respuestas, lo que baja la latencia percibida al encadenar reconocimiento de voz, generación y síntesis.
- Aplicaciones nativas para Apple Silicon: al empaquetarse como lora_pack para ANE, encaja en apps de iOS y macOS que priorizan privacidad y consumo reducido de batería.
- Atención en eslovaco e inglés: para productos dirigidos a ambos mercados con un único artefacto, evitando mantener dos despliegues distintos.
- Evaluación comparativa de adaptadores: el formato permite sustituir el adaptador en caliente, útil para probar variantes de ajuste sobre el mismo modelo base en un banco de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato numérico público es la pérdida de evaluación del adaptador en el paso 200: 1,1471.

## Requisitos de hardware

- Modelo base de 2B parámetros: en FP16 el peso requiere aproximadamente 4-5 GB de memoria; el repositorio publicado ocupa 4,5 GB, coherente con el conjunto base más adaptador.
- El adaptador LoRA añade solo 100,5 MB en FP16, por lo que el coste marginal de especialización es bajo.
- GPU recomendadas: no hay recomendaciones oficiales en la información disponible. Por tamao, un modelo de 2B en FP16 cabe holgadamente en una RTX 4090 (24 GB) y con cuantización en tarjetas de 8-12 GB.
- En Apple Silicon, el despliegue objetivo son la Neural Engine mediante BuboCoreMLRunner y el runtime mlx-swift-lm; no se documenta la memoria unificada mínima.
- Opciones de despliegue documentadas: mlx-swift-lm (LoRAContainer), BuboCoreMLRunner (lora_pack sobre ANE) y peft de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BuboAI/minicpm5-2b-lora-sk-v3 | Adaptador LoRA sobre 2B | 2B en el base (adaptador de 100,5 MB) | No disponible | Apache 2.0 | HF, mlx-swift-lm, CoreML ANE, peft |
| openbmb/MiniCPM5-2B | Modelo base completo | 2B | No disponible | No disponible en esta ficha | HF |
| BuboAI/bubo-vlm-sft-v3 | Dataset de ajuste citado | No aplica | No aplica | No disponible | HF |
| Alternativas de 2B con LoRA (p. ej., Qwen2.5-1.5B / Llama-3.2-1B) | Modelo base con adaptadores | 1-1,5B | No disponible | Variable segun familia | HF, Ollama, llama.cpp |

No se han encontrado benchmarks comparativos publicados para este adaptador.

## Limitaciones y advertencias

- El repositorio declara la licencia Apache 2.0, pero el uso comercial está supeditado a la licencia del modelo base openbmb/MiniCPM5-2B, que no se detalla en la información disponible y debe comprobarse antes de producción.
- Es un adaptador LoRA: no funciona de forma autónoma, exige cargar el modelo base MiniCPM5-2B y un runtime compatible.
- Cero descargas y cero likes en el momento de la consulta; no hay evidencia pública de validación independiente.
- La pérdida de evaluación de 1,1471 no se acompaña de métricas por tarea, por lo que no permite estimar calidad en tool calling, RAG ni modo voz.
- El ajuste se limita a SK y EN según el autor; el comportamiento en castellano u otros idiomas no está documentado.
- No se detalla el contexto máximo del modelo base, dato crítico para los casos de RAG y conversaciones multi-turno.
- El diagnóstico de rango SVD sugiere que el adaptador modifica varios subespacios, pero no cuantifica el impacto en olvido catastrófico respecto al base.
- Riesgo de alucinación no evaluado: los bloques # KNOWLEDGE dependen de que el pipeline de RAG inyecte contexto; sin él, no hay garantía de citas correctas.
- La integración Home Assistant con el protocolo hyb5 no está documentada fuera de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuboAI/minicpm5-2b-lora-sk-v3
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Dataset citado por el autor: https://huggingface.co/BuboAI/bubo-vlm-sft-v3
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
