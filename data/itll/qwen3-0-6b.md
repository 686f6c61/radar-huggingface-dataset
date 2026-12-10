# ITLL/Qwen3-0.6B

## Resumen

Qwen3-0.6B es el modelo de menor tamaño de la familia Qwen3, desarrollada por el equipo Qwen de Alibaba. Se trata de un modelo de lenguaje causal denso de aproximadamente 0,6 mil millones de parámetros (751.632.384 según los pesos en safetensors, de los cuales 0,44B son no correspondientes a embeddings), diseñado para generación de texto, razonamiento y diálogo conversacional. Esta ficha concreta corresponde a la reproducción publicada por el usuario ITLL en Hugging Face, un espejo del modelo oficial Qwen/Qwen3-0.6B con licencia Apache 2.0.

La relevancia de este modelo radica en que introduce en un tamaño muy reducido las innovaciones de la generación Qwen3: conmutación entre modo de razonamiento (thinking) y modo directo (non-thinking) dentro de un mismo modelo, soporte declarado de más de 100 idiomas y capacidades de agentes y tool calling. Con 32.768 tokens de contexto y solo 28 capas, está pensado para despliegues en hardware modesto, incluyendo GPU de consumo e incluso CPU mediante cuantización.

Al ser un modelo de 0,6B, su utilidad principal no es competir en benchmarks de razonamiento complejo con modelos de decenas de miles de millones de parámetros, sino servir como base para fine-tuning, prototipado rápido, tareas de clasificación y generación acotada, y despliegues con requisitos estrictos de latencia o memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), atención GQA con 16 cabezas Q y 8 cabezas KV |
| Parametros totales | 751.632.384 (0,6B nominales; 0,44B no-embedding) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No especificados en la model card; al ser compatible con llama.cpp, Ollama y MLX-LM se asumen disponibles GGUF y cuantizaciones de 4/8 bits en el ecosistema |
| Idiomas soportados | Más de 100 idiomas y dialectos (declarado por el autor de la familia Qwen3) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 1,5 GB); compatible con GGUF y MLX vía herramientas de la comunidad |
| Capas | 28 |
| Etapas de entrenamiento | Preentrenamiento y postentrenamiento |
| Modelo base | Qwen/Qwen3-0.6B-Base |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con 28 capas y atención con grouped-query attention (GQA), con 16 cabezas para las consultas y 8 para claves y valores, lo que reduce el coste de memoria del KV cache frente a atención multi-cabeza completa. Emplea el tokenizador y la plantilla de chat de Qwen3, con soporte nativo de las etiquetas think para delimitar el contenido de razonamiento y un interruptor `enable_thinking` que alterna entre modo de razonamiento y modo directo en la propia plantilla de chat.

Según la model card, el modelo ha pasado por preentrenamiento y postentrenamiento, e incorpora alineación con preferencias humanas orientada a escritura creativa, role-play, diálogo multi-turno y seguimiento de instrucciones. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni los métodos concretos de RLHF o DPO empleados. La model card advierte de un problema práctico relevante: en caso de repeticiones infinitas, recomienda ajustar los parámetros de muestreo y fijar `presence_penalty` en 1,5. Para el modo thinking sugiere temperatura 0,6, top-p 0,95, top-k 20 y min-p 0.

## Capacidades

- Generación de texto y diálogo conversacional multi-turno.
- Razonamiento explícito en modo thinking, con contenido de razonamiento delimitado por etiquetas think y respuesta final separada.
- Conmutación entre modo thinking y non-thinking mediante el parámetro `enable_thinking` de la plantilla de chat, también expuesto en los servidores SGLang y vLLM.
- Generación de código y matemáticas, con mejoras declaradas frente a QwQ en modo thinking y frente a Qwen2.5 instruct en modo non-thinking (según el autor de la familia).
- Soporte de tool calling y function calling, integrable con herramientas externas en ambos modos.
- Capacidades de agente y razonamiento multi-paso.
- Seguimiento de instrucciones multilingüe y traducción en más de 100 idiomas y dialectos.
- Escritura creativa y role-play con alineación de preferencias humanas.
- No se declara soporte de visión ni audio en esta variante.

## Casos de uso

