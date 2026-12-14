# mertkayacs/Tholos-2B

## Resumen

Tholos-2B es un modelo de lenguaje de 2.000 millones de parámetros desarrollado por Eschatia Labs, un laboratorio de investigación en IA de código abierto sin ánimo de lucro, mediante un ajuste fino (finetune) del modelo base openbmb/MiniCPM5-2B. Está especializado en una tarea muy concreta: actuar como planificador de llamadas a herramientas (tool selection) para asistentes de IA locales que operan sobre tablas, notas y tareas, devolviendo en cada turno un objeto JSON con los campos `thought`, `tool` y `args`.

Su relevancia radica en que demuestra que un modelo pequeño de 2B, ejecutable en una GPU de consumo o incluso en CPU, puede superar a su propio modelo base en una tarea de agentes estructurada: según el autor, Tholos-2B pasa 137 de 160 escenarios de Tholos-Bench frente a los 112 de MiniCPM5-2B, ambos con cuantización Q4_K_M, decodificación con esquema JSON en llama.cpp y una única GPU Kaggle T4. El modelo está orientado a despliegue en dispositivo (on-device), con pesos en safetensors de 16 bits en el repositorio principal y builds GGUF distribuidas aparte.

El proyecto se distribuye bajo licencia Apache 2.0, soporta únicamente inglés y se publica con artefactos complementarios: dataset de trayectorias de entrenamiento, benchmark propio, aplicación de escritorio con validación de llamadas a herramientas y paquetes para Ollama, LM Studio, Docker Hub, ModelScope y Kaggle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Llama, según tag `llama`); detalles internos no disponibles |
| Parametros totales | 2B (según model card; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama.cpp usa `-c 16384` |
| Tipos de cuantizacion | GGUF Q4_K_M (1,56 GB) distribuido en repositorio separado; pesos principales en 16 bits |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16 bits, fusionados) en el repo principal; GGUF en `eschatialabs/Tholos-2B-GGUF` |

## Arquitectura y entrenamiento

Tholos-2B es un ajuste fino del modelo openbmb/MiniCPM5-2B, etiquetado en Hugging Face con la arquitectura `llama` dentro de la librería `transformers`. La model card no detalla la arquitectura interna del modelo base (número de capas, dimensiones, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa), por lo que esos datos deben considerarse no disponibles. El repositorio contiene pesos fusionados en safetensors de 16 bits, con un tamaño total de 5,0 GB.

El entrenamiento se realizó con Unsloth (tag `unsloth`) sobre un dataset propio de trayectorias de agente, `mertkayacs/tholos-trajectories`, compuesto por 3.438 trayectorias de entrenamiento y 349 de validación. El formato de salida enseñado al modelo es un objeto JSON estricto por turno con tres campos: `thought` (razonamiento breve), `tool` (nombre de la herramienta a invocar) y `args` (argumentos). La model card indica que solo Tholos-2B fue ajustado para este formato de tarea, lo que explica la mejora frente al modelo base en el benchmark propio. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés orientada a la selección de herramientas y a la producción de salida estructurada en JSON.
- Soporte de function calling y tool use: cada respuesta es un paso con `thought`, `tool` y `args`, validable contra un `json_schema` estricto.
- Soporte de agentes y razonamiento multi-paso: el bucle de agente se cierra devolviendo el resultado de la herramienta como mensaje de usuario dentro de etiquetas `tool_response`.
- Modo de pensamiento desactivable mediante `enable_thinking=false` en la plantilla de chat; la aplicación recomienda desactivarlo para este caso de uso.
- Capacidad de resistencia a inyección de prompts: 10 de 12 escenarios de inyección superados en Kaggle T4, frente a 8 de 12 del modelo base.
- Capacidades multilingües: únicamente inglés declarado.
- No se declaran capacidades de visión, audio ni matemáticas avanzadas.

## Casos de uso

- Asistentes personales locales sobre notas y tareas: el modelo decide qué herramienta invocar (`note_read`, `note_write`, `finish`, etc.) en cada turno y devuelve el JSON correspondiente; encaja en aplicaciones de escritorio que necesitan un planificador pequeño y ejecutable en el propio equipo.
- Automatización de flujos sobre tablas: en un workspace con tablas y registros, el modelo selecciona operaciones de lectura o escritura y pasa los argumentos estructurados, lo que permite integrarlo en herramientas tipo hoja de cálculo o bases de datos ligeras.
- Agentes con reglas de aprobación: la aplicación Tholos valida cada llamada y aplica políticas allow/ask/deny; el modelo actúa como capa de decisión mientras la aplicación controla las acciones consecuentes.
- Despliegue en hardware modesto: con Q4_K_M (1,56 GB) funciona en una GPU Kaggle T4 o en CPU con llama.cpp, lo que lo hace apto para entornos sin GPU dedicada o para prototipado rápido.
- Pipelines de CI/CD para pruebas de agentes: al emitir JSON estricto validable contra esquema, puede usarse como generador de pasos en tests automatizados de flujos de herramientas sin necesidad de un LLM grande.
- Integración en asistentes de terceros vía API compatible con OpenAI: el servidor de llama.cpp expone `/v1/chat/completions` con `response_format` de tipo `json_schema`, lo que facilita conectarlo a clientes existentes.
- Filtrado y enrutado de intenciones en inglés: con 2B parámetros y salida estructurada, puede clasificar la petición del usuario y elegir la herramienta adecuada en aplicaciones de soporte interno.

