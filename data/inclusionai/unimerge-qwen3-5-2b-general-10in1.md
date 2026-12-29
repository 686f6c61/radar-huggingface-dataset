# inclusionAI/UniMerge-Qwen3.5-2B-General-10in1

## Resumen

UniMerge-Qwen3.5-2B-General-10in1 es un modelo multimodal de 2.000 millones de parametros desarrollado por inclusionAI que fusiona diez especialistas de codigo abierto (cinco LLM y cinco MLLM) derivados del mismo checkpoint base, Qwen/Qwen3.5-2B. La fusion se realiza mediante la tecnica CADS-Flow, descrita en el articulo arXiv:2612.38977, sin reentrenamiento adicional y sin sobrecoste de inferencia respecto al modelo base.

El objetivo es resolver un problema habitual en el despliegue de modelos pequenos: especializar un modelo de 2B en OCR, parsing de documentos, SQL, matematicas o grounding de GUI suele degradar el rendimiento general. UniMerge agrega esos diez dominios en un unico checkpoint de 2B, con ganancias notables frente a la base en GSM8K (de 20,70 a 79,76), MATH-500 (de 12,00 a 65,80), MMLU (de 33,47 a 69,82) y GPQA-Diamond (de 4,55 a 38,89).

Es relevante ahora porque demuestra que la fusion de modelos puede convertir una base de 2B con rendimiento debil en tareas de razonamiento en un candidato viable para despliegue local y en el borde, manteniendo una huella de memoria propia de un modelo de 2B y publicando pesos en BF16 y GGUF cuantizados (Q8_0 y Q4_K_M) con imatrix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-2B |
| Parametros totales | 2B (segun nomenclatura del modelo; no disponible el desglose por componente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los benchmarks de razonamiento se evaluan con 16K) |
| Tipos de cuantizacion | BF16 (pesos raiz), GGUF Q8_0 y Q4_K_M con imatrix, mmproj-F16.gguf para la torre visual |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, una arquitectura Transformer multimodal con torre de vision integrada, y se obtiene por fusion de pesos (model merging) de diez especialistas, todos ellos fine-tuned desde el mismo checkpoint base. Los cinco especialistas LLM son empero-ai/Qwen3.8-2B-Distill (matematicas y razonamiento), allenai/tmax-2b (codigo), AlioLeuchtmann/qwen-3.5-sql-27B-Distill-2B (SQL y codigo), occ-ai/Qwen3.5-2B-Unloop (razonamiento general) y trl-lab/qwen3.5-2b-grpo-sqale (codigo e instrucciones). Los cinco especialistas MLLM son tencent/WePocketModel1.0-2B (GUI grounding y OCR), typhoon-ai/typhoon-ocr2-2b (OCR en tailandes y documentos), AminiTech/Soma-1X-lite (OCR de documentos), infly/Infinity-Parser2-Flash (parsing de documentos) y moganai/MoganOCR-TR (OCR en turco).

La innovacion tecnica principal es CADS-Flow, un metodo de fusion de modelos que combina los diez checkpoints en un unico modelo en precision bfloat16 sin reentrenamiento ni coste adicional de inferencia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion de los datasets ni sobre el uso de RLHF o DPO en los especialistas, mas alla de que trl-lab/qwen3.5-2b-grpo-sqale indica GRPO en su denominacion.

## Capacidades

- Generacion de texto, razonamiento general y resolucion de problemas matematicos (GSM8K, MATH-500, GPQA-Diamond).
- Generacion de codigo y capacidad de instrucciones (HumanEval+, LiveCodeBench, IFEval).
- Generacion y comprension de SQL.
- Vision-lenguaje: OCR en ingles y chino, OCR en tailandes y turco, parsing de documentos y extraccion estructurada.
- Grounding de interfaz grafica (ScreenSpot-Pro) para agentes de automatizacion de escritorio.
- Capacidad multimodal image-text-to-text con entrada de imagenes y texto.
- Modo de pensamiento con ventana de 16K segun la evaluacion de benchmarks de razonamiento.
- Capacidades conversacionales y de instrucciones generales.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- **Digitalizacion de documentos en produccion**: el modelo combina OCR, parsing estructurado y grounding de GUI en un unico checkpoint de 2B, lo que permite extraer tablas, formularios y texto de facturas o documentos escaneados con una unica dependencia y en entornos con memoria limitada.
- **Agentes de automatizacion de escritorio**: su entrenamiento en grounding (ScreenSpot-Pro via WePocketModel1.0-2B) permite localizar elementos de interfaz a partir de capturas de pantalla, util para RPA ligero y agentes que operan sobre interfaces graficas.
- **Asistente SQL embebido**: la fusion de qwen-3.5-sql-27B-Distill-2B posibilita traducir preguntas en lenguaje natural a consultas SQL dentro de aplicaciones de analitica, sin requerir un modelo de 7B o superior.
- **Tutoria de matematicas y razonamiento en local**: con GSM8K en 79,76 y MATH-500 en 65,80, el modelo es adecuado para asistencia de problemas en clientes de bajo recurso como portatiles con 8 GB de VRAM.
- **Revision de codigo y asistencia en IDE**: su rendimiento en HumanEval+ e IFEval, heredado de tmax-2b y grpo-sqale, permite autocompletado y generacion de tests en entornos de desarrollo sin acceso a la nube.
- **Procesamiento multiidioma de imagenes**: cubre OCR en ingles, chino, tailandes y turco, lo que resulta util para pipelines de digitalizacion en mercados del sudeste asiatico o Turquia.
- **Despliegue en el borde y dispositivos**: los GGUF Q4_K_M con imatrix permiten ejecutar el modelo con llama.cpp, Ollama o LM Studio en hardware de consumo, manteniendo las capacidades de vision via mmproj-F16.

