# Afreeman/Uni-Merge-Qwen3.5-4B-General-10in1-GGUF

## Resumen

Uni-Merge-Qwen3.5-4B-General-10in1 es un modelo multimodal (image-text-to-text) de 4.205.751.296 parámetros obtenido mediante fusión de pesos (model merging) de diez especialistas entrenados sobre el mismo checkpoint base, Qwen/Qwen3.5-4B. Lo desarrolla la comunidad inclusionAI (metodología CADS-Flow, arXiv:2612.38977) y esta versión en formato GGUF la publica el usuario Afreeman. El objetivo es consolidar en un único modelo de 4B capacidades que normalmente exigen varios modelos separados: OCR de documentos, extracción estructurada, grounding de GUI, razonamiento espacial, código, matemáticas y salida estructurada.

La relevancia es práctica: la fusión no requiere reentrenamiento ni añade sobrecoste de inferencia, y el autor reporta mejoras frente al base de hasta +30,0 puntos en MATH-500 (50,4 → 80,4), +23,4 en MMLU (57,0 → 80,3), +20,2 en MMMU (40,4 → 60,7) y +18,9 en GSM8K (75,4 → 94,2). El repo GGUF ocupa 3,4 GB y está pensado para despliegue local en hardware de consumo, con pipeline `image-text-to-text` y soporte únicamente de inglés y chino según los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM + torre de visión), inferida de `AutoModelForImageTextToText` y del pipeline `image-text-to-text`; detalles internos no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No es MoE (no disponible dato de arquitectura dispersa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (niveles concretos no disponibles en la informacion proporcionada); el modelo original se distribuye en bfloat16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | other |
| Formato de pesos | GGUF (repo) y safetensors/bfloat16 en el modelo original de inclusionAI |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión de pesos de diez especialistas derivados todos del mismo checkpoint Qwen/Qwen3.5-4B: cinco LLM generales (ccore/Qwen3.5-4B-3D-Coder para código y razonamiento 3D, empero-ai/Qwen3.8-4B-Distill para matemáticas, h2oai/h2o-lightning-4b para salida estructurada, TokenRhythm/NeoHorse-1-4B para uso de herramientas y código, y occ-ai/OCC-4B para código) y cinco MLLM generales (llamaindex/OCRia-1 y lightonai/LightOnOCR-3-4B para OCR documental, numind/NuExtract3 para extracción de documentos, tencent/WePocketModel1.0-4B para grounding de GUI y OCR, e inclusionAI/ZoomGain-4B para razonamiento espacial).

La técnica empleada es CADS-Flow, presentada en arXiv:2612.38977 y con implementación pública en el toolkit Uni-merge de inclusionAI. La fusión opera a nivel de pesos (bfloat16) sin reentrenamiento ni coste adicional de inferencia. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si los especialistas originales usaron RLHF o DPO. El autor reporta una retención del 113,73 % en el promedio Common-8 y una absorción global del 95,47 % en los benchmarks de especialista (94,92 % en LLM general y 96,03 % en MLLM general).

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Razonamiento matemático (MATH-500: 80,4; GSM8K: 94,2).
- Generación y razonamiento sobre código, con énfasis en código y geometría 3D (LiveCodeBench: 33,71).
- Comprensión de imagen y texto: pipeline `image-text-to-text`, con torre de visión integrada.
- OCR y parseo de documentos (olmOCR-Bench: 48,87).
- Extracción estructurada de información de documentos (NuExtract3 como especialista absorbido).
- Grounding de interfaz gráfica y elementos de pantalla (ScreenSpot-Pro en el especialista de origen; sin valor reportado para el modelo fusionado).
- Razonamiento espacial y percepción de detalle fino (ZoomBench: 52,96; vstar: 81,68; HR-Bench-4K: 74,25).
- Salida estructurada / decisiones JSON (evaluado con Jev-Decisions: 70,80).
- Uso de herramientas y function calling (herencia del especialista NeoHorse, evaluado en HumanEval+; sin cifra reportada).
- Evaluaciones de resistencia a alucinación visual (HallusionBench: 74,03).
- No se documenta modo de razonamiento extendido explícito en la versión GGUF; las cifras etiquetadas como "16K Thinking" corresponden a evaluaciones del original, sin detalle adicional disponible.

## Casos de uso

- Digitalización de archivo y facturas: el modelo combina OCR y extracción estructurada, de modo que puede recibir una imagen de documento y devolver JSON con campos validados, evitando encadenar dos sistemas distintos.
- Atención al cliente sobre documentos adjuntos: permite que el usuario envíe una captura o un PDF escaneado y el modelo responda sobre su contenido, gracias a la absorción de las capacidades OCR y MLLM en un único checkpoint de 4B desplegable en local.
- Agentes sobre interfaz gráfica: con el grounding de GUI heredado de WePocketModel, puede localizar botones y campos en capturas de pantalla para automatizar flujos RPA o pruebas de UI, siempre que la salida se valide con un ejecutor determinista.
- Asistente de código en editor local: el modelo soporta generación de código y uso de herramientas, y con 4B de parámetros cabe en GPUs de consumo, lo que lo hace viable para autocompletado y refactorización privada sin salida a la nube.
- Tutor de matemáticas paso a paso: los resultados en GSM8K (94,2) y MATH-500 (80,4) lo sitúan como candidato para resolución explicada de problemas, con verificación posterior del resultado por el usuario o un comprobador simbólico.
- Análisis de diagramas y figuras técnicas: el razonamiento espacial (vstar 81,68, ZoomBench 52,96) permite responder preguntas sobre planos, gráficos o capturas de entornos 3D.
- Clasificación y enrutado con salida estructurada: la especialización en Jev-Decisions lo habilita para devolver decisiones etiquetadas en pipelines de triaje, aunque conviene acompañarlo de una capa de validación de esquema.

## Benchmarks y rendimiento

Datos reportados por el autor (base Qwen3.5-4B frente a Uni-Merge):

| Benchmark | Base | Uni-Merge | Delta |
|---|---|---|---|
| MMMU | 40,44 | 60,67 | +20,23 |
| BBH | 48,89 | 67,41 | +18,52 |
| HallusionBench | 66,14 | 74,03 | +7,89 |
| C-Eval | 69,69 | 74,52 | +4,83 |
| ARC-Challenge | 90,78 | 93,69 | +2,91 |
| MMBench-EN | 87,50 | 90,20 | +2,70 |
| MMStar | 65,87 | 68,07 | +2,20 |
| MMLU | 56,98 | 80,35 | +23,37 |
| GSM8K | 75,36 | 94,24 | +18,88 |
| Jev-Decisions | 56,00 | 70,80 | +14,80 |
| ZoomBench | 46,56 | 52,96 | +6,40 |
| olmOCR-Bench | 44,51 | 48,87 | +4,36 |
| vstar | 79,58 | 81,68 | +2,10 |
| HR-Bench-4K | 72,62 | 74,25 | +1,63 |
| MATH-500 | 50,40 | 80,40 | +30,00 |
| LiveCodeBench | 28,00 | 33,71 | +5,71 |

Resúmenes agregados: promedio Common-8 mejorado 67,04 → 75,51 (+8,47); promedio de 9 benchmarks de especialista 56,67 → 68,58 (+11,92); retención Common-8 del 113,73 % y absorción global de especialista del 95,47 %. No se han publicado resultados de benchmarks específicos de la versión GGUF cuantizada en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,5-3,5 GB en cuantizaciones de 4-5 bits y 8-9 GB en bfloat16/fp16 para 4.205.751.296 parámetros, más el overhead del procesador de visión y la caché KV (que depende del contexto, no disponible).
- GPU recomendadas: cualquiera con 8 GB o más para bfloat16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); A100 y H100 no son necesarias para un 4B, pero sí útiles para lotes grandes con `transformers` y `device_map="auto"`.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070/4080/4090 con cuantización GGUF, y en equipos Apple Silicon con 16 GB unificados o más.
- Opciones de despliegue: `llama.cpp` y Ollama para GGUF; `transformers` con `AutoModelForImageTextToText` y `AutoProcessor` para el original en bfloat16; vLLM/TGI si el soporte de esta arquitectura multimodal Qwen3.5 está disponible (no confirmado en la información proporcionada).
- Latencia y throughput: no disponibles. El autor indica que la fusión no añade sobrecoste de inferencia frente al modelo base del mismo tamaño.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-4B-General-10in1 (este, GGUF) | 4,2B | no disponible | MMLU 80,35; MATH-500 80,40; MMMU 60,67 | other | HF (Afreeman, GGUF) y HF (inclusionAI, original) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | MMLU 56,98; MATH-500 50,40; MMMU 40,44 | no disponible en la ficha | HF |
| Uni-Merge-Qwen3.5-2B-General-10in1 | 2B | no disponible | no disponible | no disponible | HF (inclusionAI) |
| Uni-Merge-Qwen3.5-9B-General-10in1 | 9B | no disponible | no disponible | no disponible | HF (inclusionAI) |
| Uni-Merge-Qwen3.5-4B-DomainMix-16in1 | 4B | no disponible | no disponible | no disponible | HF (inclusionAI) |