## Benchmarks y rendimiento

| Benchmark / escenario | Tholos-2B | MiniCPM5-2B (base) | Condiciones |
|---|---|---|---|
| Tholos-Bench, Kaggle T4 | 137/160 | 112/160 | Q4_K_M, llama.cpp, JSON schema |
| Tholos-Bench, CPU | 134/160 | 117/160 | Q4_K_M, llama.cpp, JSON schema |
| Escenarios de inyección (Kaggle T4) | 10/12 | 8/12 | Q4_K_M, llama.cpp, JSON schema |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos anteriores proceden del benchmark propio del autor, Tholos-Bench, con una única GPU Kaggle T4 y decodificación con esquema JSON en llama.cpp; solo Tholos-2B fue ajustado para el formato de tarea evaluado, por lo que la comparación no es neutral respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,6 GB con Q4_K_M (archivo de 1,56 GB) más overhead de contexto; en 16 bits, aproximadamente 4-5 GB según el tamaño del repositorio (5,0 GB).
- GPU recomendadas: Kaggle T4 (validada por el autor), cualquier GPU consumer con 4 GB o más de VRAM para cuantización Q4_K_M; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo, RTX 3050, RTX 4060, RTX 4090) usando GGUF Q4_K_M; también se ha validado en CPU.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), Ollama (`hf.co/mertkayacs/Tholos-2B-GGUF:Q4_K_M`), LM Studio, Docker Hub, Transformers con `accelerate` y `device_map="auto"`, y endpoints compatibles con OpenAI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor solo reporta tasas de acierto en T4 y CPU, no tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en Tholos-Bench (T4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tholos-2B | 2B | No disponible (ejemplo con 16K) | 137/160 | Apache 2.0 | HF, Ollama, LM Studio, Docker, ModelScope, Kaggle |
| MiniCPM5-2B (base) | 2B | No disponible | 112/160 | No disponible en esta ficha | HF |
| Otras alternativas de 2B para tool use | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente al modelo base MiniCPM5-2B, que obtiene 25 puntos menos en Tholos-Bench en T4 y 17 puntos menos en CPU. No se han proporcionado datos de otros modelos comparables de la misma categoría (por ejemplo, otros SLM de 1-3B orientados a function calling), por lo que no se incluyen.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no hay evidencia de rendimiento en castellano u otros idiomas.
- El modelo no ejecuta herramientas por sí mismo: la aplicación debe interpretar el JSON, ejecutar la herramienta y devolver el resultado dentro de etiquetas `tool_response`; sin ese bucle externo, el modelo no puede completar tareas.
- Riesgo de alucinación en la selección de herramientas o en los argumentos: la model card recomienda mantener activadas las aprobaciones para acciones consecuentes y validar cada llamada.
- La comparación con el modelo base no es neutral: solo Tholos-2B fue ajustado para el formato de tarea evaluado en Tholos-Bench.
- Los datos de parámetros están marcados como no verificados en Hugging Face; el tamaño del repo (5,0 GB) corresponde a pesos en 16 bits, no a la cuantización Q4_K_M.
- La longitud de contexto no está documentada en la model card; el valor de 16K aparece solo en un ejemplo de línea de comandos de llama.cpp y no debe tomarse como especificación oficial.
- El informe técnico citado está pendiente de revisión por pares.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y el estado de los artefactos derivados (GGUF, dataset, benchmark), que se distribuyen en repositorios separados.
- El proyecto tiene muy poca tracción (3 likes, 571 descargas en Hugging Face en el momento de la consulta; 1 estrella en GitHub según la model card), lo que implica poca validación comunitaria independiente.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/mertkayacs/Tholos-2B
- Hugging Face (GGUF): https://huggingface.co/eschatialabs/Tholos-2B-GGUF
- Dataset de trayectorias: https://huggingface.co/datasets/eschatialabs/tholos-trajectories
- Benchmark (dataset): https://huggingface.co/datasets/eschatialabs/tholos-bench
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
