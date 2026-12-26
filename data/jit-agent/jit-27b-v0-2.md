# JIT-Agent/jit-27b-v0.2

## Resumen

JIT-Agent-27B (v0.2) es un modelo de "harness intelligence" desarrollado por JIT-Agent que sintetiza arneses de agente ejecutables y condicionados a una tarea concreta. En lugar de resolver directamente el problema que se le plantea, el modelo genera el andamiaje operativo a través del cual actúa otro modelo fundacional: cómo mantiene la memoria, cómo forma y actualiza planes, cómo ejecuta acciones y cómo orquesta herramientas y skills. Parte de Qwen/Qwen3.6-27B como modelo base y cuenta con 27,36 mil millones de parámetros en precisión BF16.

La entrada principal combina una descripción de la tarea, un registro de herramientas disponibles, un protocolo de runtime compartido y descripciones en lenguaje natural de arneses de referencia. La salida es un conjunto fijo de cinco artefactos: cuatro módulos Python (memory, planning, action y tool_policy) más un fichero prompt.yaml, emitidos mediante etiquetas de delimitación específicas (por ejemplo, etiquetas PYTHON_MEMORY o YAML). El modelo declara una longitud de contexto de arquitectura de 262.144 tokens, con 163.840 tokens recomendados para servicio.

Esta versión v0.2 es una release de investigación que mejora la calidad de síntesis de arneses, la fiabilidad del protocolo y la transferencia entre dominios y entre modelos backbone respecto a la versión inicial, y funciona como reemplazo directo en el runtime JIT-Agent. Es relevante ahora porque aborda un problema poco cubierto por los modelos conversacionales al uso: la generación programática del propio sistema agéntico, no solo la ejecución de tareas dentro de él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.6-27B (tipo declarado en Hub: qwen3_5) |
| Parametros totales | 27.356.728.560 (27,36B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (arquitectura); 163.840 tokens recomendados para servicio |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; no se listan cuantizaciones) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers); tamano del repo 54,7 GB |

## Arquitectura y entrenamiento

El modelo se deriva por fine-tuning de Qwen/Qwen3.6-27B, un transformer de 27,36B de parámetros con ventana de 262.144 tokens. El checkpoint se publica en BF16 y sigue la interfaz de transformers con pesos en safetensors. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o preferencias; tampoco se detallan innovaciones de atención como decodificación especulativa o attention linear.

La innovación funcional documentada es el protocolo de salida estructurada: el modelo emite cuatro módulos Python y un YAML de prompts delimitados por etiquetas propias, en un formato que el runtime JIT valida e instala antes de ejecutar un arnés contra un modelo agéntico estándar. El sistema de referencia recomienda inferencia best-of-N generando tres arneses candidatos a temperatura 1.0 y seleccionándolos por logprob. El modo por defecto del runtime utiliza descripciones en lenguaje natural de arneses de referencia, no su código fuente.

## Capacidades

- Síntesis de arneses de agente condicionados a una tarea, un registro de herramientas y un protocolo de runtime.
- Generación de código Python estructurado en cuatro módulos: gestión de memoria y contexto de trabajo, planificación y estado del plan, bucle de ejecución de acciones y política de exposición de herramientas y skills.
- Generación de configuración de prompts en YAML consumida por los módulos sintetizados.
- Uso de tool calling y orquestación de herramientas dentro del arnés generado.
- Razonamiento agéntico de varios pasos mediante el andamiaje que produce, no en modo conversacional directo.
- Transferencia entre modelos ejecutores y dominios de tarea, según la documentación de la versión v0.2.
- Soporte best-of-N de arneses candidatos con selección por logprob en el runtime.
- Capacidad multimodal de entrada declarada en el Hub mediante el pipeline image-text-to-text (herencia del modelo base); no se detalla más en la model card.

## Casos de uso

