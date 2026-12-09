# AdrienBrault/Qwen4-35B-A3B-NVFP4A16-4o6

## Resumen

Qwen4-35B-A3B-NVFP4A16-4o6 es una cuantizacion de pesos de tipo NVFP4 (4 bits) sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE multimodal (image-text-to-text) desarrollado por Qwen. La publica el usuario AdrienBrault como checkpoint listo para servir con vLLM, con el objetivo de reducir el peso en VRAM de un modelo grande manteniendo una fidelidad alta respecto al original en BF16.

La innovacion principal es el esquema "Four-Over-Six" (4/6): una cuantizacion weight-only de los expertos enrutados a NVFP4 W4A16 con grupo de 16, generada de forma determinista y sin datos de calibracion (data-free). El resto de componentes (capas densas, atencion, GDN, vision y MTP) se mantienen en BF16 exacto, y la tabla N-gram PLE se almacena en FP8 E4M3 en RAM de host.

El resultado ocupa 26,4 GB en VRAM de GPU mas 20,5 GB en RAM, lo que permite servirlo en una unica GPU de 32 GB (por ejemplo, una RTX 5090) o con tensor parallel 2 repartiendo unos 13,2 GB por GPU. La ficha tecnica es relevante para quienes quieran desplegar un modelo MoE multimodal de gran tamano en hardware consumer con una perdida de calidad medida y acotada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con atencion, capas GDN, vision y MTP |
| Parametros totales | 56.823.261.843 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se evalua a 16K y 64K en la model card) |
| Tipos de cuantizacion | NVFP4 W4A16 (4/6, grupo 16) en expertos; BF16 en densas/atencion/GDN/vision/MTP; FP8 E4M3 en tabla N-gram PLE |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), vLLM |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con expertos enrutados (40 x 256 expertos segun la tabla de memoria) y componentes densos, de atencion, GDN (probablemente gated delta net o similar), vision y MTP (multi-token prediction). Este checkpoint no reentrena el modelo: es una cuantizacion determinista de los pesos BF16 del base, sin datos de calibracion, de modo que cada byte cuantizado es una funcion determinista de los pesos originales.

La receta de cuantizacion se publica en el directorio `recipe/` bajo licencia MIT y reproduce el checkpoint byte a byte. Los expertos enrutados se cuantizan a NVFP4 W4A16 con grupo de 16, mientras que el resto de capas se copian exactas en BF16. La tabla N-gram PLE (20B, 128 shards) se guarda en FP8 E4M3 con escala por tensor y reside en RAM de host, con un coste declarado inferior a 0,001 nats. El checkpoint incluye soporte de decodificacion especulativa MTP: con 3 tokens draft en vLLM stock se reporta un 80,3 % de aceptacion y 3,41/4 tokens medios por paso.

## Capacidades

- Generacion de texto y razonamiento, incluyendo modo thinking (la model card evalua completions con thinking on/off y menciona etiquetas think).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision en BF16.
- Generacion de codigo y matematicas (la evaluacion desglosa KL por categoria de codigo, matematicas y prosa).
- Tool calling / function calling (categoria `tool` y `tool-think` en la evaluacion).
- Razonamiento multi-paso y agentes, apoyado por decodificacion especulativa MTP.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Salida estructurada (categoria `structured` en la evaluacion).

## Casos de uso

- Despliegue en GPU consumer: al ocupar 26,4 GB de VRAM mas 20,5 GB de RAM, cabe en una RTX 5090 de 32 GB, lo que permite servir un MoE multimodal grande en una sola maquina de escritorio.
- Servicio con tensor parallel 2: con unos 13,2 GB por GPU en dos RTX 5090 se obtiene mayor margen de VRAM para cache KV y contexto largo, adecuado para entornos de investigacion con hardware limitado.
- Asistente multimodal con imagenes: la torre de vision en BF16 y el pipeline image-text-to-text permiten tareas de descripcion de imagenes, VQA y extraccion de informacion de documentos.
- Generacion de codigo en produccion: el desglose de KL en codigo es el mas bajo (0,0094 en corpus congelado), lo que lo hace apto para autocompletado y refactorizacion integrados en pipelines.
- Agentes con tool calling: la evaluacion incluye categorias `tool` y `tool-think` con KL bajo (0,0170 y 0,0180), adecuado para orquestacion de herramientas y flujos multi-paso.
- Razonamiento matematico con thinking mode: el KL en matematicas es bajo (0,0121 sin thinking, 0,0148 con thinking), util para tutoria o resolucion de problemas paso a paso.
- Inferencia de contexto largo: se evalua a 16K y 64K con cache KV NVFP4, con un coste adicional de unos 0,005 nats frente a BF16 KV, lo que permite resumir documentos extensos.
- Evaluacion comparativa de cuantizaciones: al publicar receta y scripts de evaluacion, sirve como referencia reproducible para estudiar el impacto de NVFP4 en MoE multimodales.

## Benchmarks y rendimiento

La model card no publica benchmarks clasicos (MMLU, HumanEval, GSM8K), sino divergencia KL forward media frente al modelo BF16 y acuerdo top-1. Se reproduce a continuacion la tabla principal con vLLM stock y KV en BF16, TP2 sobre 2x RTX 5090:

