# arturofierrop/qwen-3-1.7B-teleco-slm-GGUF

## Resumen

TelecoSLM es un modelo de lenguaje pequeño (SLM) especializado en Ingeniería de Telecomunicación, desarrollado por Arturo Fierro Pardo como Trabajo Fin de Grado en la Universidad CEU San Pablo. Se trata de un fine-tuning mediante LoRA del modelo base Qwen3 1.7B, entrenado sobre un corpus de 24.680 pares pregunta-respuesta en español que cubren 33 asignaturas del grado. El modelo se distribuye en formato GGUF cuantizado a Q4_K_M (~1,1 GB) y está diseñado para inferencia 100 % offline en dispositivos móviles Android y en PC con Windows mediante llama.cpp.

El modelo resuelve un problema concreto: ofrecer un asistente de estudio especializado que funcione sin conexión y sin enviar datos a la nube, algo crítico en entornos educativos con requisitos de privacidad o conectividad limitada. Con 1.720.574.976 parámetros totales y una ventana de contexto heredada de Qwen3 1.7B, el modelo prioriza la eficiencia en dispositivo frente a la escala.

Su relevancia actual radica en demostrar que un SLM de menos de 2.000 millones de parámetros, ajustado con datos de dominio construidos manualmente y cuantizado agresivamente, puede superar a modelos más grandes sin ajustar en tareas especializadas, con un rendimiento medido de 9,6 tokens/s en CPU de portátil sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con fine-tuning LoRA |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3 1.7B) |
| Tipos de cuantizacion | Q4_K_M (distribucion principal, ~1,1 GB); otras cuantizaciones GGUF no confirmadas |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3 1.7B, un transformer decoder-only de la familia Qwen3, y se ajusta mediante LoRA (Low-Rank Adaptation) sobre un corpus de 24.680 pares pregunta-respuesta en español. El corpus fue construido a mano a partir de apuntes propios, temarios oficiales y material docente de la titulación, cubriendo 33 asignaturas de los cursos 1.º a 4.º y optativas del grado en Ingeniería de Telecomunicación. Según la model card, ninguna pregunta ni respuesta fue generada con IA y la notación matemática se normalizó a LaTeX.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de la descripción temática, ni si se aplicaron etapas de RLHF o DPO adicionales. La innovación técnica destacable es la combinación de un corpus de dominio construido manualmente con una cuantización Q4_K_M que reduce el modelo a ~1,1 GB, permitiendo inferencia nativa en ARM64 (Android) y en llama-server (Windows). El modelo conserva el modo de razonamiento (thinking) de Qwen3, que puede desactivarse añadiendo `/no_think` al prompt.

## Capacidades

- Generación de texto conversacional en español e inglés, orientada a preguntas y respuestas técnicas de telecomunicación.
- Razonamiento técnico dentro del dominio de Ingeniería de Telecomunicación (señales, modulaciones, redes, electrónica, matemáticas aplicadas).
- Modo de razonamiento (thinking) heredado de Qwen3, desactivable mediante `/no_think` para respuestas directas.
- Soporte de notación matemática en LaTeX en las respuestas.
- Ejecución 100 % offline en dispositivo (Android ARM64 y Windows), sin dependencia de red.
- Compatibilidad con llama.cpp y Ollama para despliegue local.
- Capacidades multilingües limitadas a español e inglés, con optimización clara hacia el español.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistente de estudio offline para estudiantes de telecomunicación: el modelo responde preguntas del temario del grado sin conexión, lo que permite su uso en aulas, laboratorios o entornos sin red y evita enviar datos académicos a la nube.
- Aplicación móvil educativa: integrado en la app TelecoSLM para Android mediante llama.cpp nativo ARM64, ofrece consultas rápidas sobre asignaturas concretas con un modelo de ~1,1 GB que cabe en el almacenamiento de un móvil convencional.
- Repaso de conceptos matemáticos y de señal: al normalizar la notación a LaTeX, el modelo puede explicar modulaciones (por ejemplo QAM), transformadas o ecuaciones de teoría de comunicaciones con formato legible.
- Tutor de apoyo en escritorio sin GPU: con 9,6 tokens/s en CPU de portátil, es viable para sesiones de estudio interactivas en equipos sin acelerador gráfico.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente con llama-server o Ollama, no hay tráfico de datos hacia servicios externos, adecuado para instituciones con políticas estrictas de protección de datos.
- Base para fine-tunings de dominio en otros grados: el pipeline (LoRA sobre Qwen3 1.7B + cuantización GGUF) es reutilizable para construir asistentes especializados en otras titulaciones con corpus propios.
- Generación de material de repaso: el modelo puede producir explicaciones y resúmenes de conceptos del temario para complementar apuntes, siempre con revisión humana.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el corpus propio (7.699 observaciones por modelo), comparando 9 modelos de tres familias con BLEU, ROUGE-L, METEOR y BERTScore, con validación estadística mediante Friedman, post-hoc de Nemenyi, Wilcoxon y bootstrap:

