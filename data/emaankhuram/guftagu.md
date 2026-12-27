# emaankhuram/guftagu

## Resumen

Guftagu es un adaptador LoRA bilingüe urdu-inglés entrenado sobre el modelo base Qwen2.5-0.5B, un transformer decoder-only de 0,5 mil millones de parámetros con 32 768 tokens de contexto. Lo desarrolla Emaan Afroz Khuram junto con otros tres estudiantes del NUST (Pakistán) como proyecto de asignatura, y su objetivo es mejorar la generación de texto conversacional en urdu sin degradar en exceso el inglés, partiendo de un modelo base entrenado predominantemente en inglés y chino.

El adaptador se entrenó en dos fases: un preentrenamiento continuado con 12,0 millones de tokens (80 % urdu procedente de noticias limpias, CC-100 y Wikipedia en urdu; 20 % de replay de Wikipedia en inglés) y un ajuste supervisado con 4800 ejemplos en formato ChatML. Con solo 4,4 millones de parámetros entrenables, reduce la perplejidad en urdu de 14,43 a 7,91 en el conjunto de prueba, aunque el rendimiento absoluto en traducción y fidelidad factual sigue siendo limitado. Es relevante ahora por ser un ejemplo reproducible y de bajo coste (entrenado en una única Tesla T4) de adaptación lingüística de un modelo pequeño con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen2.5-0.5B (transformer decoder-only) |
| Parámetros totales | No disponible en la model card (modelo base: 0,5B; adaptador: ~4,4M entrenables) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 32 768 tokens (heredada del modelo base Qwen2.5-0.5B, no indicada en la model card) |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | Urdu (ur) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 (alpha 16) aplicado sobre todas las proyecciones de atención y feed-forward del Qwen2.5-0.5B, lo que suma aproximadamente 4,4 millones de parámetros entrenables. El entrenamiento se realizó en dos etapas sobre una única GPU Tesla T4: primero un preentrenamiento continuado (CPT) con 12,0 millones de tokens (80 % urdu, 20 % de replay de Wikipedia en inglés) durante 5860 actualizaciones; después un ajuste supervisado (SFT) con 4800 ejemplos ChatML (Urdu Instruct, UltraChat, traducción, resúmenes y 400 turnos de seguimiento en urdu) durante 2400 actualizaciones. En cada respuesta se usa el token nativo `<|endoftext|>` del modelo base y se conserva el checkpoint con menor pérdida de validación.

La innovación técnica principal es el uso de replay de inglés durante el CPT para mitigar el olvido catastrófico: la perplejidad en urdu baja un 43 % respecto a la primera ronda del ajuste, mientras que la perplejidad en inglés sube alrededor de un 7 % (de 11,15 a 11,92). No se emplearon técnicas de RLHF ni DPO; el ajuste se limita a supervisión directa.

## Capacidades

- Generación de texto conversacional en urdu e inglés en formato ChatML.
- Traducción urdu-inglés y resumen de textos en ambos idiomas (calidad débil hacia urdu, según el propio autor).
- Respuestas de preguntas y respuestas (QA) bilingües con calidad limitada por el tamaño del modelo base.
- Seguimiento de conversaciones multiturno en formato de alrededor de 8000 respuestas (no especificado número de turnos), con formato ChatML y token de fin nativo.
- Soporte de tool calling: no disponible (no declarado en la model card).
- Capacidades de agentes o razonamiento multi-paso: no disponibles (no declaradas).
- Capacidades de visión o audio: no disponibles (modelo de solo texto).
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Chat bilingüe urdu-inglés de bajo coste: el modelo puede desplegarse en una GPU T4 o incluso en CPU con cuantización del base, y responde en formato ChatML a peticiones de conversación y QA; es adecuado para prototipos de asistentes en urdu donde el presupuesto de inferencia es mínimo.
- Resumen de noticias en urdu: la perplejidad baja un 43 % y el chrF en resúmenes en urdu alcanza 62,0 frente a 51,2 del base; puede integrarse en un pipeline de resumen de artículos limpiando el prompt con el preset correspondiente del demo Gradio.
- Investigación sobre adaptación lingüística eficiente: el repositorio ofrece una receta reproducible (CPT con replay + SFT con LoRA r=8) para estudiantes e investigadores que quieran replicar la adaptación a idiomas de bajos recursos con un presupuesto de una T4.
- Filtro de texto multilingüe en pipelines: el demo incorpora un filtro contra scripts no urdu o no latinos; el adaptador puede emplearse como componente de detección y normalización de escritura en aplicaciones de moderación.
- Prototipado de traducción asistida de baja latencia: con chrF UR→EN de 21,4 y EN→UR de 15,1, sirve para borradores de traducción que luego revisa un humano o un modelo mayor, no para producción directa.
- Docencia y evaluación comparativa de modelos pequeños: el conjunto de 60 prompts bilingües (10 por idioma y tarea) y la comparación entre base, Instruct y adaptadores permite usar el modelo como caso de estudio en asignaturas de NLP.

