# IteraCompute/IteraCoder-0.8B-v2-GGUF

## Resumen

IteraCoder-0.8B-v2-GGUF es la distribucion en formato GGUF del modelo IteraCoder-0.8B-v2 de IteraCompute, un modelo de generacion de texto orientado a programacion y uso de herramientas (tool calling) con solo 772.845.888 parametros. Esta pensado para ejecutarse en hardware muy limitado (portatiles, GPUs de gama de entrada y sistemas embebidos) y se ofrece en tres cuantizaciones: Q4_K_M (522 MiB), Q6_K (616,6 MiB) y Q8_0 (795 MiB).

El modelo deriva de Qwen/Qwen3.5-0.8B y ha sido entrenado mediante destilacion de un modelo profesor y RLVR (reinforcement learning con recompensas verificables) sobre 96 tareas. La model card declara un 44,44 % de Pass@1 y un 91,67 % en tareas de tool-use, junto con una mejora de velocidad de 1,28x respecto a su version anterior. Su relevancia actual radica en que demuestra que un modelo por debajo de 1.000 millones de parametros puede cubrir tareas basicas de generacion de codigo y llamadas a herramientas en local, sin GPU dedicada y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-0.8B; detalles internos no disponibles) |
| Parametros totales | 772.845.888 (~0,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base IteraCompute/IteraCoder-0.8B-v2) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer derivado de Qwen3.5-0.8B, segun los metadatos del Hub. La model card indica que el entrenamiento combina destilacion de un modelo profesor con RLVR sobre 96 tareas, lo que sugiere un pipeline de ajuste supervisado seguido de refuerzo con recompensas verificables orientadas a codigo y uso de herramientas. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en fases intermedias.

La model card menciona un proceso de entrenamiento en tres etapas (rsLoRA+ SFT, ORPO y Online GRPO-RLVR) para la familia IteraCoder, aunque no especifica si ese pipeline exacto se aplico tambien a la variante de 0,8B. Se menciona igualmente una reduccion del uso de etiquetas think en otras variantes de la familia, pero no se aportan cifras concretas para este modelo.

## Capacidades

- Generacion de texto en ingles y chino.
- Generacion de codigo y asistencia a la programacion (el tag principal es "coding").
- Tool calling / function calling, con un 91,67 % declarado en tareas de tool-use.
- Razonamiento multi-paso para tareas de codigo y uso de herramientas.
- Conversacion multi-turno (pipeline "conversational" en los tags del Hub).
- Compatible con endpoints OpenAI (tag "endpoints_compatible").
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think para esta variante.

## Casos de uso

- Autocompletado de codigo en el editor: con 522 MiB en Q4_K_M, el modelo puede cargarse en memoria de una GPU integrada o incluso en CPU y ofrecer sugerencias de linea o funcion con baja latencia, adecuado para entornos de desarrollo sin GPU dedicada.
- Asistente de terminal con tool calling: su 91,67 % en tool-use permite integrarlo en un agente CLI que ejecute comandos, lea archivos o consulte APIs mediante function calling en pasos encadenados.
- Prototipado rapido de agentes: sirve como modelo de pruebas para validar pipelines de agentes (ReAct, function calling, multi-step) antes de migrar a variantes mayores de la misma familia (2B, 4B, 9B, 27B).
- Clasificacion y transformacion de codigo en pipelines de CI: el modelo puede etiquetar fragmentos, generar mensajes de commit o resumir diffs en un runner sin GPU, gracias a su tamano reducido y licencia Apache 2.0.
- Educacion y tutoria de programacion: al ejecutarse en local con Ollama o llama.cpp, permite explicar fragmentos de codigo y resolver ejercicios sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Generacion de scripts auxiliares en herramientas de escritorio: integrable en asistentes locales tipo IteraBot o LM Studio para generar scripts de shell, expresiones regulares o consultas SQL en ingles o chino.
- Soporte multilingue en aplicaciones con usuarios en ingles y chino: puede gestionar respuestas tecnicas y comentarios de codigo en ambos idiomas dentro de la misma sesion.

