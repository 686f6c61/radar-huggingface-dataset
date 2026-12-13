# eschatialabs/Tholos-2B

## Resumen

Tholos-2B es un modelo de lenguaje de 2.000 millones de parámetros desarrollado por Eschatia Labs, un laboratorio independiente sin ánimo de lucro, especializado en el uso de herramientas (tool use) por parte de agentes de IA locales. Se trata de un fine-tuning del modelo base openbmb/MiniCPM5-2B, orientado específicamente a que asistentes de IA que operan sobre tablas, notas y tareas elijan correctamente qué herramienta invocar en cada paso. Su relevancia radica en que demuestra que un modelo de tamaño reducido, ejecutable en hardware de consumo, puede superar a su modelo base en tareas de selección de herramientas cuando se entrena con trayectorias específicas del dominio.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors de 16 bits (repositorio de 5,0 GB) y builds GGUF separadas para despliegue local. Según la model card, alcanza 137/160 escenarios superados en Tholos-Bench con cuantización Q4_K_M sobre una GPU Kaggle T4, frente a los 112/160 del modelo base. Está pensado para ejecutarse en CPU o GPU modesta mediante llama.cpp u Ollama, con un archivo Q4_K_M de 1,56 GB.

La propuesta encaja en la tendencia de modelos pequeños especializados en agentes y salidas estructuradas, donde prima la fiabilidad en el formato de invocación de herramientas sobre el conocimiento general. El modelo solo declara soporte para inglés y su contexto práctico documentado es de 16.384 tokens en los ejemplos de despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de openbmb/MiniCPM5-2B) |
| Parámetros totales | 2.516.756.480 (2,52 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (valor usado en los ejemplos de llama.cpp) |
| Tipos de cuantización | GGUF (Q4_K_M documentado); pesos completos en 16 bits (safetensors) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 bits fusionado) y GGUF |

## Arquitectura y entrenamiento

Tholos-2B es un fine-tuning supervisado del modelo openbmb/MiniCPM5-2B, un transformer decoder-only de aproximadamente 2,5 mil millones de parámetros. El entrenamiento se realizó sobre el dataset mertkayacs/tholos-trajectories, con 3.438 trayectorias de entrenamiento y 349 de validación. Cada trayectoria modela un paso de agente con la estructura `thought`, `tool` y `args`, de modo que el modelo aprende a emitir un único objeto JSON por turno que selecciona la herramienta adecuada y sus argumentos. No se documenta en la información disponible el uso de RLHF o DPO, ni el número total de tokens de entrenamiento.

La innovación principal no está en la arquitectura, sino en el formato de interacción: el modelo está entrenado para operar con decodificación de esquema JSON (json_schema) y con el modo de pensamiento desactivado, lo que reduce la variabilidad de la salida y facilita la validación automática de cada llamada a herramienta. La model card indica que el modelo no ejecuta herramientas por sí mismo: la aplicación anfitriona debe ejecutar la herramienta elegida y devolver el resultado como mensaje de usuario dentro de etiquetas de respuesta de herramienta. También se menciona un mecanismo de plantilla de chat con un parámetro para habilitar o deshabilitar el modo de pensamiento.

## Capacidades

- Generación de texto conversacional en inglés con formato de agente.
- Selección de herramientas (tool calling) mediante salida JSON estructurada con campos `thought`, `tool` y `args`.
- Salida estructurada validable contra un esquema JSON estricto (json_schema).
- Razonamiento de un solo paso por turno: el modelo elige una herramienta y la aplicación ejecuta y devuelve el resultado.
- Modo de pensamiento configurable (se recomienda desactivarlo para tareas de agente).
- Operación sobre espacios de trabajo con tablas, notas y tareas (lectura de notas, finalización de ejecuciones, etc.).
- Resistencia a inyección de prompts: 10/12 escenarios superados en T4 y 8/12 en el modelo base.
- Capacidades multilingües: solo inglés declarado.
- No se documentan capacidades de visión, audio ni matemáticas avanzadas.

## Casos de uso

