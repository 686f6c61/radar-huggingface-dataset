# applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1-GGUF

## Resumen

Gemma-4-31B-Heretic-RP-Vore-v1-GGUF es la cuantización Q6_K en formato GGUF del modelo applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1, un fine-tune de Gemma 4 de 31B parámetros orientado a roleplay y escritura creativa de ficción para adultos. Lo desarrolla el usuario independiente applesauce33 y se distribuye bajo licencia Apache-2.0. El modelo parte de Ilya626/gemma-4-31B-it-SDFT-Heretic-RP y se ha ajustado mediante un LoRA en BF16 de rango 64 sobre un corpus curado de relatos, fusionado al 0,70 de intensidad.

El propósito del modelo es la generación de narrativa conversacional multi-turno sin restricciones de contenido, con especial énfasis en tropos de fantasía y vore, y está pensado estrictamente para adultos. Esta variante GGUF está empaquetada para inferencia local en herramientas como LM Studio, KoboldCpp, Ollama y llama.cpp, con un tamaño de repositorio de 25,2 GB que permite ejecutarlo en una única GPU de 32 GB de VRAM.

Es relevante ahora porque demuestra el flujo típico de la comunidad open source: un fine-tune de rol sobre un modelo base grande, cuantizado a Q6_K para consumo en hardware de gama alta de escritorio, con plantillas de chat nativas de Gemma 4 y soporte de modo de razonamiento conmutable. No obstante, conviene subrayar que no es un modelo de propósito general ni apto para producción empresarial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), fine-tune LoRA fusionado |
| Parametros totales | 30.697.345.596 (≈30,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens recomendados; 64k–128k con 48 GB de VRAM |
| Tipos de cuantizacion | Q6_K (esta variante); BF16 y FP8 disponibles en repos separados |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Q6_K); BF16 y FP8 en los repos del modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 4 con 30,7 mil millones de parámetros, ajustado mediante un LoRA en BF16 con rango 64, alpha 64, aplicado sobre las 410 capas lineales del modelo de lenguaje (489,7M parámetros entrenables, un 1,57% del total). El entrenamiento usó 1,0 época (427 pasos, 131.072 tokens por paso), optimizador adamw_8bit con learning rate coseno de 3,0e-5 y Liger fused cross-entropy con softcap 30,0. El adaptador se fusionó al 0,70 de fuerza mediante acumulación en FP32.

El dataset de entrenamiento partió de 54.631 relatos en bruto, reducidos a 52.495 tras limpieza y deduplicación, puntuados por un LLM y filtrados hasta 10.153 relatos únicos curados, empaquetados en 55.967.730 tokens de Gemma 4 (6.832 secuencias de 8.192 tokens más 66 secuencias de validación reservadas). Los datos se envolvieron en el sobre de turnos nativo de Gemma 4 con enmascaramiento de prefijo -100, con un 75% condicionado por etiquetas y un 25% sin etiquetas. La pérdida de validación en el conjunto reservado descendió de 2,495 (20%) a 2,422 (100%), sin señales de sobreajuste.

## Capacidades

