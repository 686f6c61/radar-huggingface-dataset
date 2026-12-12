# CaijiTAn/assignment3-backward-lora

## Resumen

Este repositorio contiene un adaptador LoRA entrenado sobre el modelo base meta-llama/Llama-2-7b-chat-hf para resolver una tarea muy concreta: predecir la instruccion del usuario a partir de una respuesta del asistente, es decir, modelar la direccion inversa p(instruction | response). Implementa la etapa de "backward model" del metodo Self-Alignment with Instruction Backtranslation descrito en el paper arXiv:2308.06259, en el contexto de la asignatura DSAA3051 (Assignment 3).

No se trata de un checkpoint completo de Llama 2, sino de un adaptador PEFT que requiere cargar el modelo base de 7.000 millones de parametros por separado. El adaptador anade 39.976.960 parametros entrenables (aproximadamente el 0,5898 % del total), con rango LoRA 16 y alpha 32, aplicados a los modulos de atencion y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj).

Su relevancia es academica y metodologica: sirve como pieza de un pipeline de autoalineamiento por backtranslation, no como modelo de proposito general. El autor no reclama ninguna mejora medida sobre el modelo base ni publica evaluacion en held-out, por lo que debe considerarse un artefacto de curso reproducible mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible para el adaptador aislado; base Llama-2-7b-chat-hf de 7.000 millones; adaptador con 39.976.960 parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de secuencia maxima en entrenamiento (hasta 384 para el prompt del lado respuesta); contexto nativo del base Llama 2: 4.096 tokens |
| Tipos de cuantizacion | Base cargado en 4-bit NF4 con doble cuantizacion (bitsandbytes); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | No disponible (no se declaran idiomas en la model card) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre un transformer decoder-only Llama 2 de 7B en su variante chat. Durante el entrenamiento los pesos base permanecieron congelados y se cargaron en 4-bit NF4 con doble cuantizacion; solo se actualizaron las matrices LoRA (r=16, alpha=32, dropout=0,05, sin bias) sobre las proyecciones de atencion y de la MLP. Se activo gradient checkpointing y se uso BF16 cuando estuvo disponible, con FP16 como alternativa. El optimizador fue paged_adamw_8bit con learning rate 0,0002, batch por dispositivo de 1 y acumulacion de gradientes de 8.

Los datos provienen del split `train` de timdettmers/openassistant-guanaco, parseado en 9.846 pares instruccion/respuesta de primer turno. Cada par se invirtio: la respuesta del asistente se uso como entrada y la instruccion original como objetivo, con la plantilla "Given the following assistant response, write the user instruction that would produce it." Los tokens de prompt y de padding se excluyeron de la perdida. Se configuro 1 epoca, lo que supone 1.230 pasos de optimizador completados segun el notebook; la perdida de entrenamiento final registrada fue 1,3445 (agregado por lote, no una metrica de validacion). El checkpoint base se obtuvo de shakechen/Llama-2-7b-chat en ModelScope y se convirtio localmente a formato Transformers.

## Capacidades

- Generacion de instrucciones a partir de respuestas del asistente (tarea inversa de instruction backtranslation).
- Generacion de texto autoregresiva heredada del base Llama-2-7b-chat-hf.
- Capacidad de producir candidatos de instruccion para conjuntos de respuestas, tal como se uso en la asignatura con 150 respuestas muestreadas de LIMA.
- No soporta de forma fiable tool calling ni function calling: no se entreno para ello y la model card no lo declara.
- No esta orientado a razonamiento multi-paso ni a comportamiento agentico.
- Capacidades multilingues: no disponibles segun la model card.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion en autoalineamiento: generar instrucciones candidatas a partir de respuestas existentes para construir datasets sinteticos de instrucciones, replicando la etapa backward del pipeline de Instruction Backtranslation.
- Reproduccion academica del paper arXiv:2308.06259: usar el adaptador como backward model dentro de un experimento docente o de validacion metodologica, junto con el dataset autocurando y el LoRA de instrucciones publicados por el mismo autor.
- Aumento de datasets de respuestas: dado un corpus de respuestas de alta calidad (por ejemplo, LIMA), inferir instrucciones plausibles que las habrian producido y filtrar despues por calidad.
- Estudio de tecnicas PEFT: servir de ejemplo reproducible de entrenamiento LoRA con cuantizacion 4-bit NF4, paged_adamw_8bit y gradient checkpointing sobre Llama 2 7B.
- Analisis de simetria instruccion-respuesta: evaluar hasta que punto un modelo chat puede invertir su propia distribucion de salida, comparando instrucciones generadas con las originales.
- Docencia y evaluacion de pipelines: usar el adaptador como componente de un ejercicio completo (backward model, scoring y forward instruction fine-tuning) con los artefactos ya publicados por el autor.
- Prototipado de generacion de preguntas: en entornos controlados, generar preguntas o peticiones que correspondan a un texto dado, siempre con revision humana por la tasa de instrucciones vacias o desalineadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra reportada es la perdida de entrenamiento final de 1,3445 sobre el lote de entrenamiento, que no constituye una evaluacion held-out. El autor indica explicitamente que no reclama ninguna mejora medida sobre el modelo base.

