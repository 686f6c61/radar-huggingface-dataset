# GuilhermeCBR/Muse-Glimmer-1.5-30B-W8

## Resumen

Muse-Glimmer-1.5-30B-W8 es una cuantizacion de 8 bits (round-to-nearest) del modelo multimodal Muse-Glimmer-1.5-30B publicado por Meta, realizada por un tercero (GuilhermeCBR) y distribuida bajo licencia Apache-2.0. El checkpoint deriva del modelo base en BF16 y se presenta como la variante de cuantizacion mas fiel al original de la familia: ocupa el 53 % del tamano del BF16 (29,39 GiB frente a 55,46 GiB) manteniendo una concordancia del 98,93 % en el token mas probable (top-1) respecto al modelo original en texto asistente.

El modelo es de tipo image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto, con soporte para despliegue en vLLM y cuantizacion basada en `compressed-tensors`. Esta pensado para ejecutarse en GPUs de gama consumer de la generacion Ampere, en concreto tarjetas de la clase RTX 3090, donde el BF16 original no cabe y las alternativas INT4 de Meta pierden mas calidad. La ficha describe las caracteristicas del checkpoint cuantizado W8, no las del modelo base de Meta, del que no se dispone de informacion detallada en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; arquitectura interna no documentada en la informacion disponible) |
| Parametros totales | no disponible (el nombre comercial indica 30B, pero el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 de tokens (segun las mediciones de velocidad realizadas con contexto de 1M tokens) |
| Tipos de cuantizacion | W8 (8 bits, round-to-nearest) sobre pesos; cache KV en FP8 en las capas globales durante las pruebas |
| Idiomas soportados | no disponible (las evaluaciones cubren texto general, texto asistente y portugues de Brasil, PT-BR) |
| Licencia | Apache-2.0 (con la politica de uso de Meta aplicable a los pesos derivados) |
| Formato de pesos | safetensors, con `compressed-tensors`; compatible con vLLM |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de transformer, mecanismos de atencion, composicion del dataset de entrenamiento, numero de tokens vistos o si se aplico RLHF/DPO). La documentacion disponible solo indica que el modelo es multimodal (image-text-to-text) y que el checkpoint W8 es una cuantizacion round-to-nearest a 8 bits de los pesos en BF16, realizada con la libreria `compressed-tensors` para su uso en vLLM.

La innovacion tecnica destacable de este checkpoint es la fidelidad de la cuantizacion: frente al BF16 original, el W8 mantiene un 98,93 % de concordancia top-1 en texto asistente, un 98,68 % en texto general y un 98,50 % en portugues de Brasil, con una divergencia KL media de 0,0083 / 0,0041 / 0,0079 respectivamente. La perplejidad no empeora de forma estadisticamente significativa (intervalos de confianza del 95 % que incluyen cero). En GSM8K (1.319 preguntas) obtiene 0,9750, identico al BF16 (aunque esa ejecucion uso la torre de vision en BF16 con los mismos pesos de texto). Las mediciones de velocidad se realizaron con el drafter DFlash-2 (decodificacion especulativa con siete tokens draft), cache KV en FP8 en las capas globales y muestreo de Meta (temperatura 1,0, top_p 0,95, top_k 64).

## Capacidades

