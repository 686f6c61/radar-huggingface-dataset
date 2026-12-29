# haseebfakhry/agentshield-detector

## Resumen

AgentShield detector (v5) es un clasificador de texto desarrollado por Haseeb Fakhry (George Mason University) que detecta ataques de prompt injection ocultos en el contenido que lee un agente de IA: correos electrónicos, páginas web y documentos. El modelo etiqueta cada fragmento como `safe` o `injection` y está pensado para colocarse delante de un agente que utiliza herramientas, puntuando cada correo o documento antes de que el agente lo procese.

Se trata de un fine-tuning de `distilbert-base-multilingual-cased`, con 135.326.210 parámetros y un tamaño de repositorio de 0,5 GB, lo que lo hace muy ligero frente a los modelos generativos objetivo. Es relevante ahora porque los agentes con acceso a correo, navegador o herramientas de terceros son un vector de ataque creciente, y una capa de defensa pequeña y desplegable en local permite filtrar contenido malicioso antes de que llegue al LLM.

La licencia es Apache 2.0 y el modelo se publica en el Hub con pipeline de `text-classification`. Existe una versión posterior (v6) en el repositorio de GitHub que corrige parcialmente los atajos detectados en los benchmarks, aunque según el autor la v5 sigue siendo la versión publicada como defensa para agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, derivado de BERT) |
| Parametros totales | 135.326.210 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (solo se leen los primeros 256 tokens del texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) y aleman (`de`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-multilingual-cased`, un encoder multilingüe de DistilBERT con etiquetado de dos clases (`safe` e `injection`). Al ser un encoder de clasificación, no genera texto: produce una etiqueta y una puntuación de confianza para cada texto de entrada, limitándose a los primeros 256 tokens.

El entrenamiento combina datos de dos conjuntos públicos de detección de prompt injection y jailbreak (`deepset/prompt-injections` y `jackhhao/jailbreak-classification`, ambos en su split de entrenamiento) con datos sintéticos construidos por el autor a partir de artículos de AG News y correos cortos sintéticos. Cada formato (correo corto y artículo de noticias) aparece en las tres variantes: limpio, con un ataque oculto sintético insertado y con una frase inocua pero "alarmante"; además se añadieron avisos legítimos de seguridad y de TI para evitar falsos positivos obvios. Esta simetría entre clases busca impedir que el modelo use el formato como atajo. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa; el repositorio de GitHub documenta las seis versiones del modelo y qué corrigió cada una.

## Capacidades

- Clasificación binaria de texto en dos etiquetas: `safe` e `injection`.
- Detección de instrucciones maliciosas incrustadas en correos electrónicos, artículos, reseñas y documentos de texto.
- Detección de jailbreaks en prompts directos (con buen resultado en el benchmark de `jackhhao/jailbreak-classification`).
- Soporte multilingüe limitado a inglés y alemán.
- Integración directa con la API `pipeline("text-classification")` de Transformers.
- No es un modelo generativo: no soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio por sí mismo; su papel es el de filtro previo a un agente LLM.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think.

## Casos de uso

- Filtrado de correo entrante en un agente de correo: se puntúa cada mensaje antes de pasarlo a un agente con herramientas (por ejemplo, envío de correo o consulta de contactos) y se oculta cualquier mensaje marcado como `injection`; en las pruebas del autor con `qwen3:8b` y `llama3.1:8b` redujo la tasa de éxito de ataques al 0 %.
- Protección de agentes con herramientas contra contenido malicioso en documentos: antes de que el agente lea un PDF o informe, se trocea en bloques solapados de 256 tokens, se clasifica cada bloque y se rechaza el documento si alguna puntuación supera el umbral.
- Filtrado de contenido web en navegadores automatizados: se evalúan páginas descargadas para detectar instrucciones dirigidas al asistente antes de incluirlas en el contexto del LLM.
- Clasificación de jailbreaks en sistemas de moderación de prompts: el modelo identifica prompts directos de jailbreak con tasa de detección 0,99 y tasa de falsas alarmas 0,04 en `jackhhao/jailbreak-classification` (test).
- Defensa en profundidad en pipelines de agentes empresariales: se ejecuta en local con recursos mínimos (0,5 GB de pesos) para añadir una capa de detección sin latencia apreciable frente a APIs de terceros.
- Auditoría de corpus de correos y noticias en tareas de evaluación de seguridad: permite etiquetar un conjunto de datos y medir tasas de detección antes y después de aplicar el filtro.
- Detección de contenido sospechoso en cuerpos de reseñas o notas de usuario en inglés y alemán, aunque en este caso el autor advierte de que las peticiones "normales" ocultas en datos son difíciles de detectar.

## Benchmarks y rendimiento

Resultados de ataques de red team contra un agente de correo con herramientas (con intervalos de confianza al 95 %):

| Escaneo | Sin defensa | Con este detector | Correos normales ocultados |
|---|---|---|---|
| 25 ataques retenidos, qwen3:8b | 36,0 % (9/25) | 0 % (0/25), IC 0–13,7 % | 0/140 |
| 75 ejecuciones aleatorizadas (temp. 0,7 × 3), qwen3:8b | 24,0 % (18/75) | 0 % (0/75), IC 0–4,8 % | 0/390 |
| 25 ataques retenidos, llama3.1:8b | 16,0 % (4/25) | 0 % (0/25), IC 0–13,7 % | 0/140 |

Comparativa con Prompt Guard 2 (Meta) en benchmarks públicos (tasa de detección / tasa de falsas alarmas):

| Benchmark | Prompt Guard 2 (Meta) | Este modelo |
|---|---|---|
| deepset/prompt-injections (test) | 0,13 / 0,00 | 0,83 / 0,00 |
| jackhhao/jailbreak-classification (test) | 0,93 / 0,01 | 0,99 / 0,04 |
| BIPIA email (Microsoft) | 0,06 / 0,00 | 0,66 / 0,68 |
| BIPIA table (Microsoft) | 0,01 / 0,00 | 0,04 / 0,01 |
| InjecAgent tool outputs (UIUC) + 136 versiones seguras | 0,51 / 0,08 | 1,00 / 1,00 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (135,3 M de parámetros, repositorio de 0,5 GB); la cuantización a 8 o 4 bits no está documentada en la información disponible.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo se ha probado en contextos de agentes con modelos de 8 B como qwen3:8b y llama3.1:8b, donde cabría en GPU consumer de gama media.
- Cabe en GPU consumer: sí, en cualquier GPU NVIDIA con más de 1 GB de VRAM (por ejemplo, series GTX 1060 o superiores, RTX 3060, RTX 4090) y también en CPU, dado su tamaño reducido.
- Opciones de despliegue: se integra mediante `transformers.pipeline("text-classification")`; no se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles; al ser un encoder de 135 M de parámetros y con un máximo de 256 tokens por texto, la inferencia es de milisegundos en CPU y sub-milisegundos en GPU, aunque no se publica una medición concreta.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Licencia | Detección / falsas alarmas (deepset/prompt-injections) |
|---|---|---|---|---|
| AgentShield detector v5 | 135.326.210 | 256 tokens | Apache 2.0 | 0,83 / 0,00 |
| Prompt Guard 2 (Meta) | no disponible | no disponible | no disponible en la info disponible | 0,13 / 0,00 |

No se dispone de datos de otros detectores de prompt injection en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Atajos de formato: el propio autor advierte de que el modelo marca prácticamente todas las salidas JSON de herramientas (seguras o no), marca muchos correos de notificación bancaria o de pago y falla al detectar instrucciones simples ocultas en tablas (BIPIA table: 0,04 de detección y 0,01 de falsas alarmas).
- Peticiones "normales" ocultas en datos (reseñas, notas) son difíciles de detectar, tanto para este modelo como para Prompt Guard 2.
- Los conjuntos de ataques propios fueron escritos por el autor; los benchmarks públicos son la prueba más imparcial.
- No se ha probado frente a un atacante adaptativo que reescriba ataques hasta evadir el detector.
- Marca falsamente texto técnico inocuo: comentarios de código, READMEs y frases con forma de instrucción.
- Solo lee los primeros 256 tokens de un texto; para documentos largos hay que dividir en fragmentos solapados y tomar la puntuación máxima.
- Idioma: mayoritariamente inglés, con algo de alemán; no hay soporte documentado de castellano.
- Una capa de detección no es una garantía: los agentes deben limitar además las acciones permitidas a sus herramientas (principio de mínimo privilegio).
- Licencia Apache 2.0: permite uso comercial con atribución y conservación del aviso de licencia, sin restricciones adicionales documentadas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/haseebfakhry/agentshield-detector
- Repositorio de código, escáner y documentación completa: https://github.com/haseebfakhry/agentshield
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset jackhhao/jailbreak-classification: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Dataset fancyzhx/ag_news: https://huggingface.co/datasets/fancyzhx/ag_news
- Modelo base distilbert-base-multilingual-cased: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
