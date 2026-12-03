# auditdpo/qwen3-0.6b-sft

## Resumen

auditdpo/qwen3-0.6b-sft es un checkpoint de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3-0.6B-Base, publicado por el usuario auditdpo como parte del proyecto de investigacion audit_dpo. No se trata de un modelo final orientado a produccion, sino de un punto de partida reproducible para entrenamientos DPO (Direct Preference Optimization): el autor lo publica para que cualquiera pueda iniciar su propio pipeline de DPO desde un estado SFT identico al utilizado en su trabajo.

El modelo parte de la arquitectura Qwen3 en su variante mas pequena, con 596.049.920 parametros totales (aproximadamente 0,6 mil millones), y se ha entrenado sobre el dataset HuggingFaceH4/ultrachat_200k con 207.865 ejemplos, una longitud maxima de 1024 tokens, learning rate de 2e-05 y un tamano de lote efectivo de 64. La perdida final de entrenamiento reportada es de 1,222604.

Su relevancia es fundamentalmente metodologica: sirve como referencia auditable para reproducir experimentos de alineacion (SFT seguido de DPO) sobre modelos pequenos, y como base para desarrolladores que quieran experimentar con tecnicas de preferencias sin partir de cero. No es un modelo pensado para uso directo en aplicaciones de usuario final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (longitud maxima de entrenamiento: 1024 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-0.6B-Base, un transformer decoder-only de la familia Qwen3. El checkpoint publicado es el resultado de un ajuste fino supervisado sobre el modelo base fijado en el commit da87bfb608c14b7cf20ba1ce41287e8de496c0cd. El entrenamiento se realizo sobre el dataset HuggingFaceH4/ultrachat_200k (commit 8049631c405ae6576f93f445c6b8166f76f5505a), con 207.865 ejemplos, longitud maxima de 1024 tokens, learning rate de 2e-05, tamano de lote efectivo de 64 y semilla 42. La perdida final de entrenamiento fue de 1,222604.

No se documentan en la model card innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, mezcla de expertos ni tecnicas de RLHF/DPO aplicadas en este checkpoint). El proposito declarado es servir como estado SFT inicial para el pipeline DPO del repositorio audit_dpo, configurando los campos `sft_model_repo` y `sft_model_revision` en `audit_dpo/train/gpu/config.py`.

## Capacidades

- Generacion de texto autoregresiva basica, heredada del modelo base Qwen3-0.6B-Base tras el ajuste SFT.
- Conversacion multi-turno en formato de chat, dado que el dataset de entrenamiento (ultrachat_200k) contiene dialogos.
- Razonamiento y respuesta a instrucciones a nivel de modelo pequeno (0,6B), sin garantias de calidad equivalentes a modelos mayores.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Punto de partida para entrenamiento DPO: el caso de uso principal declarado por el autor. Se carga el checkpoint como modelo SFT y se configura `sft_model_repo = "auditdpo/qwen3-0.6b-sft"` en el pipeline audit_dpo para iniciar el entrenamiento con preferencias.
- Reproduccion de experimentos de alineacion: investigadores que necesiten replicar el estado SFT exacto (misma semilla, mismo dataset, mismos hiperparametros) para comparar resultados de DPO de forma controlada.
- Baseline en estudios de auditoria de alineacion: al ser un checkpoint publico y con licencia Apache 2.0, sirve como referencia para medir como cambia el comportamiento de un modelo pequeno antes y despues de DPO.
- Prototipado rapido de chatbots de bajo coste: con 0,6B de parametros, el modelo puede ejecutarse en hardware modesto para pruebas de concepto de dialogos multi-turno, aceptando la menor calidad frente a modelos mayores.
- Experimentacion docente: util para cursos y talleres sobre ajuste fino y alineacion, donde el coste computacional de entrenar y evaluar un modelo de 0,6B es asumible en una sola GPU.
- Generacion de datos sinteticos para pipelines de preferencias: el modelo puede producir respuestas candidatas que luego se filtren o etiqueten para construir pares de preferencia en experimentos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 2,4 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 1,2 GB para pesos, mas overhead; cabe holgadamente en GPUs consumer.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,6 GB para pesos; en 4 bits, en torno a 0,3 GB (estimaciones teoricas, no verificadas en la model card).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en GPUs de portatil con 8 GB o menos.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: transformers (snippet oficial de la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados en la informacion disponible, aunque al ser un modelo Qwen3 estandar son compatibles en principio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| auditdpo/qwen3-0.6b-sft | 596 M | no disponible (entrenado a 1024) | apache-2.0 | Hugging Face, 67 descargas | Checkpoint SFT para pipeline DPO |
| Qwen/Qwen3-0.6B-Base | 0,6 B | no disponible en esta ficha | apache-2.0 | Hugging Face | Modelo base sin ajuste SFT |
| Qwen/Qwen3-0.6B | 0,6 B | no disponible en esta ficha | apache-2.0 | Hugging Face | Version instruct/chat oficial de Qwen3-0.6B |

La comparativa se limita a la familia Qwen3-0.6B porque no se dispone de datos de rendimiento del checkpoint publicado que permitan contrastarlo con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Modelo de 0,6B de parametros: capacidad de razonamiento, conocimiento factual y calidad de codigo limitadas en comparacion con modelos de mayor tamano.
- No es un modelo final: el autor lo describe como el punto de partida de los modelos DPO, no como un asistente listo para produccion.
- Riesgo de alucinacion elevado: al ser un modelo pequeno entrenado con SFT sobre ultrachat_200k, puede generar afirmaciones incorrectas con fluidez.
- Sesgos: no se documenta ninguna evaluacion de sesgos en la model card; el dataset ultrachat_200k puede introducir sesgos propios de datos conversacionales.
- Limitacion de contexto: la longitud maxima de entrenamiento es de 1024 tokens, lo que restringe el rendimiento en conversaciones o documentos largos.
- Idiomas: no se especifican los idiomas soportados; el comportamiento multilingue no esta garantizado.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad de evaluar el modelo antes de desplegarlo.
- Fecha de creacion registrada en 2026-11-30: conviene verificar la vigencia y el estado del repositorio antes de depender de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/auditdpo/qwen3-0.6b-sft
- Repositorio del proyecto audit_dpo: https://github.com/IvanDobrovolsky/audit_dpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
