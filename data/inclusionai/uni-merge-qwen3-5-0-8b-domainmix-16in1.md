# inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1

## Resumen

Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 es un modelo multimodal (image-text-to-text) de 873 millones de parametros publicado por inclusionAI que fusiona 16 especialistas de dominio (10 generales y 6 verticales, tanto LLM como MLLM) derivados de Qwen/Qwen3.5-0.8B en un unico checkpoint en `bfloat16` de 1,75 GB. La fusion se realiza mediante ModuleFit, un metodo de ajuste jerarquico de activaciones en FP64 que, segun el autor, no requiere reentrenamiento ni introduce sobrecarga de inferencia.

El modelo resuelve el problema de concentrar capacidades dispersas (razonamiento, matematicas, codigo, OCR, grounding de GUI, medicina, comercio electronico, embodied) en un solo checkpoint de menos de 1.000 millones de parametros, algo relevante para despliegue en hardware de consumo. Frente al modelo base Qwen3.5-0.8B, el autor reporta mejoras de +49,0 puntos en MMLU (3,86 a 52,84), +49,0 en GSM8K (0,00 a 48,98) y +30,6 en MATH-500 con contexto de 16K (0,00 a 30,60), ademas de +17,5 en MMBench-EN y +15,5 en MMMU.

El checkpoint se publica bajo licencia Apache-2.0, con id de modelo `inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1` y fecha de creacion 24 de diciembre de 2026. La longitud de contexto, el numero de tokens de entrenamiento y los detalles de arquitectura interna no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el pipeline es image-text-to-text y la base es Qwen/Qwen3.5-0.8B, sin detalle de capas en la informacion) |
| Parametros totales | 873.438.784 (~0,87B), segun metadatos del Hub |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el benchmark MATH-500 se evalua con 16K, pero no se declara ventana oficial) |
| Tipos de cuantizacion | no disponible en la model card; checkpoint publicado en bfloat16 |
| Idiomas soportados | en, zh, fr, th, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Tamanos adicionales de la familia publicados: 2B, 4B y 9B.

## Arquitectura y entrenamiento

El modelo es el resultado de una fusion de pesos (model merging) aplicada a 16 especialistas con licencia Apache-2.0, todos derivados del mismo backbone Qwen/Qwen3.5-0.8B. Los especialistas cubren dos modalidades: LLM (razonamiento e instrucciones, agentes y SFT general, uso de herramientas, codigo, matematicas) y MLLM (vision general y OCR, grounding de GUI, OCR de documentos, decision multimodal, vision clinica, e-commerce). El metodo de fusion es ModuleFit, descrito por el autor como un ajuste jerarquico de activaciones en precision FP64 por modulo; la model card afirma cero reentrenamiento y cero sobrecarga de inferencia.

La model card no documenta datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) porque no han habido fases de entrenamiento propias de la fusion. Si se explica una nota tecnica relevante: el base Qwen3.5-0.8B entra en bucle sin cerrar la etiqueta think en los benchmarks de razonamiento bajo el protocolo unificado de pensamiento, y la fusion restaura la terminacion correcta.

Especialistas fusionados (16): occ-ai/Qwen3.5-0.8B-Unloop, apodex/Apodex-1.0-0.8B-SFT, qvac/BotPsy-0.8B, rahul7star/Qwen3.5-0.8B-Coder-Calude-Full, rilixai/Qwen3.5-0.8B-Beaker-math-all-fixes, qvac/VisionPsy2-850M, Hcompany/Holo-3.1-0.8B, ATH-MaaS/OvisOCR3, internlm/Sage-Decision-1.5-0.8B, OmniJev/OneJev1.6-0.8B, kurakurai/Luth-2-0.8B, qvac/TranslatePsy-AfriSLM-0.8B, OpenMed/Qwen3.5-0.8B-WSP-Clinical-Direct, typhoon-ai/typhoon-ocr2-0.8b, tencent/WeMM-Ecom-0.8B y THUSI-Lab/GameScaling-0.8B-S3.

## Capacidades