## Benchmarks y rendimiento

Resultados sobre 60 prompts bilingües retenidos (QA, resumen y traducción; 10 por idioma y tarea):

| Modelo | Juez (1-5) | chrF UR→EN | chrF EN→UR | chrF resumen EN | chrF resumen UR | PPL urdu | PPL inglés |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B (base) | 1,98 | 6,3 | 5,0 | 27,2 | 51,2 | 14,43 | 11,21 |
| Qwen2.5-0.5B-Instruct | 3,13 | 17,8 | 7,7 | 55,4 | 32,1 | 15,68 | 11,78 |
| Adaptador primera ronda (sft80) | 2,70 | 9,4 | 1,0 | 32,7 | 43,8 | 13,97 | 11,15 |
| sft80 + EOS nativo (eos80) | 2,95 | 14,0 | 7,8 | 55,5 | 61,8 | – | – |
| **Este adaptador (V2)** | 2,87 | **21,4** | **15,1** | **61,3** | **62,0** | **7,91** | 11,92 |

El juez es Qwen2.5-3B-Instruct; el autor advierte de que no es fiable en traducción (puntuó 5/5 a frases fluidas sin relación con la fuente y 4/5 a copias del inglés), por lo que se reporta chrF contra las referencias. No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card; el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB de pesos, y el adaptador añade ~4,4 M parámetros entrenables (decenas de MB), por lo que la inferencia completa cabe en GPUs consumer con 2-4 GB de VRAM.
- GPU recomendadas: el entrenamiento se realizó en una única Tesla T4; el modelo base de 0,5B puede ejecutarse en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problemas de memoria (no se aportan datos de rendimiento específicos).
- Cabe en GPU consumer: sí, en toda la gama RTX 20xx/30xx/40xx y similares con al menos 2 GB de VRAM (estimación; no confirmado por el autor).
- Opciones de despliegue: transformers + peft (script de ejemplo en la model card); el demo se sirve con Gradio (`app.py`). No se declara compatibilidad con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Rendimiento en urdu | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen2.5-0.5B (base) | 0,5B | No indicado en la ficha (modelo base) | Apache 2.0 | Inglés, chino y otros | Juez 1,98; PPL urdu 14,43 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5B | No indicado en la ficha | Apache 2.0 | Multilingüe (incluye inglés y chino) | Juez 3,13; PPL urdu 15,68 | Hugging Face |
| Guftagu (este adaptador) | 0,5B + 4,4M LoRA | Heredado del base | Apache 2.0 | Urdu, inglés | Juez 2,87; PPL urdu 7,91; chrF UR→EN 21,4 | Hugging Face |
| Qwen2.5-3B-Instruct (juez usado) | 3B | No indicado en la ficha | Apache 2.0 | Multilingüe | No evaluado como modelo de urdu | Hugging Face |

La comparativa se limita al ecosistema Qwen2.5 citado en la model card; no se dispone de datos comparativos con otros modelos adaptados a urdu (por ejemplo, de Meta o de la comunidad) en la información disponible.

## Limitaciones y advertencias

- El adaptador produce urdu más fluido que las versiones anteriores, pero con frecuencia comete errores en hechos, números y significado.
- La traducción hacia urdu es débil (chrF EN→UR de 15,1) y a veces cambia el sujeto de la frase (ejemplo del autor: "میری بہن کل لاہور جائے گی" se traduce como "I will go to Lahore tomorrow").
- El autor recomienda explícitamente no confiar en sus respuestas para uso real.
- El modelo base de 0,5B es pequeño y puede heredar sesgos del corpus de entrenamiento (noticias, CC-100, Wikipedia y UltraChat); no se documentan análisis de sesgo.
- Riesgo elevado de alucinación: el propio evaluador con Qwen2.5-3B-Instruct muestra puntuaciones que no correlacionan con la corrección factual en traducción.
- Ventana de contexto: la model card no indica explícitamente el límite de 32 768 tokens, por lo que conviene verificar el comportamiento del base a partir de longitudes medias para evitar degradación.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo y la ausencia de garantías del autor desaconsejan su uso en producción sin validación humana.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni de mantenimiento más allá de diciembre de 2026.
- El demo añade filtros contra scripts ajenos al modelo, señal de que el adaptador puede generar caracteres o idiomas no deseados si no se controla la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emaankhuram/guftagu
- Modelo base Qwen2.5-0.5B: https://huggingface.co/Qwen/Qwen2.5-0.5B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
