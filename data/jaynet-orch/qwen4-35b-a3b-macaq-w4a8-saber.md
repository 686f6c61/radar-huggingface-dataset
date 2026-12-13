# jaynet-orch/Qwen4-35B-A3B-MACaQ-W4A8-SABER

## Resumen

Qwen4-35B-A3B-MACaQ-W4A8-SABER es un empaquetado cuantizado del modelo Qwen4-35B-A3B de Alibaba Cloud (Qwen Team), publicado por el usuario jaynet-orch. No es un modelo nuevo ni un fine-tune: es una distribución autocontenida de pesos cuantizados con el algoritmo MACaQ en precisión W4A8-iu8, pensada para ejecutarse exclusivamente con el motor Saber JayNet sobre dos GPU AMD Radeon AI PRO R9700 (arquitectura RDNA4, ROCm gfx1201).

El modelo base es un MoE de 35.000 millones de parámetros totales con 3.000 millones activos, 40 capas, 256 expertos, atención híbrida Gated DeltaNet más QSA GQA8 con top-512, Hyper-Connections de 4 flujos y una tabla PLE de n-gramas transmitida desde host. El pack incluye además una torre de visión nativa en BF16 y un drafter especulativo DFlash2, lo que lo convierte en un artefacto multimodal image-text-to-text completo.

Su relevancia es fundamentalmente práctica: demuestra que es posible servir un MoE multimodal de 35B en un par de GPU de consumo profesional AMD con un empaquetado de 63,6 GB que cabe en un solo download, sin depender de `transformers` ni de GGUF. El interés es acotado a un stack muy concreto (Saber JayNet, ROCm, RDNA4), pero dentro de ese nicho resuelve el problema de despliegue end-to-end.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas, Gated DeltaNet + QSA GQA8 (sparse top-512), 4-stream Hyper-Connections, 256 expertos enrutados + 1 compartido |
| Parametros totales | 35B (aproximado, según nombre del modelo base) |
| Parametros activos | 3B (aproximado, según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MACaQ W4A8-iu8 (block-32 Hadamard + full-Hessian flip-refinement); W8A8-iu8 en proyecciones de salida; BF16 en lm_head, embeddings, routers, normas y visión |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Pack binario nativo Saber (`quant: "macaq_iu8/1"`), no compatible con `transformers` ni GGUF; estructura `rank0/`, `rank1/`, `shared/`, `ple/`, `vision/`, `dflash2/` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina atención lineal Gated DeltaNet con atención QSA GQA8 dispersa (top-512) en un esquema híbrido por capas, e incorpora Hyper-Connections de 4 flujos y una tabla PLE de n-gramas que en este pack se transmite desde host (38,15 GiB empaquetados aparte). El MoE cuenta con 256 expertos enrutados más uno compartido. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) del modelo original en la información proporcionada.

La innovación de este pack es la cuantización MACaQ: rotación Hadamard por bloques de 32, recorte ponderado por Hessiana y refinamiento por flip sobre la Hessiana completa, calibrado con propagación de activaciones realmente cuantizadas. La calibración usó 91 secuencias y 156.232 tokens (132.730 tokens enmascarados para la Hessiana), con un 10,5% de trayectorias de agente y un 89,5% de datos públicos (fineweb-edu, CodeFeedback, OpenThoughts-114k, hermes-function-calling y ultrachat_200k). Se aplica W4A8-iu8 a las proyecciones `gdn.in_proj_qkvz`/`attn.qkv` y a todos los expertos, y se promueve a W8A8-iu8 las proyecciones `gdn.out_proj`/`attn.o_proj`. El `lm_head` se almacena en BF16 completo. El pack incluye un drafter especulativo DFlash2 (754 MiB, `block_size=8`, taps en capas 19, 23, 27, 31 y 35) y una torre de visión BF16 de 852 MiB por rango.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento nativo (bloques con etiquetas think en el template de Qwen4).
- Generación y edición de código, incluyendo formato de instrucciones de código.
- Tool calling y function calling (el template nativo de Qwen4 lo soporta y la calibración incluyó datos de function calling).
- Razonamiento agéntico multi-paso (la calibración incluyó trayectorias de agente).
- Comprensión de imágenes: torre de visión BF16 nativa con M-RoPE 3D y pipeline image-text-to-text.
- Decodificación especulativa integrada mediante el drafter DFlash2, que acelera la generación.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional multimodal autoalojado: el pack incluye torre de visión y drafter especulativo, por lo que puede atender consultas con imagen y texto en una API compatible con OpenAI servida localmente, sin salida a la nube.
- Automatización de agentes con tool calling: el modelo base está entrenado y calibrado con trayectorias de agente y formato nativo de function calling, lo que permite construir pipelines de razonamiento multi-paso con llamadas a herramientas.
- Generación de código en entornos con requisito de soberanía de datos: al ejecutarse en hardware propio con licencia Apache-2.0, encaja en equipos que no pueden enviar código a APIs externas.
- Procesamiento de documentación técnica con imágenes: la torre de visión permite extraer información de capturas, diagramas o documentos escaneados dentro de un flujo de texto.
- Despliegue en clústeres AMD RDNA4: es una de las pocas opciones de servir un MoE de 35B multimodal en dos Radeon AI PRO R9700 con ROCm, útil para laboratorios con hardware AMD.
- Evaluación e investigación de cuantización: el pack documenta receta de calibración y métricas de calidad frente a BF16 y MXFP4, por lo que sirve como referencia reproducible para estudiar el impacto de W4A8 en MoE multimodales.
- Servicio de inferencia de baja latencia con decodificación especulativa: el drafter DFlash2 integrado reduce el coste por token en cargas de generación larga.