La comparativa más directa es contra el base Qwen3.5-4B, del que este modelo mejora todos los benchmarks reportados con el mismo coste de inferencia. Frente a las variantes de 2B y 9B de la misma familia Uni-Merge no hay cifras publicadas en la información disponible.

## Limitaciones y advertencias

- Licencia "other": no se especifican términos de uso comercial en la información disponible; hay que revisar el archivo de licencia del repo antes de desplegar en producción.
- Idiomas limitados a inglés y chino; no se garantiza calidad en castellano ni en otros idiomas.
- La longitud de contexto no está publicada en esta ficha, lo que impide fijar expectativas sobre documentos largos o conversaciones multi-turno extensas.
- Riesgo de alucinación presente: HallusionBench en 74,03 implica que aproximadamente una de cada cuatro pruebas de alucinación visual falla.
- Los benchmarks reportados corresponden al modelo bfloat16 de inclusionAI; el comportamiento de los cuantizados GGUF puede degradarse, especialmente en tareas de OCR, grounding de GUI y razonamiento matemático sensible a precisión numérica.
- La fusión de diez especialistas puede producir interferencias entre dominios: la absorción global del 95,47 % no es del 100 %, por lo que algunas capacidades especializadas (por ejemplo, grounding fino de pantalla) no están cuantificadas en el modelo final.
- El repo GGUF tiene 0 descargas y 0 likes y fue creado el 2026-12-25: es una publicación reciente y sin validación comunitaria.
- Las capacidades de visión requieren un procesador y una torre de visión, de modo que no todos los backends GGUF (según versión de llama.cpp) soportarán la entrada de imagen; es necesario verificar compatibilidad.
- Las cifras de "16K Thinking" proceden de evaluaciones etiquetadas así por el autor y no se detalla el procedimiento de inferencia (longitud de razonamiento, petición de etiquetas think), por lo que la reproducibilidad no está garantizada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Afreeman/Uni-Merge-Qwen3.5-4B-General-10in1-GGUF
- Modelo original (bfloat16): https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Pagina del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Toolkit en GitHub: https://github.com/inclusionAI/Uni-merge
- Paper: https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
- Coleccion Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-General-10in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Variante DomainMix-16in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Especialistas fusionados: https://huggingface.co/ccore/Qwen3.5-4B-3D-Coder, https://huggingface.co/empero-ai/Qwen3.8-4B-Distill, https://huggingface.co/h2oai/h2o-lightning-4b, https://huggingface.co/TokenRhythm/NeoHorse-1-4B, https://huggingface.co/occ-ai/OCC-4B, https://huggingface.co/llamaindex/OCRia-1, https://huggingface.co/lightonai/LightOnOCR-3-4B, https://huggingface.co/numind/NuExtract3, https://huggingface.co/tencent/WePocketModel1.0-4B, https://huggingface.co/inclusionAI/ZoomGain-4B
- Contacto del autor: mailto:yanhong.sjtu@gmail.com
