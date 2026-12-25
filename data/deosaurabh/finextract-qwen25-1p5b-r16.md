# deosaurabh/finextract-qwen25-1p5b-r16

## Resumen

FineXtract Qwen2.5 1.5B R16 es un ajuste fino (fine-tuning) con LoRA de rango 16 sobre el modelo instructivo Qwen2.5-1.5B-Instruct en su variante cuantizada en 4 bits de Unsloth. Lo publica el usuario de Hugging Face deosaurabh, y el nombre del repositorio sugiere que está orientado a tareas de extracción de información (fine-grained extraction), aunque la model card no documenta el conjunto de datos ni la tarea exacta de ajuste.

El modelo base es Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.543.714.304 parámetros (unos 1,54 mil millones) desarrollado por Alibaba Qwen, con una ventana de contexto de 32.768 tokens en su versión instructiva original. El ajuste se realizó con Unsloth y TRL, según indica la propia model card, lo que permite entrenar aproximadamente 2 veces más rápido que con el pipeline estándar de Hugging Face.

Su relevancia práctica es acotada: se trata de un experimento de ajuste fino muy reciente (creado el 25 de diciembre de 2026), con cero descargas y cero likes en el momento de la consulta, y sin benchmarks publicados. Resulta útil como referencia de reproducibilidad de un pipeline de fine-tuning con Unsloth sobre un modelo pequeño y de licencia permisiva, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, tipo Qwen2) |
| Parametros totales | 1.543.714.304 (1,54 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el base Qwen2.5-1.5B-Instruct soporta 32.768 tokens |
| Tipos de cuantizacion | El repositorio publica pesos en safetensors; el base usado para el ajuste estaba cuantizado en 4 bits (bnb-4bit). No se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamaño del repo: 3,1 GB) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura Qwen2: transformer decoder-only con atención causal, normalización RMSNorm y embeddings rotatorios (RoPE). No hay cambios estructurales respecto al base; el ajuste se aplica mediante adaptadores LoRA de rango 16, como indica el sufijo "r16" del identificador. El modelo de partida es `unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit`, una versión cuantizada en 4 bits optimizada para entrenamiento con Unsloth.

La model card únicamente menciona que el entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, con una aceleración aproximada de 2x. No se especifican el número de tokens de entrenamiento, la composición del dataset, la duración del ajuste, hiperparámetros de LoRA (salvo el rango 16), ni si hubo etapas de RLHF, DPO o ajuste supervisado adicional tras el fine-tuning. Tampoco se documenta si el adaptador se fusionó en los pesos base o si el repositorio contiene únicamente pesos fusionados.

## Capacidades

- Generación de texto en inglés en formato conversacional (pipeline text-generation, tag conversational).
- Razonamiento y comprensión de instrucciones heredados del modelo base Qwen2.5-1.5B-Instruct.
- Extracción de información estructurada, presumiblemente la tarea objetivo según el nombre "finextract", aunque no está documentada en la model card.
- Soporte de tool calling y function calling: inherente al base Qwen2.5-Instruct, no verificado tras el ajuste.
- Capacidades de agentes y razonamiento multi-paso: limitadas por el tamaño de 1,5B parámetros, disponibles en el base pero no verificadas en este ajuste.
- Capacidad multilingüe: la model card declara únicamente inglés; el base Qwen2.5 es multilingüe, pero el ajuste no documenta su conservación.
- No hay soporte de visión, audio ni modo de razonamiento extendido (thinking) documentado.

## Casos de uso

