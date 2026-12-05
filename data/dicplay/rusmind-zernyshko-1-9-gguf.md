# DICPlay/RusMind-Zernyshko-1.9-GGUF

## Resumen

RusMind Зёрнышко 1.9 es un modelo de lenguaje de 83 millones de parámetros desarrollado por DICPlay, entrenado desde cero con tokenizador propio y orientado específicamente al idioma ruso. Forma parte de la familia RusMind, una línea de modelos de distintos tamaños (desde este "Зёрнышко" hasta "Знание"), y se distribuye principalmente en formato GGUF para su ejecución local en llama.cpp, LM Studio u Ollama. Su reducido tamaño (unos 167 MB en F16) permite inferencia completamente offline en portátiles e incluso teléfonos.

El modelo emplea una arquitectura transformer de 10 capas con dimensión oculta de 768 y una ventana de contexto de 1024 tokens, con formato de diálogo ChatML. Su entrenamiento se realizó en tres etapas: primero con 310 millones de tokens de web rusa filtrada mediante un pipeline propio de detección de publicidad y spam, después con datos de diálogo y finalmente con una fase de refuerzo de conocimiento sobre Rusia. Destaca por su capacidad declarada de memoria conversacional (8 de 8 en el test propio del autor) y por mejoras en puntuación y corrección ortográfica respecto a la versión 1.6.

