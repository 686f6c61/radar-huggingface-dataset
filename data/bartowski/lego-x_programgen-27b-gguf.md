# bartowski/Lego-X_ProgramGen-27B-GGUF

## Resumen

ProgramGen-27B es un modelo de chat orientado a agentes de programación, desarrollado por Lego-X y fine-tuneado a partir de Qwen3.8-27B. Su entrenamiento se centra en trayectorias de agente en las que un modelo reconstruye un proyecto de código abierto desde cero, lo que lo orienta a tareas de ingeniería de software de horizonte largo: planificación de múltiples pasos, edición de ficheros, ejecución de comandos y verificación de resultados. La variante aquí descrita es la cuantización GGUF publicada por bartowski, pensada para ejecución local con llama.cpp y derivados.

El checkpoint fuente declara 28B de parámetros, mientras que los pesos en safetensors del repositorio suman 27.320.697.856 parámetros, coherente con un transformer denso de la familia Qwen. Mantiene el codificador visual del modelo base sin cambios, por lo que acepta entradas de texto e imagen cuando se acompaña del fichero mmproj correspondiente. Soporta decodificación especulativa mediante MTP y cuantización con imatrix.

La relevancia actual reside en su enfoque específico hacia flujos agénticos de software: no es un modelo generalista, sino uno ajustado sobre trayectorias de reconstrucción de proyectos, lo que encaja con pipelines de agentes que necesitan mantener coherencia a lo largo de muchas iteraciones. La licencia Apache 2.0 facilita su adopción comercial, y la disponibilidad de cuantizaciones desde bf16 hasta IQ4_XS permite desplegarlo desde estaciones de trabajo con GPU de consumo hasta servidores multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8-27B), con codificador visual del modelo base |
| Parametros totales | 27.320.697.856 (28B segun model card del checkpoint fuente) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S, Q4_0, IQ4_XS |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el checkpoint base) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27.320.697.856 parámetros derivado de Qwen3.8-27B. Conserva el codificador visual del modelo base sin modificaciones, lo que habilita la entrada image-text-to-text cuando se carga junto con el fichero mmproj en llama.cpp. La model card del checkpoint fuente menciona soporte de decodificación especulativa mediante MTP (multi-token prediction), lo que puede acelerar la generación en despliegues compatibles. Las cuantizaciones publicadas por bartowski emplean imatrix, es decir, matrices de importancia calculadas sobre datos de calibración, para preservar mejor la calidad en los niveles bajos.

El ajuste fino se realizó sobre el dataset Lego-X/ProgramGen, compuesto por trayectorias de agente en las que un modelo reconstruye un proyecto de código abierto desde cero. Este tipo de datos enfatiza la planificación a largo plazo, la lectura y escritura de ficheros, la ejecución de herramientas y la corrección iterativa de errores. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO. La model card fuente indica que parte de su contenido descriptivo está generado por IA, por lo que conviene tratar esos detalles con cautela.

## Capacidades

- Generación de texto y razonamiento orientado a tareas de ingeniería de software.
- Generación y edición de código en el contexto de proyectos completos, con foco en reconstrucción desde cero.
- Soporte de tool calling y function calling con un formato XML explícito (`<tool_call>`, `<function=...>`, `<parameter=...>`).
- Razonamiento multi-paso y flujos agénticos de horizonte largo.
- Entrada multimodal texto-imagen cuando se carga el fichero mmproj.
- Modo de razonamiento explícito mediante etiquetas think en el prompt del asistente.
- Capacidades multilingües limitadas al inglés según la model card.
- Compatibilidad con endpoints (tag endpoints_compatible) para servir el modelo mediante APIs.

## Casos de uso

