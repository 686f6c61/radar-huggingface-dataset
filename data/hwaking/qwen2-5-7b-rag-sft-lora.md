# hwaking/qwen2.5-7b-rag-sft-lora

## Resumen

`hwaking/qwen2.5-7b-rag-sft-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen2.5-7B-Instruct, publicado por el usuario hwaking. El adaptador está orientado a tareas de generación aumentada por recuperación (RAG): según el nombre del artefacto y el identificador interno del model-index (`gtht-rag-grounded-sft-lora`), el ajuste fino busca que el modelo genere respuestas ancladas en contexto recuperado. Se entrenó con LLaMA-Factory sobre el dataset `gtht_rag_sft_v1`, del que no se publica composición ni tamaño.

El modelo hereda del base Qwen2.5-7B-Instruct la arquitectura transformer densa de 7.600 millones de parámetros, ventana de contexto de 32.768 tokens (ampliable a 131.072 con RoPE scaling) y soporte multilingüe (más de 29 idiomas). El adaptador en sí ocupa unos 0,2 GB, lo que corresponde a un rango LoRA reducido sobre las capas de atención y MLP.

Su relevancia es acotada: se trata de un experimento de ajuste fino con 19 descargas y sin métricas publicadas, útil como referencia de pipeline (LLaMA-Factory + PEFT + Qwen2.5) más que como modelo listo para producción. La model card es la generada automáticamente por el Trainer y no documenta datos de entrenamiento, evaluación ni usos previstos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 7.600 millones (modelo base Qwen2.5-7B-Instruct); adaptador de ~0,2 GB |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en el base (hasta 131.072 con RoPE scaling, segun Qwen2.5) |
| Tipos de cuantizacion | no disponible en el adaptador; el base admite GPTQ, AWQ, GGUF y bitsandbytes (4/8 bits) |
| Idiomas soportados | no disponible en la model card; el base Qwen2.5-Instruct soporta mas de 29 idiomas |
| Licencia | other (heredada de Qwen2.5; requiere revisar los terminos del base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar junto al base en transformers |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only denso con atención de causalidad completa, RMSNorm, SwiGLU y RoPE. El ajuste se hizo con LLaMA-Factory y PEFT 0.18.1 sobre Transformers 4.57.1, PyTorch 2.14.1+cu130. Hiperparámetros declarados: learning rate 2e-05, batch efectivo 16 (batch 2 × acumulación 8), optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler coseno con warmup del 10 %, 1,5 épocas y semilla 42. No se especifica el rango LoRA, alpha, dropout ni las capas objetivo.

El dataset de entrenamiento (`gtht_rag_sft_v1`) no está descrito en la model card: se desconoce el número de ejemplos, la composición (pares pregunta-contexto-respuesta, instrucciones de citación, etc.) y si hubo filtrado o anotación humana. Tampoco se documenta ninguna fase de RLHF/DPO posterior; el ajuste es SFT supervisado puro sobre el base ya alineado. No hay innovaciones técnicas declaradas más allá del propio pipeline de LoRA.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-7B-Instruct.
- Generación anclada en contexto recuperado (RAG): el ajuste apunta a respuestas condicionadas por documentos, aunque no hay evaluación publicada que lo confirme.
- Razonamiento, matemáticas y código: capacidades del base, no reforzadas específicamente por este adaptador.
- Tool calling / function calling: soportado por el base Qwen2.5-Instruct; no se documenta si el adaptador lo preserva.
- Capacidades de agente y razonamiento multi-paso: disponibles en el base, sin validación específica en este adaptador.
- Multilingüismo: el base cubre más de 29 idiomas; el adaptador no declara idiomas ni evaluación por idioma.
- Capacidades especiales (visión, audio, modo thinking explícito): no disponibles; Qwen2.5-7B-Instruct es solo texto y no expone un modo de razonamiento separado.

## Casos de uso

- Prototipado de asistentes RAG: cargar el adaptador sobre Qwen2.5-7B-Instruct con `PeftModel.from_pretrained` para experimentar con respuestas ancladas en contexto recuperado antes de invertir en un ajuste mayor.
- Respuesta sobre documentación interna: usar el adaptador en un pipeline de recuperación (p. ej. FAISS o pgvector) para responder preguntas sobre manuales o bases de conocimiento, aprovechando la ventana de 32.768 tokens del base para incluir varios fragmentos.
- Investigación sobre ajuste fino con LLaMA-Factory: sirve como referencia reproducible de hiperparámetros (LR 2e-05, 1,5 épocas, batch efectivo 16) para comparar configuraciones LoRA en tareas RAG.
- Evaluación de alucinación en modelos anclados: comparar las respuestas del adaptador con las del base sobre el mismo contexto para medir si el SFT reduce la invención de datos, aunque requiere construir un conjunto de evaluación propio.
- Extracción y resumen de documentos largos: alimentar contratos o informes de hasta decenas de miles de tokens y pedir resúmenes o respuestas puntuales, apoyándose en el contexto largo del base.
- Base para un segundo ajuste: al ser un adaptador ligero (0,2 GB), se puede combinar o continuar el entrenamiento con datos propios sin reentrenar el modelo completo.
- Despliegue de bajo coste en entornos de prueba: servir el base cuantizado en 4 bits más el adaptador en una única GPU consumer para demos internas.

## Benchmarks y rendimiento

El model-index declara una entrada (`gtht-rag-grounded-sft-lora`) con la lista de resultados vacía. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el base en fp16 requiere ~15-16 GB; en 8 bits ~8-9 GB; en 4 bits (GPTQ/AWQ/bitsandbytes) ~5-6 GB. El adaptador añade un consumo marginal (<0,5 GB).
- GPU recomendadas: A100 40/80 GB o H100 para fp16 con contexto largo; L40S o RTX A6000 (48 GB) para producción moderada.
- GPU consumer: cabe en RTX 4090 (24 GB) en fp16 con contexto moderado y en RTX 3090/4080/4070 Ti Super (16 GB) solo con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers + PEFT (carga directa del adaptador), vLLM (soporte de adaptadores LoRA), TGI con adaptadores, llama.cpp/Ollama tras fusionar el adaptador en el base y convertir a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hwaking/qwen2.5-7b-rag-sft-lora | 7,6 B + LoRA | 32.768 (base) | Adaptador LoRA sobre Qwen2.5 | other | Hugging Face, 19 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 (hasta 131.072) | Modelo completo | Apache 2.0 (Qwen2.5, salvo excepciones) | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.3 | 7,2 B | 32.768 | Modelo completo | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8,0 B | 131.072 | Modelo completo | Llama 3.1 Community License | Hugging Face |

El adaptador no aporta parámetros ni contexto adicionales frente al base; su única diferencia es el ajuste SFT sobre datos RAG no documentados. Frente a Mistral-7B-Instruct y Llama-3.1-8B-Instruct, la comparación relevante es la del base Qwen2.5-7B-Instruct, con licencia más permisiva en el caso de Qwen (Apache 2.0) que en Llama 3.1.

## Limitaciones y advertencias

- Sin evaluación publicada: no hay benchmarks ni métricas de calidad que respalden el ajuste; el rendimiento real en RAG es desconocido.
- Dataset no documentado: se desconoce el origen, tamaño y posible sesgo de `gtht_rag_sft_v1`, lo que impide evaluar la generalización.
- Riesgo de alucinación: aunque el objetivo sea el anclaje en contexto, no hay evidencia de que el adaptador reduzca las invenciones del base; conviene validar con conjuntos propios.
- Licencia "other": hay que revisar los términos del modelo base Qwen2.5 y del adaptador antes de cualquier uso comercial; la model card no aclara condiciones.
- Idiomas no declarados: el adaptador no especifica cobertura lingüística; el multilingüismo depende del base y puede degradarse tras el SFT.
- Model card incompleta: generada automáticamente, con secciones "More information needed" en descripción, usos previstos y datos de entrenamiento.
- Madurez baja: 19 descargas, 0 likes y creado en 2026; no hay comunidad ni soporte, por lo que no es recomendable para producción sin validación exhaustiva.
- Dependencia del base: requiere descargar Qwen2.5-7B-Instruct (~15 GB en fp16) además del adaptador, y la versión de PEFT/Transformers debe ser compatible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hwaking/qwen2.5-7b-rag-sft-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
- PEFT: https://github.com/huggingface/peft
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