| Checkpoint | Expertos | GPU GB | Frozen KL | Sampled KL |
|---|---|--:|--:|--:|
| primitive-ai mixed | W4A16 + 20x FP8 | 33,5 | 0,0153 (96,4 %) | 0,0310 (95,7 %) |
| AdrienBrault 4o6-FP8-15-24 | W4A16 + 10x FP8 | 29,9 | 0,0158 (95,3 %) | 0,0341 (95,3 %) |
| Este checkpoint (4o6) | W4A16 (4/6) | 26,4 | 0,0171 (94,9 %) | 0,0408 (94,9 %) |
| philbert440 | W4A16 | 26,4 | 0,0175 (95,6 %) | 0,0427 (94,9 %) |
| primitive-ai NVFP4A16 | W4A16 (min-max) | 26,4 | 0,0197 (95,6 %) | 0,0443 (94,7 %) |
| ProCreations | W4A4 nativo | 26,4 | 0,0273 (94,2 %) | 0,0624 (93,6 %) |
| RadixArk | W4A4 nativo | 26,4 | 0,0265 (94,6 %) | 0,0653 (93,6 %) |
| Enntity | W4A4 + MXFP8 | 25,0 | 0,0955 (89,8 %) | 0,2028 (88,4 %) |

Con cache KV NVFP4 y pila parcheada, este checkpoint obtiene KL frozen 0,0202 (94,1 %) y sampled 0,0455 (94,6 %); a 16K/64K el KL es 0,0258 (94,6 %). Las sondas de comportamiento dan gate estricto 86/86, respuestas conocidas 72/72 y conteo largo 12/12 en tres ejecuciones. La decodificacion especulativa MTP con 3 tokens draft alcanza 80,3 % de aceptacion y 3,41/4 tokens por paso.

## Requisitos de hardware

- VRAM de pesos: 26,4 GB en GPU (unos 13,2 GB por GPU con TP2); 20,5 GB adicionales de tabla N-gram PLE anclados en RAM de host.
- GPU recomendadas: RTX 5090 (32 GB) para una sola GPU; 2x RTX 5090 con TP2 para mayor margen de cache KV; A100/H100 de 40 u 80 GB para produccion con contexto largo.
- Cabe en GPU consumer: si, en RTX 5090 de 32 GB; en GPUs de 24 GB no cabe con este esquema sin reducir componentes.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`), con soporte de compressed-tensors, cache KV NVFP4 y MTP especulativo. Otros motores como llama.cpp u Ollama no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles de forma directa; se reporta 3,41/4 tokens medios por paso con MTP a 80,3 % de aceptacion.
- Disco: 46,9 GB (93.547 tensores) frente a 113,6 GB en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Formato expertos | VRAM pesos | KL frozen | Licencia |
|---|---|--:|--:|--:|---|
| Este checkpoint (4o6) | 56,8B totales | NVFP4 W4A16 (4/6) | 26,4 GB | 0,0171 | apache-2.0 |
| AdrienBrault 4o6-FP8-15-24 | 56,8B totales | W4A16 + 10x FP8 | 29,9 GB | 0,0158 | apache-2.0 |
| primitive-ai NVFP4A16 | 56,8B totales | W4A16 (min-max) | 26,4 GB | 0,0197 | apache-2.0 |
| ProCreations NVFP4 | 56,8B totales | W4A4 nativo | 26,4 GB | 0,0273 | apache-2.0 |

Frente a la variante FP8-15-24, este checkpoint sacrifica 3,5 GB de VRAM y gana en footprint; frente a la cuantizacion min-max de primitive-ai mejora el KL con el mismo tamano; frente a las W4A4 nativas reduce el KL aproximadamente a la mitad. Todos comparten el modelo base y licencia apache-2.0.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad medible: KL frozen 0,0171 y sampled 0,0408 frente al BF16; en categorias como prosa el KL sube a 0,0467.
- Con cache KV NVFP4 el KL aumenta (0,0202 frozen, 0,0455 sampled) y anade unos 0,005 nats a 16K/64K; conviene valorar BF16 KV si la precision es critica.
- Requiere la imagen especifica `vllm/vllm-openai:qwen4`; en vLLM stock con MTP se reporta KL ligeramente superior (0,0208 frozen, 0,0471 sampled).
- La tabla N-gram PLE en FP8 reside en RAM de host; un host con menos de 20,5 GB libres impedira el arranque.
- El checkpoint Enntity muestra problemas de compatibilidad con vLLM stock (10.159 de 10.240 expertos con escalas globales desalineadas), lo que ilustra el riesgo de servir variantes no verificadas.
- No se publican datos de sesgos, idiomas soportados ni evaluaciones de alucinacion; deben asumirse los del modelo base.
- Licencia apache-2.0 permite uso comercial, pero debe verificarse la licencia y terminos del modelo base Qwen4-35B-A3B.
- Hay variabilidad entre arranques (hasta 0,0032 en KL sampled para W4A4), por lo que las comparaciones deben hacerse con medias de varias ejecuciones.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/AdrienBrault/Qwen4-35B-A3B-NVFP4A16-4o6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FP8-15-24: https://huggingface.co/AdrienBrault/Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24
- primitive-ai mixed: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8
- primitive-ai NVFP4A16: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4A16
- philbert440: https://huggingface.co/philbert440/Qwen4-35B-A3B-NVFP4A16
- ProCreations: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4
- RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Enntity: https://huggingface.co/Enntity/Qwen4-35B-A3B-NVFP4
