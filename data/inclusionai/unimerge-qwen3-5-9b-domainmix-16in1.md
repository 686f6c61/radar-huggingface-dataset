# inclusionAI/UniMerge-Qwen3.5-9B-DomainMix-16in1

## Resumen

UniMerge-Qwen3.5-9B-DomainMix-16in1 es un modelo multimodal (texto e imagen) de 9.000 millones de parámetros desarrollado por inclusionAI (Ant Group) mediante la fusión de 16 especialistas de código abierto, todos ellos ajustados a partir del mismo checkpoint base, Qwen/Qwen3.5-9B. El modelo combina 10 expertos de propósito general y 6 verticales en un único checkpoint en `bfloat16` usando CalibFlow (λ_gen=1.0, 2-Pass), sin reentrenamiento ni sobrecoste de inferencia.

El objetivo es obtener un único modelo que cubra razonamiento, matemáticas, código, OCR, agentes GUI, razonamiento espacial, medicina, comercio electrónico y traducción multilingüe, evitando mantener una colección de adaptadores separados. Las ganancias declaradas frente al base son notables en tareas de razonamiento: MATH-500 pasa de 51,2 a 81,0 (+29,8), GSM8K de 69,8 a 95,4 (+25,6), MMLU de 67,2 a 84,6 (+17,4) y LiveCodeBench de 26,9 a 38,3 (+11,4).

