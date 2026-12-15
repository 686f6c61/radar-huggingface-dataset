# amarsadan/AMARSADAN-X-YEMEN-v.1

## Resumen

AMARSADAN-X-YEMEN-v.1 es un adaptador LoRA (PEFT) publicado por el usuario amarsadan sobre el modelo base nurdich/Qwen3.8-9B-Distill-uncensored-heretic, una variante destilada y sin censura de la familia Qwen3 de 9B parámetros. El repositorio incluye tanto los pesos del adaptador en formato safetensors como conversiones GGUF (Q4_K_M y Q8_0) con su fichero mmproj de visión, lo que permite ejecución local tanto en Ollama como con Transformers/PEFT.

El modelo está orientado a conversación en árabe con soporte multimodal (image-text-to-text), tool calling y razonamiento, según las etiquetas declaradas por el autor. Se entrenó con Unsloth y TRL mediante SFT/LoRA. Es relevante porque propone un pipeline de ajuste ligero (adaptador) sobre un modelo de 9B con capacidades de visión y uso de herramientas, empaquetado para despliegue inmediato en local.

No obstante, la ficha pública es muy escasa: no se declaran licencia, idiomas oficiales, longitud de contexto, número de tokens de entrenamiento ni resultados de benchmarks, y el repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según etiquetas del autor); adaptador LoRA/PEFT sobre modelo base |
| Parametros totales | No disponible (el modelo base se identifica como Qwen3.8-9B, ~9B parámetros; el adaptador añade un número no especificado) |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible (el ejemplo de fine-tuning usa max_seq_length = 2048) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 (declarados en la model card); safetensors para el adaptador |
| Idiomas soportados | No disponibles oficialmente; la model card está en árabe y las etiquetas incluyen "arabic" |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) y GGUF (Q4_K_M, Q8_0) con mmproj para visión |
| Tamano del repositorio | 17.3 GB |
| Libreria | peft |
| Pipeline | image-text-to-text |
| Modelo base | nurdich/Qwen3.8-9B-Distill-uncensored-heretic |

## Arquitectura y entrenamiento

El modelo se construye como un adaptador LoRA (PEFT) sobre el checkpoint nurdich/Qwen3.8-9B-Distill-uncensored-heretic, que a su vez deriva de la arquitectura Qwen3 de 9B parámetros en una variante destilada y sin censura. El autor declara el uso de Unsloth y TRL para el ajuste supervisado (SFT) con LoRA, lo que reduce los requisitos de memoria frente a un fine-tuning completo.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones técnicas más allá del propio pipeline LoRA/SFT. La presencia del fichero mmproj en las conversiones GGUF indica que el adaptador conserva la torre de visión del modelo base, habilitando entrada image-text-to-text.

## Capacidades

- Generación de texto conversacional en árabe (la model card y el ejemplo de uso están redactados en árabe).
- Razonamiento y modo de pensamiento (etiqueta "reasoning" declarada por el autor).
- Uso de herramientas / function calling (etiqueta "tool-use").
- Capacidades de visión: pipeline image-text-to-text y fichero mmproj incluido en las conversiones GGUF.
- Soporte multilingüe: no confirmado oficialmente; las etiquetas solo mencionan árabe.
- Ejecución local mediante Ollama (comando `ollama run hf.co/amarsadan/AMARSADAN-X-YEMEN-v.1:Q4_K_M`) y mediante Transformers/PEFT.
- Reentrenamiento posterior con Unsloth (`FastLanguageModel.from_pretrained` con `load_in_4bit=True`).

## Casos de uso

- Asistente conversacional en árabe: el modelo está ajustado y documentado en árabe, por lo que es adecuado para atención al usuario en ese idioma mediante despliegue local con Ollama y el cuantizado Q4_K_M.
- Análisis de imágenes con descripción en árabe: gracias al pipeline image-text-to-text y al fichero mmproj, puede emplearse para tareas de captioning o VQA en árabe en entornos sin conexión.
- Agentes con uso de herramientas: la etiqueta tool-use sugiere integración en flujos de function calling para automatizar consultas a APIs o bases de datos.
- Prototipado de razonamiento multi-paso: la etiqueta reasoning permite experimentar con cadenas de pensamiento en tareas de análisis o resolución de problemas.
- Fine-tuning continuado sobre dominio propio: al ser un adaptador LoRA, un equipo puede cargarlo con Unsloth/TRL y seguir entrenando con datos propios sin reentrenar el modelo base completo.
- Despliegue en entornos con recursos limitados: las conversiones GGUF Q4_K_M y Q8_0 permiten ejecución en estaciones de trabajo o portátiles con GPU consumer, útil para demos y pruebas offline.
- Investigación sobre modelos sin censura: el modelo base es una variante "uncensored", por lo que puede servir para estudiar comportamientos de modelos sin filtros, siempre con las cautelas legales y éticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa para un modelo base de ~9B parámetros: en Q4_K_M se sitúa aproximadamente en el rango de 6-8 GB de VRAM; en Q8_0 alrededor de 10-12 GB; en precisión completa (fp16) en torno a 18-20 GB. Estas cifras son estimaciones basadas en el tamaño del modelo base y no en datos publicados por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamaño del modelo base, cabría esperar ejecución en GPUs consumer como RTX 3090/4090 (24 GB) en cuantizaciones Q4_K_M/Q8_0, y en GPUs de datacenter (A100, H100) para precisión completa.
- Cabe en GPU consumer: probablemente sí en cuantizaciones GGUF Q4_K_M y Q8_0, según el tamaño del modelo base; no confirmado por el autor.
- Opciones de despliegue: Ollama (comando documentado en la model card), Transformers + PEFT, y Unsloth para fine-tuning. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AMARSADAN-X-YEMEN-v.1 | Adaptador sobre base ~9B | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) | Árabe, visión, tool-use, reasoning |
| Qwen3 9B (modelo base de la familia) | ~9B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Referencia arquitectónica |
| nurdich/Qwen3.8-9B-Distill-uncensored-heretic | ~9B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Modelo base directo del adaptador |

No se dispone de datos suficientes para comparar rendimiento, benchmarks ni contexto con alternativas concretas.

## Limitaciones y advertencias

- La model card no declara licencia; el uso comercial queda sin garantía legal hasta que el autor o el modelo base la especifiquen.
- El modelo base es una variante "uncensored", lo que implica un mayor riesgo de generar contenido sensible o inapropiado; requiere filtros y políticas de uso en producción.
- Riesgo de alucinación no evaluado: no hay benchmarks publicados ni evaluaciones de fiabilidad.
- Idiomas soportados no confirmados oficialmente; la evidencia apunta a árabe como idioma principal.
- Longitud de contexto no declarada; el ejemplo de fine-tuning usa 2048 tokens, lo que sugiere un contexto efectivo limitado en ese flujo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El tamaño del repositorio (17.3 GB) incluye múltiples formatos (adaptador safetensors y GGUF Q4_K_M/Q8_0 con mmproj); conviene descargar solo el formato necesario.
- No se han publicado métricas de latencia, throughput ni requisitos de hardware oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/amarsadan/AMARSADAN-X-YEMEN-v.1
- Modelo base: https://huggingface.co/nurdich/Qwen3.8-9B-Distill-uncensored-heretic
- Ejecución con Ollama: `ollama run hf.co/amarsadan/AMARSADAN-X-YEMEN-v.1:Q4_K_M`
- Otros enlaces (papers, blogs, demos): no disponibles en la información proporcionada.
