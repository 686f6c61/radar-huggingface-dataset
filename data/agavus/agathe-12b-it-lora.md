# Agavus/agathe-12b-it-lora

## Resumen

Agathe 12B Instruct es un adaptador LoRA de dominio jurídico para el modelo base google/gemma-4-12B-it, desarrollado por el usuario Agavus. Está especializado en derecho de familia y violencia doméstica en el contexto brasileño, con salida en portugués de Brasil. El adaptador se publica como pesos PEFT (formato safetensors) y requiere descargar el modelo base por separado. Su propósito es servir como asistente experimental que aplique fragmentos de estatutos públicos numerados que se le proporcionan en el prompt, citándolos de forma trazable y derivando a la Defensoría Pública cuando la consulta exija orientación individual.

La relevancia de esta ficha es doble: por un lado, documenta un caso de adaptación de bajo coste (58 ejemplos de entrenamiento, LoRA de rango 8 sobre 12 capas) sobre un modelo de 12B; por otro, ilustra un patrón de despliegue RAG jurídico donde el adaptador no memoriza legislación, sino que aprende a razonar sobre extractos recuperados. El propio autor lo etiqueta como "experimental release. For research and evaluation only" y advierte explícitamente de fallos observados: orientación a la parte equivocada, confusión entre revisión judicial y revocación, y pérdida del sujeto en preguntas de seguimiento.