El modelo se publica bajo licencia Apache 2.0, con pesos safetensors y builds GGUF oficiales (Q8_0 y Q4_K_M con imatrix, más `mmproj-F16.gguf`), y su relevancia actual radica en mostrar que la fusión de modelos puede consolidar capacidades verticales sin degradar el rendimiento general y sin necesidad de datos de entrenamiento adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5, pipeline image-text-to-text) |
| Parámetros totales | 9B (denominación del modelo; recuento no verificado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (se evaluaron benchmarks con configuración de 16K en modo thinking) |
| Tipos de cuantización | BF16 (pesos completos), GGUF Q8_0 y Q4_K_M (con imatrix), mmproj-F16 |
| Idiomas soportados | inglés, chino y multilingüe (incluye evaluación en FLORES-200 y AfriMMLU) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (raíz) y GGUF (`gguf/`) |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es el resultado de una fusión de modelos (model merging) sobre Qwen/Qwen3.5-9B aplicando el método CalibFlow con λ_gen=1.0 y dos pasadas (2-Pass). Los 16 especialistas fusionados son todos fine-tunes del mismo checkpoint base: ornith-ai/Ornith-1.5-9B (código y razonamiento), empero-ai/Qwen3.8-9B-Distill (matemáticas), ConnorYU/Qwen3.5-9B-GRPO-ifeval-v0-think-step200 (seguimiento de instrucciones), empero-ai/Qwythos-9B-v2 (razonamiento general), Tesslate/OmniCoder-9B (código), microsoft/Sico-GUI-9B y tencent/UI-Mate-9B (agentes GUI), inclusionAI/VISTA-9B y ZoomGain-9B (visión y zoom), IndexTeam/Index-Translate-9B (traducción), FreedomIntelligence/HuatuoGPT-3-9B y adidukrembzuai/MedChain-R1-9B (médico), McGill-NLP/AfriqueQwen3.5-9B-50Langs-Instruct-v1 (multilingüe africano), Alibaba-DAMO-Academy/RynnBrain1.1-9B (razonamiento espacial y embodied AI), Cloudflare/clairic-flash y tencent/WeMM-Ecom-9B (comercio electrónico).

No se han publicado en la información disponible datos sobre corpus de entrenamiento, número de tokens, técnicas de RLHF/DPO ni innovaciones de decodificación. La innovación principal documentada es el propio algoritmo CalibFlow y el pipeline de fusión Uni-Merge, descritos en el paper arXiv:2612.38977. El repo incluye además un build GGUF con cuantización imatrix, lo que reduce la degradación en cuantizaciones de 4 bits.

## Capacidades

- Generación de texto y razonamiento multi-paso, con evaluación en BBH, MMLU y GSM8K.
- Matemáticas avanzadas: MATH-500 de 51,2 a 81,0 puntos sobre el base.
- Programación: HumanEval+ y LiveCodeBench (16K), con modo thinking.
- Visión y multimodalidad: comprensión de imágenes, OCR (olmOCR-Bench), razonamiento espacial (EmbSpatial) y benchmarks de visión general (MMStar, MMMU, MMBench-EN).
- Agentes GUI: ScreenSpot-Pro y tareas de interacción con interfaces, gracias a los expertos Sico-GUI y UI-Mate.
- Zoom y alta resolución: evaluación específica en ZoomBench y HR-Bench-4K.
- Dominio médico: PathVQA y los especialistas HuatuoGPT-3 y MedChain-R1.
- Comercio electrónico: Chinese-EcomQA y el experto WeMM-Ecom.
- Traducción y multilingüismo: FLORES-200 y AfriMMLU, con foco en inglés, chino y lenguas africanas.
- Seguimiento de instrucciones: incorpora el experto GRPO-ifeval y etiquetas think para razonamiento extendido.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Automatización de atención al cliente en comercio electrónico: el modelo fusiona el experto WeMM-Ecom y capacidad multilingüe, por lo que puede gestionar consultas de producto con imágenes y texto en inglés y chino, evaluado con Chinese-EcomQA (77,46 frente a 74,57 del base).
- Agentes GUI para automatización de escritorio y móvil: los expertos Sico-GUI y UI-Mate permiten interpretar capturas de pantalla y decidir acciones; ScreenSpot-Pro sube de 41,75 a 46,87, lo que lo hace adecuado para pilotos de automatización de flujos en entornos controlados.
- Asistente de programación en producción: LiveCodeBench pasa de 26,86 a 38,29 en configuración de 16K, por lo que puede integrarse en pipelines de revisión de código o generación de tests donde se requiera razonamiento previo (modo thinking).
- Procesamiento documental con OCR: olmOCR-Bench mejora de 49,62 a 50,40 y el modelo soporta entrada de imagen, lo que permite extracción de texto y estructura en documentos escaneados, aunque la mejora es modesta y conviene combinarlo con un OCR especializado.
- Traducción automática multilingüe: FLORES-200 sube de 60,55 a 62,13 y AfriMMLU de 41,80 a 50,00, útil para traducción de contenidos hacia y desde lenguas africanas donde hay pocos modelos disponibles.
- Triage de imágenes médicas: PathVQA muestra una mejora marginal (36,90 a 37,30), por lo que solo sería adecuado como componente de apoyo en revisión humana, no como diagnóstico autónomo.
- Razonamiento espacial y robótica (embodied AI): EmbSpatial mejora de 70,40 a 81,60, lo que permite tareas de localización y comprensión de escenas en prototipos de robótica.
- Sustitución de colecciones de adaptadores: al consolidar 16 especialistas en un único checkpoint, se simplifica el despliegue en entornos con un solo endpoint y se evita el enrutamiento entre modelos.

## Benchmarks y rendimiento

Datos publicados en la model card (comparación frente al base Qwen3.5-9B):

| Benchmark | Base | UniMerge | Δ vs Base |
|---|---:|---:|---:|
| MMStar | 67,53 | 70,53 | +3,00 |
| MMMU | 57,78 | 60,33 | +2,55 |
| BBH | 52,44 | 53,78 | +1,34 |
| MMBench-EN | 89,90 | 90,60 | +0,70 |
| C-Eval | 77,27 | 77,86 | +0,59 |
| GSM8K | 69,75 | 95,38 | +25,63 |
| MMLU | 67,23 | 84,63 | +17,40 |
| AfriMMLU | 41,80 | 50,00 | +8,20 |
| FLORES-200 | 60,55 | 62,13 | +1,58 |
| Jev-Decisions | 55,40 | 66,50 | +11,10 |
| HR-Bench-4K | 72,62 | 78,63 | +6,01 |
| ScreenSpot-Pro | 41,75 | 46,87 | +5,12 |
| ZoomBench | 48,70 | 51,66 | +2,96 |
| olmOCR-Bench | 49,62 | 50,40 | +0,78 |
| EmbSpatial | 70,40 | 81,60 | +11,20 |
| Chinese-EcomQA | 74,57 | 77,46 | +2,89 |
| PathVQA | 36,90 | 37,30 | +0,40 |
| MATH-500 | 51,20 | 81,00 | +29,80 |
| LiveCodeBench | 26,86 | 38,29 | +11,43 |

Medias agregadas reportadas: 68,98 → 70,62 (+1,64) en los cinco benchmarks Common-8 con mejora, y 54,81 → 64,42 (+9,61) en los 14 benchmarks especializados. No se han publicado comparaciones frente a modelos de terceros en la información disponible.

## Requisitos de hardware

- VRAM estimada (no verificada en la fuente): en BF16 un modelo de 9B requiere en torno a 18-20 GB de pesos más caché KV; en Q8_0 aproximadamente 10-11 GB; en Q4_K_M aproximadamente 6-7 GB. Los cálculos son orientativos y no aparecen en la model card.
- GPU recomendadas para BF16: A100 40/80 GB, H100, L40S o dos RTX 4090 de 24 GB.
- LLMs en consumer GPU: en cuantización Q4_K_M debería caber en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090); en Q8_0 requiere 12-16 GB y por tanto encaja en RTX 4080/4090. Para el componente multimodal debe sumarse el `mmproj-F16.gguf`.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio mediante los GGUF oficiales; Transformers para los pesos safetensors; vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Tipo | Rendimiento destacado |
|---|---|---|---|---|---|
| UniMerge-Qwen3.5-9B-DomainMix-16in1 | 9B | no disponible | Apache 2.0 | Fusión multimodal de 16 especialistas | MMLU 84,63; GSM8K 95,38; MATH-500 81,00 |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | no disponible | Modelo base multimodal | MMLU 67,23; GSM8K 69,75; MATH-500 51,20 |
| Uni-Merge-Qwen3.5-9B-General-10in1 | 9B | no disponible | Apache 2.0 | Fusión solo de expertos generales | No disponible en la información |
| Uni-Merge-Qwen3.5-4B/2B/0.8B-DomainMix-16in1 | 4B / 2B / 0,8B | no disponible | Apache 2.0 | Variantes reducidas de la misma fusión | No disponible en la información |