## Requisitos de hardware

- VRAM estimada: con el base en 4-bit NF4 y el adaptador cargado, el peso del modelo ronda los 4-5 GB; sumando activaciones y cache KV para 512 tokens, es razonable prever entre 6 y 10 GB de VRAM. No hay mediciones publicadas por el autor.
- GPU recomendadas: cualquier GPU CUDA con al menos 8-12 GB; el autor menciona que se entreno en HPC universitario. Una RTX 3090, RTX 4090, A100 o H100 son opciones validas para inferencia.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 con la configuracion 4-bit descrita.
- Opciones de despliegue: transformers + peft + bitsandbytes (ruta documentada por el autor); vLLM y TGI requeririan fusionar el adaptador con el base o soporte de adaptadores LoRA; llama.cpp/Ollama requeririan convertir el adaptador a GGUF, no documentado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CaijiTAn/assignment3-backward-lora | Adaptador LoRA sobre Llama-2-7b (39,98 M entrenables) | 512 en entrenamiento; 4.096 nativo del base | Respuesta a instruccion (backtranslation) | llama2 | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 7.000 M | 4.096 | Chat general | llama2 | Hugging Face, ampliamente usado |
| CaijiTAn/assignment3-instruction-lora | Adaptador LoRA sobre el mismo base | No disponible | Instrucciones (forward) | llama2 | Hugging Face, artefacto complementario del mismo autor |
| Adaptadores de backtranslation de Humpback (paper original) | No disponible | No disponible | Respuesta a instruccion | No disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo de asignatura: el propio autor lo describe como artefacto de curso, sin evaluacion held-out ni mejora medida sobre el base.
- Las instrucciones generadas pueden ser vacias, incompletas o estar desalineadas con la respuesta, especialmente tras truncar a 512 tokens.
- El limite de 512 tokens y la asignacion maxima de 384 al prompt del lado respuesta provocan truncamiento en ejemplos largos.
- No esta pensado para pregunta-respuesta ordinaria; usarlo como chat convencional dara resultados pobres.
- Las valoraciones de calidad basadas en modelo son imperfectas, segun advierte el autor.
- Sesgos: hereda los sesgos de Llama 2 y de openassistant-guanaco; no se documenta ninguna mitigacion.
- Riesgo de alucinacion: alto en cuanto a inventar instrucciones plausibles pero no reales.
- Licencia llama2: el uso comercial esta sujeto a la Llama 2 Community License y a los terminos de Meta; requiere cargar el base con acceso autorizado.
- El `adapter_config.json` puede contener rutas locales del HPC original; el autor recomienda cargar el base explicitamente antes de adjuntar el adaptador.
- No se declaran idiomas soportados ni se ha validado el comportamiento fuera del ingles del dataset de entrenamiento.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/CaijiTAn/assignment3-backward-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Paper de referencia (Self-Alignment with Instruction Backtranslation): https://arxiv.org/abs/2308.06259
- Dataset de entrenamiento: https://huggingface.co/datasets/timdettmers/openassistant-guanaco
- Dataset autocurando generado: https://huggingface.co/datasets/CaijiTAn/assignment3-self-curated
- LoRA de instrucciones final: https://huggingface.co/CaijiTAn/assignment3-instruction-lora
- Checkpoint base en ModelScope: https://www.modelscope.cn/models/shakechen/Llama-2-7b-chat
