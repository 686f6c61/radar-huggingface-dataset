# kutup-project/DeepSeek-V4.1-Flash-1214-UD-IQ1_M-Strata

## Resumen

DeepSeek-V4.1-Flash-1214-UD-IQ1_M-Strata es un empaquetado en un único archivo `.basalt` del modelo DeepSeek-V4.1-Flash-1214 en cuantización `UD-IQ1_M`, publicado por kutup-project. No se trata de un modelo entrenado desde cero, sino de una redistribución optimizada para el motor de inferencia nativo `strata-ds41` sobre GPUs AMD RDNA4 (`gfx1201`), que combina los pesos cuantizados de Unsloth con el drafter especulativo oficial DSpark (`mtp.*`) extraído de los safetensors originales de DeepSeek.

El pack ocupa 242,1 GiB en disco y separa explícitamente el tronco denso en alta precisión (7,63 GiB), los expertos MoE enrutados (123,13 GiB), una tabla Engram de 103 GiB residente en RAM DDR5, el drafter DSpark (7,41 GiB) y el proyector de visión en BF16 (0,91 GiB). Su relevancia radica en que permite ejecutar un modelo MoE de gran escala con ventana de contexto nativa de 1.048.576 tokens sobre dos tarjetas AMD Radeon AI PRO R9700 (64 GB de VRAM) más 256 GB de DDR5, con decodificación especulativa de 5 tokens y cero lecturas a NVMe en tiempo de ejecución.

La arquitectura del modelo base es MoE con atención dispersa top-K=512 MQA y KV comprimida en FP8/FP4, e incorpora un mecanismo Engram de dos capas con 768 millones de filas. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa top-K=512 MQA, KV comprimida FP8/FP4 y tabla Engram de 2 capas (768M filas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 40 capas × 384 expertos enrutados) |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | UD-IQ1_M (Unsloth Dynamic 3.0) para expertos MoE; IQ4_NL para la tabla Engram; BF16 para el proyector de visión; FP8 para KV cache |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (pack único de 242,1 GiB); base en GGUF y safetensors |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer de mezcla de expertos (MoE) con 40 capas y 384 expertos enrutados por capa. La atención es dispersa con top-K=512 sobre MQA (multi-query attention) y caché KV comprimida en FP8/FP4, lo que permite sostener una ventana nativa de 1.048.576 tokens. Una innovación destacable es la tabla Engram: dos capas con 768 millones de filas almacenadas en `IQ4_NL`, que en el motor `strata-ds41` se mantiene residente al 100 % en RAM DDR5 sin tráfico a NVMe durante la inferencia.

El empaquetado añade el drafter especulativo oficial DSpark (`mtp.*`, 5 tokens de borrador) extraído de los safetensors `model-00044..00046-of-00048` del repositorio original de DeepSeek, y el proyector de visión `mmproj-BF16.gguf` de Unsloth. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El pack está construido para el motor `strata-ds41` (HIP nativo `gfx1201`) y `kutup-inference`, con APIs compatibles con OpenAI (`/v1/chat/completions`, `/v1/models`) y Anthropic (`/v1/messages` con bloques `thinking`).

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (bloques `thinking` vía API Anthropic).
- Capacidades multimodales de visión mediante el proyector `mmproj` en BF16.
- Decodificación especulativa con DSpark de 5 tokens (`d=5`), con perfil de enrutamiento aprendido.
- Contexto largo nativo de 1.048.576 tokens con atención dispersa top-K=512.
- Soporte de APIs compatibles con OpenAI y Anthropic para integración directa.
- No se dispone de información sobre tool calling, function calling, agentes o capacidades multilingües específicas.

## Casos de uso

- Análisis de documentos extensos: la ventana nativa de 1M tokens permite procesar libros completos, expedientes o bases de código sin troceado, con atención dispersa top-K=512 que limita el coste computacional.
- Asistentes de razonamiento con modo de pensamiento: los bloques `thinking` de la API Anthropic permiten exponer cadenas de razonamiento en aplicaciones de análisis técnico o científico.
- Inferencia multimodal en local: el proyector de visión en BF16 habilita consultas sobre imágenes dentro del mismo pipeline de texto.
- Despliegue soberano sobre hardware AMD: el pack está optimizado para RDNA4 (`gfx1201`) con dos R9700 y 256 GB DDR5, adecuado para entornos que exigen GPU AMD y control de datos.
- Servicio de API compatible con OpenAI/Anthropic: la doble compatibilidad permite sustituir endpoints existentes sin reescribir clientes.
- Evaluación de decodificación especulativa: el drafter DSpark de 5 tokens y el perfil de enrutamiento aprendido sirven como banco de pruebas para investigar aceleración de inferencia MoE.

## Benchmarks y rendimiento

Datos verificados por el autor en `2× AMD Radeon AI PRO R9700 (64 GB VRAM) + 256 GB DDR5 + Ryzen 5 9600X`:

| Metrica | Valor |
|---|---|
| Lecturas NVMe en runtime | 0 (181,5 GiB en DDR5 + 52,6 GiB en VRAM) |
| Carga en frío | ~44 s |
| Contexto | 1.048.576 tokens |
| Decode (DSpark `d=5`, perfil aprendido) | ~42,75 tok/s (88,7 % de acierto de expertos en GPU, 4,55 tok/step) |
| Prefill (chunking MoE de 64 tokens) | ~45,85 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 52,6 GiB en VRAM en la configuración verificada, con 181,5 GiB adicionales en RAM DDR5.
- GPU recomendadas: 2× AMD Radeon AI PRO R9700 (64 GB VRAM total) como configuración de referencia; arquitectura RDNA4 (`gfx1201`).
- No cabe en GPU de consumo: el pack completo ocupa 242,1 GiB y requiere al menos 256 GB de RAM DDR5 además de la VRAM.
- Opciones de despliegue: motor nativo `strata-ds41` (HIP `gfx1201`) y `kutup-inference`; APIs compatibles con OpenAI y Anthropic. No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: decode ~42,75 tok/s y prefill ~45,85 tok/s en la configuración de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-UD-IQ1_M-Strata | no disponible (MoE 40×384) | 1.048.576 | MIT | `.basalt` (242,1 GiB) | Pack para `strata-ds41` en AMD RDNA4 |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | 1.048.576 | MIT | safetensors | Modelo base original |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | no disponible | 1.048.576 | MIT | GGUF (5 shards, UD-IQ1_M) | Cuantización dinámica de Unsloth |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría.

## Limitaciones y advertencias

- La cuantización `UD-IQ1_M` es de muy baja precisión (1 bit mixto), con pérdida de calidad esperable frente al modelo en BF16/FP16.
- El pack está diseñado específicamente para el motor `strata-ds41` sobre `gfx1201`; no se garantiza su uso en otros motores o GPUs.
- No se dispone de información sobre sesgos, idiomas soportados ni evaluación de alucinación.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria.
- La licencia MIT aplica al pack y al modelo base según el autor; conviene verificar los términos del modelo original de DeepSeek antes de uso comercial.
- El tamaño de 242,1 GiB y la dependencia de 256 GB de DDR5 limitan el despliegue a servidores de gama alta.

## Enlaces

- Hugging Face: https://huggingface.co/kutup-project/DeepSeek-V4.1-Flash-1214-UD-IQ1_M-Strata
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantización GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Repositorio kutup-strata: https://github.com/kutup-project
- Repositorio kutup-inference: https://github.com/kutup-project/kutup-inference
