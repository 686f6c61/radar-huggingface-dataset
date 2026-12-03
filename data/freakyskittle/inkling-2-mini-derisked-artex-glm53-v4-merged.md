# freakyskittle/Inkling-2-Mini-Derisked-artex-glm53-v4-merged

## Resumen

Inkling-2-Mini-Derisked-artex-glm53-v4-merged es un modelo multimodal de tipo image-text-to-text publicado por el usuario freakyskittle en Hugging Face. Se trata de un merge de un LoRA de ajuste fino orientado a agentes y tool calling (denominado "artex + GLM-5.3 agent finetune") sobre el modelo base Blackfrost-AI/Inkling-2-Mini-Derisked, aplicado a una fuerza del 60% y descartando los 8 módulos LoRA de tipo sconv. El resultado conserva la arquitectura del modelo base, con 26.388.641.280 parámetros totales según los pesos en safetensors (aproximadamente 26,4 mil millones).

El modelo está pensado para flujos agénticos: conversación multi-turno con soporte de tool calling y function calling, además de entrada de imagen y texto. La model card indica que fue entrenado con un máximo de 3072 tokens de contexto, lo que limita su uso a ventanas relativamente cortas. El autor advierte explícitamente de que este merge sustituye a una revisión anterior a fuerza completa que entraba en bucles y generaba menos llamadas a herramientas válidas que el modelo base.