- Reconstrucción de proyectos de código abierto: el modelo puede recibir la especificación de un repositorio y generar la estructura de ficheros, implementar módulos y verificar la compilación, aprovechando su entrenamiento específico sobre trayectorias de reconstrucción.
- Agentes de ingeniería de software en CI/CD: integrado como planificador que invoca herramientas (ejecución de tests, linters, git) mediante function calling, puede automatizar la corrección de fallos detectados en pipelines.
- Asistente de refactorización multi-fichero: con soporte de tool calling y razonamiento multi-paso, puede leer varios ficheros, proponer cambios coordinados y aplicar parches de forma secuencial.
- Migración de código entre versiones o frameworks: el modelo puede analizar el código existente, planificar la migración y ejecutar cambios por etapas, reportando el progreso en cada paso.
- Generación de tests y verificación: dado un módulo, puede proponer casos de prueba, ejecutarlos mediante herramientas y corregir los fallos encontrados de forma iterativa.
- Automatización de tareas de mantenimiento en repositorios: actualización de dependencias, limpieza de código muerto o documentación, con capacidad de razonar sobre el impacto de cada cambio.
- Análisis de capturas o diagramas de arquitectura: gracias a la entrada de imagen con mmproj, puede interpretar diagramas y traducirlos a esqueletos de código o documentación técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: bf16 ~54,66 GB; Q8_0 ~29,05 GB; Q6_K ~23,78 GB; Q5_K_M ~20,85 GB; Q4_K_M ~17,38 GB; Q4_K_S ~16,29 GB; IQ4_XS ~ligeramente por debajo de IQ4_NL (~17,38 GB).
- GPU recomendadas: para bf16, A100 80 GB o H100; para Q8_0 y Q6_K, A100 40 GB o dos GPU de 24 GB; para Q4_K_M y Q4_K_S, una RTX 4090 (24 GB) o RTX 3090.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) con cuantizaciones Q4 o inferiores, y en GPUs de 12 GB solo con cuantizaciones muy agresivas y posible offload parcial a CPU.
- Opciones de despliegue: llama.cpp (versión b12969 o superior, usada para la cuantización), Ollama, y servidores compatibles con endpoints; también es posible servir el checkpoint safetensors con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput: no disponible en la información proporcionada. El soporte de decodificación especulativa MTP puede mejorar el throughput en backends que lo implementen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Lego-X ProgramGen-27B (esta ficha) | 27,3B | no disponible | Agente de software, reconstrucción de proyectos | apache-2.0 | GGUF, safetensors |
| Qwen3.8-27B (base) | ~27B | no disponible | Generalista, texto e imagen | no disponible | safetensors |
| Modelos de código de ~30B de la familia Qwen | no disponible | no disponible | Generación de código generalista | no disponible | safetensors, GGUF |

La comparativa con alternativas concretas no puede completarse con datos verificables a partir de la información disponible; los modelos de la familia Qwen aparecen como referencia por ser el origen del checkpoint, pero no se dispone de sus especificaciones exactas en esta ficha.

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de Qwen3.8-27B, puede heredar sesgos del modelo base y del dataset ProgramGen.
- Alucinación: en tareas de código, el riesgo se manifiesta como APIs inventadas, ficheros inexistentes o comandos incorrectos; conviene validar toda salida con tests y ejecución real.
- Contexto: la longitud de contexto no está especificada en la información disponible, lo que impide planificar con precisión tareas que requieran ventanas muy largas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.8-27B y del dataset ProgramGen por si imponen restricciones adicionales.
- Model card generada por IA: parte del contenido descriptivo del checkpoint fuente está marcado como generado por IA, por lo que los detalles técnicos deben contrastarse con los pesos y la configuración real.
- Producción: el repositorio GGUF tiene 0 descargas y 0 likes en el momento de la ficha, sin evidencia de uso comunitario ni validación independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/Lego-X_ProgramGen-27B-GGUF
- Modelo base: https://huggingface.co/Lego-X/ProgramGen-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/Lego-X/ProgramGen
- llama.cpp (release b12969): https://github.com/ggml-org/llama.cpp/releases/tag/b12969
