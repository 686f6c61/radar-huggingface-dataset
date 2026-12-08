# Cyrax321/MIEU-M1-Mini

## Resumen

MIEU-M1-Mini es un modelo de lenguaje causal de 600 millones de parámetros (596.049.920 según los pesos en safetensors) desarrollado por Cyrax321 como pieza central de la arquitectura de memoria bi-temporal para agentes MIEU. No es un modelo conversacional de propósito general: es un consolidador estructurado que, dado un turno de conversación, una marca temporal y un conjunto de memorias candidatas recuperadas por su modelo hermano MIEU-M1-Nano, emite transiciones de estado JSON deterministas bajo el esquema E-R-V-T-v1 con las operaciones ADD, UPDATE, DELETE y NOOP. Su función es mantener un almacén de conocimiento bi-temporal coherente y auditable en SQLite, invalidando hechos de forma suave en lugar de sobrescribirlos.

El modelo parte del base Qwen/Qwen3-0.6B y se ha afinado mediante LoRA SFT seguido de una alineación con DPO contrastivo regularizado con pérdida SFT (beta=0.1, lambda_SFT=0.05), combinando pares offline con rollouts on-policy guiados por verificador (VO-DPO). Está pensado para ejecutarse en modo determinista sin razonamiento (temperature=0.0) con una ventana de contexto de 2048 tokens, lo que lo sitúa en el segmento edge: se distribuye en FP32, FP16 y GGUF (f16, Q4_K_M, Q8_0), y la variante Q4_K_M ocupa unos 373 MiB.

Su relevancia actual reside en que aborda un problema específico y poco cubierto por los LLM generalistas: la consolidación fiable de memoria de largo plazo en agentes. En lugar de pedir a un modelo grande que decida qué recordar y cómo actualizarlo, MIEU-M1-Mini produce salidas JSON verificables por esquema y por consistencia temporal, lo que permite integrarlo en pipelines de producción con validación determinista y trazabilidad punto-en-el-tiempo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivado de Qwen3-0.6B) |
| Parametros totales | 596.049.920 (600M; 749M contando el pipeline con Nano de 149M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens (modo determinista sin razonamiento) |
| Tipos de cuantizacion | FP32, FP16, GGUF f16, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | Inglés (en); no se declaran otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch HF fp32/fp16), GGUF (llama.cpp/Ollama) |

## Arquitectura y entrenamiento

MIEU-M1-Mini es un transformer causal denso construido sobre Qwen3-0.6B. Opera como etapa 2 del sistema MIEU: recibe la compuerta de MIEU-M1-Nano (gatekeeper y reranker bi-encoder de 149M) junto con el top-5 de átomos reranqueados y las probabilidades de conflicto, y genera un lote JSON E-R-V-T-v1 con operaciones ADD, UPDATE, DELETE o NOOP. Cada átomo almacenado lleva intervalos de validez bi-temporal (t_valid, t_invalid, t_ingested), de modo que un UPDATE o DELETE no destruye el dato sino que fija t_invalid al timestamp del turno, preservando el histórico para consultas punto-en-el-tiempo.

El entrenamiento parte de LoRA SFT y continúa con una alineación DPO contrastiva con regularización SFT (dpo_with_sft_loss, beta=0.1, lambda_SFT=0.05) sobre pares offline combinados con rollouts on-policy guiados por verificador (VO-DPO). El verificador determinista etiqueta automáticamente los rechazos por json_invalid, duplicate_add, wrong_target_id, hallucinated_delete o missing_update, lo que convierte la corrección de esquema y la consistencia temporal en señal de entrenamiento. Los datasets declarados son nayohan/multi_session_chat, AlekseyKorshuk/persona-chat y YuWangX/Memalpha-full. El número total de tokens de entrenamiento no está disponible en la información proporcionada.

## Capacidades

- Generación de JSON estructurado determinista bajo el esquema E-R-V-T-v1 con operaciones ADD, UPDATE, DELETE y NOOP.
- Consolidación de memoria de agente con razonamiento bi-temporal: invalidación suave de hechos y preservación de histórico para consultas punto-en-el-tiempo.
- Procesamiento de turnos de conversación con marca temporal, átomos candidatos y probabilidades de conflicto como entrada.
- Modo determinista sin razonamiento (enable_thinking=False, temperature=0.0) orientado a reproducibilidad.
- Salida verificable por esquema y por consistencia temporal, apta para validadores deterministas aguas abajo.
- Ejecución en edge: variantes GGUF para llama.cpp y Ollama, además de PyTorch.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: indirecto, como componente de memoria dentro de un pipeline de agente; no se documenta razonamiento multi-paso propio.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: etiquetas think desactivables (enable_thinking=False) y formato de chat con plantilla de Qwen3.

## Casos de uso