La relevancia de esta ficha es acotada: se trata de un modelo derivado, con muy poca tracción (9 descargas y 1 like en el momento de la consulta), sin benchmarks publicados sobre los pesos fusionados y con una licencia heredada del upstream ("other", términos de Thinking Machines). Es útil como ejemplo de pipeline de merge LoRA para ajuste agéntico, pero no debe evaluarse como un modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text; tag de librería `inkling2_loop`; estructura MoE (los expertos se desquantizan a bf16 en el merge) |
| Parametros totales | 26.388.641.280 (26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 3072 tokens (límite de entrenamiento declarado); contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible en el repo; la evaluación se hizo sobre un GGUF IQ4_XS del base con el LoRA aplicado en carga |
| Idiomas soportados | no disponible |
| Licencia | other (hereda los términos de Thinking Machines del modelo upstream) |
| Formato de pesos | safetensors (librería transformers); repo de 104,0 GB |

## Arquitectura y entrenamiento

El modelo es un merge de pesos: un LoRA de ajuste fino agéntico (identificado como `freakyskittle/Inkling-2-Mini-Derisked-artex-glm53-v4-lora-3072`) fusionado sobre `Blackfrost-AI/Inkling-2-Mini-Derisked` a escala 0,6. Los 8 módulos LoRA de tipo sconv se excluyen del merge. Los expertos MoE se desquantizan a bf16 y el resto de tensores mantiene el layout del base. El nombre del tag `inkling2_loop` sugiere una arquitectura con componentes recurrentes o de bucle, aunque la model card no detalla el diseño interno.

El ajuste se realizó con un máximo de 3072 tokens de contexto. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. La model card menciona que el merge anterior a fuerza completa (1,0) entraba en bucles y producía menos llamadas a herramientas válidas que el base, motivo por el que se rebajó la fuerza a 0,6. El código de merge se verificó numéricamente: a escala 1,0 reproducía bit a bit todos los tensores muestreados del merge previo de Unsloth. No se ha probado la generación desde estos pesos bf16 fusionados.

## Capacidades

- Generación de texto conversacional multi-turno.
- Entrada multimodal image-text-to-text (procesa imágenes junto con texto).
- Tool calling y function calling, con énfasis en producir llamadas a herramientas válidas.
- Uso en flujos agénticos y razonamiento multi-paso (tag `agent`).
- Modo de razonamiento con "effort" configurable: la plantilla de chat por defecto usa 0,9 y el autor recomienda bajarlo a 0,2 (etiquetas think internas).
- Capacidades multilingües: no disponibles.
- No se declaran capacidades de audio ni de visión más allá de la entrada de imagen.

## Casos de uso

- Automatización de agentes con herramientas: el ajuste está orientado a tool calling, por lo que encaja en orquestadores que necesiten que el modelo emita llamadas estructuradas a APIs. La evaluación del autor muestra 29 llamadas válidas sobre 30 prompts con temperatura 0,7 y effort 0,2.
- Asistentes conversacionales de contexto corto: con 3072 tokens de entrenamiento, es adecuado para diálogos de pocos turnos o tareas acotadas donde no se requiera memoria larga.
- Procesamiento de capturas o documentos con imagen: al ser image-text-to-text, puede recibir una imagen y texto y devolver una respuesta o una acción, por ejemplo en soporte técnico guiado por capturas de pantalla.
- Prototipado de pipelines agénticos en investigación: útil para comparar el efecto de distintos niveles de merge LoRA y de effort de razonamiento sobre la tasa de llamadas válidas.
- Extracción de acciones a partir de instrucciones en lenguaje natural: puede convertir una petición del usuario en una llamada a función con parámetros, integrándose en backends de automatización.
- Evaluación de robustez frente a bucles: sirve como caso de estudio de cómo la fuerza del merge afecta al comportamiento repetitivo del modelo (el autor documenta el problema del merge a 1,0).

## Benchmarks y rendimiento

La model card incluye una evaluación propia, medida sobre un GGUF IQ4_XS del modelo base con el LoRA aplicado en carga (no sobre estos pesos fusionados), con 30 prompts reservados y un límite de 2000 tokens:

| Configuración | Terminados | Llamadas válidas | En bucle | Herramienta de referencia |
|---|---|---|---|---|
| LoRA 100%, greedy, effort 0.9 | 23 | 23 | 6 | 19 |
| Base, t0.7, effort 0.2 | 30 | 29 | 0 | 15 |
| LoRA 60%, t0.7, effort 0.2 | 30 | 29 | 0 | 21 |

El autor señala que las llamadas válidas igualan al base pero no lo superan, y que la diferencia en la herramienta de referencia (p=0,03 con comparaciones múltiples) es solo indicativa. En una prueba adicional con 60 prompts a effort 0.9 y t0.7, las llamadas válidas fueron 54 para el LoRA al 60% y 58 para el base. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada: con 26,4 mil millones de parámetros en bf16, los pesos ocupan aproximadamente 52,8 GB; en cuantización de 4 bits (tipo IQ4_XS, la usada en la evaluación) se reduce a unos 13-15 GB.
- GPU recomendadas: para bf16, A100 80 GB o H100; para cuantización 4 bits, RTX 4090 (24 GB) o A6000 (48 GB) pueden ser suficientes.
- Cabe en GPU de consumo: sí, en cuantización de 4 bits en tarjetas de 16-24 GB, aunque con margen ajustado por el contexto y el procesamiento de imágenes.
- Opciones de despliegue: transformers (librería declarada); el autor no ha probado vLLM ni la conversión a GGUF desde este repo. La evaluación se hizo con llama.cpp/GGUF del base con LoRA en carga.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Inkling-2-Mini-Derisked-artex-glm53-v4-merged | 26,4 mil millones | 3072 tokens (entrenamiento) | other | Merge publicado, 9 descargas |
| Blackfrost-AI/Inkling-2-Mini-Derisked (base) | no disponible | no disponible | other (Thinking Machines) | Modelo upstream |
| freakyskittle/Inkling-2-Mini-Derisked-artex-glm53-v4-lora-3072 | no disponible (LoRA) | 3072 tokens | no disponible | Adaptador LoRA de origen |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La licencia es "other" y hereda los términos de Thinking Machines del upstream; es imprescindible revisarlos antes de cualquier uso comercial.
- El contexto de entrenamiento es de solo 3072 tokens, insuficiente para tareas que requieran ventanas largas.
- El autor no ha probado la generación desde estos pesos bf16 fusionados; solo verificó numéricamente el código de merge.
- No se han probado vLLM, la conversión a GGUF desde este repo ni decodificación especulativa o MTP.
- Riesgo de bucles: el merge a fuerza completa (1,0) entraba en bucles; la versión a 0,6 lo mitiga, pero el autor advierte de no usar revisiones anteriores del repo.
- La configuración importa: evitar decodificación greedy y usar temperature 0,7, top_p 0,95 y effort 0,2; con effort 0,9 el modelo "piensa en exceso".
- Las llamadas válidas igualan al base pero no lo superan; la mejora en la herramienta de referencia es solo indicativa.
- No hay información sobre sesgos, idiomas soportados ni datos de entrenamiento, lo que dificulta evaluar riesgos de alucinación y sesgo.
- Tracción muy baja (9 descargas, 1 like) y ausencia de benchmarks estándar; no es un modelo validado para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/freakyskittle/Inkling-2-Mini-Derisked-artex-glm53-v4-merged
- Modelo base: https://huggingface.co/Blackfrost-AI/Inkling-2-Mini-Derisked
- LoRA de origen: https://huggingface.co/freakyskittle/Inkling-2-Mini-Derisked-artex-glm53-v4-lora-3072
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada.
