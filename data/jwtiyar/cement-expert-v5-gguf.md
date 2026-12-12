# jwtiyar/cement-expert-v5-gguf

## Resumen

cement-expert-v5-gguf es un modelo de lenguaje especializado en ingeniería del cemento, derivado de Qwen/Qwen3-8B mediante un proceso de ajuste fino en dos etapas (SFT con QLoRA de 4 bits y GRPO multi-tarea). Lo desarrolla jwtiyar como proyecto personal de formación e investigación, y su objetivo es demostrar hasta dónde puede llegar un modelo abierto de 8B ejecutable en local cuando se combina con herramientas deterministas de química y recuperación documental (RAG).

El modelo resuelve el problema de la respuesta fiable en un dominio técnico muy concreto: análisis de clínker, cálculo de fases Bogue, control de calidad de laboratorio (Lab-QC) y consulta de normas ASTM y BS EN. Para ello se apoya en un enrutador externo (`cement_router.py`) que combina un motor de física-química (`physics.py`), una tabla de estándares verificada y búsqueda BM25 sobre manuales.

Es relevante porque muestra un patrón práctico de despliegue: un modelo compacto cuantizado en GGUF Q4_K_M (5,0 GB) que cabe en GPU de consumo y se distribuye vía Ollama, con énfasis en salidas JSON estructuradas para invocación de herramientas y en la detección de anomalías en datos de laboratorio. La versión publicada en este repositorio es la v5, aunque la model card describe principalmente el comportamiento de la v7.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos de uso emplean `num_ctx` de 8192) |
| Tipos de cuantizacion | GGUF Q4_K_M (publicado); el entrenamiento usa QLoRA de 4 bits |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 14,7 GB; el archivo Q4_K_M ocupa 5,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de 8,19 mil millones de parámetros. El ajuste se realiza en dos etapas sobre la variante `unsloth/Qwen3-8B-unsloth-bnb-4bit`: primero un SFT multi-tarea con QLoRA de 4 bits y después un GRPO multi-tarea con recompensas deterministas basadas en el cálculo de clínker, la auditoría de Lab-QC y el anclaje a recuperación documental (RAG). El entrenamiento se ejecutó en Kaggle con GPU T4 x2.

La innovación principal no está en la arquitectura del modelo, sino en el pipeline que lo rodea: las respuestas se validan contra `physics.py` (cálculo de LSF, SM, AM, fases Bogue, fase líquida y resolución de mezclas crudas 4x4) y contra una tabla de estándares ASTM/BS EN. El SFT incluye 300 ejemplos compactos de JSON de una sola línea para `rawmix_solve`. La exportación final se hace a GGUF Q4_K_M para su uso con Ollama.

## Capacidades

- Generación de texto técnico en el dominio de la ingeniería del cemento (clínker, cementos, normas ASTM y BS EN).
- Razonamiento químico asistido por herramientas: estructura llamadas JSON a `physics.py` para LSF, SM, AM, fases Bogue, fase líquida y resolución de mezclas crudas.
- Tool calling / function calling con salida JSON válida y ejecución fiable de herramientas (según los benchmarks declarados).
- Detección de anomalías en control de calidad de laboratorio: inversiones de resistencia (2D >= 28D), balances de masa de óxidos imposibles, fases Bogue negativas o contradicciones entre Blaine y %R,80.
- Respuestas ancladas con citas en línea `[1]`/`[2]` sobre extractos pegados, informes de laboratorio y fragmentos de manual.
- Estabilidad: sin fugas de etiquetas think ni bucles de repetición según la model card.
- Capacidades multilingües: solo inglés declarado.
- No se declaran capacidades de visión ni audio.

## Casos de uso

- Control de calidad en planta de cemento: el modelo puede auditar registros de laboratorio y marcar muestras sospechosas (inversiones de resistencia, balances de óxidos imposibles) como alertas de doble comprobación, integrándose en el flujo de validación antes de liberar un lote.
- Cálculo de fases Bogue y parámetros de mezcla: mediante invocación estructurada a `physics.py`, extrae los óxidos de un análisis y devuelve JSON con LSF, SM, AM y fases, lo que reduce errores de aritmética mental en un modelo de 8B.
- Resolución de mezclas crudas (rawmix): con `rawmix_solve` y JSON compacto de una línea, calcula proporciones de hasta cuatro materiales a partir de sus composiciones, útil para ajustes de dosificación en molienda.
- Consulta de normas técnicas: con el enrutador BM25 y la tabla de estándares, responde preguntas cerradas sobre límites ASTM C150 o BS EN (por ejemplo, contenido máximo de C3A para cemento Tipo V) con citas verificables.
- Asistente de formación para ingenieros junior: responde dudas de química del cemento ancladas a manuales y extractos, con citas en línea que permiten al usuario comprobar la fuente.
- Extracción de datos de informes de laboratorio: convierte texto libre con composiciones de clínker en JSON estructurado listo para bases de datos o pipelines de analítica, usando decodificación JSON restringida.
- Despliegue local en planta o entorno sin conectividad: el GGUF Q4_K_M de 5,0 GB se ejecuta con Ollama en una estación de trabajo, sin depender de servicios en la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto custom `cement-llm-trainer-eval-v7`; no verificados de forma independiente):