- Generacion de texto conversacional y de texto general, con calidad practicamente identica al BF16 segun las metricas de concordancia top-1 y KL.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), con torre de vision.
- Razonamiento matematico: 0,9750 en GSM8K (1.319 preguntas), igual que el modelo original en BF16.
- Generacion de codigo: las mediciones de velocidad incluyen generacion de codigo (126 tok/s en 4x RTX 3090), lo que indica capacidad de generacion de codigo, aunque no se reportan benchmarks de codigo.
- Soporte multilingue limitado en las evaluaciones a texto general, texto asistente y portugues de Brasil (PT-BR); no se documentan otros idiomas.
- Compatible con vLLM, incluida decodificacion especulativa mediante el drafter DFlash-2 (1,78 tokens por paso con INT4-vLLM).
- No se documenta soporte de tool calling, function calling, agentes o modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Despliegue en GPUs consumer de gama alta: el checkpoint ocupa 29,39 GiB, por lo que cabe en configuraciones de 4x RTX 3090 (tensor parallel 2 x pipeline parallel 2) con la torre de vision cargada, permitiendo servir un modelo de 30B multimodal en hardware Ampere sin recurrir a INT4.
- Asistente conversacional multimodal de calidad casi BF16: con un 98,93 % de concordancia top-1 respecto al original, es adecuado para aplicaciones donde la fidelidad al modelo de referencia es critica y no se puede asumir la perdida de calidad de las variantes INT4 (93,76 %).
- Procesamiento de documentos con imagenes: al aceptar entradas image-text-to-text, puede usarse para extraer y resumir informacion de capturas, diagramas o documentos escaneados combinados con instrucciones de texto.
- Razonamiento matematico en produccion: el rendimiento en GSM8K (0,9750) lo hace apto para tutoria o resolucion automatizada de problemas aritmeticos de varios pasos.
- Generacion de codigo asistida: con 126 tok/s en 4x RTX 3090 en generacion de codigo, es viable para autocompletado o generacion de fragmentos en entornos de desarrollo con infraestructura local.
- Contexto largo: la ventana de 1M tokens permite analisis de repositorios completos, libros o conversaciones extensas sin truncado, con un pool de cache KV de 5,82M tokens en 4 tarjetas.
- Servicio en portugues de Brasil: las metricas especificas para PT-BR (98,50 % top-1) respaldan su uso en aplicaciones en ese idioma.
- Evaluacion e investigacion de cuantizacion: sirve como referencia para comparar tecnicas de cuantizacion (W8, W6, W4, INT4, NVFP4) sobre el mismo modelo base.

## Benchmarks y rendimiento

| Metrica | BF16 (original) | Meta INT4 | Este checkpoint (W8) |
|---|---:|---:|---:|
| Tamano | 55,46 GiB | 14,92 GiB | 29,39 GiB |
| Top-1 vs BF16: asistente / texto / PT-BR | 100 % | 93,76 % / 90,13 % / 89,74 % | 98,93 % / 98,68 % / 98,50 % |
| Perplejidad vs BF16: asistente / texto / PT-BR | 0 | -2,6 % / +2,6 % / +2,0 % | +0,1 % (ns) / 0,0 % (ns) / 0,0 % (ns) |
| KL vs BF16: asistente / texto / PT-BR | 0 | 0,0720 / 0,0677 / 0,0867 | 0,0083 / 0,0041 / 0,0079 |
| GSM8K (1.319 preguntas) | 0,9750 | 0,9727 | 0,9750 |
| 4x RTX 3090: prosa / codigo (tok/s) | 34-35 / 103 | 82-83 / 203 | 61-64 / 126 |
| Pool de KV con vision (4 tarjetas) | 1,31M | 7,75M | 5,82M |

Notas: las metricas de calidad se midieron offline contra BF16 sobre 48 secuencias reservadas de 4.096 tokens. Top-1 es la concordancia del token mas probable con BF16; la perplejidad es el cambio en el log-likelihood negativo del token real x100 (positivo es peor); "(ns)" indica que el intervalo de confianza del 95 % incluye cero. Las velocidades son decodificacion de una sola peticion con el drafter DFlash-2, siete tokens draft y cache KV FP8; las diferencias inferiores al 10 % no se consideran resueltas. La medicion del BF16 en 4 tarjetas uso quince tokens draft, cache KV BF16 y sin torre de vision, por lo que no es directamente comparable.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint pesa 29,39 GiB en pesos; con cache KV y overhead de ejecucion, requiere configuraciones de 4x RTX 3090 (24 GiB cada una) para servir con torre de vision y contexto de hasta 1M tokens (pool de KV de 5,82M tokens).
- GPUs recomendadas: RTX 3090 (clase Ampere, objetivo declarado del checkpoint); no se documentan mediciones en A100, H100 u otras.
- Cabe en GPU consumer: si, en 4x RTX 3090; no se reportan mediciones en 2x RTX 3090 para este checkpoint (marcado como "n/m").
- Opciones de despliegue: vLLM (con `compressed-tensors`), con soporte de tensor parallel 2 y pipeline parallel 2; decodificacion especulativa con el drafter DFlash-2 (checkpoint INT4-assistant-vLLM de 1,67 GiB, 1,78 tokens por paso con INT4-vLLM).
- Throughput estimado: 61-64 tok/s en prosa y 126 tok/s en codigo en 4x RTX 3090 (tensor parallel 2 x pipeline parallel 2, vision cargada, sonda corta). No hay datos de latencia absoluta.

