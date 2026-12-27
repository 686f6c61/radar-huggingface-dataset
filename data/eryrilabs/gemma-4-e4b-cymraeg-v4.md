# EryriLabs/gemma-4-e4b-cymraeg-v4

## Resumen
EryriLabs/gemma-4-e4b-cymraeg-v4 es un ajuste fino conversacional en galés (cymraeg) del modelo google/gemma-4-E4B-it, el modelo pequeño "effective 4B" de Google orientado a dispositivos de borde (móviles, portátiles, Raspberry Pi) y a funcionamiento sin conexión. Lo desarrolla EryriLabs, un proyecto centrado en IA en galés, y su objetivo es que el modelo hable galés natural (mutaciones correctas, registro ti/chi coherente, vocabulario idiomático) sin perder su competencia en inglés.

El modelo se entrena en dos etapas mediante LoRA: preentrenamiento continuado sobre texto plano en galés y posterior ajuste supervisado sobre instrucciones en galés. El repositorio contiene los pesos completos fusionados en bf16, listos para `from_pretrained`, además de los dos adaptadores LoRA producidos durante el entrenamiento.

Es relevante ahora porque demuestra que un modelo con arquitectura Gemma 4 de tipo multimodal (image-text-to-text en los tags) puede adaptarse a un idioma de recursos limitados con presupuesto de cómputo acotado y con datos abiertos del sector público galés, manteniendo compatibilidad comercial (Apache-2.0 en el modelo base y licencias abiertas en las fuentes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (model_type `gemma4`, clase `Gemma4ForConditionalGeneration`); ajuste fino mediante LoRA (r=128, alpha=32) sobre proyecciones q, k, v, o, gate, up, down y embeddings entrenados completos |
| Parametros totales | 6.9B según la model card (el alcance del recuento del Hub no está verificado; no se infiere tamaño de pesos ni VRAM a partir de él) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (secuencia de entrenamiento: 2048 tokens en la etapa CPT) |
| Tipos de cuantizacion | no disponible en este repositorio; existen builds GGUF en `EryriLabs/gemma-4-e4b-cymraeg-v4-GGUF` |
| Idiomas soportados | cy (galés), en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos completos fusionados en bf16); adaptadores LoRA; GGUF en repositorio separado |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-4-E4B-it, un transformer de la familia Gemma 4 con soporte de entrada de imagen y texto según los tags del Hub. El ajuste se realiza con LoRA con escalado rank-stabilised (rsLoRA), r=128, alpha=32 y dropout 0, aplicado a las proyecciones q, k, v, o, gate, up y down. Los embeddings `embed_tokens` se entrenan en su totalidad mediante `modules_to_save`, ya que `lm_head` está atado a esa matriz; en total se entrenan 950M de 6.9B parámetros (279M de LoRA más 671M de embeddings).

La etapa 1 (preentrenamiento continuado, CPT) se ejecuta sobre un corpus en galés de 85.269 documentos y 78.002.622 tokens, construido a partir de fuentes como fineweb-2 y varios conjuntos de techiaith (Universidad de Bangor): cardiff-university-tm-en-cy, llyw-cymru-cy-ogl, cofnodycynulliad_en-cy y banc-trawsgrifiadau-bangor. Por presupuesto de cómputo, se entrenan 43.835.392 tokens seleccionados como subconjunto aleatorio uniforme tras un shuffle global, de modo que el subconjunto sea representativo de todas las fuentes. La configuración incluye QLoRA con base en 4 bits, precisión bf16, longitud de secuencia 2048, learning rate 1e-4 para LoRA y 1e-5 para la matriz de embeddings (grupos de optimizador separados), scheduler coseno con 2% de warmup, 668 pasos y 1 época, con un throughput medido de 6.100 tokens/s y 48,2 GB de VRAM pico en la GPU de entrenamiento.

La etapa 2 (SFT) se realiza sobre 19.443 instrucciones en galés; la model card describe el comienzo de este bloque pero los detalles completos no aparecen en la información disponible. Parte de los datos de instrucción procede de una fuente con copyright de la Corona bajo Open Government Licence v3.0, relacionada con concienciación sobre fraude. La model card recomienda explícitamente mantener el canal de "thinking" desactivado (`enable_thinking=False`, etiquetas think), ya que con el thinking activado algunos clientes agotan el presupuesto de tokens razonando y devuelven una respuesta vacía.

