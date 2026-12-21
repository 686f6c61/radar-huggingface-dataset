# HyperionGrayAI/cybermodels-superuser-os

## Resumen

HyperionGrayAI/cybermodels-superuser-os (v0.3) es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3-Coder-Next, publicado por HyperionGrayAI. Su objetivo es especializar al modelo base en administración y resolución de problemas de sistemas operativos (Linux, Windows y macOS) con enfoque estricto en seguridad defensiva e ingeniería de sistemas. El adaptador se entrena con una técnica denominada GPUless native averaged MeZO junto con pTPU VNNI, con adaptación rank-4 dispersa sobre `lm_head`.

El modelo se distribuye como adaptador PEFT (`adapter_model.safetensors` y `adapter_config.json`) acompañado de un índice SQLite FTS5 offline (`references.sqlite`) para recuperación aumentada, además de artefactos de evaluación y procedencia (`eval/scores.json`, `release.json`). El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta. La licencia es Apache 2.0 y el único idioma declarado es inglés.

Su relevancia radica en el enfoque de especialización de bajo coste computacional (entrenamiento sin GPU mediante MeZO y pTPU VNNI) aplicado a un dominio técnico concreto, con evaluación held-out sin fuga de pasajes entre particiones de entrenamiento y test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-Coder-Next; adaptación rank-4 dispersa en `lm_head` |
| Parametros totales | No disponible (adaptador PEFT; el tamaño del modelo base no se indica en la información proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de PEFT que se aplica sobre el modelo base Qwen/Qwen3-Coder-Next. El entrenamiento emplea una técnica descrita por el autor como GPUless native averaged MeZO (zeroth-order optimization sin GPU) combinada con pTPU VNNI, con una adaptación rank-4 dispersa sobre la capa `lm_head`. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset más allá de que proviene de preguntas y respuestas de SuperUser mejor valoradas sobre administración de sistemas operativos.

La evaluación held-out se realizó garantizando cero fuga de pasajes entre las particiones de entrenamiento y test. El paquete incluye un índice SQLite FTS5 offline (`references.sqlite`) para recuperación de referencias, lo que sugiere un flujo de inferencia con RAG local. No se han documentado innovaciones adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto especializada en administración y resolución de problemas de sistemas operativos (Linux, Windows, macOS).
- Conocimiento técnico de herramientas de shell, sistemas de ficheros y redes.
- Enfoque estricto en seguridad defensiva e ingeniería de sistemas.
- Integración con recuperación aumentada mediante el índice SQLite FTS5 incluido (`references.sqlite`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma declarada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistencia técnica en administración de Linux: el modelo puede responder consultas sobre configuración de servicios, permisos, sistemas de ficheros y diagnóstico de red, apoyándose en el índice FTS5 para recuperar referencias locales relevantes y reducir alucinaciones.
- Resolución de incidencias en Windows y macOS para usuarios avanzados: útil como copiloto interno para equipos de soporte que necesitan respuestas técnicas sobre herramientas de línea de comandos y configuración del sistema.
- Base para un asistente de seguridad defensiva: al estar especializado en seguridad defensiva, puede emplearse en tareas de hardening, revisión de configuraciones y análisis de buenas prácticas, siempre con validación humana.
- Integración en pipelines de documentación técnica: generación y revisión de runbooks y guías de administración a partir de conocimiento técnico consolidado.
- Evaluación de técnicas de entrenamiento sin GPU: el adaptador y sus artefactos de evaluación sirven como referencia reproducible para investigar MeZO y pTPU VNNI en dominios especializados.
- Prototipado de sistemas RAG locales: el paquete incluye el índice SQLite FTS5, lo que facilita montar un flujo de recuperación offline sin dependencias externas.
- Formación interna de equipos de soporte: como fuente de respuestas técnicas en inglés con trazabilidad mediante las referencias incluidas.

## Benchmarks y rendimiento

El autor publica una evaluación held-out sin fuga de pasajes entre entrenamiento y test:

| Condición | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 1380 | 54.06% | 54.49% | 2.532 | 2.522 |
| Con recuperación FTS5 (`test-rag`) | 1811 | 91.44% | 91.77% | 0.485 | 0.475 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base Qwen/Qwen3-Coder-Next, cuyas dimensiones no se detallan en la información proporcionada).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT; el entrenamiento se realizó sin GPU (GPUless MeZO + pTPU VNNI). No se documentan opciones específicas como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa con alternativas de la misma categoría (adaptadores LoRA especializados en seguridad defensiva o administración de sistemas). No disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el dataset proviene de preguntas y respuestas de SuperUser, lo que puede introducir sesgos propios de la comunidad.
- Riesgo de alucinación: presente como en cualquier modelo generativo; el uso de recuperación FTS5 reduce el riesgo (NLL de 0.475 frente a 2.522 en modo cerrado), pero no lo elimina.
- Limitaciones de idioma: solo se declara inglés; el rendimiento en castellano no está evaluado.
- Limitaciones de contexto: la longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen/Qwen3-Coder-Next.
- Caveats para producción: el repositorio no registra descargas ni likes y el tamaño es de 0.0 GB; la evaluación publicada es limitada (dos condiciones, 1380 y 1811 tokens) y no incluye benchmarks estándar. El modelo está orientado estrictamente a seguridad defensiva y administración de sistemas, por lo que su uso fuera de ese dominio no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-superuser-os
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
