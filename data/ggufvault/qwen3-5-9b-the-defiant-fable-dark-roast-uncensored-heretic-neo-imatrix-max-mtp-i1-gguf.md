# ggufvault/Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-i1-GGUF

## Resumen

Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-i1-GGUF es una redistribución cuantizada en formato GGUF del modelo DavidAU/Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP, un ajuste fino multimodal de la familia Qwen3.5 de 9,65B de parámetros (~9B). El repositorio lo publica el usuario ggufvault con cuantizaciones i1 generadas mediante llama.cpp y matrices de importancia (imatrix), listas para ejecutarse en motores locales como llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Se trata de un modelo de tipo imagen-texto-a-texto (pipeline `image-text-to-text`) con soporte de visión mediante fichero `mmproj`, etiquetas think en la plantilla de chat ChatML y capacidad declarada de tool calling. La conversión conserva la licencia Apache 2.0 del modelo base y declara inglés y chino como idiomas soportados.

Su relevancia práctica radica en que permite desplegar en hardware de consumo un modelo multimodal de ~9,65B parámetros con cuantizaciones optimizadas por tensor (perfil `vlm_mmproj_sota` sobre el corpus de calibración `bartowski_v6`), evitando la dependencia de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal imagen-texto) |
| Parametros totales | 9,65B (según la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix i1 (perfil iMatrix); el autor indica que los K-Quants estáticos Q8_0, Q6_K, Q5_K_M y Q4_K_M se publican en otro repositorio |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero mmproj para visión |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal de la familia Qwen3.5 que procesa texto e imágenes y genera texto. El autor del cuantizado mantiene el chat template ChatML original de 7.756 caracteres, con soporte de etiquetas think y de `--jinja` en llama.cpp, además de stop tokens `<|im_end|>` y `<|im_start|>`.

La cuantización se realizó con llama.cpp aplicando matrices de importancia (iMatrix) y un perfil de protección de tensores orientado a visión (`vlm_mmproj_sota`). El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid, con mezcla de chat, tool calling, código y cadena de pensamiento), construido a partir de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los detalles de entrenamiento del modelo base (número de tokens, composición exacta del dataset, si hubo RLHF o DPO) no están disponibles en la información proporcionada; las etiquetas del repositorio mencionan fine-tuning con unsloth, tuning multi-etapa y técnicas de abliteración ("heretic", "abliterated").

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Comprensión de imágenes (pipeline imagen-texto-a-texto) mediante fichero `mmproj`.
- Tool calling / function calling, con plantilla específica que incluye bloque `<tools>` y respuestas `<tool_call>`.
- Modo de razonamiento con etiquetas think, activable a través de la plantilla Qwen "Thinking-Ready".
- Capacidades multilingües en inglés y chino.
- Conversación con system prompt personalizado y soporte de plantilla Jinja2.
- Comportamiento sin censura ("uncensored", "abliterated") orientado a casos de uso sin filtros por defecto.

## Casos de uso

- Asistente local multimodal: desplegar en Ollama o LM Studio un asistente que responda preguntas sobre capturas o fotografías aportadas por el usuario, aprovechando el soporte `mmproj` y la cuantización i1 para caber en GPU de consumo.
- Atención al cliente con guion propio: personalizar el system prompt del ChatML para conversaciones multi-turno con un tono definido, usando la variante sin censura cuando el dominio requiera respuestas directas.
- Automatización de agentes con herramientas: integrar el bloque `<tools>` y `<tool_call>` en un orquestador (por ejemplo, Open WebUI) para que el modelo decida cuándo invocar funciones de búsqueda, cálculo o acceso a bases de datos.
- Análisis de documentación técnica con imágenes: procesar diagramas de arquitectura, esquemas de red o capturas de errores junto a texto explicativo para extraer descripciones y pasos de resolución.
- Generación de código asistida local: emplear el modelo en editores con extensión compatible con llama.cpp para autocompletado o explicación de fragmentos, beneficiándose de la calibración que incluye código Python.
- Moderación o simulación de personajes: aprovechar el ajuste "DARK-ROAST" para generar diálogos con estilos provocadores o de crítica, útil en proyectos de entretenimiento o prototipado creativo.
- Evaluación de modelos sin filtros en investigación: comparar el comportamiento del base frente a la versión abliterada en estudios de seguridad o de alineación, cargando los GGUF directamente desde llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente referencias a imágenes de resultados del modelo base sin cifras textuales; no se han transcrito números concretos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma específica; el tamaño del repositorio es de 12,6 GB repartido entre cuantizaciones y `mmproj`, por lo que las variantes i1 de menor bits deberían caber en GPU de consumo de 8-16 GB, aunque no se detallan los tamaños por fichero.
- GPU recomendadas: no disponibles de forma explícita; por tamaño (~9,65B parámetros) son razonables RTX 3090/4090 para las cuantizaciones más pequeñas, y A100/H100 solo si se requieren contextos muy largos o lotes grandes.
- GPU de consumo: plausible en RTX 4090 y GPUs de 16 GB o más con cuantizaciones bajas; no confirmado en la información.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST... i1-GGUF (este) | 9,65B | no disponible | Si (mmproj) | Apache 2.0 | HF: ggufvault/...-i1-GGUF |
| Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST... (base) | 9,65B | no disponible | Si | Apache 2.0 | HF: DavidAU/... |
| Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST...-GGUF (K-Quants) | 9,65B | no disponible | Si | Apache 2.0 | HF: ggufvault/...-GGUF |
| Otros modelos multimodales ~9B de la familia Qwen3.5 | no disponible | no disponible | Si | no disponible | no disponible |

No hay en la información proporcionada datos de rendimiento comparado con alternativas fuera de la familia Qwen3.5; conviene contrastar con la web oficial de Qwen para ese apartado.

## Limitaciones y advertencias

- El ajuste "uncensored" y "abliterated" implica que el modelo puede generar contenido sensible o inapropiado; requiere controles externos en entornos de producción.
- Riesgo de alucinación estándar en modelos de ~9B, agravado por la falta de datos publicados de evaluación de esta cuantización concreta.
- Idiomas soportados limitados a inglés y chino; el comportamiento en castellano no está verificado.
- La longitud de contexto no está especificada en la información disponible.
- La cuantización i1 puede degradar la calidad respecto al modelo base de precisión completa, especialmente en tareas de visión; la carta del autor no reporta métricas de pérdida por cuantización.
- Aunque el modelo base se publica bajo Apache 2.0, el uso de datos de entrenamiento y ajustes finos de terceros puede tener implicaciones legales que conviene revisar en la fuente original de DavidAU.
- Las cifras de parámetros provienen de la model card; la plataforma advierte de que el recuento no está verificado.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta; no hay historial comunitario que valide su comportamiento real.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ggufvault/Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
- Repositorio K-Quants estáticos: https://huggingface.co/ggufvault/Qwen3.5-9B-The-Defiant-Fable-DARK-ROAST-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