- Prototipado rápido de asistentes conversacionales: con 32.768 tokens de contexto y un peso de 1,5 GB en safetensors, permite levantar un chatbot multi-turno en una sola GPU de consumo o incluso en CPU cuantizado, ideal para validar productos antes de escalar a modelos mayores.
- Fine-tuning específico de dominio: al ser un modelo base pequeño con licencia Apache 2.0, es adecuado para ajuste supervisado sobre datos propios (soporte técnico, normativa interna, atención al cliente) con costes de entrenamiento bajos.
- Clasificación y extracción de información: se puede usar para etiquetado de textos, análisis de sentimiento o extracción de entidades en pipelines de procesamiento por lotes, donde el throughput importa más que el razonamiento profundo.
- Generación de código asistida en entornos con recursos limitados: su soporte de tool calling permite integrarlo en editores o scripts de CI/CD para autocompletar, generar tests o resumir diffs, aunque conviene validar la calidad frente a modelos mayores.
- Traducción y atención multilingüe: el soporte declarado de más de 100 idiomas lo hace útil para traducción automática de baja latencia o para normalizar textos multilingües antes de pasarlos a un modelo mayor.
- Agentes ligeros con herramientas: en modo non-thinking puede orquestar llamadas a APIs (consultas a bases de datos, envío de correos, búsqueda) con latencia reducida, mientras que en modo thinking puede abordar tareas de varios pasos.
- Despliegue en el borde o entornos aislados: al caber en cuantizaciones de pocos cientos de MB, es candidato para inferencia local en portátiles, mini-PC o dispositivos con GPU integrada mediante llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog y la documentación oficiales de Qwen3 para las evaluaciones, pero no incluye cifras concretas para esta variante de 0,6B.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 1,5 GB solo para pesos, más KV cache y activaciones; un despliegue realista requiere del orden de 2 a 3 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,8 GB de pesos; en 4 bits, en torno a 0,4 GB, con margen adicional para contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 con contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque en las de gama alta el modelo queda limitado por latencia de kernel más que por memoria.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU dedicadas modernas, y también en CPU mediante llama.cpp u Ollama.
- Opciones de despliegue: transformers (versión 4.51.0 o superior, para evitar el error `KeyError: 'qwen3'`), vLLM 0.8.5 o superior con `--enable-reasoning --reasoning-parser deepseek_r1`, SGLang 0.4.6.post1 o superior con `--reasoning-parser qwen3`, además de Ollama, LM Studio, MLX-LM, llama.cpp y KTransformers.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU modernas, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-0.6B (esta ficha, espejo ITLL) | 0,6B (0,44B no-embedding) | 32.768 | Apache 2.0 | Modo thinking/non-thinking, 100+ idiomas, tool calling |
| Qwen3-0.6B oficial (Qwen/Qwen3-0.6B) | 0,6B | 32.768 | Apache 2.0 | Modelo original del que este es espejo; mismas capacidades |
| Qwen3-1.7B | 1,7B | 32.768 | Apache 2.0 | Misma familia, mayor capacidad a costa de más VRAM |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | Apache 2.0 | Generación anterior, sin modo thinking nativo |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer diferencias cuantitativas de rendimiento entre estas variantes.

## Limitaciones y advertencias

- Tamaño reducido: con 0,6B de parámetros, la profundidad de razonamiento, la fidelidad factual y la calidad de código quedan por debajo de modelos mayores de la misma familia; no es adecuado para tareas que exijan razonamiento complejo sin verificación humana.
- Riesgo de alucinación elevado en comparación con modelos grandes, especialmente en preguntas factuales y cálculos de varios pasos.
- La model card advierte de posibles repeticiones infinitas; recomienda ajustar el muestreo y fijar `presence_penalty` en 1,5, lo que debe tenerse en cuenta en producción.
- El modo thinking consume muchos más tokens de salida, lo que aumenta la latencia y el coste; conviene desactivarlo para diálogo general.
- La información sobre idiomas es una declaración del autor de la familia; no se aportan métricas por idioma para esta variante, por lo que el rendimiento real en idiomas distintos del inglés y el chino puede ser desigual.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero se recomienda revisar el archivo LICENSE enlazado en la model card original.
- Este repositorio concreto (ITLL/Qwen3-0.6B) es un espejo sin descargas ni validación de la comunidad en el momento de la consulta; para producción conviene usar el repositorio oficial Qwen/Qwen3-0.6B.
- No se declaran capacidades de visión ni audio en esta variante.
- Requiere transformers 4.51.0 o superior; versiones anteriores fallan al cargar la arquitectura.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/ITLL/Qwen3-0.6B
- Modelo oficial: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Licencia: https://huggingface.co/Qwen/Qwen3-0.6B/blob/main/LICENSE
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub: https://github.com/QwenLM/Qwen3
- Documentación: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper de referencia (arXiv): https://arxiv.org/abs/2505.09388
