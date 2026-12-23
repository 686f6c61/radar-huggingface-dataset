# GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-vLLM

## Resumen

Muse-Glimmer-1.5-30B-INT4-vLLM es un checkpoint cuantizado en INT4 de 30B parámetros derivado de Muse Glimmer 1.5 30B de Meta (licencia Apache-2.0), publicado por el usuario GuilhermeCBR. No es una release oficial de Meta: es una build comunitaria que reempaqueta los códigos de 4 bits y los offsets del checkpoint INT4 original de Meta —entrenado con quantization-aware training— para que vLLM lo sirva con sus propios kernels Marlin (texto, vision tower y drafter) en lugar de un lector personalizado. El objetivo es ejecutar un modelo multimodal de 30B en GPUs Ampere consumer como la RTX 3090.

El checkpoint ocupa 15,51 GiB, frente a los 55,46 GiB del BF16 original, y mantiene una fidelidad alta respecto a BF16: 93,79 % de acuerdo top-1 en el conjunto "assistant", 90,21 % en texto y 89,85 % en portugués de Brasil, con perplejidad prácticamente idéntica (-2,6 % / +2,7 % / +2,1 %). La diferencia clave frente al INT4 oficial de Meta es el rendimiento en Ampere: el checkpoint de Meta se sirve con un plugin comunitario y activaciones INT8, mientras que esta build usa activaciones de 16 bits y los kernels Marlin de vLLM, logrando 95 tok/s en prosa y 333 tok/s en código con dos RTX 3090.

Es relevante porque demuestra que un modelo multimodal de 30B cuantizado a 4 bits puede servirse en dos GPUs consumer con PCIe 3.0 sin NVLink, con un pool de KV de 3,23 millones de tokens y decodificación especulativa mediante un drafter INT4 de 1,67 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text con vision tower y drafter para decodificacion especulativa; familia muse_glimmer) |
| Parametros totales | 30B (segun el nombre del checkpoint; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (contexto usado en las mediciones de rendimiento) |
| Tipos de cuantizacion | INT4 (pesos, con codigos y offsets del checkpoint QAT de Meta); activaciones de 16 bits; KV cache FP8 en las capas globales |
| Idiomas soportados | no disponible (las evaluaciones cubren texto general, "assistant" y portugues de Brasil) |
| Licencia | Apache-2.0 (con la USAGE_POLICY.md de Meta aplicable) |
| Formato de pesos | safetensors (compressed-tensors), 15,51 GiB; repo de 16,7 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es el modelo Muse Glimmer 1.5 30B de Meta, un modelo multimodal de tipo image-text-to-text que incluye un vision tower y un drafter para decodificacion especulativa. El checkpoint base fue entrenado por Meta con quantization-aware training (QAT) para pesos INT4 y activaciones INT8. Esta build comunitaria no reentrena: conserva los códigos de 4 bits y los offsets del checkpoint INT4 de Meta sin tocar y reordena el layout para que vLLM use sus kernels Marlin en texto, vision tower y drafter.

La innovacion tecnica principal es la sustitución del lector personalizado por los kernels Marlin nativos de vLLM, lo que permite servir el modelo en GPUs Ampere (RTX 3090) con activaciones de 16 bits en lugar de INT8. Las mediciones de calidad se hicieron offline contra BF16 sobre 48 secuencias retenidas de 4.096 tokens, midiendo acuerdo top-1, cambio de perplejidad y divergencia KL. Las de velocidad se hicieron en un host con tarjetas clase RTX 3090 sobre PCIe 3.0 sin NVLink, contexto de 1M tokens, siete tokens de draft y muestreo de Meta (temperatura 1.0, top_p 0.95, top_k 64).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Procesamiento de imagen y texto (image-text-to-text) mediante vision tower; verificacion de vision con 21/24 imagenes correctas en configuracion de 2 y 4 tarjetas.
- Razonamiento matematico: GSM8K con 1.319 preguntas alcanza 0,9727 en el checkpoint INT4 de Meta con plugin comunitario (no medido en esta build).
- Generacion de codigo: 333 tok/s en codigo con dos RTX 3090.
- Decodificacion especulativa mediante drafter INT4 separado (1,78 tokens por paso con INT4-vLLM).
- Contexto largo de hasta 1M tokens con KV cache FP8 en capas globales.
- Multilingue: evaluado en texto general y portugues de Brasil; lista completa de idiomas no disponible.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1M tokens con KV cache FP8) en dos RTX 3090, lo que permite mantener historiales extensos sin truncar.
- Generacion de codigo en producción: con 333 tok/s en codigo sobre dos RTX 3090 y decodificacion especulativa, es adecuado para autocompletado y generacion de codigo en pipelines internos con presupuesto de hardware consumer.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados; la verificacion de vision dio 21/24 aciertos.
- Asistentes de investigación en portugués de Brasil: el checkpoint mantiene 89,85 % de acuerdo top-1 con BF16 en PT-BR, por lo que es viable para prototipos y despliegues en ese idioma.
- Despliegue en infraestructura Ampere existente: al usar kernels Marlin de vLLM, se integra en servidores con RTX 3090 o A-series sin necesidad de GPUs Blackwell.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de INT4 frente a BF16 en un modelo multimodal de 30B, con métricas de KL y perplejidad publicadas.
- Servicio de alto rendimiento con vLLM: con dos tarjetas alcanza 269 tok/s totales a 16 peticiones concurrentes, adecuado para cargas batch moderadas.

