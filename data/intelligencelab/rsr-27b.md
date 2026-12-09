# IntelligenceLab/RSR-27B

## Resumen

RSR-27B es un modelo multimodal de tipo image-text-to-text desarrollado por IntelligenceLab, construido como un fine-tuning de Qwen-3.8-27B sobre trayectorias de Recursive Self-Rewrite (RSR). El modelo parte de la familia Qwen (etiqueta `qwen3_5` en el repositorio) y se especializa en tareas de terminal y agentes de larga duración, donde el modelo debe explorar un entorno, ejecutar comandos y resolver problemas técnicos de forma autónoma. Cuenta con 27.781.427.952 parámetros totales según los pesos en safetensors y un repositorio de 55,6 GB.

La propuesta central del modelo es el paradigma RSR: a partir de una trayectoria experta de un modelo base, el sistema genera un "runbook" (guion de procedimiento) que luego se reutiliza para producir una reescritura más corta y eficiente de la misma tarea. Según la model card, en tres tareas de ejemplo (tree-sitter, CMake y OpenFOAM) las reescrituras pasaron de entre 56 y 64 pasos a entre 23 y 34 pasos, y de aproximadamente 2 horas de tiempo de agente a entre 21 y 28 minutos, con 4 de 4 repeticiones superadas en cada caso.

El modelo es relevante para quienes trabajan en agentes autónomos de terminal, automatización de ingeniería y evaluación de razonamiento multi-paso, ya que combina capacidades conversacionales y de visión con entrenamiento específico en tareas de sistemas. Su licencia Apache 2.0 facilita el uso comercial, aunque la documentación pública sobre idiomas, cuantizaciones y benchmarks es todavía muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen-3.8-27B con fine-tuning RSR y RL adicional |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La model card describe RSR-27B como un fine-tuning de Qwen-3.8-27B sobre trayectorias de Recursive Self-Rewrite, seguido de un entrenamiento adicional con RL para estabilizar el modelo en tareas de terminal difíciles (los detalles de ese RL se anuncian como "coming soon"). No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO más allá de la mención genérica al RL. La arquitectura subyacente es la de Qwen-3.8-27B, un transformer multimodal con pipeline image-text-to-text, aunque la ficha no detalla innovaciones como atención lineal o decodificación especulativa.

La innovación metodológica destacable es el propio paradigma RSR: se parte de una trayectoria experta generada por el modelo base en modo "continue-until-timeout", se destila un runbook verificado por un juez de fugas (leak judge) y se reutiliza para producir una trayectoria reescrita más corta que el modelo aprende a imitar. En los ejemplos publicados, las reescrituras reducen el número de comandos (de 153 a 78 en la tarea de tree-sitter) y el tiempo de agente de forma sustancial, manteniendo la tasa de éxito en las repeticiones del runbook.

## Capacidades

- Generación de texto y conversación multi-turno en formato conversacional.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Ejecución de tareas de terminal y agentes autónomos de larga duración.
- Razonamiento multi-paso con planificación y exploración de entornos.
- Resolución de tareas de ingeniería en dominios como sistemas e infraestructura (CMake), datos y consultas formales (tree-sitter) y simulación científica (OpenFOAM).
- Generación y seguimiento de runbooks y procedimientos operativos.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas de terminal: el modelo puede explorar un directorio, leer manifiestos y ejecutar comandos encadenados para resolver tareas de configuración, como se muestra en las trayectorias de tree-sitter y CMake.
- Agentes de ingeniería de software en CI/CD: dado su entrenamiento en tareas de sistemas, puede integrarse en pipelines que requieran diagnosticar fallos de compilación o generar cabeceras y configuraciones de build de forma autónoma.
- Asistencia en simulación científica: en el ejemplo de OpenFOAM, el modelo resuelve tareas de transporte escalar y sondas de contorno, lo que lo hace útil para automatizar la preparación y validación de casos de simulación.
- Generación de runbooks operativos: a partir de una trayectoria experta, el modelo puede producir guiones de procedimiento reutilizables que reduzcan el tiempo de resolución de tareas repetitivas.
- Agentes de soporte técnico con visión: al ser image-text-to-text, puede interpretar capturas de pantalla o diagramas junto con instrucciones textuales en flujos de diagnóstico.
- Evaluación y destilación de trayectorias: el modelo sirve como base para experimentos de Recursive Self-Rewrite, comparando trayectorias expertas frente a reescrituras en entornos controlados.
- Automatización de tareas de datos y consultas formales: el ejemplo de tree-sitter muestra su uso para reconstruir salidas de referencia y verificar que generalizan más allá de los ejemplos públicos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). La única evidencia de rendimiento son las métricas de las tres trayectorias de ejemplo:

| Tarea | Dominio | Pasos (experto → reescritura) | Tiempo de agente (experto → reescritura) | Repeticiones del runbook superadas |
|---|---|---|---|---|
| tree_sitter_markdown_inline__05 | Datos, consultas y formal (tree-sitter) | 64 → 34 | 2,0 h → 22 min | 4 de 4 |
| cmake_generated_header_config__06 | Sistemas e infraestructura (CMake) | 59 → 27 | 2,0 h → 21 min | 4 de 4 |
| openfoam_scalar_transport_boundary_probe__02 | Ciencia física y simulación (OpenFOAM) | 56 → 23 | 1,9 h → 28 min | 4 de 4 |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 27,78 mil millones de parámetros, en FP16 se necesitan aproximadamente 55,6 GB de pesos, lo que exige GPUs de 80 GB o múltiples GPUs.
- GPU recomendadas: para FP16, A100 80 GB, H100 80 GB o configuraciones multi-GPU. Para cuantizaciones de 8 bits o 4 bits (no publicadas oficialmente) podría caber en GPUs consumer de 24 GB como la RTX 4090, aunque no hay confirmación del autor.
- ¿Cabe en GPU consumer? No en FP16; posiblemente en cuantizaciones agresivas no documentadas.
- Opciones de despliegue: transformers (librería indicada), endpoints compatibles según la etiqueta `endpoints_compatible`. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RSR-27B (IntelligenceLab) | 27,78 B | no disponible | Agentes de terminal con RSR | Apache 2.0 | Hugging Face |
| Qwen-3.8-27B (base) | ~27 B | no disponible | Modelo multimodal generalista | según Qwen | Hugging Face |
| Alternativas de agentes de terminal de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- La model card es muy escasa: no se documentan idiomas, contexto, cuantizaciones ni detalles del RL adicional, lo que dificulta evaluar el modelo en producción.
- Los resultados publicados se limitan a tres tareas de ejemplo; no hay evidencia de generalización a otros dominios ni benchmarks estándar.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en tareas de terminal donde comandos incorrectos pueden tener efectos destructivos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos de la familia Qwen subyacente y las dependencias del modelo base.
- El modelo está entrenado para tareas de terminal y agentes; su uso fuera de ese ámbito puede degradar el rendimiento respecto al modelo base.
- La fecha de creación (2026-10-01) y el bajo número de descargas (33) sugieren un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/IntelligenceLab/RSR-27B
- Visor interactivo de trayectorias: https://huggingface.co/spaces/IntelligenceLab/RSR-27B-trajectories
- Trayectoria tree_sitter_markdown_inline__05: https://intelligencelab-rsr-27b-trajectories.static.hf.space/tree_sitter_markdown_inline__05.html
- Trayectoria cmake_generated_header_config__06: https://intelligencelab-rsr-27b-trajectories.static.hf.space/cmake_generated_header_config__06.html
- Trayectoria openfoam_scalar_transport_boundary_probe__02: https://intelligencelab-rsr-27b-trajectories.static.hf.space/openfoam_scalar_transport_boundary_probe__02.html