- Extracción de campos estructurados en documentos cortos: el modelo puede recibir un fragmento de texto en inglés y devolver un JSON con entidades o campos extraídos, aprovechando el ajuste orientado a extracción y su bajo coste computacional.
- Prototipado de pipelines de información: sirve para validar rápidamente un flujo de extracción de datos antes de escalar a un modelo mayor, dado que ocupa 3,1 GB en disco y cabe en GPU de consumo.
- Clasificación y etiquetado de texto corto: tareas de extracción de atributos, categorización de reseñas o resúmenes breves en inglés, con latencia baja por su tamaño.
- Evaluación de técnicas de fine-tuning con Unsloth y LoRA: el repositorio sirve como referencia reproducible de un ajuste r16 sobre base cuantizada en 4 bits.
- Despliegue en entornos con recursos limitados: al ser un modelo de 1,5B, puede ejecutarse en CPU o en GPU de gama media para tareas de generación y extracción con throughput razonable.
- Generación asistida de borradores de extracción en herramientas internas: integrable con la API de transformers o con text-generation-inference (tag text-generation-inference) para servir peticiones de extracción en aplicaciones internas.
- Base para experimentos de destilación: puede emplearse como modelo alumno o como punto de partida para ajustes adicionales con datasets propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas de extracción de información, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en fp16 (pesos del repositorio); alrededor de 1,2-1,5 GB si se cuantiza a 4 bits (GPTQ, AWQ o GGUF Q4_K_M), más el overhead de la ventana de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM, como RTX 3050, RTX 3060, RTX 4060 o superiores; en entornos de servidor, A100, H100 o L40S funcionan sin problema pero están sobredimensionadas para 1,5B.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6-8 GB de VRAM en fp16 y en tarjetas de 4 GB con cuantización 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI, etiqueta oficial en el repositorio), vLLM, llama.cpp y Ollama si se convierte a GGUF; también compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño, cabría esperar decenas de tokens por segundo en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| deosaurabh/finextract-qwen25-1p5b-r16 | 1,54B | No disponible (base: 32.768) | Apache 2.0 | Hugging Face, 0 descargas | Ajuste r16 sobre Qwen2.5-1.5B-Instruct 4-bit |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Apache 2.0 | Hugging Face, ampliamente descargado | Modelo base oficial, con benchmarks publicados |
| Qwen2.5-3B-Instruct | ~3B | 32.768 | Apache 2.0 | Hugging Face | Mismo linaje, mayor capacidad y mayor coste de VRAM |
| Llama 3.2 1B Instruct | 1,24B | 128.000 | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar, licencia no Apache y restricciones comerciales |

La comparativa se limita a la información disponible en la ficha y en el conocimiento general de los modelos base; no hay benchmarks del ajuste para comparar rendimiento objetivo.

## Limitaciones y advertencias

- La model card no documenta el dataset ni la tarea de entrenamiento; el uso de "finextract" en el nombre es una inferencia, no un dato verificado.
- Idioma restringido a inglés según la model card; no se garantiza comportamiento en castellano u otros idiomas.
- Riesgo de alucinación intrínseco a un modelo de 1,5B parámetros, especialmente en tareas de extracción donde puede inventar campos o valores no presentes en el texto.
- No se han publicado evaluaciones de calidad; el ajuste podría degradar capacidades generales del base (olvido catastrófico) si el dataset era muy específico.
- El modelo base de partida es una versión cuantizada en 4 bits; no queda claro si el ajuste se hizo sobre pesos cuantizados y cómo afecta eso a la precisión final.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el modelo base Qwen2.5-1.5B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Repositorio sin descargas ni validación comunitaria; no debe asumirse calidad de producción.
- El tamaño del repo (3,1 GB) es mayor que el esperado para un adaptador LoRA puro, lo que sugiere pesos fusionados o múltiples artefactos; conviene revisar el contenido antes de desplegar.
- Falta información sobre la longitud de contexto efectiva tras el ajuste y sobre el formato de prompt esperado (plantilla de chat de Qwen).

## Enlaces

- Hugging Face: https://huggingface.co/deosaurabh/finextract-qwen25-1p5b-r16
- Modelo base (Unsloth, 4-bit): https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Unsloth (GitHub): https://github.com/unslothai/unsloth
- Unsloth (web): https://unsloth.ai
- Repositorio oficial de Qwen2.5: no disponible en la información proporcionada