El adaptador tiene 1.298.432 parámetros entrenados y se distribuye bajo licencia Apache 2.0, igual que el modelo base. El repositorio ocupa 0.0 GB según Hugging Face, lo que es coherente con un adaptador de este tamaño. No se han publicado resultados de benchmarks en la información disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (Gemma 4 12B Instruct) |
| Parametros totales | 1.298.432 parámetros entrenados en el adaptador; el modelo base no se incluye en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la información) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; el autor entrenó con una copia del base en 8 bits. No se documentan cuantizaciones del adaptador |
| Idiomas soportados | Portugués de Brasil (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 aplicado a las proyecciones query y value de las 12 capas de texto finales del modelo base Gemma 4 12B Instruct, fijado a la revisión `43c9d014b231474fa7212dbb48a762566c2b255d`. El entrenamiento se realizó con MLX LM 0.32.2 sobre una copia en 8 bits del base, con optimizador AdamW, learning rate 0.0001 y dos pasadas sobre el conjunto de entrenamiento, calculando la pérdida únicamente sobre los tokens del asistente. El export contiene 1.298.432 parámetros entrenados en formato PEFT.

Los datos de entrenamiento son 58 ejemplos de entrenamiento y 11 de validación, con la validación separada por artículo para evitar fuga de información. Las entradas combinan texto estatutario público (Código Civil y Ley Maria da Penha) con diálogo sintético generado localmente por la revisión fijada del modelo base. No se documenta RLHF ni DPO. La innovación principal no es arquitectónica sino metodológica: el adaptador se entrena para aplicar reglas contenidas en extractos numerados y para señalar cuándo falta un precepto, en lugar de memorizar el corpus legal. El autor informa de una sonda de memorización con cero alertas sobre los 58 ejemplos (la model card se corta en ese punto).

## Capacidades

- Generación de texto en portugués de Brasil con registro jurídico y respuestas limitadas a tres frases según el prompt de sistema del ejemplo.
- Aplicación de extractos legales numerados a hechos declarados por el usuario, citando las etiquetas proporcionadas (por ejemplo, [1]).
- Gestión de historial multi-turno mediante el campo `history`, con reformulación del sujeto de la pregunta anterior.
- Abstención explícita: indicar en la primera frase qué regla o texto falta cuando los extractos no cubren el procedimiento solicitado.
- Distinción entre figuras jurídicas próximas (revisión, sustitución y revocación de órdenes de protección), al menos como objetivo de entrenamiento.
- Derivación a la Defensoría Pública o a un profesional de la abogacía para orientación individual.
- Desactivación del modo de razonamiento mediante `enable_thinking=False` en la plantilla de chat.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas.

## Casos de uso

- Asistente RAG jurídico de demostración: el adaptador recibe extractos numerados de estatutos públicos recuperados por un sistema externo y genera una respuesta citada. Es adecuado porque el entrenamiento se diseñó exactamente para ese formato de entrada.
- Evaluación de pipelines de recuperación: al exigir que el modelo señale extractos faltantes, sirve para medir si el retriever aporta el precepto correcto en cada consulta.
- Investigación sobre atribución y citación en modelos pequeños: el adaptador permite estudiar si un LoRA de 1,3M de parámetros aprende a citar etiquetas y a abstenerse, con un coste de entrenamiento muy bajo.
- Prototipado de asistentes de derecho de familia en portugués: útil para validar flujos de conversación multi-turno con historial antes de invertir en un modelo mayor o en anotación humana.
- Docencia y formación jurídica simulada: con extractos controlados y escenarios ficticios, permite ilustrar cómo se aplica el artículo 1.581 del Código Civil o el artículo 19 de la Ley Maria da Penha, siempre con revisión humana.
- Pruebas de robustez y sesgo: la advertencia del autor sobre orientación a la parte equivocada lo convierte en un caso de estudio para detectar fallos de alineación en dominios sensibles.
- No debe usarse para asesoramiento legal real ni para decisiones sobre órdenes de protección, según la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona una sonda de memorización con cero alertas sobre 58 ejemplos y una validación de 11 ejemplos separados por artículo, sin métricas numéricas publicadas.

## Requisitos de hardware

- El adaptador pesa aproximadamente 5 MB (1.298.432 parámetros en safetensors); el coste real lo determina el modelo base Gemma 4 12B Instruct.
- VRAM estimada para el base en 8 bits: alrededor de 12-13 GB, más overhead de activaciones y caché KV; en 4 bits, en torno a 7-8 GB.
- GPU recomendadas: A100 40/80 GB o H100 para FP16/BF16 sin cuantizar; RTX 4090 (24 GB) para 8 bits con margen; RTX 3090 (24 GB) y RTX 4080 (16 GB) para 8 y 4 bits respectivamente, con contextos moderados.
- Cabe en GPU de consumo si se cuantiza el base; el adaptador en sí no añade requisitos apreciables.
- Despliegue: PEFT + Transformers (versiones del ejemplo: Transformers 5.24.1, PyTorch 2.15.0, PEFT 0.22.0, Accelerate 1.16.0), con `device_map="auto"`. Para serving de mayor throughput, vLLM o TGI admiten adaptadores LoRA, aunque la información no confirma compatibilidad con esta revisión concreta de Gemma 4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agathe 12B Instruct (este) | 1,3M en adaptador sobre base 12B | no disponible | Derecho de familia y violencia doméstica, pt-BR | Apache 2.0 | Hugging Face, 51 descargas |
| Modelo base google/gemma-4-12B-it | 12B | no disponible en la información | Generalista, multimodal según la clase usada | Apache 2.0 | Hugging Face |
| Alternativas jurídicas en pt-BR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros adaptadores jurídicos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Liberación experimental: el autor la restringe a investigación y evaluación, y prohíbe confiar en ella para asesoramiento legal o decisiones sobre órdenes de protección.
- Fallos documentados: orientación a la parte equivocada, confusión entre revisión judicial y revocación, y pérdida del sujeto en preguntas de seguimiento.
- Riesgo de alucinación sobre preceptos no incluidos en los extractos; el prompt de sistema intenta mitigarlo, pero no lo elimina.
- Dependencia crítica del retriever: si los extractos recuperados son irrelevantes o incompletos, la respuesta será incorrecta aunque el formato sea correcto.
- Entrenamiento con solo 58 ejemplos y 11 de validación, sin benchmarks públicos; la generalización a otros artículos o a otras áreas del derecho no está demostrada.
- Idiomas: solo portugués de Brasil; no se documenta soporte de portugués europeo ni de otros idiomas.
- Contexto: no se especifica la longitud soportada; las respuestas se limitan a tres frases por diseño del prompt, no por capacidad del modelo.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental y las advertencias del autor desaconsejan producción sin evaluación propia y supervisión jurídica humana.
- El ejemplo de código usa `AutoModelForMultimodalLM`, lo que sugiere capacidades multimodales del base no explotadas ni evaluadas por este adaptador.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/Agavus/agathe-12b-it-lora
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Demo RAG con estatutos públicos: https://falconiere-agathe-public-rag.hf.space
- Código Civil brasileño, artículo 1.581: https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm
- Ley Maria da Penha, artículo 19: https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/lei/l11340.htm
