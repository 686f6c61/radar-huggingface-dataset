# apptotech/apptotech-Bilge-9B-Instruct-TR

## Resumen

apptotech-Bilge-9B-Instruct-TR es un modelo de lenguaje de 9.031.693.312 parámetros, derivado mediante ajuste fino con LoRA (adaptador fusionado en los pesos) sobre el modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. Lo publica el usuario apptotech y está orientado a conversación, resumen de texto y seguimiento de instrucciones en turco, con soporte secundario de inglés. Su arquitectura es de tipo transformer (etiqueta `qwen3` en el Hub), con pesos en formato safetensors y una licencia comunitaria propia, `bilge-community-1.0`.

El objetivo declarado de la versión v1.1-alpha es reducir las alucinaciones sobre información factual de la propia organización apptotech (cargo, dirección, productos, hubs, enlaces) y conseguir que el modelo responda "no lo sé" cuando no dispone del dato, en lugar de inventarlo. El autor reporta 85 aciertos sobre 87 preguntas en una prueba de conocimiento institucional, con dos errores conocidos y un límite de memorización.

Es relevante ahora porque ejemplifica el ecosistema de modelos soberanos en turco impulsado desde instituciones públicas (TÜBİTAK BİLGEM) y reutilizado por terceros mediante ajuste fino comunitario. No obstante, el propio autor lo etiqueta como versión alpha de investigación y desaconseja su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `qwen3` en el Hub; detalles internos no disponibles) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos publicados están en BF16; el autor menciona que el archivo de pesos ocupa 18,06 GB) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | `bilge-community-1.0` (licencia comunitaria Bilge; enlace en la model card) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un modelo base de 9.031.693.312 parámetros de TÜBİTAK BİLGEM. Sobre él, apptotech realizó un ajuste fino con LoRA orientado a instrucciones y conversación en turco, y posteriormente fusionó el adaptador con los pesos base para distribuir un único paquete ejecutable. La model card indica que la plantilla de chat es ChatML, que el modo de razonamiento está desactivado y que el token de fin de secuencia es `<|im_end|>` con identificador 1 (de ahí `eos_token_id=[1]` en Transformers y `stop_token_ids=[1]` en vLLM).

El entrenamiento de la versión v1.1-alpha se centró en datos factuales de apptotech extraídos de páginas públicas de apptotech.com, con el fin de corregir las invenciones detectadas en v1-alpha. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset, ni de si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y conversación multi-turno en turco, con soporte de inglés.
- Seguimiento de instrucciones: la model card muestra la conversión de notas de reunión en listas de tareas con responsable y día asignados.
- Resumen de texto (capacidad declarada en la descripción del modelo).
- Respuesta factual sobre la organización apptotech con comportamiento de abstención ("no lo sé") ante preguntas fuera de su conocimiento, según el autor.
- Plantilla de chat ChatML con modo de razonamiento desactivado (no hay etiquetas think activas).
- Compatibilidad con text-generation-inference y endpoints compatibles (según las etiquetas del Hub).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo está ajustado para instrucciones y conversación en turco, por lo que puede gestionar diálogos multi-turno en ese idioma con la plantilla ChatML indicada por el autor.
- Resumen y extracción de tareas de notas de reunión: la propia model card demuestra la conversión de una nota en elementos de acción con responsable y fecha, un caso directamente aplicable a herramientas internas de productividad.
- Base para prototipos de investigación en PLN turco: al ser un modelo abierto de 9B con licencia comunitaria, sirve para experimentar con ajuste fino adicional o evaluación comparativa en turco.
- Chatbot de información institucional para organizaciones que quieran replicar el enfoque de "responder o abstenerse": el autor documenta el método de ajuste sobre datos factuales públicos para reducir alucinaciones en preguntas de dominio.
- Evaluación académica de modelos soberanos: permite estudiar el rendimiento de la familia Bilge-9B tras un ajuste LoRA fusionado y comparar con el modelo base.
- Despliegue experimental con vLLM o Transformers en entornos de laboratorio: el autor proporciona ejemplos de servidor vLLM local y de inferencia con `AutoModelForCausalLM`, adecuados para pruebas de concepto.
- No se recomienda su uso en producción: el autor lo etiqueta explícitamente como versión alpha de investigación y ensayo.

## Benchmarks y rendimiento

