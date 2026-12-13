# 0smanturgut/Dem-Bilge-9B-Instruct-TR

## Resumen

Dem-Bilge-9B-Instruct-TR es un ajuste fino (finetune) de tipo instruct/chat sobre el modelo base Bilge-9B-Base desarrollado por TÜBİTAK BİLGEM (el centro de investigación en tecnologías de la información y electrónica del consejo científico y tecnológico de Turquía). El ajuste lo publica el usuario independiente 0smanturgut y está orientado exclusivamente al turco, con datos de instrucción y conversación multi-turno. El modelo tiene 9.031.693.312 parámetros (unos 9,03 mil millones), sigue la estructura `Qwen3ForCausalLM` con 36 capas y una ventana de contexto de 40.960 tokens.

El modelo se distribuye en bf16 safetensors (11 fragmentos, 18 GB) para transformers y vLLM, y existe un repositorio GGUF paralelo con cuantización Q4_K_M de 5,5 GB para llama.cpp y Ollama. Usa formato de chat ChatML con etiquetas `<|im_start|>` y `<|im_end|>`, y la licencia es `bilge-community-1.0`, definida por el autor del modelo base. El autor declara explícitamente que no es una versión oficial de Bilge ni está afiliada a TÜBİTAK ni a TÜBİTAK BİLGEM.

