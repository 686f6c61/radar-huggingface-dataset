# inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1

## Resumen

Uni-Merge-Qwen3.5-4B-General-10in1 es un modelo multimodal (image-text-to-text) de 4.659.865.088 parámetros publicado por inclusionAI el 22 de diciembre de 2026. No es un entrenamiento desde cero, sino una fusión de pesos de diez especialistas de código abierto (cinco LLM y cinco MLLM) construidos todos sobre el mismo checkpoint base, Qwen/Qwen3.5-4B, mediante la técnica CADS-Flow descrita en el artículo arXiv:2612.38977.

El objetivo es consolidar en un único checkpoint de 4B capacidades repartidas entre modelos especializados: matemáticas, razonamiento, generación de código, salida estructurada, OCR de documentos, extracción de información, grounding de interfaces gráficas y razonamiento espacial. La fusión se realizada sin reentrenamiento y sin sobrecoste de inferencia, de modo que el resultado mantiene la arquitectura y el tamaño del modelo base.

Es relevante ahora porque demuestra que la fusión de pesos sobre un tronco común permite recuperar de forma simultánea capacidades que normalmente exigen varios modelos desplegados en paralelo, con ganancias declaradas de +30,00 puntos en MATH-500, +23,37 en MMLU, +20,23 en MMMU y +18,88 en GSM8K frente al base. Los ieguas declarados para los benchmarks Common-8 y especialistas son del 113,73 % de retención y del 95,47 % de absorción global.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de la familia Qwen3.5 (no se detalla la capa interna en la informacion disponible) |
| Parametros totales | 4.659.865.088 (4,66B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks citan evaluacion en 16K de modo pensamiento y HR-Bench-4K) |
| Tipos de cuantizacion | no disponible (los pesos publicados estan en bfloat16) |
| Idiomas soportados | en, zh |
| Licencia | other |
| Formato de pesos | safetensors, bfloat16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y fusiona diez especialistas derivados del mismo checkpoint base con la relacion `merge`. Los cinco especialistas de texto son ccore/Qwen3.5-4B-3D-Coder (codigo 3D y razonamiento), empero-ai/Qwen3.8-4B-Distill (matematicas y razonamiento), h2oai/h2o-lightning-4b (salida estructurada), TokenRhythm/NeoHorse-1-4B (uso de herramientas y codigo) y occ-ai/OCC-4B (codigo). Los cinco multimodales son llamaindex/OCRia-1 y lightonai/LightOnOCR-3-4B (OCR de documentos), numind/NuExtract3 (extraccion de documentos), tencent/WePocketModel1.0-4B (grounding de GUI y OCR) e inclusionAI/ZoomGain-4B (razonamiento espacial).

El metodo aplicado es CADS-Flow, descrito en arXiv:2612.38977 y publicado en el repositorio GitHub inclusionAI/Uni-merge. La operacion es una fusión directa de pesos en bfloat16: no hay entrenamiento adicional, ni RLHF o DPO posteriores, ni cambios en el grafo de inferencia. La model card declara una retencion del 113,73 % en el grupo Common-8 (de 68,95 a 75,68) y una absorcion del 95,47 % en benchmarks especialistas (94,92 % en LLM general y 96,03 % en MLLM general). No se documenta en la informacion disponible el número de tokens empleado en los modelos de partida ni la composicion de sus datasets.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento aritmetico y matematico: evaluado en MATH-500 (80,40) y GSM8K (94,24).
- Razonamiento general y de sentido comun: MMLU (80,35), BBH (67,41), ARC-Challenge (93,69), C-Eval (74,52).
- Generacion de codigo: evaluado en LiveCodeBench con ventana de 16K (33,71) y en los especialistas de partida mediante HumanEval+.
- Salida estructurada: incorporada a traves de h2oai/h2o-lightning-4b, evaluada con Jev-Decisions (70,80).
- Uso de herramientas: procede de TokenRhythm/NeoHorse-1-4B; la model card lo etiqueta como "Tool Use & Code", sin detallar el protocolo de function calling.
- Comprension de imagenes y documentos: pipeline `image-text-to-text`, con OCR y parsing de documentos evaluados en olmOCR-Bench (48,87).
- Extraccion de informacion de documentos: olmOCR-Bench y HR-Bench-4K (74,25).
- Grounding de interfaz grafica: procede de tencent/WePocketModel1.0-4B, evaluado en ScreenSpot-Pro por el especialista de partida.
- Razonamiento espacial y visual de alta resolucion: ZoomBench (52,96), MMStar (68,07), MMBench-EN (90,20), vstar (81,68), MMMU (60,67).
- Modo de pensamiento extendido: la model card indica evaluaciones con 16K de "thinking", aunque no se explicita en la informacion disponible el formato de activacion ni si emplea etiquetas think.

## Casos de uso