- Generacion de texto y conversacion multi-turno con soporte de modo de pensamiento (etiquetas think).
- Razonamiento y matematicas: GSM8K 48,98, MMLU 52,84, MATH-500 30,60 con 16K.
- Generacion y comprension de codigo: el especialista de codigo se evalua con HumanEval+ y LiveCodeBench (6,29 tras la fusion).
- Vision y entendimiento imagen-texto: MMBench-EN 80,20, MMMU 37,78, MMStar 51,93.
- OCR de documentos: olmOCR-Bench, ThaiOCRBench con idioma tailandes.
- Grounding de GUI y comprension espacial: ScreenSpot-Pro 18,72, EmbSpatial 65,50, ZoomBench.
- Dominio medico: MedQA 41,95, MedMCQA 40,20.
- Comercio electronico en chino: Chinese-EcomQA 69,36.
- Dominio africano multilingue: AfriMMLU 29,60 mediante el especialista TranslatePsy-AfriSLM.
- Seguimiento de instrucciones y uso de herramientas: IFEval 57,30; el especialista BotPsy-0.8B esta orientado a tool use y el especialista apodex a agentes.
- Razonamiento multi-paso y competicion de razonamiento: BBH 38,37, GPQA-Diamond 4,04.
- Idiomas declarados: ingles, chino, frances, tailandes y multilingue.

## Casos de uso

- OCR de documentos y extraccion estructurada: usar la modalidad image-text-to-text para procesar facturas, formularios y documentos escaneados, aprovechando el especialista OvisOCR3 y el checkpoint fusionado de 0,87B para desplegar en servidores modestos.
- Analitica de imagenes medicas de apoyo (no diagnostico): orientar preguntas sobre casos clinicos y preguntas tipo MedQA con el especialista OpenMed, siempre con revision humana devido a la limitacion de tamano.
- Atencion al cliente multimodal en comercio electronico: combinar imagen de producto y texto de consulta; Chinese-EcomQA 69,36 da una idea del rendimiento en catalogo en chino.
- Automatizacion de interfaces y agentes de escritorio: localizacion de elementos UI con ScreenSpot-Pro (18,72) para generar clics y acciones en pipelines de automatizacion de pruebas.
- Analisis espacial y robótica ligera: EmbSpatial 65,50 permite tareas de razonamiento sobre disposicion de objetos a partir de imagen, util en prototipos de embodied AI.
- Generacion de codigo asistida: el especialista Coder-Calude-Full se evalua con HumanEval+ y BBH; integrable como autocompletado en IDE o en revision de parches, con rendimiento orientado a tareas basicas por el tamano.
- Traduccion y asistencia multilingue en frances y tailandes: AfriMMLU y ThaiOCRBench cubren la parte africana y tailandesa; util en triaje documental en esos idiomas.
- Razonamiento matematico educativo: MATH-500 a 30,60 con 16K de contexto permite tutorias de problemas con cadenas de razonamiento mas largas, siempre con verificacion externa.
- Clasificacion de estado de partidas y videojuegos (GameScaling): el especialista THUSI-Lab/GameScaling-0.8B-S3 y el benchmark Jev-Decisions (37,20) indican soporte para prediccion de decisiones en entornos interactivos.

## Benchmarks y rendimiento

Los datos proceden de la model card y comparan el checkpoint fusionado con el base Qwen/Qwen3.5-0.8B.

| Benchmark | Base | UniMerge | Delta |
|---|---:|---:|---:|
| ARC-Challenge | 43,43 | 66,30 | +22,87 |
| MMBench-EN | 62,70 | 80,20 | +17,50 |
| MMMU | 22,33 | 37,78 | +15,45 |
| BBH | 31,26 | 38,37 | +7,11 |
| IFEval | 52,50 | 57,30 | +4,80 |
| C-Eval | 42,35 | 46,73 | +4,38 |
| MMStar | 50,20 | 51,93 | +1,73 |
| GSM8K | 0,00 | 48,98 | +48,98 |
| MMLU | 3,86 | 52,84 | +48,98 |
| MATH-500 (16K) | 0,00 | 30,60 | +30,60 |
| AfriMMLU | 24,40 | 29,60 | +5,20 |
| MedQA | 38,65 | 41,95 | +3,30 |
| MedMCQA | 38,30 | 40,20 | +1,90 |
| Jev-Decisions | 35,00 | 37,20 | +2,20 |
| ScreenSpot-Pro | 17,58 | 18,72 | +1,14 |
| EmbSpatial | 57,90 | 65,50 | +7,60 |
| ThaiOCRBench | 24,03 | 28,90 | +4,87 |
| Chinese-EcomQA | 67,05 | 69,36 | +2,31 |
| LiveCodeBench | 0,00 | 6,29 | +6,29 |
| GPQA-Diamond | 0,00 | 4,04 | +4,04 |

