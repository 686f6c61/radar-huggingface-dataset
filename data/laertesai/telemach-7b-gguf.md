# LaertesAI/Telemach-7B-GGUF

## Resumen
Telemach-7B-GGUF es el repositorio oficial de cuantizaciones GGUF de LaertesAI/Telemach-7B, un modelo de generacion de codigo de 7.615.616.512 parametros derivado de Qwen2.5-Coder-7B-Instruct y entrenado mediante RLVR y GRPO por LaertesAI. Su proposito es ofrecer un asistente de programacion local, compatible con Ollama, LM Studio y llama.cpp, que puede integrarse en IDEs y agentes de codigo como Continue.dev, Cline, Roo Code u OpenCode mediante una API compatible con OpenAI.

El repositorio incluye tres cuantizaciones (Q4_K_M de 4,36 GB, Q6_K de 5,82 GB y Q8_0 de 7,54 GB) pensadas para GPUs de consumo de 6 a 16 GB de VRAM, lo que reduce la barrera de hardware frente al modelo original en BF16. Segun la model card, el modelo alcanza 87,8 % en HumanEval, 83,5 % en HumanEval+, 81,0 % en MBPP y 70,4 % en MBPP+ en cuantizacion 4-bit NF4.

Su relevancia actual reside en la combinacion de licencia Apache 2.0, pesos GGUF listos para uso local, soporte de agentes de codigo y un harness abierto en Rust (Penelope) que permite desplegar flujos de programacion asistida sin depender de servicios en la nube.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen2.5-Coder-7B-Instruct (detalles de capas no disponibles) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de llama-server usa --ctx-size 16384 |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles y aleman |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base LaertesAI/Telemach-7B esta en BF16 |

## Arquitectura y entrenamiento
Telemach-7B parte de Qwen2.5-Coder-7B-Instruct, un transformer denso de 7.615.616.512 parametros, y se afina mediante RLVR (reinforcement learning with verifiable rewards) y GRPO (group relative policy optimization), segun los tags y la model card del repositorio. El entrenamiento se orienta a generacion de codigo y a comportamiento de agente de programacion, con enfasis en herramientas como Cline, Roo Code, Continue.dev y OpenCode. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO.

El repositorio GGUF no modifica la arquitectura del modelo base: contiene cuantizaciones de los pesos originales en BF16 mediante llama.cpp, con tres niveles de precision (Q4_K_M, Q6_K y Q8_0). La model card menciona un harness propio en Rust, Penelope, para ejecutar agentes de codigo, y una configuracion recomendada de temperatura 0.0 en el Modelfile incluido.

## Capacidades
- Generacion de codigo y finalizacion de codigo en contextos de programacion.
- Comportamiento de agente de codigo con soporte para herramientas de desarrollo (Cline, Roo Code, Continue.dev, OpenCode).
- Integracion mediante API compatible con OpenAI a traves de llama-server y Ollama.
- Conversacion multi-turno (tag conversational) en ingles y aleman.
- Razonamiento de varios pasos orientado a tareas de programacion, segun el entrenamiento con RLVR y GRPO.
- Ejecucion local en GPU de consumo gracias a las cuantizaciones GGUF.
- No se documentan capacidades de vision, audio, tool calling generico fuera del entorno de agentes de codigo ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso
- Asistente de programacion en IDE local: configurando Continue.dev contra Ollama con el modelo Q4_K_M, el desarrollador obtiene chat, edicion y aplicacion de cambios sin enviar codigo a servicios externos, lo que encaja con la licencia Apache 2.0 y el formato GGUF.
- Agentes de codigo autonomos en Cline, Roo Code u OpenCode: el modelo se conecta mediante un endpoint OpenAI-compatible de llama-server y ejecuta tareas de edicion multi-paso; su entrenamiento con RLVR y GRPO esta orientado precisamente a este tipo de flujos.
- Servidor de codigo en estacion de trabajo con GPU de 8 GB: con Q4_K_M (4,36 GB) cabe en GPUs de 6-8 GB de VRAM, permitiendo servir autocompletado y chat de codigo en una unica GPU de consumo.
- Revision y generacion de codigo en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp u Ollama, el codigo fuente no sale de la maquina, adecuado para equipos con politicas estrictas de confidencialidad.
- Prototipado de agentes con el harness Penelope: el proyecto Rust de LaertesAI permite orquestar el modelo en flujos de agente, util para equipos que quieran evaluar agentes de codigo antes de llevarlos a produccion.
- Despliegue en portatiles Apple Silicon: la model card indica que Q4_K_M cabe en Mac de 8 GB y Q6_K/Q8_0 en Mac de 16 GB o mas, lo que permite usar el modelo en desarrollo movil con Ollama o LM Studio.
- Generacion de codigo en aleman e ingles: el modelo declara soporte para ambos idiomas, util en equipos con documentacion o prompts en aleman.

