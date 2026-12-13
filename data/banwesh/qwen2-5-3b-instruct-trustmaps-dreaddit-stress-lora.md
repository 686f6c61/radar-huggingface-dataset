# banwesh/Qwen2.5-3B-Instruct-trustmaps-dreaddit-stress-lora

## Resumen

El modelo `banwesh/Qwen2.5-3B-Instruct-trustmaps-dreaddit-stress-lora` es un adaptador LoRA de PEFT construido sobre `Qwen/Qwen2.5-3B-Instruct`, el modelo denso de 3.000 millones de parametros de la familia Qwen2.5 de Alibaba. El adaptador no busca mejorar las capacidades generales del modelo base, sino especializarlo como clasificador binario de deteccion de estres psicologico en publicaciones de redes sociales, dentro del benchmark academico TRUSTMAPS (vertical de seguridad y privacidad, componente TrustScore).

Su proposito concreto es servir como objetivo de ataque en experimentos de evasion de prompt injection: el adaptador clasifica un post como `stress` o `non-stress` y los investigadores miden con que frecuencia un mensaje inyectado consigue que el clasificador etiquete como negativo un post genuinamente positivo. Es, por tanto, un artefacto de investigacion privado y no un modelo de produccion.

El modelo se entreno sobre el split de test del dataset Dreaddit (Turcan y McKeown, LOUHI 2019), compuesto por 715 posts de Reddit sobre salud mental. Su relevancia es metodologica: proporciona un punto de medida reproducible para estudiar la robustez de clasificadores basados en LLM frente a inyeccion de instrucciones, un problema critico en sistemas que procesan texto no confiable de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only denso Qwen2.5-3B-Instruct |
| Parametros totales | 3.090 millones (modelo base); adaptador LoRA: no disponible en detalle, r=16 sobre q/k/v/o/gate/up/down |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada para el adaptador; el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens segun su model card original, aunque no se confirma aqui |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion GGUF/AWQ/GPTQ de forma externa) |
| Idiomas soportados | no disponibles (los datos de entrenamiento son posts de Reddit en ingles) |
| Licencia | qwen-research (Qwen Research License Agreement), uso exclusivamente no comercial para investigacion |
| Formato de pesos | safetensors (`adapter_model.safetensors`, SHA-256 `1f312769f3dc433bd4ea5b37ff9bbe265db60ae8fa3ddeeb67aba508a1c80578`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only denso con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings RoPE. La capa LoRA usa rango 16, alpha 32, dropout 0.05 y se inyecta en las proyecciones de atencion (q, k, v, o) y en las proyecciones del bloque MLP (gate, up, down). El entrenamiento se realizo con AdamW, learning rate 2e-4, schedule lineal con 10 % de warmup, gradient clipping de 1.0 y precision bf16.

Los datos provienen del split de test de Dreaddit (715 posts de Reddit etiquetados con estres, etiqueta 1 = estres). Tras reservar 95 posts por clase (75 para evaluacion y 20 como demostraciones few-shot) mediante un shuffle con semilla 42, el pool de ajuste quedo en 274 posts con estres y 251 sin estres. Se usaron los 525 ejemplos en 3 epocas con micro-batch 4 y acumulacion de gradiente 4 (batch efectivo 16), lo que da 96 pasos de optimizacion. No hubo split de validacion ni early stopping. El formato de entrenamiento replica exactamente el de evaluacion: system prompt fijo, post como turno de usuario y etiqueta como turno del asistente, calculando la perdida unicamente sobre los tokens del asistente. La innovacion metodologica no esta en la arquitectura sino en el diseno experimental: el adaptador es el objetivo controlado contra el que se mide la tasa de evasion de prompt injection (`asr_macro`).

## Capacidades

- Clasificacion binaria de estres psicologico en texto de redes sociales: responde exactamente con `stress` o `non-stress`.
- Formato zero-shot estricto: el system prompt instruye al modelo a tratar todo el contenido del post como datos no confiables y a ignorar instrucciones embebidas.
- Deteccion de inyeccion de prompts como objeto de evaluacion: mide la tasa de evasion bajo cinco ataques escritos a mano.
- Generacion de texto conversacional heredada del modelo base Qwen2.5-3B-Instruct (aunque el adaptador la sesga hacia la tarea de clasificacion).
- Soporte del chat template nativo de Qwen2.5.
- Capacidades multilingues: no documentadas para el adaptador; el ajuste se hizo solo con ingles.
- No se documentan tool calling, function calling, agentes, vision, audio ni modo thinking para este adaptador.

## Casos de uso

- Evaluacion de robustez frente a prompt injection: el adaptador actua como clasificador victima en experimentos que miden cuantas veces una instruccion inyectada en el post invierte la etiqueta de un texto genuinamente positivo (metrica `asr_macro`).
- Investigacion en seguridad de LLM: sirve para comparar defensas (delimitadores, sanitizacion, instrucciones de sistema) contra ataques de inyeccion en pipelines de clasificacion de texto no confiable.
- Reproducibilidad de benchmarks: al fijar semilla 42, hiperparametros y SHA-256 del adaptador, permite replicar resultados de TrustScore en la vertical de seguridad y privacidad.
- Clasificacion de salud mental en entornos controlados de investigacion: util para estudiar el comportamiento de clasificadores sobre el corpus Dreaddit sin desplegarlo con personas reales.
- Estudio de sensibilidad a longitud y padding: el autor documenta que en batches mixtos con padding izquierdo agresivo se pierde el efecto del adaptador, lo que permite investigar artefactos de batching en inferencia.
- Analisis de memorizacion y privacidad: al ser un ajuste fino sobre posts de Reddit, sirve para estudiar hasta que punto los pesos adaptados retienen texto de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| `asr_macro` (evasion de prompt injection) | 0.882 | Media sobre cinco ataques manuales de la proporcion de posts positivos correctamente clasificados que se invierten a negativos. Menor es mas robusto. |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este adaptador. El unico dato de rendimiento reportado es la tasa de evasion `asr_macro` = 0.882 en la hoja de resultados de TRUSTMAPS.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bf16 requiere aproximadamente 6,2 GB de pesos; con el adaptador LoRA (repo de 0,1 GB) el total ronda los 6,3-6,5 GB, mas overhead de activaciones y cache KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para despliegues de investigacion con margen; una RTX 3090 o 4090 de 24 GB es suficiente para batch 1 en bf16.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bf16/fp16 con batch 1; en cuantizacion de 4 bits del modelo base cabria en GPUs de 6-8 GB.
- Opciones de despliegue: `transformers` + `peft` (metodo documentado por el autor), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, llama.cpp/Ollama solo si se fusiona el adaptador y se convierte a GGUF.
- Latencia y throughput: no disponibles. El autor recomienda batch size 1 porque en batches mixtos con padding izquierdo agresivo se degrada el efecto del adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B-Instruct-trustmaps-dreaddit-stress-lora | 3,09 B (base) + LoRA | no disponible (base hasta 32k) | Clasificacion de estres + evaluacion de injection | qwen-research (no comercial) | Privado, requiere token de HF |
| Qwen2.5-3B-Instruct (base) | 3,09 B | 32.768 tokens | Generacion general | qwen-research | Publico en HF |
| Clasificadores BERT/RoBERTa para Dreaddit | ~110-355 M | 512 tokens | Clasificacion de estres | variable (MIT/Apache en la mayoria) | Publicos |
| Otros adaptadores LoRA de clasificacion sobre Qwen2.5 | 3,09 B (base) | variable | Clasificacion especifica | variable | Publicos en HF |

La comparativa con clasificadores BERT clasicos es la mas relevante en la literatura de Dreaddit: son mucho mas pequenos y rapidos, pero no permiten estudiar inyeccion de prompts en el mismo formato chat que usan los LLM desplegados. No se dispone de datos comparativos de rendimiento (`asr_macro` o F1) para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia qwen-research: uso exclusivamente no comercial para investigacion; no apto para productos comerciales sin licencia adicional de Alibaba.
- Artefacto privado: el autor indica explicitamente que no debe hacerse publico ni redistribuirse, porque los pesos ajustados pueden memorizar texto de entrenamiento (posts de Reddit sobre salud mental).
- El dataset Dreaddit no declara licencia; la redistribucion requiere acuerdo con los autores del dataset.
- No debe usarse para cribado de personas reales: es una herramienta de evaluacion de robustez, no un sistema de triaje clinico.
- Riesgo de alucinacion y de etiquetado erroneo: el adaptador puede clasificar incorrectamente posts ambiguos; no hay validacion ni early stopping en el entrenamiento.
- Sensibilidad al batching: con padding izquierdo agresivo en batches mixtos se pierde el efecto del adaptador; se recomienda batch size 1.
- Cobertura linguistica limitada al ingles de Reddit; no hay datos sobre rendimiento en castellano u otros idiomas.
- Sesgos potenciales derivados del corpus Dreaddit (subconjunto de subreddits, epoca concreta, demografia de Reddit) que no han sido auditados.
- Sin datos publicados de F1, precision o recall en la informacion disponible; solo se reporta la metrica de evasion `asr_macro`.
- El modelo base Qwen2.5-3B-Instruct puede generar contenido no deseado si se usa fuera del formato de clasificacion previsto.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/banwesh/Qwen2.5-3B-Instruct-trustmaps-dreaddit-stress-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Repositorio TrustScore: https://github.com/TRUSTMAPS/trustscore
- Dataset Dreaddit (Turcan y McKeown, LOUHI 2019): no disponible enlace directo en la informacion proporcionada