## Benchmarks y rendimiento

Datos publicados por el autor comparando con la base Qwen/Qwen3.5-2B:

| Benchmark | Base | UniMerge | Delta |
|---|---:|---:|---:|
| GSM8K | 20,70 | 79,76 | +59,06 |
| MMLU | 33,47 | 69,82 | +36,35 |
| MATH-500 | 12,00 | 65,80 | +53,80 |
| GPQA-Diamond | 4,55 | 38,89 | +34,34 |
| LiveCodeBench | 1,71 | 15,43 | +13,72 |
| ThaiOCRBench | 28,33 | 49,73 | +21,40 |
| TurkishOCR-Bench | 79,37 | 93,37 | +14,00 |
| olmOCR-Bench | 46,96 | 49,15 | +2,19 |
| MMMU | 36,00 | 48,56 | +12,56 |
| BBH | 37,78 | 42,96 | +5,18 |
| MMBench-EN | 82,30 | 85,80 | +3,50 |
| C-Eval | 54,09 | 57,21 | +3,12 |
| HallusionBench | 68,03 | 69,72 | +1,69 |
| ARC-Challenge | 80,46 | 81,57 | +1,11 |

Medias agregadas: Common-8 (6 benchmarks) pasa de 59,78 a 64,30 (+4,53); Especialistas (8 benchmarks) pasa de 28,39 a 57,74 (+29,36). No se publican comparaciones contra modelos de terceros como Llama 3.2 3B o Phi-4-mini en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos BF16 ocupan aproximadamente 4,4 GB (2B parametros x 2 bytes), mas la torre visual; el repo completo pesa 8,8 GB por incluir BF16 y GGUF.
- Q8_0 GGUF: aproximadamente 2,3 GB de pesos mas el proyector mmproj-F16.
- Q4_K_M GGUF: aproximadamente 1,4-1,5 GB, apto para GPU de 4 GB o inferencia en CPU.
- GPU recomendadas: para BF16 en produccion, cualquier GPU con 8 GB o mas (RTX 4070/4060 Ti 16GB, L4, A10); para Q4_K_M cabe en GPUs de consumo de 4-6 GB (RTX 3060, RTX 4060).
- Opciones de despliegue: transformers (biblioteca declarada), llama.cpp, Ollama y LM Studio mediante los GGUF oficiales; no se confirma compatibilidad con vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| UniMerge-Qwen3.5-2B-General-10in1 | 2B | No disponible | Apache 2.0 | Safetensors, GGUF | Fusion de 10 especialistas multimodal; benchmarks propios arriba |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Apache 2.0 | Safetensors | Referencia de comparacion; rendimiento inferior en todos los ejes mostrados |
| Uni-Merge-Qwen3.5-4B-General-10in1 | 4B | No disponible | Apache 2.0 | No disponible | Variante superior del mismo metodo, disponible en el catalogo inclusionAI |
| Uni-Merge-Qwen3.5-0.8B-General-10in1 | 0.8B | No disponible | Apache 2.0 | No disponible | Variante inferior del mismo metodo |

No se dispone de datos de benchmarks de terceros para comparar directamente con modelos de otros fabricantes de tamano equivalente.

## Limitaciones y advertencias

- Idiomas oficiales limitados a ingles y chino; los especialistas OCR cubren tailandes y turco, pero no hay declaracion de cobertura multilingue amplia.
- Riesgo de alucinacion inherente a modelos de 2B, especialmente en tareas de razonamiento extendido o documentos de baja calidad.
- El rendimiento en LiveCodeBench (15,43) y GPQA-Diamond (38,89) sigue siendo bajo en terminos absolutos; el modelo no es adecuado para tareas de codigo avanzado o ciencia de alto nivel en produccion sin verificacion humana.
- La longitud de contexto no esta especificada; los benchmarks de razonamiento usan 16K, por lo que se recomienda no asumir ventanas mayores.
- La fusion de pesos puede degradar capacidades no presentes en ningun especialista (por ejemplo, tool calling o instrucciones largas); conviene validar en caso de uso propio.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking con etiquetas think; su comportamiento en agentes complejos no esta garantizado.
- La licencia Apache 2.0 permite uso comercial sin restricciones, pero los modelos base de los especialistas pueden tener condiciones propias adicionales no detalladas aqui.
- El recuento de parametros no esta verificado por el autor; no inferir requisitos de VRAM mas alla de la nomenclatura 2B.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-2B-General-10in1
- GGUF: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-2B-General-10in1/tree/main/gguf
- Pagina de proyecto: https://www.inclusion-ai.org/Uni-merge/
- Toolkit en GitHub: https://github.com/inclusionAI/Uni-merge
- Paper arXiv: https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
- Coleccion en Hugging Face: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Domain-Mix 16-in-1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Contacto: yanhong.sjtu@gmail.com