## Capacidades
- Generación de texto en galés e inglés, con respuesta en el idioma del usuario.
- Galés natural con mutaciones consonánticas correctas, registro ti/chi consistente y vocabulario idiomático.
- Conversación multi-turno y respuesta a preguntas.
- Redacción y borradores de documentos en galés e inglés.
- Capacidad multimodal de imagen a texto heredada de Gemma 4 E4B (tags `image-text-to-text` y clase `Gemma4ForConditionalGeneration`).
- Canal de pensamiento opcional ("thinking"), aunque el modelo se entrenó y evaluó con thinking desactivado.
- Soporte de plantilla de chat con `apply_chat_template`.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible`) y con text-generation-inference.
- No se detalla en la información disponible si conserva capacidades de tool calling o agentes del modelo base.

## Casos de uso
- Conversación y soporte al público en galés: el modelo mantiene registro formal o informal coherente (ti/chi) y responde en el idioma del usuario, apto para asistentes de organismos con obligaciones de servicio en galés.
- Despliegue en dispositivos de borde: los builds GGUF funcionan en llama.cpp y LM Studio con 5 a 9 GB de memoria, lo que permite asistentes locales en portátiles, Raspberry Pi de gama alta y equipos sin conexión.
- Redacción de comunicaciones bilingües: creación de borradores y avisos compartidos en galés e inglés en un mismo flujo de trabajo, útil en administración y educación.
- Preguntas frecuentes y atención en puntos de información: el modelo puede responder sobre temas generales con datos suministrados en el contexto; para hechos sensibles, la model card recomienda obtenerlos por prompt de sistema o recuperación en lugar de confiar en la memoria del modelo.
- Concienciación sobre fraude en galés: módulo de preguntas y respuestas sobre fraude pensado para entornos de servicio público, siempre que los números de contacto, nombres de organizaciones y rutas de denuncia se inyecten desde el contexto.
- Práctica y aprendizaje del idioma: generación de textos y conversaciones de ejemplo con mutaciones correctas para aprendices, con revisión humana en usos que impliquen riesgo.
- Evaluación experimental de adaptación lingüística: el repositorio y el data card permiten reproducir el pipeline LoRA (CPT + SFT) como referencia para otros idiomas de bajos recursos.
- Prototipado con integración en transformers: los pesos fusionados bf16 cargan directamente con `from_pretrained` y `device_map="auto"`, útil para pruebas de inferencia sin paso de fusión de adaptadores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

Únicamente hay datos operativos del entrenamiento: throughput de 6.100 tokens/s y 48,2 GB de VRAM pico en la GPU usada para la etapa CPT, y un conjunto de parámetros de muestreo recomendados (temperatura 0.3, top_p 0.9, min_p 0.05, repeat_penalty 1.05).

## Requisitos de hardware
- VRAM para inferencia: la model card indica 5 a 9 GB de memoria para los builds GGUF en llama.cpp y LM Studio; no se especifica el tamaño concreto de cada cuantización ni la VRAM exacta de los pesos bf16 fundidos.
- GPUs recomendadas: no disponible; la model card no lista GPU concretas (A100, H100, RTX 4090, etc.).
- GPU de consumo: el rango de 5-9 GB de memoria de los GGUF permite ejecución en tarjetas de consumo con 8-12 GB de VRAM, así como en portátiles y placas tipo Raspberry Pi con memoria compartida; específicamente no se indica qué modelos de GPU están validados.
- Opciones de despliegue: transformers (>= 5.15) con `Gemma4ForConditionalGeneration`; llama.cpp; LM Studio; text-generation-inference (tag); Hugging Face endpoints (`endpoints_compatible`).
- Clase de carga correcta: es obligatorio cargar con `Gemma4ForConditionalGeneration` (model_type `gemma4`), no con la clase unificada `Gemma4Unified...` del 12B; usar la clase equivocada no lanza error, descarta tensores y devuelve un modelo parcialmente aleatorio con texto fluido pero incorrecto. Conviene revisar las claves ausentes o inesperadas al cargar.
- Latencia y throughput: solo se conoce el throughput de entrenamiento (6.100 tokens/s); no se publican cifras de latencia ni de decode throughput en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| EryriLabs/gemma-4-e4b-cymraeg-v4 | 6.9B (LoRA sobre E4B) | cy, en | no disponible | apache-2.0 | Ajuste conversacional en galés, despliegue GGUF en 5-9 GB |
| google/gemma-4-E4B-it | E4B (modelo base) | no disponible en la información | no disponible | apache-2.0 | Base multimodal; galés no garantizado frente al ajuste específico |
| EryriLabs/gemma-4-e4b-cymraeg-v4-GGUF | no disponible | cy, en | no disponible | no disponible | Builds cuantizados del mismo modelo para borde |
| Otros ajustes galés de tamaño similar | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

No hay datos de rendimiento comparativo en la información disponible; la comparación se limita a características publicadas.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos concretos, pero el corpus de CPT procede de fuentes públicas galesas (fineweb-2, techiaith, sector público) y puede heredar sus sesgos de cobertura y estilo.
- Riesgo de alucinación: la model card advierte explícitamente de que los datos sobre fraude (números de contacto, organizaciones, rutas de denuncia) no deben confiarse a la memoria del modelo, sino suministrarse por prompt de sistema o recuperación. No se publican tasas de alucinación.
- Contexto e idioma: soporte centrado en cy y en; no se detalla longitud de contexto y la secuencia de entrenamiento CPT es de 2048 tokens. No apto para traducción automática con riesgo del mundo real ni para asesoría legal, médica o financiera.
- Licencia: Apache-2.0 permite uso comercial; las fuentes de entrenamiento tienen licencias comerciales (ODC-By 1.0, CC-BY-4.0, OGL v3, CC0). Para la parte de datos de instrucción con Open Government Licence v3.0, se deben reproducir las atribuciones correspondientes; el detalle está en `DATA-CARD-v4.md`.
- Riesgo técnico de carga: transformers anteriores a 5.15 no reconocen el model_type `gemma4`; cargar con la clase unificada del 12B produce silenciosamente un modelo parcialmente aleatorio.
- Modo de pensamiento: si el cliente deja activado el canal de "thinking", el modelo puede consumir el presupuesto de tokens razonando y devolver respuesta vacía; se recomienda `enable_thinking=False`. La clasificación en Hugging Face no está verificada.
- Recomendaciones de muestreo: temperatura 0.3, top_p 0.9, min_p 0.05, repeat_penalty 1.05; no está justificada la variación de esos valores en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/EryriLabs/gemma-4-e4b-cymraeg-v4
- Builds GGUF: https://huggingface.co/EryriLabs/gemma-4-e4b-cymraeg-v4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Web de EryriLabs: https://asiant.ai/
- Datasets citados: HuggingFaceFW/fineweb-2, techiaith/cardiff-university-tm-en-cy, techiaith/llyw-cymru-cy-ogl, techiaith/cofnodycynulliad_en-cy, techiaith/banc-trawsgrifiadau-bangor
- Documentación interna del repositorio: `DATA-CARD-v4.md`, `corpus_report.json`, `README-stopthinkfraud.md`