- Investigación en síntesis de arquitecturas agénticas adaptadas a tarea: el modelo genera arneses específicos para cada benchmark (el script de ejemplo apunta a xbench) en lugar de ejecutar tareas directamente, lo que permite estudiar la relación entre diseño del arnés y rendimiento.
- Co-diseño modelo–arnés: generar variantes de memoria, planificación y política de herramientas para un mismo ejecutor y comparar resultados, aprovechando el modo best-of-N con tres candidatos a temperatura 1.0.
- Orquestación de herramientas en dominios nuevos: dada una lista de herramientas y un protocolo de runtime, el modelo produce la política de exposición y el bucle de acción necesarios para que un modelo estándar las use de forma estructurada.
- Benchmarking reproducible de runtimes agénticos: el arnés generado se valida, instala y ejecuta mediante JIT-Agent, lo que permite repetir experimentos con arneses fijos y auditables frente a los de referencia descritos en texto.
- Transferencia entre dominios y backbones: crear arneses para un modelo ejecutor concreto a partir de descripciones de arneses de referencia y evaluar su portabilidad a otros ejecutores o tareas.
- Investigación sobre composición modular de agentes: separar memoria, planificación, acción y política de herramientas en módulos independientes facilita ablaciones controladas sobre cada componente.
- Prototipado en entornos de investigación con servicio OpenAI-compatible: el lanzador vLLM del repositorio expone un endpoint en http://localhost:8000/v1 para integrar el generador de arneses en pipelines experimentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el checkpoint ocupa 54,7 GB en disco, por lo que la inferencia sin cuantizar requiere más de 55 GB de memoria de GPU repartida.
- El repositorio proporciona un lanzador vLLM con tensor parallelism de 4 GPUs (`TP=4`), orientado a despliegue multi-GPU; con 4 GPU el reparto ronda 14 GB por GPU más overhead de caché KV.
- GPU recomendadas: H100, A100 de 80 GB o configuraciones multi-GPU de 40-48 GB; no cabe en GPU consumer de 24 GB en BF16 sin cuantización adicional.
- No se dispone de pesos cuantizados publicados (GGUF, AWQ, GPTQ) en la información disponible, por lo que el uso en GPU consumer no está validado.
- Opciones de despliegue: vLLM mediante `scripts/serve_meta_model.sh` con endpoint OpenAI-compatible; también transformers, dado que la librería declarada es transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JIT-Agent/jit-27b-v0.2 | 27,36B | 262.144 (163.840 recomendados) | Generacion de arneses agénticos | Apache 2.0 | Hugging Face (repo JIT-Agent) |
| Qwen/Qwen3.6-27B (modelo base) | 27B | 262.144 | Chat y generacion general | Apache 2.0 | Hugging Face |
| Otros generadores de arneses comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican en la información proporcionada alternativas específicas de la misma categoría (síntesis programática de arneses agénticos). El único punto de comparación directo es su propio modelo base, Qwen3.6-27B, del que el modelo hereda arquitectura y ventana de contexto pero del que difiere por el fine-tuning orientado a la generación de arneses y no a la conversación general.

## Limitaciones y advertencias

- No es un modelo de chat general: la model card advierte que el prompting conversacional directo sin el protocolo y el contexto del runtime probablemente no produzca arneses ejecutables válidos.
- El uso está orientado a investigación; no se documentan validaciones de producción ni resultados de benchmarks.
- Se limita a dos idiomas declarados (inglés y chino); el comportamiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación no medido en la información disponible; la salida debe validarse mediante el runtime JIT antes de instalar y ejecutar los arneses.
- Requiere integrarse con el runtime JIT-Agent y con un modelo ejecutor agéntico externo; el desempeño final depende tanto del arnés generado como del ejecutor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es una release de investigación v0.2 sin garantías de estabilidad de protocolo o de calidad.
- Consumo de memoria elevado en BF16 (más de 55 GB) y necesidad de despliegue multi-GPU sin cuantizaciones publicadas.
- Los sesgos conocidos heredados del modelo base Qwen no están documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JIT-Agent/jit-27b-v0.2
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Articulo enlazado: https://huggingface.co/papers/2608.25593
- Runtime JIT-Agent: https://github.com/bingreeky/JIT