## Comparativa con modelos similares

| Modelo | Tamano (GiB) | Top-1 vs BF16 (asistente) | KL vs BF16 (asistente) | GSM8K | 4x RTX 3090 prosa / codigo (tok/s) | Licencia |
|---|---:|---:|---:|---:|---|---|
| Meta BF16 (original) | 55,46 | 100 % | 0 | 0,9750 | 34-35 / 103 | Apache-2.0 |
| Meta INT4 | 14,92 | 93,76 % | 0,0720 | 0,9727 | n/m | Apache-2.0 |
| Muse-Glimmer-1.5-30B-INT4-vLLM | 15,51 | 93,79 % | 0,0720 | no medido | 82-83 / 203 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-W4 | 16,99 | 95,14 % | 0,0615 | 0,9727 | 80-84 / 237 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-W6 | 23,47 | 98,15 % | 0,0175 | 0,9735 | 72-81 / 178 | Apache-2.0 |
| **Muse-Glimmer-1.5-30B-W8 (este)** | 29,39 | 98,93 % | 0,0083 | 0,9750 | 61-64 / 126 | Apache-2.0 |

La comparativa se limita a los checkpoints de la misma familia y proyecto; no se dispone de datos de modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Es una compilacion comunitaria: no esta publicada, respaldada ni afiliada a Meta. Los pesos derivan del modelo de Meta bajo Apache-2.0, pero la politica de uso de Meta (`USAGE_POLICY.md`) es aplicable.
- No se dispone de informacion sobre sesgos del modelo base ni sobre riesgos de alucinacion especificos; al ser una cuantizacion fiel al BF16 (KL de 0,0083), hereda el comportamiento del original.
- La cuantizacion W8 introduce una perdida minima pero no nula: 98,93 % de concordancia top-1 en asistente, frente al 100 % del BF16.
- Las mediciones de velocidad de este checkpoint en 4x RTX 3090 son inferiores a las de las variantes INT4 y W4 (61-64 tok/s en prosa frente a 82-83 y 80-84), a cambio de mayor fidelidad; el W8 no se midio en 2x RTX 3090.
- La medicion de GSM8K del W8 uso la torre de vision en BF16 con los mismos pesos de texto, por lo que no refleja una ejecucion completamente cuantizada.
- El modelo base NVFP4 de Meta no se ejecuta de forma nativa en Ampere (esta orientado a Blackwell), lo que limita las alternativas oficiales en el hardware objetivo de este checkpoint.
- No se documentan idiomas soportados oficialmente ni capacidades de tool calling o agentes; las evaluaciones se limitan a texto general, asistente y portugues de Brasil.
- El recuento de parametros (30B) no esta verificado y no debe usarse para inferir el tamano de los pesos o la VRAM necesaria.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W8
- Repositorio con codigo, parches, recetas y mediciones: https://github.com/guilhermedemelocabral/muse-glimmer-1.5-int4-vllm-ampere
- Modelo base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Modelo base INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Checkpoint INT4-vLLM de la familia: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-vLLM
- Checkpoint INT4-Hybrid: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-Hybrid
- Checkpoint W4: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W4
- Checkpoint W4W6: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W4W6
- Checkpoint W6: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W6
- Drafter INT4-assistant-vLLM: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-assistant-vLLM