Su relevancia actual radica en ser un ejemplo de modelo "from scratch" de muy bajo coste computacional, especializado en ruso y ejecutable en hardware de consumo, lo que lo hace útil para tareas ligeras de conversación, corrección de texto y prototipado en entornos con recursos limitados. La licencia es propia (RusMind License) y restringe el uso comercial sin contrato escrito.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (10 capas, dimensión 768) |
| Parámetros totales | 83.083.008 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | F16 (único archivo publicado) |
| Idiomas soportados | Ruso (ru) |
| Licencia | RusMind License (DICPlay) |
| Formato de pesos | GGUF (F16); safetensors en repo separado |
| Formato de diálogo | ChatML |
| Tamaño del repositorio | 0,2 GB |
| Archivo principal | RusMind-Zernyshko-1.9-F16.gguf (167 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 10 capas con anchura de 768, entrenado íntegramente desde cero con un tokenizador propio diseñado para ruso. No se trata de un fine-tuning sobre una base existente, sino de un entrenamiento completo, lo que explica su tamaño reducido y su especialización idiomática. La información disponible no detalla el número de cabezas de atención ni otros hiperparámetros internos.

El entrenamiento se estructuró en tres fases: (1) preentrenamiento con 310 millones de tokens de web en ruso, filtrados mediante un sistema propio de eliminación de publicidad y spam; (2) una fase de ajuste con datos conversacionales; y (3) una etapa final de refuerzo de conocimiento sobre historia y cultura de Rusia. La model card no especifica si se emplearon técnicas de RLHF o DPO, ni el volumen exacto de datos de las fases de diálogo y refuerzo. Tampoco se documentan innovaciones arquitectónicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en ruso con formato ChatML.
- Memoria conversacional: retiene datos como nombre, ciudad, edad o nombre de mascota mencionados en el chat (8 de 8 en el test propio del autor).
- Conocimiento factual sobre Rusia: historia, cultura y símbolos nacionales (12 de 12 en el test propio).
- Corrección ortográfica y de puntuación en textos rusos (mejora respecto a la versión 1.6 en las métricas SAGE).
- Razonamiento básico y comprensión de situaciones cotidianas y chistes (métricas NewReasoning y LIMUR de MERA 2.0).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al ruso según la metadata del modelo.

## Casos de uso

- Asistente conversacional ligero en ruso: puede gestionar diálogos multi-turno dentro de su ventana de 1024 tokens y recordar datos personales del usuario, adecuado para chatbots de acompañamiento o demos.
- Corrección ortográfica y de puntuación: útil como paso de postprocesado en pipelines de redacción en ruso, con métricas SAGE que muestran mejora frente a la versión anterior.
- Prototipado offline en dispositivos de bajos recursos: al ocupar 167 MB en F16, puede desplegarse en portátiles y teléfonos sin conexión, ideal para pruebas de concepto y entornos sin red.
- Aplicaciones educativas sobre cultura rusa: su fase de refuerzo de conocimiento permite responder preguntas básicas de historia y tradiciones (Maslenitsa, símbolos nacionales, etc.).
- Filtrado y generación de texto en herramientas de escritorio: integrable en LM Studio o llama.cpp para tareas de autocompletado o reescritura en ruso.
- Evaluación e investigación de modelos pequeños: sirve como referencia para estudiar el rendimiento de modelos "from scratch" de menos de 100 M de parámetros en tareas MERA 2.0.
- Base para fine-tuning experimental: su reducido tamaño facilita experimentos de ajuste en una sola GPU de consumo, siempre que se respete la licencia.

## Benchmarks y rendimiento

| Benchmark | RusMind Зёрнышко 1.9 | Referencia |
|---|---|---|
| MERA 2.0 (global) | 0,048 | SmolLM-3B (36× mayor): nivel comparable según el autor |
| MERA 2.0 NewReasoning (lógica) | 0,12–0,13 | no disponible |
| MERA 2.0 LIMUR (comprensión cotidiana) | 0,21–0,22 | no disponible |
| SAGE puntuación | 0,34 | Зёрнышко 1.6: 0,27 |
| SAGE ortografía | 0,10–0,15 | Зёрнышко 1.6: 0,06 |
| Test de memoria del autor | 8/8 | no disponible |
| Test de conocimiento de Rusia | 12/12 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores proceden de la model card y de tests propios del autor, por lo que deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en F16 (167 MB de pesos más overhead de contexto y runtime); en la práctica cabe en cualquier GPU con 1–2 GB libres.
- GPU recomendadas: cualquier GPU de consumo (GTX 1050, RTX 3050, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU de consumo y en teléfonos; también funciona en CPU sin GPU dedicada.
- Opciones de despliegue: llama.cpp (`llama-cli -hf DICPlay/RusMind-Zernyshko-1.9-GGUF -cnv`), Ollama (`ollama run hf.co/DICPlay/RusMind-Zernyshko-1.9-GGUF`), LM Studio (búsqueda "RusMind Zernyshko") y Transformers con los pesos safetensors del repo `DICPlay/RusMind-Zernyshko-1.9`.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera muy baja latencia en hardware moderno, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| RusMind Зёрнышко 1.9 | 83 M | 1024 | Ruso | RusMind License (uso comercial restringido) | GGUF, safetensors |
| SmolLM-3B | 3 B | no disponible | Multilingüe | no disponible | safetensors, GGUF |
| RusMind Зёрнышко 1.6 | no disponible | no disponible | Ruso | RusMind License | GGUF |

El autor compara su modelo con SmolLM-3B (36 veces mayor) en MERA 2.0, situándose a un nivel similar en la puntuación global (0,048). La comparación con Зёрнышко 1.6 muestra mejoras en puntuación (0,34 frente a 0,27) y ortografía (0,10–0,15 frente a 0,06). No se dispone de datos de otros modelos pequeños especializados en ruso para una comparación más amplia.

## Limitaciones y advertencias

- Ventana de contexto muy corta (1024 tokens), insuficiente para documentos largos o conversaciones extensas.
- Especializado exclusivamente en ruso; no se garantiza un rendimiento aceptable en otros idiomas.
- Riesgo elevado de alucinación en temas fuera de su dominio, dado su tamaño y volumen de entrenamiento (310 M de tokens de preentrenamiento).
- Sesgos potenciales derivados de la web rusa utilizada y de la fase de refuerzo de conocimiento sobre Rusia, que puede introducir una orientación temática concreta.
- Licencia restrictiva: uso comercial, reventa, distribución de versiones modificadas e integración en productos requieren contrato escrito con DICPlay; el uso personal, no comercial, de investigación y evaluación es gratuito.
- Los benchmarks publicados son tests propios del autor y métricas MERA 2.0, no comparables directamente con evaluaciones estándar internacionales.
- No se documentan capacidades de tool calling, agentes ni multimodalidad, por lo que no es adecuado para pipelines que las requieran.
- Modelo distribuido "tal cual", sin garantías; conviene validar su comportamiento en producción antes de desplegarlo.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/DICPlay/RusMind-Zernyshko-1.9-GGUF
- Hugging Face (safetensors): https://huggingface.co/DICPlay/RusMind-Zernyshko-1.9
- Archivo F16 GGUF: https://huggingface.co/DICPlay/RusMind-Zernyshko-1.9-GGUF/blob/main/RusMind-Zernyshko-1.9-F16.gguf
- Licencia: https://huggingface.co/DICPlay/RusMind-Zernyshko-1.9-GGUF/blob/main/LICENSE
- Contacto Telegram: https://t.me/DanKirillin
- Contacto MAX: https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
- Modelo siguiente en la familia (Зёрнышко 2.0.1): https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Familia RusMind (Малыш 4.7): https://huggingface.co/DICPlay/RusMind-Malysh-4.7
- Familia RusMind (Моментум): https://huggingface.co/DICPlay/RusMind-Momentum
- Familia RusMind (Вспышка): https://huggingface.co/DICPlay/RusMind-Vspyshka
- Familia RusMind (Сокол 4.7): https://huggingface.co/DICPlay/RusMind-Sokol-4.7
- Familia RusMind (Знание): https://huggingface.co/DICPlay/RusMind-Znanie