No se han encontrado en la información disponible comparaciones frente a modelos de terceros (Llama, Mistral, otros Qwen) de tamaño equivalente.

## Limitaciones y advertencias

- Sesgos: al ser una fusión de fine-tunes sobre Qwen3.5-9B sin entrenamiento adicional, hereda los sesgos de los 16 especialistas y del base; la model card no documenta auditoría de sesgos.
- Alucinación: en el proceso de fusión puede producirse interferencia entre expertos; la documentación no reporta evaluación de factualidad ni tasa de alucinación.
- Mejoras muy desiguales: algunos benchmarks apenas cambian (PathVQA +0,40, C-Eval +0,59, MMBench-EN +0,70), por lo que no cabe esperar mejoras significativas en todos los dominios.
- Idiomas: la cobertura se centra en inglés y chino, con refuerzo en lenguas africanas; el rendimiento en castellano no está documentado.
- Contexto: la longitud máxima de contexto no está especificada, y los benchmarks con 16K corresponden a configuraciones de evaluación, no necesariamente al máximo soportado.
- Licencia: Apache 2.0 permite uso comercial, pero los 16 modelos base tiene cada uno sus propios términos, que conviene verificar antes de producción.
- Verificación de parámetros: el recuento de parámetros es la denominación del modelo y no está verificado por Hugging Face; el tamaño del repo (36,6 GB) sugiere presencia de múltiples formatos y cuantizaciones, no un único conjunto de pesos.
- Advertencia de benchmarking: la variante General-10in1 y las versiones 4B/2B/0,8B son alternativas que pueden comportarse distinto; conviene evaluar el modelo en la tarea concreta antes de sustituir el base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-9B-DomainMix-16in1
- Página del proyecto: https://www.inclusion-ai.org/Uni-merge/
- Repositorio del toolkit: https://github.com/inclusionAI/Uni-merge
- Paper (arXiv:2612.38977): https://arxiv.org/abs/2612.38977
- PDF del paper: https://arxiv.org/pdf/2612.38977
- Colección Uni-Merge: https://huggingface.co/collections/inclusionAI/uni-merge
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Variante 2B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-2B-DomainMix-16in1
- Variante 0.8B: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-0.8B-DomainMix-16in1
- Variante General-10in1: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-General-10in1
- GGUF oficiales: https://huggingface.co/inclusionAI/UniMerge-Qwen3.5-9B-DomainMix-16in1/tree/main/gguf
- Contacto: yelan.lj@antgroup.com, yanhong.sjtu@gmail.com
