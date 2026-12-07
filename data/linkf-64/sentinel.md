# linkf-64/sentinel

## Resumen

Sentinel v1.0 es un ajuste fino (fine-tune) del modelo Qwen3.5 de 9B en su variante abliterated (Huihui-Qwen3.5-9B-abliterated), desarrollado por el usuario linkf-64. El modelo está especializado en ciberseguridad ofensiva, pentesting, retos CTF y asistencia de seguridad local, y forma parte de un proyecto mayor denominado Project-Sentinel: un asistente de seguridad por voz que opera de forma totalmente offline sobre un contenedor aislado de Kali Linux.

El modelo resuelve un problema concreto: ofrecer un LLM local capaz de razonar sobre herramientas de seguridad, ejecutar flujos de pentesting autorizado y responder con citas a notas propias, sin depender de APIs en la nube. Se distribuye principalmente en formato GGUF para su uso con Ollama, con un tamaño de pesos de aproximadamente 5,7 GB por cuantización.

Con 8.953.803.264 parámetros totales (un transformer denso de ~9B), licencia Apache 2.0 y un dataset de ajuste específico (PentesterFlow/OffsecCyber), Sentinel se posiciona como una alternativa práctica para laboratorios de seguridad y entornos controlados donde la privacidad y el funcionamiento offline son requisitos. El proyecto incluye salvaguardas de alcance (scope.yaml), registro de auditoría (logs/audit.jsonl) y confirmaciones explícitas antes de ejecutar acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5), ajuste fino con LoRA/Unsloth |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (archivos de ~5,7 GB, probablemente Q4_K_M u similar; la model card no especifica el nivel exacto) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para Ollama); safetensors disponible en el repo base |

## Arquitectura y entrenamiento

Sentinel se construye sobre Huihui-Qwen3.5-9B-abliterated, un modelo Qwen3.5 de aproximadamente 9B parámetros al que se le ha aplicado la técnica de abliteration (eliminación de la dirección de rechazo en el espacio de activaciones) para reducir las negativas del modelo ante peticiones sensibles. Sobre esa base, linkf-64 realizó un ajuste fino supervisado utilizando LoRA con la librería Unsloth, empleando el dataset PentesterFlow/OffsecCyber, orientado a contenido de ciberseguridad ofensiva.

El entrenamiento busca alinear el modelo con tareas de pentesting, reconocimiento, explotación en laboratorio y resolución de CTF, así como con el formato de tool calling que utiliza el asistente Project-Sentinel. La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones arquitectónicas propias más allá del ajuste LoRA y la abliteration heredada del modelo base.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.5 de 9B.
- Soporte de tool calling / function calling, requisito para la integración con herramientas de seguridad del proyecto Sentinel.
- Capacidades de agente multi-paso orientadas a flujos de pentesting y resolución de CTF.
- Conocimiento especializado en ciberseguridad ofensiva: reconocimiento, enumeración, explotación en entornos autorizados y uso de herramientas de Kali Linux.
- Asistente de voz: el modelo se integra en un pipeline de push-to-talk con transcripción y síntesis de voz (la voz la gestiona la aplicación, no el modelo).
- Búsqueda en notas propias con citas (RAG sobre documentos del usuario, gestionado por la aplicación).
- Modo abliterated: menor tendencia a rechazar peticiones relacionadas con seguridad ofensiva.
- Capacidades multilingües limitadas: la model card declara únicamente inglés.

## Casos de uso

- Pentesting autorizado en laboratorio: el modelo razona sobre el alcance definido en scope.yaml y propone comandos de reconocimiento y enumeración sobre sistemas propios o con permiso escrito, registrando cada acción en el audit log.
- Resolución de retos CTF: asistencia en la identificación de vulnerabilidades, construcción de payloads y explicación de técnicas dentro de entornos de competición.
- Asistente de voz para operadores de seguridad: mediante push-to-talk, el operador dicta consultas y recibe respuestas habladas mientras trabaja con las manos ocupadas en una consola.
- Consulta de notas y documentación interna: el sistema indexa las notas del usuario y el modelo responde con citas a las fuentes, útil para runbooks y procedimientos internos.
- Formación y práctica guiada: explicación paso a paso de herramientas de Kali Linux y técnicas de explotación en un entorno aislado en Docker.
- Automatización de tareas repetitivas de reconocimiento: el modelo orquesta llamadas a herramientas dentro del contenedor Kali, respetando las confirmaciones y el registro de auditoría de la aplicación.
- Análisis de configuraciones y hardening: revisión de configuraciones de sistemas y sugerencias de mitigación en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con cuantización GGUF de ~5,7 GB, se estima un consumo de VRAM en torno a 6-8 GB, aunque el dato no está confirmado por el autor.
- RAM mínima indicada por el proyecto: 16 GB (12 GB asignados a WSL2 en Windows).
- Espacio en disco: 35 GB libres (dos modelos de 11,4 GB, imagen de Kali de 5,7 GB, imágenes de laboratorio de 4 GB y voz de 0,4 GB).
- GPU recomendadas: no especificadas. En WSL2, solo las GPU NVIDIA aprovechan aceleración por GPU a través del driver de Windows; Intel y AMD ejecutan Ollama en CPU.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 8 GB o más de VRAM dada la cuantización GGUF, aunque el autor no lo confirma.
- Opciones de despliegue: Ollama (método principal documentado), con archivos GGUF compatibles con llama.cpp. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel (linkf-64) | ~9B | no disponible | Ciberseguridad ofensiva, tool calling, abliterated | Apache 2.0 | GGUF en Hugging Face |
| Huihui-Qwen3.5-9B-abliterated | ~9B | no disponible | Base abliterated sin especializar | Apache 2.0 (heredada) | Hugging Face |
| Qwen3.5 9B (base) | ~9B | no disponible | Propósito general | Apache 2.0 | Hugging Face |

La comparación con otros fine-tunes de ciberseguridad de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Uso restringido a pentesting autorizado, CTF y práctica en laboratorio; el autor prohíbe explícitamente su uso contra sistemas de terceros.
- El modo abliterated reduce los rechazos de seguridad, lo que incrementa el riesgo de generar contenido ofensivo o peligroso si se usa fuera de un entorno controlado.
- Riesgo de alucinación inherente a los modelos de ~9B, especialmente en comandos y rutas de herramientas concretas; requiere validación humana.
- Idioma limitado al inglés según la model card; el rendimiento en castellano no está documentado.
- Longitud de contexto no especificada, lo que dificulta planificar conversaciones o documentos largos.
- macOS no está soportado por la aplicación; Windows solo mediante WSL2 y con limitaciones de aceleración en GPU no NVIDIA.
- La licencia Apache 2.0 permite uso comercial, pero el uso del modelo para actividades ilícitas queda fuera de su propósito declarado y puede conllevar responsabilidad legal para el usuario.
- El proyecto depende de un contenedor Docker con Kali Linux y de la configuración de scope.yaml y del audit log; un despliegue sin estas salvaguardas elimina las garantías de seguridad del sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/linkf-64/sentinel
- Proyecto Project-Sentinel: https://huggingface.co/linkf-64/Project-Sentinel
- GGUF principal: https://huggingface.co/linkf-64/Project-Sentinel/blob/main/gguf/sentinel-ft.gguf
- GGUF abliterated (Heretic): https://huggingface.co/linkf-64/Project-Sentinel/blob/main/gguf/sentinel-ft-heretic.gguf
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Dataset de ajuste: https://huggingface.co/datasets/PentesterFlow/OffsecCyber