| Modelo | ROUGE-L | BERTScore | BLEU |
|---|---|---|---|
| Qwen3 1.7B fine-tuned (este modelo) | 0,286 | 0,895 | 0,069 |
| Gemma 3 1B fine-tuned | 0,264 | 0,889 | 0,053 |
| Qwen3 1.7B base (sin ajustar) | 0,159 | 0,846 | 0,011 |
| Llama 3.2 1B fine-tuned | 0,146 | 0,859 | 0,020 |

Frente a su modelo base, el fine-tuning mejora el ROUGE-L un 80 % y multiplica el BLEU por seis. El modelo fine-tuned supera a todos los SLM sin ajustar evaluados. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

Rendimiento de inferencia y validación con usuarios:
- 9,6 tokens/s en CPU de portátil sin GPU.
- Beta de 14 días con 12 usuarios: valoraciones de 4,1 a 4,7 sobre 5 y un 88 % de recomendación.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo Q4_K_M ocupa ~1,1 GB y puede ejecutarse íntegramente en CPU y RAM del sistema.
- GPU recomendadas: no aplica para el caso de uso principal; cualquier GPU con suficiente memoria podría acelerar la inferencia vía llama.cpp, pero no se documentan requisitos específicos.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos ~1,5 GB de VRAM libre si se opta por aceleración, aunque el diseño objetivo es CPU.
- Cabe en dispositivo móvil: sí, en Android ARM64 mediante llama.cpp nativo, con ~1,1 GB de almacenamiento.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/arturofierrop/qwen-3-1.7B-teleco-slm-GGUF`), app Android TelecoSLM.
- Latencia y throughput: 9,6 tokens/s en CPU de portátil sin GPU (dato publicado). No se dispone de datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROUGE-L (corpus propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3 1.7B TelecoSLM (este modelo) | 1,72 B | no disponible | 0,286 | Apache 2.0 | GGUF en HF, app Android, Ollama |
| Gemma 3 1B TelecoSLM (fine-tuned) | ~1 B | no disponible | 0,264 | Apache 2.0 (segun model card enlazada) | GGUF en HF |
| Qwen3 1.7B base | 1,72 B | no disponible | 0,159 | Apache 2.0 | HF, amplia disponibilidad |
| Llama 3.2 1B fine-tuned | ~1 B | no disponible | 0,146 | Llama 3.2 Community License | HF |

La comparativa se limita al corpus propio del autor; no se dispone de resultados en benchmarks estándar que permitan comparación cruzada con alternativas generalistas.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado sobre el temario de un grado concreto; fuera de ese dominio el rendimiento cae de forma significativa.
- Riesgo de alucinación: como cualquier SLM, puede inventar datos o ecuaciones incorrectas; la model card lo describe explícitamente como herramienta de apoyo al estudio y no sustituto del material oficial.
- Sesgos: no se documentan análisis de sesgos en la información disponible; el corpus es de autoría única y podría reflejar sesgos de selección temática o de estilo.
- Limitaciones de idioma: optimizado para español; el inglés está soportado pero no es el foco del ajuste.
- Limitaciones de contexto: no se especifica la longitud de contexto efectiva tras el fine-tuning; se hereda la del modelo base Qwen3 1.7B, pero no se confirma en la información disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3 1.7B y de los datos de entrenamiento (apuntes y material docente) antes de un despliegue comercial.
- Validación limitada: la evaluación con usuarios se basa en una beta de 14 días con 12 participantes, muestra pequeña que limita la generalización de los resultados.
- Madurez: modelo con pocas descargas (13) y un único like en el momento de la consulta; ecosistema y soporte comunitario reducidos.

## Enlaces

- Hugging Face: https://huggingface.co/arturofierrop/qwen-3-1.7B-teleco-slm-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo hermano (Gemma 3 1B fine-tuned): https://huggingface.co/arturofierrop/gemma-3-1b-teleco-slm-GGUF
- App Android (Google Play): https://play.google.com/store/apps/details?id=com.telecoslm.app
- Código (app + pipelines): https://github.com/ArturoFierroPardo/TelecoSLM
