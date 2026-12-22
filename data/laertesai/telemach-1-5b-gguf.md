# LaertesAI/Telemach-1.5B-GGUF

## Resumen

Telemach-1.5B-GGUF es la distribucion en formato GGUF del modelo Telemach-1.5B, desarrollado por LaertesAI. Se trata de un modelo de lenguaje de 1.543.714.304 parametros orientado a generacion de codigo y ejecucion local, afinado mediante tecnicas de aprendizaje por refuerzo con recompensas verificables (RLVR) y GRPO sobre una base Qwen2.5-Coder-1.5B. La model card lo describe como un "worker de codigo local" con un ahorro declarado del 91,4 % de tokens en la nube.

El modelo esta pensado para integrarse en flujos de trabajo de agentes locales mediante el harness Penelope (escrito en Rust), y se distribuye con cuantizaciones listas para Ollama, LM Studio y llama.cpp. Su relevancia radica en que ofrece un modelo pequeno (1,5B) con licencia Apache 2.0, ejecutable en hardware de consumo, y especializado en generacion de codigo y uso de herramientas.

La ficha se centra en la version GGUF; los detalles completos de entrenamiento y benchmarks se remiten a la model card del modelo base en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-Coder-1.5B; detalles arquitectonicos completos no disponibles) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (2,88 GB), Q8_0 (1,53 GB), Q6_K (1,19 GB), Q4_K_M (940 MB) |
| Idiomas soportados | ingles (en), aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en BF16 |

## Arquitectura y entrenamiento

La model card indica que Telemach-1.5B parte de Qwen2.5-Coder-1.5B y ha sido afinado mediante RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO (Group Relative Policy Optimization), tecnicas de aprendizaje por refuerzo orientadas a mejorar la generacion de codigo con recompensas verificables. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO.

El repositorio GGUF no aporta innovaciones tecnicas propias mas alla de la cuantizacion: los ficheros F16, Q8_0, Q6_K y Q4_K_M son conversiones del modelo base BF16 para su ejecucion con llama.cpp, Ollama y LM Studio. La model card menciona el harness Penelope (Rust) como parte del ecosistema de agentes que acompana al modelo.

## Capacidades

- Generacion de texto y codigo en ingles y aleman.
- Generacion de codigo especializada (etiquetas del repositorio: code-generation, coding).
- Capacidades de agente y uso de herramientas, segun la model card ("agent-harness", "agent trio").
- Ejecucion local en Ollama, LM Studio y llama.cpp.
- Afinado con RLVR/GRPO para tareas de codigo con recompensas verificables.
- Soporte conversacional (tag "conversational").
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Autocompletado y generacion de codigo en IDE local: el modelo puede ejecutarse con llama.cpp u Ollama en una maquina de desarrollo y ofrecer sugerencias de codigo sin enviar datos a la nube, gracias a su tamano de 1,5B y a las cuantizaciones de 940 MB a 1,53 GB.
- Agente de codigo local con Penelope: la model card vincula el modelo al harness Rust Penelope para tareas de agente; se usaria como motor de generacion dentro de un bucle de herramientas ejecutado en local.
- Pipelines de CI/CD con generacion de parches: al ser un modelo pequeno y con licencia Apache 2.0, puede desplegarse en runners para proponer cambios o tests sobre repositorios en ingles o aleman.
- Asistente de programacion en entornos con restricciones de privacidad: la ejecucion 100 % local con llama.cpp evita el envio de codigo propietario a servicios externos.
- Prototipado rapido en LM Studio: la model card indica que el modelo se puede buscar directamente en LM Studio y seleccionar la cuantizacion Q8_0 para pruebas interactivas.
- Evaluacion de tecnicas RLVR/GRPO en modelos pequenos: investigadores pueden reproducir la inferencia del modelo afinado con recompensas verificables en hardware de consumo.
- Despliegue en dispositivos con poca VRAM: la cuantizacion Q4_K_M (940 MB) permite ejecutar el modelo en GPUs de gama de entrada o incluso en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio GGUF remite a la model card del modelo base (LaertesAI/Telemach-1.5B) para los benchmarks completos, pero no incluye cifras en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB con Q4_K_M (940 MB de pesos), 1,2 GB con Q6_K, 1,5-1,7 GB con Q8_0 y 2,9-3,2 GB con F16, mas el overhead de la ventana de contexto.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) es suficiente para las cuantizaciones Q4_K_M y Q8_0; GPUs de datacenter como A100 o H100 no son necesarias para un modelo de 1,5B.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU mediante llama.cpp.
- Opciones de despliegue: Ollama (`ollama run hf.co/LaertesAI/Telemach-1.5B-GGUF:Q8_0`), llama.cpp (`llama-cli -hf LaertesAI/Telemach-1.5B-GGUF:Q8_0`), LM Studio (buscar `LaertesAI/Telemach-1.5B-GGUF` y seleccionar Q8_0).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Telemach-1.5B-GGUF | 1,5B | no disponible | Apache 2.0 | GGUF | Afinado con RLVR/GRPO sobre Qwen2.5-Coder-1.5B |
| Qwen2.5-Coder-1.5B | 1,5B | no disponible en la informacion proporcionada | Apache 2.0 | safetensors, GGUF | Modelo base del que deriva Telemach |
| Nostos-0.6B (LaertesAI) | 0,6B | no disponible | no disponible | BF16, GGUF | Modelo hermano del mismo autor, orientado a tool calling |
| Telemach-7B (LaertesAI) | 7B | no disponible | no disponible | BF16, GGUF | Version mayor del mismo autor |

La comparativa se limita a los datos disponibles en la informacion proporcionada; no se dispone de cifras de rendimiento para contrastar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; al ser un modelo de 1,5B, la generacion de codigo y texto puede contener errores factuales o sintacticos.
- Limitaciones de idioma: solo se declaran ingles y aleman; no hay soporte declarado para castellano.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las obligaciones de la licencia en produccion.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion; los benchmarks no estan publicados en este repositorio y se remiten al modelo base.
- El modelo esta etiquetado como derivado de Qwen2.5-Coder-1.5B; las limitaciones del modelo base pueden heredarse.

## Enlaces

- Repositorio GGUF: https://huggingface.co/LaertesAI/Telemach-1.5B-GGUF
- Modelo base BF16: https://huggingface.co/LaertesAI/Telemach-1.5B
- Harness Penelope (Rust): https://github.com/LaertesAI/Penelope
- Demo de tool calling (Nostos 0.6B): https://huggingface.co/spaces/LaertesAI/Nostos-0.6B-Tool-Calling-Demo
- Nostos 0.6B BF16: https://huggingface.co/LaertesAI/Nostos-0.6B
- Nostos 0.6B GGUF: https://huggingface.co/LaertesAI/Nostos-0.6B-GGUF
- Telemach 7B BF16: https://huggingface.co/LaertesAI/Telemach-7B
- Telemach 7B GGUF: https://huggingface.co/LaertesAI/Telemach-7B-GGUF
