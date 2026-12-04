# mradermacher/aletheia-prover-0.5b-GGUF

## Resumen

Aletheia-prover-0.5b es un modelo especializado en demostración formal de teoremas y verificación formal en Lean 4, desarrollado por el usuario ahrazzle y cuantizado a GGUF por mradermacher. Se trata de un ajuste fino mediante LoRA (posteriormente fusionado) sobre Qwen2.5-0.5B, lo que le confiere una arquitectura transformer decoder-only de aproximadamente 494 millones de parámetros. Su propósito es asistir en tareas de demostración automática de teoremas, verificación formal de código y auditoría de seguridad, nichos donde los modelos generalistas rinden de forma limitada.

El modelo destaca por su especialización vertical: en lugar de competir en capacidades generales, se entrena sobre un dataset específico de especialistas (aletheia-specialists-s95-datasets) orientado a Lean 4 y verificación formal. Con solo 0,5 mil millones de parámetros, está diseñado para ejecutarse en hardware muy modesto, incluyendo CPU, lo que lo hace atractivo para integrarse en pipelines de CI/CD o entornos de desarrollo con recursos limitados.

La relevancia actual reside en la creciente demanda de herramientas de verificación formal asistidas por IA, especialmente en contextos de auditoría de smart contracts y demostración matemática. Al ser un modelo Apache 2.0 y con cuantizaciones GGUF de tan solo 0,4 GB, ofrece un punto de entrada de bajo coste para experimentar con generación de tácticas Lean 4 y comprobación formal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste LoRA fusionado |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, IQ4_XS, Q2_K |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-0.5B, un transformer decoder-only con atención causal estándar. Sobre esta base se aplicó un ajuste fino mediante LoRA, que posteriormente fue fusionado en los pesos del modelo base (tag "merged"). El entrenamiento se realizó sobre el dataset aletheia-specialists-s95-datasets, orientado específicamente a tareas de demostración formal en Lean 4, verificación formal y auditoría de seguridad. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal no es arquitectónica sino de especialización: el modelo está afinado para producir tácticas y demostraciones en Lean 4, un lenguaje de demostración interactivo. El proceso de cuantización estática realizado por mradermacher genera múltiples variantes GGUF sin quants ponderados por imatrix, lo que sugiere que no se aplicó calibración avanzada durante la cuantización.

## Capacidades

- Generación de demostraciones y tácticas en Lean 4 para demostración formal de teoremas.
- Verificación formal de código y asistentes de prueba.
- Auditoría de seguridad orientada a razonamiento formal.
- Generación de texto conversacional (tag "conversational").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés (language: en).
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Asistencia en demostración formal de teoremas: el modelo puede generar tácticas Lean 4 sugeridas a partir de un objetivo de prueba, actuando como copiloto en entornos como Lean 4 o VSCode con extensiones de demostración interactiva. Su tamaño reducido permite invocaciones frecuentes sin coste elevado.
- Verificación formal en CI/CD: al ser un GGUF de 0,4-0,6 GB, puede desplegarse en runners de integración continua para comprobar automáticamente que las demostraciones generadas compilan en Lean 4 antes de fusionar cambios.
- Auditoría de smart contracts: el modelo puede asistir en la generación de especificaciones formales y comprobaciones de invariantes en contratos, apoyando revisiones de seguridad con razonamiento formal verificable.
- Entornos educativos de lógica y matemáticas: sirve como herramienta de bajo coste para que estudiantes practiquen demostraciones Lean 4, generando pasos intermedios y explicaciones en inglés.
- Prototipado en hardware modesto: al caber en CPU y en GPUs de gama baja, permite experimentar con demostración automática sin infraestructura dedicada, por ejemplo en portátiles o Raspberry Pi.
- Investigación en especialización de modelos pequeños: sirve como caso de estudio de cómo un ajuste LoRA sobre una base de 0,5B puede especializarse en un dominio formal concreto, útil para comparar estrategias de fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,6 GB en cuantizaciones Q2_K a Q8_0; 1,1 GB en f16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GTX 1050, RTX 3050, RTX 4090, A100 o H100 sin problema, aunque el modelo no aprovecha el potencial de GPUs de gama alta.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y endpoints_compatible.
- Latencia y throughput estimados: no disponible en la información proporcionada; por el tamaño (0,5B), se espera baja latencia en CPU y muy alta en GPU, pero no hay cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aletheia-prover-0.5b | 494 M | no disponible | Lean 4 / verificación formal | Apache 2.0 | GGUF y safetensors |
| Qwen2.5-0.5B (base) | 494 M | 32 768 (según Qwen2.5) | Generalista | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-Coder-0.5B | 494 M | 32 768 | Código | Apache 2.0 | safetensors, GGUF |

La comparativa se limita a la familia Qwen2.5 por ser la base del modelo; no se dispone de información sobre otros modelos especializados en Lean 4 de tamaño comparable en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés (language: en), lo que limita su uso en castellano u otros idiomas.
- Riesgo de alucinación elevado en demostraciones formales: un modelo de 0,5B puede generar tácticas Lean 4 sintácticamente plausibles pero incorrectas; toda salida debe validarse compilando en Lean 4.
- La longitud de contexto no está documentada; se desconoce si conserva la ventana de 32 768 tokens de Qwen2.5 o si el ajuste LoRA la modificó.
- No hay datos de benchmarks publicados, por lo que no se puede evaluar su rendimiento real frente a alternativas.
- El modelo es un ajuste LoRA fusionado sobre una base muy pequeña; su capacidad de razonamiento formal está acotada por los 494 M de parámetros.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base Qwen2.5-0.5B (enlazada en la model card) para confirmar compatibilidad.
- Las cuantizaciones estáticas no incluyen quants ponderados por imatrix, lo que puede reducir la calidad en cuantizaciones bajas (Q2_K, Q3_K_S) frente a alternativas calibradas.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/aletheia-prover-0.5b-GGUF
- Modelo base: https://huggingface.co/ahrazzle/aletheia-prover-0.5b
- Dataset: https://huggingface.co/datasets/ahrazzle/aletheia-specialists-s95-datasets
- Licencia Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B/blob/main/LICENSE
- Página de descargas del cuantizador: https://hf.tst.eu/model#aletheia-prover-0.5b-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