## Benchmarks y rendimiento
La model card del repositorio GGUF cita los siguientes resultados para Telemach-7B en cuantizacion 4-bit NF4:

| Benchmark | Resultado |
|---|---|
| HumanEval | 87,8 % |
| HumanEval+ | 83,5 % |
| MBPP | 81,0 % |
| MBPP+ | 70,4 % |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, GSM8K u otros) ni comparativas con modelos similares en el mismo repositorio.

## Requisitos de hardware
- Q4_K_M (4,36 GB): cabe en GPUs de 6-8 GB de VRAM, segun la model card; tambien en Mac de 8 GB.
- Q6_K (5,82 GB): recomendado para GPUs de 8-12 GB de VRAM o Mac de 16 GB.
- Q8_0 (7,54 GB): recomendado para GPUs de 12-16 GB de VRAM o Mac de 16 GB o mas.
- No se especifican modelos concretos de GPU (A100, H100, RTX 4090) en la informacion proporcionada.
- Opciones de despliegue documentadas: Ollama, LM Studio, llama.cpp (llama-server con API compatible con OpenAI), y como cliente Continue.dev, Cline, Roo Code u OpenCode.
- Latencia y throughput estimados: no disponibles.
- El repositorio completo ocupa 19,0 GB, aunque cada cuantizacion individual pesa entre 4,36 GB y 7,54 GB.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Telemach-7B-GGUF | 7.615.616.512 | No disponible (ejemplo con 16384) | Apache 2.0 | GGUF (Q4_K_M, Q6_K, Q8_0) | Hugging Face, Ollama, LM Studio, llama.cpp |
| Qwen2.5-Coder-7B-Instruct (modelo base) | No disponible en la informacion | No disponible | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| Telemach-1.5B-GGUF (LaertesAI) | No disponible en la informacion | No disponible | No disponible en la informacion | GGUF | Hugging Face |
| Nostos-0.6B (LaertesAI) | No disponible en la informacion | No disponible | No disponible en la informacion | BF16, GGUF | Hugging Face, demo en navegador |

No se dispone de datos de benchmarks de los modelos comparados en la informacion proporcionada, por lo que no es posible una comparativa de rendimiento numerica.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de Qwen2.5-Coder-7B-Instruct, puede heredar los sesgos de su modelo base, pero no se detallan.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; en generacion de codigo puede producir APIs o funciones inexistentes, por lo que se recomienda validar el codigo generado.
- Limitaciones de idioma: solo se declaran ingles y aleman; el rendimiento en castellano no esta documentado.
- Contexto: la informacion no especifica la longitud de contexto nativa; el ejemplo de llama-server usa 16384 tokens, pero no se confirma como maximo oficial.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base Qwen2.5-Coder-7B-Instruct.
- Cuantizaciones: Q4_K_M introduce perdida de precision frente al BF16 original; los benchmarks publicados corresponden a 4-bit NF4 y no necesariamente a cada cuantizacion GGUF.
- El repositorio tiene 1200 descargas y 2 likes en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.
- Temperatura recomendada de 0.0 en el Modelfile incluido; valores superiores pueden degradar la calidad en tareas de codigo.

## Enlaces
- Repositorio GGUF: https://huggingface.co/LaertesAI/Telemach-7B-GGUF
- Modelo base BF16: https://huggingface.co/LaertesAI/Telemach-7B
- Harness Penelope (Rust): https://github.com/LaertesAI/Penelope
- Nostos-0.6B BF16: https://huggingface.co/LaertesAI/Nostos-0.6B
- Nostos-0.6B GGUF: https://huggingface.co/LaertesAI/Nostos-0.6B-GGUF
- Demo de tool calling en el navegador: https://huggingface.co/spaces/LaertesAI/Nostos-0.6B-Tool-Calling-Demo
- Telemach-1.5B BF16: https://huggingface.co/LaertesAI/Telemach-1.5B
- Telemach-1.5B GGUF: https://huggingface.co/LaertesAI/Telemach-1.5B-GGUF
- Imagen del modelo: https://huggingface.co/LaertesAI/Telemach-7B-GGUF/resolve/main/assets/telemach-7b-hero.png