- Generación de texto narrativo y conversacional multi-turno, orientado a roleplay y ficción creativa.
- Escritura creativa para adultos con temáticas explícitas (NSFW, vore y tropos de fantasía relacionados).
- Condicionamiento por etiquetas: admite una línea `Tags: ...` en la nota del autor, tarjeta de personaje o lorebook para dirigir el contenido.
- Modo de razonamiento conmutable mediante `enable_thinking` en los kwargs de la plantilla de chat.
- Soporte de plantilla de chat nativa de Gemma 4 con `--jinja` en llama.cpp.
- Compatibilidad con endpoints OpenAI-compatible (LM Studio, KoboldCpp, llama-server) para integrarse en SillyTavern u otros clientes.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Roleplay conversacional local: el modelo mantiene personajes y contexto a lo largo de sesiones largas gracias a su ventana de 32k tokens, adecuado para usuarios que ejecutan SillyTavern contra un servidor local.
- Escritura creativa de ficción para adultos: generación de relatos y escenas con tropos específicos, controlables mediante etiquetas en la nota del autor.
- Prototipado de personajes y narrativa interactiva: investigadores de interacción persona-máquina pueden estudiar dinámicas de rol sin restricciones de contenido en entornos controlados.
- Evaluación de fine-tunes de rol: sirve como referencia para comparar técnicas de LoRA fusionado y cuantización Q6_K frente a BF16 y FP8.
- Despliegue en estación de trabajo con una RTX 5090: inferencia completamente en VRAM con contexto de 25k–45k tokens y velocidades de 55–65 tok/s.
- Servicio local multi-cliente: mediante `llama-server` con endpoints OpenAI-compatible para conectar varias interfaces (SillyTavern, LM Studio) en una red doméstica.
- Investigación sobre alineación y contenido: análisis de cómo un fine-tune "herético" modifica el comportamiento de rechazo del modelo base en dominios sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la pérdida de validación del entrenamiento (2,495 → 2,422) y estimaciones de rendimiento en inferencia (55–65 tok/s en una RTX 5090 con caché KV Q8_0).

## Requisitos de hardware

- VRAM estimada para inferencia: ~25,2 GB para los pesos Q6_K, más la caché KV; con caché Q8_0 cabe en 32 GB con contexto de 25k–45k tokens.
- GPU recomendadas: 1× RTX 5090 (32 GB) para ejecución completa en VRAM; 2× RTX 3090 o 2× RTX 4090 (48 GB) para contexto de 64k–128k.
- No cabe en GPU de consumo de 24 GB o menos sin offload parcial a CPU.
- Opciones de despliegue: LM Studio, KoboldCpp, Ollama (`ollama run hf.co/...:Q6_K`) y llama.cpp (`llama-server`).
- Latencia y throughput estimados: ~55–65 tok/s en 1× RTX 5090 con `-ngl 99`, flash attention y caché KV Q8_0.
- Configuración recomendada en llama.cpp: `--flash-attn on`, `--cache-type-k q8_0 --cache-type-v q8_0`, `--jinja`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-Heretic-RP-Vore-v1 (BF16) | 30,7B | 32k+ | safetensors BF16 (~61,4 GB) | apache-2.0 | Hugging Face |
| Gemma-4-31B-Heretic-RP-Vore-v1 (FP8) | 30,7B | 32k+ | FP8 blockwise (~32,1 GB) | apache-2.0 | Hugging Face |
| Gemma-4-31B-Heretic-RP-Vore-v1 (GGUF Q6_K) | 30,7B | 32k+ | GGUF (~25,2 GB) | apache-2.0 | Hugging Face |
| Ilya626/gemma-4-31B-it-SDFT-Heretic-RP (base) | 30,7B | no disponible | safetensors | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo frente a otros fine-tunes de rol de tamaño similar.

## Limitaciones y advertencias

- Contenido exclusivamente para adultos: el modelo está entrenado sobre ficción explícita y no debe usarse con menores ni en entornos no consentidos.
- Idiomas: solo inglés; el rendimiento en castellano no está validado y probablemente sea deficiente.
- Riesgo de alucinación y de deriva narrativa en sesiones muy largas, especialmente cerca del límite de contexto.
- Sesgos: al derivar de Gemma 4, hereda los sesgos del modelo base; el fine-tune puede amplificar sesgos temáticos del corpus.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado puede infringir políticas de plataformas y normativas locales sobre material para adultos.
- No se documentan capacidades de tool calling, agentes ni visión; no es adecuado para pipelines de producción que requieran esas funciones.
- El modelo no incluye salvaguardas de seguridad efectivas (etiqueta "uncensored"); requiere moderación externa si se expone a usuarios.
- La model card no reporta evaluaciones formales de calidad ni de seguridad más allá de la pérdida de validación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1-GGUF
- Modelo base BF16: https://huggingface.co/applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1
- Variante FP8: https://huggingface.co/applesauce33/Gemma-4-31B-Heretic-RP-Vore-v1-FP8
- Modelo de partida: https://huggingface.co/Ilya626/gemma-4-31B-it-SDFT-Heretic-RP
