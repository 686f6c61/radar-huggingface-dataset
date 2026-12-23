# darkc0de/XORTRON-RICO-UNIFIED

## Resumen

XORTRON-RICO-UNIFIED es un modelo multimodal de tipo imagen-texto-a-texto obtenido mediante una fusión lineal (merge) con mergekit de tres ajustes finos del autor darkc0de sobre una base Qwen3.8-27B (familia qwen3_5): RICO, XORTRON-RICO-v3 y XORTRON-AgentRICO. El resultado conserva la arquitectura y el tokenizador del modelo base RICO, con pesos ponderados al 34 %, 33 % y 33 % respectivamente, y se distribuye en formato safetensors con 27.356.728.560 parámetros totales (unos 27,36 mil millones).

La relevancia de esta ficha es limitada pero informativa: se trata de un merge experimental publicado en diciembre de 2026, sin descargas ni valoraciones en el momento de la consulta, orientado a combinar las capacidades conversacionales de RICO con las de un ajuste orientado a agentes (AgentRICO) y una tercera iteración (v3). Al no publicarse datos de entrenamiento, benchmarks ni licencia, el modelo debe evaluarse como un artefacto de investigación reproducible más que como un candidato listo para producción.

El punto técnico más cuidado del autor es la plantilla de chat: se copia literalmente la de darkc0de/RICO (verificada byte a byte tras el merge) y se evita deliberadamente la plantilla estándar de Qwen que traen dos de los tres donantes, lo que sugiere que el comportamiento conversacional depende de forma crítica de esa plantilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia qwen3_5, pipeline image-text-to-text); detalles internos no disponibles |
| Parametros totales | 27.356.728.560 (27,36 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados por el autor; al estar en safetensors bfloat16 es cuantizable a GGUF/AWQ/GPTQ con herramientas externas, pero no se documenta |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (bfloat16), repo de 54,7 GB |
| Metodo de creacion | Merge lineal con mergekit (pesos 0.34 / 0.33 / 0.33) |
| Modelos base (donantes) | darkc0de/RICO, darkc0de/XORTRON-RICO-v3, darkc0de/XORTRON-AgentRICO |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es una interpolación lineal de pesos (merge_method: linear) en bfloat16 sobre tres checkpoints derivados de Qwen3.8-27B (etiqueta qwen3_5), todos ellos modelos de visión-lenguaje (VLM) ajustados por el mismo autor. La receta YAML publicada indica que el modelo base declarado es darkc0de/RICO y que la tarea de tokenizador se omite a propósito para que mergekit copie el conjunto completo de ficheros del tokenizador desde RICO, incluida su plantilla de chat personalizada (`chat_template.jinja`), en lugar de la plantilla estándar de Qwen que traen dos de los tres donantes.

No se dispone de información sobre el número de tokens de entrenamiento de los donantes, la composición de sus datasets ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del merge más allá de la preservación de la plantilla de chat. La operación se realizó con la herramienta ML Intern (etiqueta ml-intern) y el resultado se publica como artefacto reproducible con la receta incluida.

## Capacidades

- Generación de texto conversacional multirronda, heredada del ajuste RICO.
- Procesamiento de imagen y texto (pipeline image-text-to-text): entrada de imágenes junto con instrucciones textuales.
- Capacidades orientadas a agentes y razonamiento multi-paso, presumiblemente aportadas por el donante XORTRON-AgentRICO.
- Soporte de tool calling / function calling: no confirmado explícitamente en la documentación disponible.
- Capacidades multilingües: no documentadas.
- Modo de razonamiento con etiquetas think: no confirmado en la información disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente conversacional con imágenes: el modelo puede recibir una imagen y mantener una conversación multi-turno sobre ella, aprovechando la combinación de RICO (conversacional) y AgentRICO (agente). Adecuado para prototipos de atención al usuario con soporte visual.
- Automatización de tareas de agente en entornos controlados: el peso del 33 % de XORTRON-AgentRICO sugiere capacidad para planificación multi-paso y uso de herramientas, útil en prototipos de agentes que interpretan capturas de pantalla o documentos escaneados.
- Extracción de información estructurada de documentos con imagen: al ser un VLM de 27 B, puede procesar facturas, formularios o tickets y devolver campos en JSON, siempre que se valide la salida por la ausencia de benchmarks.
- Evaluación comparativa de técnicas de merge: el modelo es un caso de estudio reproducible (receta mergekit incluida) para investigadores que quieran medir el efecto de fusiones lineales sobre VLM de 27 B.
- Generación de descripciones y resúmenes de contenido visual en flujos internos: por ejemplo, etiquetado automático de imágenes en un pipeline de datos, con revisión humana posterior.
- Base para ajuste fino adicional (SFT/LoRA): al estar en safetensors bfloat16 y con tokenizador completo, puede servir como punto de partida para especializaciones posteriores, aunque sin licencia clara no debe usarse en productos comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se necesitan 60-70 GB, lo que exige una GPU de 80 GB (A100/H100) o varias GPUs.
- Cuantización a 8 bits: unos 28-30 GB de pesos, viable en una RTX 4090 de 24 GB solo con cuantización de 4 bits (aproximadamente 14-16 GB de pesos) y contexto reducido.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bfloat16; RTX 4090/3090 solo con cuantización agresiva (4 bits) y ventanas de contexto cortas.
- Opciones de despliegue: al ser un modelo transformers con safetensors, es compatible con vLLM, TGI y transformers; para consumer GPU requeriría conversión a GGUF (llama.cpp/Ollama) o AWQ/GPTQ, no documentada por el autor.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| XORTRON-RICO-UNIFIED | 27,36 B | No disponible | No disponible | Hugging Face (0 descargas) | Merge lineal de 3 VLM qwen3_5 |
| darkc0de/RICO | No disponible | No disponible | No disponible | Hugging Face | Donante principal (34 %) y base del tokenizador |
| darkc0de/XORTRON-RICO-v3 | No disponible | No disponible | No disponible | Hugging Face | Donante (33 %) |
| darkc0de/XORTRON-AgentRICO | No disponible | No disponible | No disponible | Hugging Face | Donante (33 %), orientado a agentes |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoría (VLM de ~27 B) porque la información proporcionada no incluye benchmarks ni especificaciones de los modelos comparables.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el merge mejore o degrade las capacidades de los donantes; el rendimiento real es desconocido.
- Licencia no disponible: no se puede asumir uso comercial; la licencia de los modelos base Qwen3.8-27B y de los donantes no se detalla en la ficha.
- Idiomas no documentados: no se puede garantizar soporte multilingüe más allá del comportamiento heredado del modelo base.
- Riesgo de alucinación: inherente a los VLM de este tamaño y agravado por la falta de evaluación; cualquier salida debe validarse en producción.
- Dependencia crítica de la plantilla de chat: el autor advierte que se usa la plantilla de RICO y no la estándar de Qwen; usar otra plantilla puede degradar el comportamiento conversacional.
- Modelo experimental sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de que existan reportes de la comunidad sobre su comportamiento.
- Tamaño de despliegue elevado: 54,7 GB en safetensors bfloat16 impide su uso en GPUs de consumo sin cuantización no documentada.
- Sesgos conocidos: no documentados; al ser un merge de ajustes del mismo autor, los sesgos de los datos de ajuste se heredan sin control adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darkc0de/XORTRON-RICO-UNIFIED
- Donante RICO: https://huggingface.co/darkc0de/RICO
- Donante XORTRON-RICO-v3: https://huggingface.co/darkc0de/XORTRON-RICO-v3
- Donante XORTRON-AgentRICO: https://huggingface.co/darkc0de/XORTRON-AgentRICO
- Herramienta ML Intern (enlace incluido en la model card): https://hf.co/chat?mode=ml-intern
- Evaluación comparativa sugerida por el autor: https://hf.co/chat?mode=ml-intern&prompt=Evaluate%20darkc0de%2FXORTRON-RICO-UNIFIED%20against%20darkc0de%2FRICO
