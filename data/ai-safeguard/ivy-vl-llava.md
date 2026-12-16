# AI-Safeguard/Ivy-VL-llava

## Resumen

Ivy-VL-llava es un modelo multimodal de tipo vision-language desarrollado por AI-Safeguard, construido mediante fine-tuning del modelo base Qwen/Qwen2.5-3B-Instruct con la arquitectura LLaVA. El modelo combina un codificador visual con el backbone de lenguaje Qwen2.5-3B para resolver tareas de respuesta a preguntas sobre imagenes (visual question answering), generacion de texto condicionada por imagen y comprension visual multilingue.

Con aproximadamente 3.000 millones de parametros en su componente de lenguaje, Ivy-VL-llava se posiciona en el segmento de modelos vision-language ligeros, pensados para despliegue en hardware de consumo o entornos con restricciones de VRAM. Su relevancia radica en que ofrece capacidades multimodales sobre un backbone bien conocido (Qwen2.5) y con licencia Apache 2.0, lo que facilita su integracion en pipelines de produccion y su uso comercial.

El modelo fue publicado en diciembre de 2024 y ha recibido actualizaciones hasta diciembre de 2026. Su pipeline declarado en Hugging Face es visual-question-answering y es compatible con text-generation-inference y endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (LLaVA) sobre backbone Qwen2.5-3B-Instruct |
| Parametros totales | Aproximadamente 3.000 millones (backbone de lenguaje Qwen2.5-3B) mas codificador visual no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | zho, eng, fra, spa, por, deu, ita, rus, jpn, kor, vie, tha, ara (segun tags) |
| Licencia | Apache 2.0 (segun tags) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Ivy-VL-llava sigue el patron arquitectonico LLaVA: un codificador visual que proyecta representaciones de imagen al espacio de embeddings del modelo de lenguaje, que en este caso es Qwen2.5-3B-Instruct. El backbone Qwen2.5-3B-Instruct es un transformer decoder-only de 3.000 millones de parametros, entrenado por Alibaba con datos multilingues y optimizado para instrucciones.

El modelo se ha obtenido mediante fine-tuning supervisado del backbone sobre datos multimodales, aunque la informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. Tampoco se especifica el codificador visual empleado (por ejemplo, CLIP ViT o SigLIP) ni la dimension de proyeccion. La informacion disponible no permite confirmar innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto condicionada por imagen y respuesta a preguntas visuales (VQA).
- Comprension de imagenes y extraccion de informacion visual para tareas de descripcion y analisis.
- Razonamiento multimodal de un solo turno y multi-turno sobre contenido visual.
- Capacidades multilingues en 13 idiomas: chino, ingles, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes y arabe.
- Integracion con el ecosistema transformers y compatibilidad con text-generation-inference y endpoints de Hugging Face.
- No se dispone de informacion sobre soporte de tool calling, function calling, modo thinking, audio u otras capacidades especiales.

## Casos de uso

- Respuesta a preguntas sobre imagenes en aplicaciones de asistencia: el modelo puede recibir una imagen y una pregunta en cualquiera de los 13 idiomas soportados y generar una respuesta textual, adecuado para interfaces de accesibilidad o chatbots con entrada visual.
- Moderacion de contenido visual: dado su nombre y origen (AI-Safeguard), puede emplearse para analizar imagenes y generar descripciones o clasificaciones textuales que alimenten pipelines de revision de contenido.
- Extraccion de informacion de documentos escaneados: el modelo puede procesar imagenes de documentos y responder preguntas sobre su contenido, util en digitalizacion y archivo.
- Asistencia en comercio electronico: generacion automatica de descripciones de producto a partir de imagenes, con soporte multilingue para catalogos internacionales.
- Analisis de imagenes medicas o tecnicas de baja complejidad: como apoyo en la generacion de informes descriptivos preliminares, siempre con supervision humana.
- Educacion y tutoria visual: el modelo puede responder preguntas de estudiantes sobre diagramas, graficos o ilustraciones en su idioma nativo.
- Despliegue en entornos con recursos limitados: al tener un backbone de 3.000 millones de parametros, puede ejecutarse en GPUs de consumo para prototipos y aplicaciones de borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un backbone de 3.000 millones de parametros, se estima que en precision completa (fp16) requiere aproximadamente 6-8 GB de VRAM solo para los pesos del lenguaje, mas el codificador visual y el overhead de inferencia.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs de consumo como RTX 3090, RTX 4090 o superiores, asi como en A100, H100 o L40S para despliegue en servidor.
- Cabe en GPU de consumo: probablemente si, en GPUs con 12 GB o mas de VRAM, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: transformers, text-generation-inference (TGI) y endpoints de Hugging Face. No se confirma soporte de llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ivy-VL-llava | ~3.000 M (backbone) | No disponible | Apache 2.0 | Hugging Face |
| LLaVA-1.5-7B | ~7.000 M | 4.096 tokens (tipico) | Apache 2.0 | Hugging Face |
| Qwen2-VL-2B | ~2.000 M | 32.768 tokens (segun documentacion publica) | Apache 2.0 | Hugging Face |
| InternVL2-2B | ~2.000 M | No disponible | MIT | Hugging Face |

La comparativa se basa en caracteristicas publicas de modelos de la misma categoria (vision-language ligeros). No se dispone de datos de rendimiento comparativo para Ivy-VL-llava en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al derivar de Qwen2.5-3B-Instruct, hereda los sesgos del backbone y de los datos de fine-tuning multimodal, que no se detallan.
- Riesgo de alucinacion: presente en modelos de 3.000 millones de parametros, especialmente en tareas de razonamiento visual complejo o con imagenes ambiguas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte multilingue se declara en 13 idiomas, pero no se especifica el nivel de calidad por idioma.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero el campo de licencia en la ficha de Hugging Face aparece como "no disponible", por lo que conviene verificar el archivo LICENSE del repositorio antes de uso comercial.
- Caveats para produccion: el modelo tiene solo 60 descargas y 72 likes en el momento de la consulta, lo que sugiere una adopcion limitada y poca validacion comunitaria. No se han publicado benchmarks ni detalles de entrenamiento, lo que dificulta evaluar su fiabilidad en produccion. Se recomienda validacion exhaustiva antes de desplegarlo en casos criticos.

## Enlaces

- Hugging Face: https://huggingface.co/AI-Safeguard/Ivy-VL-llava
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