Su relevancia es acotada pero clara: cubre el hueco de asistentes conversacionales abiertos en turco, un idioma con poca representación en modelos abiertos de 9B, y permite despliegue local tanto en GPU como en hardware de consumo mediante GGUF. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, y no publica benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, estructura `Qwen3ForCausalLM`, 36 capas |
| Parametros totales | 9.031.693.312 (9,03 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | bf16 (repo principal); Q4_K_M (repo GGUF) |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (categoría "other") |
| Formato de pesos | safetensors (bf16, 11 fragmentos, 18 GB); GGUF (Q4_K_M, 5,5 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar con la estructura de Qwen3, con 36 capas y 9,03 mil millones de parámetros. El modelo base es Bilge-9B-Base de TÜBİTAK BİLGEM, sobre el que se aplica un ajuste fino supervisado con datos de instrucción en turco y conversación multi-turno. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; tampoco documenta innovaciones arquitectónicas propias más allá de la estructura Qwen3 heredada.

El elemento diferencial del ajuste es la definición de una identidad ("Dem") y una plantilla de chat ChatML integrada en `tokenizer_config.json` y en `chat_template.jinja`, que transformers y vLLM consumen automáticamente. La plantilla aplica un mensaje de sistema por defecto cuando el usuario no proporciona uno. No hay información sobre decodificación especulativa, atención lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generación de texto conversacional en turco con identidad propia ("Dem") y conocimiento de su origen (ajuste de Osman Turgut sobre Bilge-9B-Base).
- Conversación multi-turno con plantilla ChatML y ventana de contexto de 40.960 tokens.
- Razonamiento aritmético básico: el ejemplo de la model card resuelve correctamente un cálculo de descuento porcentual paso a paso.
- Explicación didáctica: adapta el registro a audiencias infantiles (ejemplo de fotosíntesis para un niño de 10 años).
- Generación de código en Python con docstrings, ejemplos de uso y análisis de complejidad algorítmica.
- Reescritura de texto con cambio de registro: convierte una frase coloquial en un correo formal con estructura de asunto, saludo y despedida.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo "thinking" o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en turco: el modelo puede gestionar conversaciones multi-turno con hasta 40.960 tokens de contexto, suficiente para incorporar historial de tickets, políticas de la empresa y datos del cliente en el mismo prompt, y mantener coherencia a lo largo de la conversación.
- Generación de documentación y correos formales: como muestra el ejemplo de la model card, reescribe texto coloquial en registro formal con estructura de correo (asunto, saludo, cuerpo, despedida), útil para herramientas internas de comunicación corporativa en empresas turcas.
- Asistencia educativa: adapta explicaciones a distintos niveles (por ejemplo, explicar fotosíntesis a un niño de 10 años en tres frases), lo que lo hace adecuado para tutores virtuales o generación de material didáctico en turco.
- Generación de código auxiliar en Python: produce funciones con docstring, ejemplo de uso y comentario de complejidad, útil como asistente de programación integrado en editores o en pipelines de revisión de código para equipos que trabajan en turco.
- Despliegue local en hardware de consumo: la versión GGUF Q4_K_M de 5,5 GB permite ejecutar el modelo en portátiles y equipos sin GPU dedicada mediante llama.cpp u Ollama, útil para prototipos, demos offline y entornos con requisitos de privacidad.
- Servicio de inferencia compatible con OpenAI: mediante `vllm serve` con `--max-model-len 32768`, expone un endpoint `/v1/chat/completions`, lo que permite sustituir APIs comerciales en aplicaciones existentes sin cambiar el código cliente.
- Procesamiento de textos largos en turco: con 40.960 tokens de contexto puede resumir o extraer información de documentos extensos (contratos, informes) sin truncar, dentro de las limitaciones de un modelo de 9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos; solo presenta ejemplos cualitativos de conversación generados con la versión GGUF Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 20 GB (el autor indica "unos 20 GB de memoria GPU" para el repo principal de 18 GB).
- VRAM estimada para GGUF Q4_K_M: alrededor de 5,5 GB de pesos, más overhead de contexto; viable en GPUs de 8 GB.
- GPUs recomendadas: A100, H100 o L40S para bf16 con contexto completo; RTX 4090 (24 GB) para bf16; RTX 3060/4060 Ti (8-16 GB) para GGUF Q4_K_M.
- Cabe en GPU de consumo: sí, mediante la versión GGUF en GPUs de 8 GB o superiores; en bf16 requiere 24 GB o más.
- Opciones de despliegue: transformers (>=5) con accelerate, vLLM (`vllm serve` con `--max-model-len 32768`), llama.cpp y Ollama mediante el repo GGUF. El repo incluye `chat.py` (terminal) y `app.py` (Gradio en el puerto 7860).
- Latencia y throughput: no disponibles en la información proporcionada.
- Parámetros de muestreo recomendados por el autor: `temperature=0.6`, `top_p=0.9`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dem-Bilge-9B-Instruct-TR | 9,03B | 40.960 | tr | bilge-community-1.0 | HF (safetensors + GGUF) |
| Bilge-9B-Base (modelo base) | 9B (no confirmado en detalle) | no disponible | tr | bilge-community-1.0 | HF (BILGEM-AI) |
| Alternativas de 9B en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre Dem-Bilge-9B-Instruct-TR y otros modelos de la misma categoría. La comparación con el modelo base es estructural (el ajuste añade identidad y plantilla de chat), pero no se han publicado métricas que cuantifiquen la mejora.

## Limitaciones y advertencias

- Modelo monolingüe: solo declara soporte de turco; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en tareas estándar, lo que dificulta evaluar su idoneidad frente a alternativas.
- Riesgo de alucinación: como todo modelo de 9B sin verificación factual documentada, puede generar información incorrecta, especialmente en dominios especializados.
- Sesgos: no se documenta ningún análisis de sesgos; los datos de ajuste fino no se detallan, por lo que se desconocen sesgos de género, políticos o culturales presentes en el corpus turco.
- Licencia restrictiva potencial: `bilge-community-1.0` es una licencia "other" definida por el autor del modelo base; es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial, ya que las condiciones no se resumen en la model card.
- Falta de afiliación oficial: el autor declara explícitamente que el modelo no es una versión oficial de Bilge ni está respaldado por TÜBİTAK o TÜBİTAK BİLGEM, lo que puede afectar a su credibilidad en entornos institucionales.
- Adopción nula: cero descargas y cero likes en el momento de la consulta, sin comunidad que reporte problemas o validaciones independientes.
- Capacidades avanzadas no confirmadas: no hay información sobre tool calling, agentes, modo thinking ni multimodalidad; no debe asumirse su disponibilidad en producción.
- Contexto efectivo: aunque declara 40.960 tokens, el ejemplo de despliegue con vLLM usa `--max-model-len 32768`, lo que sugiere que el autor recomienda operar por debajo del máximo nominal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0smanturgut/Dem-Bilge-9B-Instruct-TR
- Versión GGUF: https://huggingface.co/0smanturgut/Dem-Bilge-9B-Instruct-TR-GGUF
- Repositorio GitHub (scripts y notas de versión): https://github.com/0smanturgut/Dem-Bilge-9B-Instruct-TR
- Modelo base Bilge-9B-Base (TÜBİTAK BİLGEM): https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