## Benchmarks y rendimiento

La model card reporta una evaluación de calidad de cuantización sobre 16 secuencias de validación estrictamente disjuntas (21.126 tokens enmascarados) frente a logits BF16 exactos, comparando con un pack MXFP4 W4A8 previo. La tabla de resultados aparece truncada en la información disponible, por lo que solo se puede confirmar la existencia de la comparación y no los valores numéricos.

| Split | Metrica | MXFP4 W4A8 previo | Este pack (MACaQ W4A8-iu8) |
|---|---|---|---|
| Held-out (16 secuencias) | Calidad vs BF16 | no disponible (tabla truncada) | no disponible (tabla truncada) |

Dato aislado mencionado en la model card: la cuantización opcional del `lm_head` a Hadamard-32 W8A8 en tiempo de carga reporta un KL Top-5 de 0,000352, un 100,00% de coincidencia Top-1 y una aceleración de 3,03× en la evaluación de la cabeza de salida. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el pack completo ocupa 63,6 GB en disco (59,2 GiB); los pesos objetivo cuantizados son 18,62 GiB, la tabla PLE 38,15 GiB (transmitida desde host), la visión 852 MiB por rango y el drafter 754 MiB. El reparto TP=2/EP=2 implica que la tabla PLE se sirve desde memoria host, no desde VRAM.
- GPU recomendadas: dos AMD Radeon AI PRO R9700 (RDNA4, gfx1201) con ROCm; es el hardware para el que está construido el pack.
- GPU de consumo: sí, en el sentido de que las R9700 son tarjetas profesionales de consumo, pero no es compatible con GPU NVIDIA ni con el stack CUDA en el estado actual.
- Opciones de despliegue: exclusivamente Saber JayNet v0.14.0+ (recomendado v0.14.2+, rama `jaynet-integration`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni `transformers`. El motor upstream GGZ14/saber-engine no incluye el ejecutor MACaQ de Qwen4-35B-A3B, el streamer PLE, el drafter DFlash2 ni la torre de visión.
- Latencia y throughput: no disponibles en la información proporcionada, más allá de la aceleración de 3,03× en la evaluación del `lm_head` cuantizado on-the-fly y del uso de decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16 original) | 35B totales / 3B activos | no disponible | Apache-2.0 | `transformers` / safetensors | Referencia de calidad exacta; requiere mucho más espacio y VRAM |
| Qwen4-35B-A3B-GGUF (unsloth) | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF / llama.cpp | Portable a muchas plataformas; sin el drafter DFlash2 ni el empaquetado TP2 nativo |
| Qwen4-35B-A3B-Dflash2 (RadixArk) | 35B totales / 3B activos | no disponible | Apache-2.0 | safetensors | Variante con drafter especulativo, sin cuantización W4A8 |
| Este pack (jaynet-orch) | 35B totales / 3B activos | no disponible | Apache-2.0 | Binario nativo Saber JayNet | Cuantización W4A8-iu8, visión y DFlash2 integrados; atado a ROCm/RDNA4 |

## Limitaciones y advertencias

- Compatibilidad extremadamente restringida: solo funciona con Saber JayNet v0.14.0+ sobre ROCm y GPU RDNA4 (gfx1201). No es un checkpoint `transformers` ni GGUF, por lo que no se puede usar con las herramientas habituales del ecosistema.
- Dependencia de hardware AMD: no hay soporte CUDA ni NVIDIA documentado; migrar a otra plataforma requiere reconvertir los pesos.
- La tabla PLE se transmite desde host, lo que introduce dependencia del ancho de banda de PCIe y de la RAM del sistema; el rendimiento real puede degradarse si el host no acompaña.
- La cuantización W4A8 introduce pérdida de calidad respecto a BF16; la model card solo ofrece una comparación parcial (tabla truncada) y no benchmarks estándar, por lo que la magnitud real de la degradación no está cuantificada de forma pública.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de fidelidad en la información disponible.
- Sesgos conocidos del modelo base no documentados en la información proporcionada.
- Idiomas soportados no especificados; no se puede garantizar calidad multilingüe más allá de lo que ofrezca el modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el pack incorpora componentes de terceros (MACaQ de Huawei CSL, DFlash2 de RadixArk, visión de unsloth, motor Saber de GGZ14) cuyas licencias deben respetarse por separado; revisar `LICENSE` y `NOTICE` incluidos.
- El número de descargas (37) y de likes (0) es muy bajo, lo que sugiere poca validación comunitaria del pack.
- No hay información sobre contexto máximo, por lo que planificar cargas de contexto largo es arriesgado sin verificación previa.

## Enlaces

- Hugging Face del pack: https://huggingface.co/jaynet-orch/Qwen4-35B-A3B-MACaQ-W4A8-SABER
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- GGUF de unsloth (origen de la torre de visión): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor Saber JayNet: https://github.com/jspawn/saber-jaynet
- Motor Saber Engine original: https://github.com/GGZ14/saber-engine
- Algoritmo MACaQ (Huawei CSL): https://github.com/huawei-csl/MACaQ
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset CodeFeedback-Filtered-Instruction: https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
- Dataset OpenThoughts-114k: https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k
- Dataset hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