- Memoria de largo plazo en asistentes conversacionales: el modelo recibe cada turno con su timestamp y los átomos candidatos recuperados, y emite las transiciones ADD, UPDATE o DELETE necesarias para mantener el perfil del usuario actualizado sin perder hechos históricos. Es adecuado porque su salida es JSON verificable y su ventana de 2048 tokens basta para el turno más los candidatos.
- Auditoría punto-en-el-tiempo: al conservar t_valid y t_invalid, permite responder qué creía el sistema sobre un usuario en una fecha concreta, útil en sistemas de cumplimiento, soporte o CRM donde hay que reconstruir el estado histórico.
- Agentes autónomos con estado persistente: integrado como etapa de consolidación en un bucle de agente, evita que el contexto crezca sin control y mantiene un almacén SQLite bi-temporal consultable entre sesiones.
- Despliegue en dispositivos edge: con la variante Q4_K_M (~373 MiB) puede ejecutarse en portátiles, mini-PC o contenedores ligeros vía llama.cpp u Ollama, lo que permite memoria persistente en asistentes locales sin GPU dedicada.
- Personalización de chatbots con memoria de usuario: combinado con persona-chat y multi_session_chat en el entrenamiento, gestiona preferencias y hechos del usuario a lo largo de múltiples sesiones, actualizando o invalidando entradas cuando el usuario cambia de opinión o de circunstancias.
- Deduplicación y resolución de conflictos en bases de conocimiento: las operaciones ADD y NOOP con la restricción de no duplicar átomos activos permiten limpiar y consolidar hechos extraídos de fuentes conversacionales antes de persistirlos.
- Investigación en memoria de agentes: al ser un modelo pequeño con pipeline y código de evaluación publicados (Apache-2.0), sirve como banco de pruebas reproducible para experimentos de consolidación bi-temporal y DPO guiado por verificador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las métricas de evaluación aún no se han adjuntado al bundle y que deben generarse ejecutando `python3 evaluation/evaluate.py` y republicarse para poblar esa sección.

## Requisitos de hardware

- VRAM estimada para inferencia: FP16 en torno a 1,2 GB de pesos; FP32 en torno a 2,4 GB; GGUF Q8_0 aproximadamente 0,6 GB; GGUF Q4_K_M aproximadamente 373 MiB.
- GPU recomendadas: cualquier GPU consumer con al menos 2-3 GB de VRAM libre para FP16 (por ejemplo, RTX 3060, RTX 4060, RTX 4090); para FP32 se recomienda 4 GB o más. En A100/H100 cabe holgadamente, aunque está sobredimensionado para este modelo.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas e incluso en CPU vía llama.cpp con la variante Q4_K_M.
- Opciones de despliegue: transformers (PyTorch), llama.cpp, Ollama, text-generation-inference (tag declarado) y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la generación está limitada a max_new_tokens=160 en el ejemplo de la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Formatos |
|---|---|---|---|---|---|
| MIEU-M1-Mini | 600M (749M con Nano) | 2048 | Consolidador JSON bi-temporal | Apache-2.0 | safetensors, GGUF |
| Qwen3-0.6B (base) | 600M | mayor, no especificado aquí | LLM conversacional general | Apache-2.0 | safetensors, GGUF |
| MIEU-M1-Nano | 149M | no disponible | Gatekeeper, reranker y bi-encoder | Apache-2.0 | FP32, FP16, ONNX |

La comparación con modelos de memoria de agente de propósito general no está disponible en la información proporcionada. Frente a su base Qwen3-0.6B, MIEU-M1-Mini sacrifica generalidad conversacional a cambio de salida JSON determinista y consistencia bi-temporal verificable; frente a MIEU-M1-Nano, cubre la etapa de consolidación que el Nano no realiza.

## Limitaciones y advertencias

- Modelo especializado: no está diseñado como LLM conversacional general; su uso previsto es la consolidación de memoria dentro del pipeline MIEU.
- Ventana de contexto corta (2048 tokens) en modo determinista, suficiente para el turno más candidatos pero no para contextos largos.
- Idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación en la generación de operaciones: la model card menciona rechazos por hallucinated_delete y missing_update, lo que indica que el modelo puede producir transiciones incorrectas; se recomienda validar con el verificador determinista de esquema y consistencia temporal antes de persistir.
- Ausencia de métricas publicadas: no hay benchmarks adjuntos, por lo que el rendimiento real en consolidación no puede evaluarse a partir de la información disponible.
- Dependencia del pipeline: su calidad depende de la compuerta y el reranking de MIEU-M1-Nano y de la recuperación híbrida SQLite; usarlo aislado puede degradar los resultados.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia del modelo base Qwen3-0.6B, también Apache-2.0.
- Para producción: fijar temperature=0.0 y desactivar el modo de razonamiento para reproducibilidad, y aplicar validación de esquema E-R-V-T-v1 en cada lote generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cyrax321/MIEU-M1-Mini
- Modelo hermano MIEU-M1-Nano: https://huggingface.co/Cyrax321/MIEU-M1-Nano
- Código fuente y pipeline: https://github.com/Cyrax321/mieu
- Dataset nayohan/multi_session_chat: https://huggingface.co/datasets/nayohan/multi_session_chat
- Dataset AlekseyKorshuk/persona-chat: https://huggingface.co/datasets/AlekseyKorshuk/persona-chat
- Dataset YuWangX/Memalpha-full: https://huggingface.co/datasets/YuWangX/Memalpha-full
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