## Benchmarks y rendimiento

La model card declara los siguientes resultados agregados para IteraCoder-0.8B-v2 (no se detallan por tarea individual):

| Metrica | Resultado declarado |
|---|---|
| Pass@1 | 44,44 % |
| Tool-Use | 91,67 % |
| Mejora de velocidad | 1,28x |

No se han publicado en la informacion disponible resultados desglosados de benchmarks estandar como MMLU, HumanEval o GSM8K, ni comparaciones numericas con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-0,9 GB segun cuantizacion (Q4_K_M 522 MiB, Q6_K 616,6 MiB, Q8_0 795 MiB), mas overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU consumer con 1-2 GB de VRAM libre es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 3050, RTX 4090, etc.) e incluso en GPUs integradas.
- Opciones de despliegue: Ollama (`ollama run hf.co/IteraCompute/IteraCoder-0.8B-v2-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf ...`), LM Studio y cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints OpenAI.
- Latencia y throughput estimados: no disponibles de forma numerica; la model card solo declara una mejora de velocidad de 1,28x respecto a la version anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Formato |
|---|---|---|---|---|---|
| IteraCoder-0.8B-v2-GGUF | ~0,8B | No disponible | 44,44 % Pass@1, 91,67 % Tool-Use | Apache 2.0 | GGUF |
| IteraCoder-2B-v2 | ~2B | No disponible | 47,2 % Pass@1, +8,3 pp sobre base | Apache 2.0 (familia) | GGUF (1,23 GiB) |
| IteraCoder-4B-v2 | ~4B | No disponible | 69,4 % Pass@1 | Apache 2.0 (familia) | GGUF (2,62 GiB) |
| Qwen3.5-0.8B | ~0,8B | No disponible | No disponible | No disponible en la informacion | No disponible |

La comparativa con modelos externos de otros fabricantes no esta disponible en la informacion proporcionada. Dentro de la propia familia IteraCoder, la variante 0,8B es la mas ligera y la de menor Pass@1 declarado, mientras que la 2B y la 4B ofrecen mejoras progresivas a cambio de mayor huella de memoria.

## Limitaciones y advertencias

- Tamano muy reducido (0,8B): el rendimiento en tareas complejas de razonamiento o codigo de varios archivos sera limitado; el 44,44 % de Pass@1 indica que falla en mas de la mitad de las tareas evaluadas.
- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni evaluado.
- Longitud de contexto no disponible: no se puede asumir una ventana amplia para conversaciones o repositorios largos.
- Riesgo de alucinacion: como todo modelo pequeno, puede inventar APIs, funciones o sintaxis, especialmente en lenguajes poco representados en el entrenamiento.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible, pero el modelo hereda los del modelo base Qwen3.5-0.8B y del dataset de destilacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-0.8B por si imponen requisitos adicionales.
- Los datos de rendimiento proceden de la propia model card del autor y no se han verificado de forma independiente.
- No se especifica si el modelo usa etiquetas think ni como gestionarlas; en produccion conviene probar el comportamiento de razonamiento antes de desplegar.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/IteraCompute/IteraCoder-0.8B-v2-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-0.8B-v2
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Coleccion de la familia IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Organizacion IteraCompute: https://huggingface.co/IteraCompute
- Plataforma API: https://iteracompute.com/
- Documentacion de la API: https://iteracompute.com/docs.html
- IteraBot (asistente de escritorio): https://iteracompute.com/harness/
- Repositorio IteraBot Releases: https://github.com/IteraCompute/IteraBot-Releases
- Toolkit de cuantizacion qwen4-35b-a3b-quant: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Pipeline iteracoder-4b-adaptive: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Agent Skills MCP: https://github.com/IteraCompute/agent-skills-mcp