La model card solo reporta una prueba interna de conocimiento institucional: 85 respuestas correctas de 87 preguntas sobre datos de apptotech, con dos errores conocidos y un límite de memorización. El autor indica además que las pruebas de capacidades generales no se volvieron a ejecutar en esta versión. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Prueba | Resultado | Notas |
|---|---|---|
| Conocimiento institucional apptotech | 85/87 correctas | Prueba interna del autor; dos errores conocidos |
| Benchmarks generales | No disponible | No reejecutados en v1.1-alpha según la model card |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el archivo de pesos ocupa 18,06 GB, por lo que se necesita al menos esa cantidad más memoria para entradas, respuestas y concurrencia; en la práctica, alrededor de 20-24 GB o más según longitud de contexto y número de peticiones simultáneas.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de pesos, encajan GPU de 24 GB o más (por ejemplo, clase RTX 4090/A6000) en BF16, y GPU de centro de datos (A100, H100) para mayor concurrencia.
- GPU de consumo: cabe en tarjetas de 24 GB en BF16; en tarjetas de 16 GB o menos sería necesario cuantizar, aunque el autor no publica versiones cuantizadas.
- Opciones de despliegue: Transformers (ejemplo oficial con `dtype="bfloat16"` y `device_map="auto"`), vLLM (ejemplo oficial con `vllm serve`) y text-generation-inference (etiqueta del Hub). No se mencionan llama.cpp, Ollama ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| apptotech-Bilge-9B-Instruct-TR | 9,03B | No disponible | tr, en | bilge-community-1.0 | Ajuste LoRA fusionado sobre Bilge-9B-base; alpha de investigación |
| BILGEM-AI/Bilge-9B-base | 9,03B (según modelo derivado) | No disponible | No disponible | No disponible | Modelo base de TÜBİTAK BİLGEM del que deriva este |
| Otras alternativas de 9B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Versión alpha de investigación: el autor indica explícitamente que no debe usarse en producción.
- Alucinaciones: aunque v1.1-alpha reduce las invenciones sobre apptotech, persisten dos errores conocidos en la prueba institucional y un límite de memorización documentado por el autor.
- Pruebas generales no reejecutadas: las evaluaciones de capacidades generales no se volvieron a correr en esta versión, por lo que su rendimiento fuera del dominio institucional es incierto.
- Cobertura lingüística limitada a turco e inglés; no se documenta soporte de otros idiomas, incluido el español.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificarlo.
- Licencia `bilge-community-1.0`: es una licencia comunitaria con condiciones propias; hay que revisar el texto enlazado antes de cualquier uso comercial.
- No es un modelo oficial de TÜBİTAK ni de TÜBİTAK BİLGEM: el autor declara que no está aprobado, probado, certificado ni respaldado por dichas instituciones, y que sus salidas no representan su opinión.
- Sin cuantizaciones publicadas: no hay versiones GGUF ni cuantizadas en la información disponible, lo que limita el despliegue en hardware modesto.
- Modo de razonamiento desactivado: no hay etiquetas think activas, por lo que no se espera un modo de razonamiento explícito.

## Enlaces

- Hugging Face: https://huggingface.co/apptotech/apptotech-Bilge-9B-Instruct-TR
- Archivos del repositorio: https://huggingface.co/apptotech/AppToTech-Bilge-9B-Instruct-TR/tree/main
- Licencia: https://huggingface.co/apptotech/AppToTech-Bilge-9B-Instruct-TR/blob/main/LICENSE
- Licencia Bilge: https://bilge.gov.tr/license
- NOTICE: https://huggingface.co/apptotech/AppToTech-Bilge-9B-Instruct-TR/blob/main/NOTICE
- Fuentes de datos: https://huggingface.co/apptotech/AppToTech-Bilge-9B-Instruct-TR/blob/main/DATA_SOURCES.md
- Model card técnica: https://huggingface.co/apptotech/AppToTech-Bilge-9B-Instruct-TR/blob/main/MODEL_CARD.md
- Discusiones y feedback: https://huggingface.co/apptotech/AppToTech-Bilge-9B-Instruct-TR/discussions
- Etiqueta v1.1-alpha: https://huggingface.co/apptotech/AppToTech-Bilge-9B-Instruct-TR/tree/v1.1-alpha
- Etiqueta v1.0-alpha: https://huggingface.co/apptotech/AppToTech-Bilge-9B-Instruct-TR/tree/v1.0-alpha
- Modelo base: BILGEM-AI/Bilge-9B-base (referenciado en los metadatos del Hub)