- Procesamiento de facturas y documentos en un pipeline de back office: el modelo combina OCR y extraccion estructurada (olmOCR-Bench 48,87, HR-Bench-4K 74,25) en un solo checkpoint, por lo que no hace falta encadenar un OCR y un extractor separados.
- Automatizacion de agentes de interfaz grafica: las capacidades de grounding procedentes de WePocketModel1.0-4B permiten localizar elementos de pantalla a partir de capturas y encadenar acciones multi-paso en entornos escritorio o web.
- Asistente de programacion autoalojado: con 4,66B de parametros y codigo heredado de OCC-4B y 3D-Coder, puede desplegarse en una unica GPU para autocompletado y generacion de codigo sin depender de APIs externas.
- Extraccion de JSON y salidas validadas: la linea de h2o-lightning-4b aporta una puntuacion de 70,80 en Jev-Decisions, util para tareas de clasificacion y parseo estructurado.
- Tutoria de matematicas con razonamiento paso a paso: MATH-500 en 80,40 y GSM8K en 94,24 sobre un modelo de 4B lo hacen adecuado para resolucion explicada de problemas en entornos con presupuesto de VRAM reducido.
- Analisis de graficos, diagramas y planos tecnicos: el componente espacial de ZoomGain-4B y sus resultados en vstar y ZoomBench cubren consultas sobre imagenes de alta resolucion.
- Atencion al cliente multilingue castellano no disponible: solo se declaran ingles y chino, asi que este caso queda fuera del alcance del modelo.

## Benchmarks y rendimiento

Benchmarks generales (Common-8):

| Benchmark | Base | UniMerge | Delta |
|---|---:|---:|---:|
| MMMU | 40,44 | 60,67 | +20,23 |
| BBH | 48,89 | 67,41 | +18,52 |
| HallusionBench | 66,14 | 74,03 | +7,89 |
| C-Eval | 69,69 | 74,52 | +4,83 |
| ARC-Challenge | 90,78 | 93,69 | +2,91 |
| MMBench-EN | 87,50 | 90,20 | +2,70 |
| MMStar | 65,87 | 68,07 | +2,20 |
| Media Common-8 (7 benchmarks) | 67,04 | 75,51 | +8,47 |

Benchmarks especialistas:

| Categoria | Benchmark | Base | UniMerge | Delta |
|---|---|---:|---:|---:|
| LLM general | MMLU | 56,98 | 80,35 | +23,37 |
| LLM general | GSM8K | 75,36 | 94,24 | +18,88 |
| LLM general | Jev-Decisions | 56,00 | 70,80 | +14,80 |
| MLLM general | ZoomBench | 46,56 | 52,96 | +6,40 |
| MLLM general | olmOCR-Bench | 44,51 | 48,87 | +4,36 |
| MLLM general | vstar | 79,58 | 81,68 | +2,10 |
| MLLM general | HR-Bench-4K | 72,62 | 74,25 | +1,63 |
| Pensamiento 16K | MATH-500 | 50,40 | 80,40 | +30,00 |
| Pensamiento 16K | LiveCodeBench | 28,00 | 33,71 | +5,71 |
| Media especialistas (9 benchmarks) | | 56,67 | 68,58 | +11,92 |

Retencion y absorcion declaradas: Common-8 113,73 % (de 68,95 a 75,68); absorcion LLM general 94,92 %; absorcion MLLM general 96,03 %; absorcion global de especialistas 95,47 %.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9,3 GB solo de pesos, mas memoria de KV cache y activaciones; el repositorio completo ocupa 9,3 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para servicio concurrente; RTX 4090 24 GB, RTX 3090 24 GB o L4 24 GB para despliegue individual.
- En GPU de consumo: el checkpoint bfloat16 cabe en tarjetas de 24 GB. Para tarjetas de 16 GB o inferiores seria necesario cuantizar, pero no se publican pesos GGUF ni AWQ/GPTQ, por lo que la cuantizacion habria que generar el usuario.
- Opciones de despliegue: `transformers` mediante `AutoModelForImageTextToText` y `AutoProcessor` (unico flujo documentado). No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Nota |
|---|---:|---|---|---|
| Uni-Merge-Qwen3.5-4B-General-10in1 | 4,66B | no disponible | other | Fusion de 10 especialistas |
| Qwen/Qwen3.5-4B | 4B | no disponible | no disponible | Modelo base; Uni-Merge lo supera en todos los benchmarks reportados |
| inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1 | 2B | no disponible | other | Misma receta de fusion en tamano menor |
| inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1 | 9B | no disponible | other | Misma receta en tamano mayor, mayor coste de VRAM |

## Limitaciones y advertencias

- La ficha solo cubre ingles y chino: no hay soporte declarado de castellano ni de otros idiomas.
- La licencia es "other": antes de uso comercial o redistribucion conviene leer los terminos y comprobar las licencias de los diez modelos de origen, ya que los pesos se derivan de todos ellos.
- La tecnica de fusion no garantiza retencion perfecta: la absorcion global declarada es del 95,47 %, lo que implica perdida de rendimiento respecto a cada especialista por separado en sus tareas originales.
- El modelo no aporta longitudes de contexto conocidas: los resultados en 16K y 4K sugieren ventanas amplias, pero no hay un maximo oficial publicado.
- Riesgo de alucinacion inherente a modelos de 4B en tareas de OCR, extraccion y grounding de GUI; conviene validacion por reglas o esquemas aguas abajo.
- No se documentan sesgos conocidos ni evaluaciones de seguridad o toxicidad en la informacion disponible.
- La model card proporcionada esta truncada (se corta a mitad del ejemplo de codigo): faltan cifras oficiales de soporte de tool calling, requisitos oficiales de despliegue y cualquier advertencia adicional.
- El modelo tiene 227 descargas y fecha de creacion 22 de diciembre de 2026: es un lanzamiento muy reciente, con comunidad y pruebas de produccion todavía limitadas.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Pagina del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Repositorio GitHub: https://github.com/inclusionAI/Uni-merge
- Articulo arXiv: https://arxiv.org/abs/2612.38977
- PDF: https://arxiv.org/pdf/2612.38977
- Coleccion Hugging Face: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Variante Domain-Mix 16-in-1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