Medias resumidas por el autor: Common-8 (7 benchmarks) pasa de 43,54 a 54,09 (+10,55); media de 13 benchmarks especialistas pasa de 23,60 a 36,48 (+12,88). No se han publicado resultados de benchmark de otros modelos comparables en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint en bfloat16 ocupa 1,75 GB; se estima un consumo total de ejecucion de varios GB en funcion de la longitud de contexto y de las imagenes de entrada (estimacion, no dato del autor).
- Cabe con holgura en GPU de consumo: RTX 3060 12 GB, RTX 4070, RTX 4090; tambien en tarjetas de 8 GB si se cuantiza a 8/4 bits con herramientas compatibles.
- GPU de centro de datos: A100, H100, L40S sobran en memoria; el cuello de botella sera la latencia de preprocesado de imagen, no la VRAM.
- Despliegue: `transformers` con safetensors es la via documentada en la model card. Para servir en produccion no hay guia oficial de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Concurrencia: el tamano reducido permite several replicas por GPU, aunque no hay datos de medicion publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1 | 873M | no disponible | Apache-2.0 | Hugging Face (inclusionAI) |
| Uni-Merge-Qwen3.5-0.8B-General-10in1 | ~0,8B | no disponible | Apache-2.0 | Hugging Face (inclusionAI) |
| Qwen/Qwen3.5-0.8B | ~0,8B | no disponible | Apache-2.0 (base del proyecto) | Hugging Face (Qwen) |
| Uni-Merge-Qwen3.5-2B-DomainMix-16in1 | ~2B | no disponible | Apache-2.0 | Hugging Face (inclusionAI) |

La variante General-10in1 fusiona solo 10 especialistas generales; la 16in1 anade 6 verticales (medicina, comercio, OCR tailandes, embodied, vision clinica). Los hermanos 2B, 4B y 9B escalan parametros sin cambiar la receta de fusion. Respecto a Qwen3.5-0.8B, el checkpoint fusionado anade rendimiento medido en todas las familias de benchmark reportadas.

## Limitaciones y advertencias

- Riesgo de alucinacion propio de un modelo de 0,87B: incluso con mejoras de +49 puntos en MMLU o GSM8K, los valores absolutos (52,84 y 48,98) siguen siendo bajos para uso autonomo en dominios sensibles.
- Rendimiento muy limitado en tareas dificiles: GPQA-Diamond 4,04 y LiveCodeBench 6,29 indican incapacidad practica en razonamiento cientifico avanzado y programacion competitiva.
- Modo de pensamiento: la model card advierte que el base entra en bucle sin cerrar la etiqueta think; aunque la fusion lo corrige, el modelo conserva el patron de pensamiento y puede consumir tokens de forma excesiva.
- Fusion de especialistas heterogeneos: los 16 modelos base tienen objetivos en conflicto (OCR, codigo, medicina, embodied); la media por benchmark mejora, pero no hay garantia de que cada dominio alcance el nivel del especialista original.
- Cobertura idiomatica declarada en angosto: en, zh, fr, th y multilingue; no hay validacion contrastada para castellano.
- Licencia Apache-2.0 permite uso comercial, pero el proyecto depende de 16 repositorios de terceros que conviene verificar individualmente antes de redistribuir.
- No hay analisis publicado de sesgos demograficos, culturales o de genero en la informacion disponible.
- Tarea multimodal sensible: en aplicaciones medicas (MedQA, MedMCQA) o documentos legales debe usarse con supervision humana y nunca como diagnostico automatico.
- Evaluaciones a 16K de contexto solo para MATH-500; no hay datos de degradacion de calidad a contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Pagina del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Repositorio del toolkit: https://github.com/inclusionAI/Uni-merge
- Paper (arXiv): https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
- Coleccion Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Variante 9B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Variante General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-General-10in1
- Contacto: yanhong.sjtu@gmail.com