## Benchmarks y rendimiento

Calidad offline contra BF16 (48 secuencias retenidas de 4.096 tokens):

| Metrica | BF16 (original) | Meta INT4 | Este checkpoint |
|---|---:|---:|---:|
| Tamano | 55,46 GiB | 14,92 GiB | 15,51 GiB |
| Top-1 vs BF16: assistant / text / PT-BR | 100 % | 93,76 % / 90,13 % / 89,74 % | 93,79 % / 90,21 % / 89,85 % |
| Perplejidad vs BF16: assistant / text / PT-BR / code | 0 | -2,6 % / +2,6 % / +2,0 % / -0,3 % (ns) | -2,6 % / +2,7 % / +2,1 % / -0,4 % (ns) |
| KL vs BF16: assistant / text / PT-BR | 0 | 0,0720 / 0,0677 / 0,0867 | 0,0720 / 0,0683 / 0,0877 |
| GSM8K (1.319 preguntas) | 0,9750 | 0,9727 (plugin comunitario) | no medido |

Rendimiento en servidor (RTX 3090, PCIe 3.0 sin NVLink, contexto 1M, 7 tokens de draft, KV FP8):

| Configuracion | KV pool | Prosa / codigo (tok/s) | Total tok/s a 1 / 4 / 8 / 16 peticiones |
|---|---:|---|---|
| Dos tarjetas | 3,23M | 95 / 333 | 81 / 206 / 252 / 269 |
| Cuatro tarjetas con vision | 7,75M | 82-83 / 203 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 15,51 GiB; con dos RTX 3090 (24 GB cada una) cabe con margen para KV cache FP8 y pool de 3,23M tokens.
- GPU recomendadas: RTX 3090 (objetivo declarado, clase Ampere); no requiere Blackwell, a diferencia del NVFP4 de Meta.
- Cabe en consumer GPU: si, en dos RTX 3090; el BF16 original (55,46 GiB) no cabe.
- Opciones de despliegue: vLLM con kernels Marlin (texto, vision tower y drafter); el drafter INT4 se sirve como modelo separado de 1,67 GiB.
- Latencia y throughput estimados: 95 tok/s en prosa y 333 tok/s en codigo con dos tarjetas; 269 tok/s totales a 16 peticiones concurrentes; 1,78 tokens por paso con decodificacion especulativa.
- Con cuatro tarjetas y vision tower: KV pool de 7,75M tokens.

## Comparativa con modelos similares

| Modelo | Tamano (GiB) | Top-1 vs BF16 (assistant/text/PT-BR) | GSM8K | 2x RTX 3090 prosa/codigo (tok/s) | Licencia |
|---|---:|---|---:|---|---|
| Meta BF16 (original) | 55,46 | 100 % | 0,9750 | no cabe | Apache-2.0 |
| Meta NVFP4 (evaluado weight-only) | 16,21 | 94,19 % / 92,17 % / 91,59 % | n/m | n/m (no se sirve en Ampere) | Apache-2.0 |
| Meta INT4 | 14,92 | 93,76 % / 90,13 % / 89,74 % | 0,9727 | 79 / 324 (plugin comunitario) | Apache-2.0 |
| Este checkpoint (INT4-vLLM) | 15,51 | 93,79 % / 90,21 % / 89,85 % | no medido | 95 / 333 | Apache-2.0 |
| INT4-Hybrid | 16,64 | 93,78 % / 90,57 % / 90,24 % | 0,9719 | 84 / 231 | Apache-2.0 |
| W4 | 16,99 | 95,14 % / 92,67 % / 92,45 % | 0,9727 | 99 / 277 | Apache-2.0 |
| W8 | 29,39 | 98,93 % / 98,68 % / 98,50 % | 0,9750 | n/m | Apache-2.0 |

## Limitaciones y advertencias

- Build comunitaria: no esta publicada, respaldada ni afiliada a Meta; la USAGE_POLICY.md de Meta se aplica ademas de la licencia Apache-2.0.
- Usa activaciones de 16 bits, mientras que Meta entreno el modelo con activaciones INT8; puede haber diferencias menores de calidad frente al uso previsto.
- La evaluacion de calidad es offline sobre 48 secuencias de 4.096 tokens; no sustituye una evaluacion de tareas completas.
- GSM8K no se ha medido en este checkpoint concreto.
- La verificacion de vision dio 21/24 imagenes correctas; hay margen de error en tareas visuales.
- Las diferencias de velocidad inferiores a ~10 % no se resuelven en las mediciones.
- No hay informacion sobre sesgos, idiomas soportados completos ni riesgo de alucinacion especifico.
- La cuantizacion INT4 introduce una divergencia KL de 0,072-0,088 respecto a BF16, mayor en PT-BR.
- El recuento de parametros del repo no esta verificado; el tamano de 30B proviene del nombre del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-vLLM
- Repositorio con codigo, parches, recetas y mediciones: https://github.com/guilhermedemelocabral/muse-glimmer-1.5-int4-vllm-ampere
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Meta BF16 original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Meta NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Variante INT4-Hybrid: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-Hybrid
- Variante W4: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W4
- Variante W4W6: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W4W6
- Variante W6: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W6
- Variante W8: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W8
- Drafter INT4: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-assistant-vLLM