| Suite | Metrica | Valor |
|---|---|---|
| Suite 3 - Tool-Math | JSON valido (accuracy) | 100 % |
| Suite 3 - Tool-Math | Ejecucion de herramienta (accuracy) | 100 % |
| Suite 3 - Tool-Math | Precision exacta de campos (accuracy) | 96,1 % |
| Suite 4 - Lab-QC | Deteccion de anomalias (accuracy) | 84 % |
| Suite 4 - Lab-QC | F1 | 0,900 |

Datos adicionales citados en la model card para la version v7: deteccion del 100 % de anomalias reales (18/18) con TNR del 42,9 % (4 de 7 registros limpios sobre-marcados), respuestas ancladas con 50,0 % de aprobados y 87,5 % de citas correctas, y 8/8 en estabilidad. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5-6 GB para el GGUF Q4_K_M (archivo de 5,0 GB) mas overhead de contexto; con `num_ctx` de 8192 el consumo sube de forma moderada.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); en profesional, A100 o H100 sobran para este tamano.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB en adelante con la cuantizacion Q4_K_M.
- Opciones de despliegue: Ollama (formato nativo del autor, `jwtiyar/cement-expert:v7`), llama.cpp / llama-cpp-python (ejemplo en Kaggle/Colab), y otros runners compatibles con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card recomienda `temperature: 0.0`, `num_predict: 1024` y `format: json` para reducir latencia y evitar truncamientos en payloads de `rawmix_solve`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cement-expert-v5-gguf (este) | 8,19 B | no disponible | Cemento, quimica, Lab-QC | apache-2.0 | HF + Ollama |
| Qwen/Qwen3-8B (base) | 8,19 B | no disponible | Proposito general | apache-2.0 | HF |
| Modelos 7-8B generalistas (p. ej. Llama 3.1 8B, Mistral 7B) | 7-8 B | 32k-128k segun modelo | Proposito general | licencias variables | HF + Ollama |

La comparacion relevante es con el modelo base: cement-expert hereda el tamano y la licencia de Qwen3-8B y anade especializacion de dominio a costa de perder capacidades generales y multilingues. Frente a modelos generalistas de 7-8B, su ventaja esta en la fiabilidad del JSON de herramientas y en la deteccion de anomalias de laboratorio, no en conocimiento general. No hay datos de benchmarks comparativos cruzados en la informacion disponible.

## Limitaciones y advertencias

- Proyecto personal de hobby: no hay garantia de mantenimiento, soporte ni validacion independiente de los benchmarks.
- El modelo es de dominio estrecho (cemento y quimica asociada); su rendimiento fuera de ese ambito sera inferior al de Qwen3-8B base.
- Solo ingles declarado: no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion en preguntas de normas o matematicas sin herramientas: la propia model card recomienda usar `physics.py` y `cement_router.py` porque un 8B aislado puede fallar en aritmetica de cuatro oxidos para C2S.
- La deteccion de anomalias sobre-marca registros limpios (TNR 42,9 % en v7): una alerta ANOMALY debe tratarse como "revisar esta muestra", no como veredicto.
- Requiere configuracion especifica en Ollama: desactivar el modo thinking (`"think": false`) y usar `format: json` y `num_predict: 1024`; sin ello, `message.content` puede volver vacio o truncarse.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar las respuestas contra fuentes normativas oficiales antes de usarlas en produccion.
- La ficha corresponde al repositorio v5, mientras que la model card describe principalmente la v7; los datos de comportamiento pueden no coincidir exactamente con los pesos publicados aqui.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/jwtiyar/cement-expert-v5-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante de entrenamiento Unsloth: https://huggingface.co/unsloth/Qwen3-8B-unsloth-bnb-4bit
- Repositorio GGUF v7 citado en la model card: https://huggingface.co/jwtiyar/cement-expert-v7-gguf
- Registro Ollama: https://ollama.com/jwtiyar/cement-expert:v7
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada.