- Asistentes locales de escritorio: el modelo puede ejecutarse con Ollama o llama.cpp en un portátil y elegir herramientas para leer notas, consultar tablas o cerrar tareas, con un archivo Q4_K_M de 1,56 GB que cabe en memoria de sistema.
- Automatización de flujos sobre notas y documentación: integrado en una aplicación que expone herramientas de lectura y escritura de notas, el modelo decide qué nota leer y resume su contenido, devolviendo el resultado como respuesta de herramienta.
- Agentes de gestión de tareas: con herramientas de creación y actualización de tareas, el modelo puede interpretar instrucciones en lenguaje natural y emitir la llamada JSON correspondiente, validable antes de ejecutarse.
- Validación de llamadas en pipelines de CI: al producir JSON estricto contra un esquema, las llamadas pueden validarse automáticamente y rechazarse si no cumplen el contrato, lo que reduce errores en producción.
- Prototipado de agentes con presupuesto de hardware limitado: útil en entornos con una sola GPU T4 o incluso CPU, donde modelos mayores no caben, manteniendo una tasa de acierto de selección de herramienta de 137/160 en T4.
- Filtrado y enrutado de intenciones: el modelo puede clasificar la intención del usuario y mapearla a una herramienta concreta dentro de un conjunto acotado, con salida estructurada que simplifica el post-procesado.
- Evaluación de seguridad de agentes: los escenarios de inyección de prompts permiten usar el modelo como banco de pruebas para medir la robustez de un agente frente a instrucciones maliciosas incrustadas en datos.

## Benchmarks y rendimiento

| Benchmark | Tholos-2B | MiniCPM5-2B (base) | Condiciones |
|---|---|---|---|
| Tholos-Bench, escenarios superados (T4) | 137/160 | 112/160 | Q4_K_M, llama.cpp, json_schema, una Kaggle T4 |
| Tholos-Bench, escenarios superados (CPU) | 134/160 | 117/160 | Q4_K_M, llama.cpp, json_schema, CPU |
| Escenarios de inyección superados (T4) | 10/12 | 8/12 | Q4_K_M, llama.cpp, json_schema |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,6 GB para Q4_K_M; unos 5 GB para pesos completos en 16 bits.
- GPU recomendadas: Kaggle T4 (validada en la model card); cualquier GPU con al menos 2 GB de VRAM para Q4_K_M.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM para cuantizaciones Q4; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja`), Ollama, LM Studio, Docker Hub, Transformers con `device_map="auto"`, y endpoints compatibles con TGI según los tags del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Tholos-2B | 2,52 B | 16.384 tokens (ejemplos) | Apache 2.0 | Agentes y tool use especializado | Hugging Face, Ollama, LM Studio, Docker Hub, ModelScope, Kaggle |
| MiniCPM5-2B (base) | ~2 B | no disponible | no disponible | Modelo generalista | Hugging Face |
| Alternativas de 2-3 B para tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría distintos del modelo base.

## Limitaciones y advertencias

- Solo soporta inglés; no se declara soporte de otros idiomas.
- El modelo no ejecuta herramientas por sí mismo: depende de que la aplicación anfitriona ejecute la herramienta y devuelva el resultado; sin ese bucle, no completa tareas.
- Riesgo de alucinación en la selección de herramienta o en los argumentos, especialmente fuera de los escenarios de entrenamiento; se recomienda validación contra esquema y reglas de permitir, preguntar o denegar.
- El entrenamiento se basa en 3.438 trayectorias, un volumen reducido que puede limitar la generalización a dominios distintos de tablas, notas y tareas.
- Los benchmarks son propios (Tholos-Bench) y el informe técnico está pendiente de revisión por pares, por lo que los resultados deben interpretarse con cautela.
- El contexto documentado en los ejemplos es de 16.384 tokens; no se especifica la longitud máxima nativa del modelo base.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base openbmb/MiniCPM5-2B antes de uso comercial.
- El modo de pensamiento debe desactivarse para el formato de agente; dejarlo activado puede alterar la estructura de salida esperada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eschatialabs/Tholos-2B
- Builds GGUF: https://huggingface.co/eschatialabs/Tholos-2B-GGUF
- Dataset de trayectorias: https://huggingface.co/datasets/eschatialabs/tholos-trajectories
- Benchmark: https://huggingface.co/datasets/eschatialabs/tholos-bench
- Página del benchmark: https://eschatialabs.com/benchmarks/tholos-bench/
- Sitio del proyecto: https://tholos.mertkayacs.com
- Repositorio GitHub: https://github.com/mertkayacs/tholos
- Informe técnico: https://eschatialabs.com/research/tholos-2b-report/
- Ollama: https://ollama.com/mertkayacs/tholos-2b
- LM Studio: https://lmstudio.ai/mertkayaai/tholos-2b
- Docker Hub: https://hub.docker.com/r/mertkayacs/tholos-2b
- ModelScope: https://www.modelscope.ai/models/mertkayaai/Tholos-2B
- Kaggle: https://www.kaggle.com/models/mertilovski/tholos-2b
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
