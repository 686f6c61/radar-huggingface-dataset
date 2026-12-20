# GuilhermeCBR/Muse-Glimmer-1.5-30B-W4

## Resumen

Muse-Glimmer-1.5-30B-W4 es una cuantizacion post-entrenamiento a 4 bits del modelo multimodal Muse-Glimmer 1.5 30B de Meta, publicada por el usuario independiente GuilhermeCBR. No es un lanzamiento oficial de Meta: se trata de una build comunitaria derivada de los pesos BF16 originales (licencia Apache-2.0) que conserva la torre de vision en 8 bits para reducir el peso total a 16,99 GiB, frente a los 55,46 GiB del BF16. El objetivo es ejecutar un modelo de 30.000 millones de parametros con capacidad imagen-texto en dos o cuatro GPU de 24 GB (clase RTX 3090) sin perder calidad apreciable.

La ficha tecnica se centra en el compromiso calidad/tamano: la cuantizacion W4 mantiene un 95,14 % de acuerdo top-1 con el BF16 en el conjunto de evaluacion de asistente, con un aumento de perplejidad de solo el 0,6 %, y alcanza 80-84 tok/s en prosa y 237 tok/s en codigo sobre cuatro RTX 3090 con decodificacion especulativa. El checkpoint emplea el formato compressed-tensors y esta pensado para servirse con vLLM en GPU Ampere, donde las alternativas NVFP4 de Meta no funcionan de forma nativa.

El modelo base es un modelo de pipeline image-text-to-text, orientado a conversacion multimodal, con soporte de contexto largo (se menciona una ventana de 1M tokens en las mediciones de velocidad). Su relevancia actual radica en que permite desplegar un modelo multimodal de 30B en hardware consumer de gama alta, algo inviable con el BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (mencionada en las mediciones de velocidad con KV pool de 7,54M tokens en cuatro tarjetas) |
| Tipos de cuantizacion | W4 (pesos a 4 bits) con torre de vision en 8 bits; formato compressed-tensors |
| Idiomas soportados | no disponible (las evaluaciones cubren asistente, texto y PT-BR) |
| Licencia | Apache-2.0 (pesos derivados de Meta; aplica la politica de uso de Meta) |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Muse-Glimmer 1.5 30B en la informacion proporcionada: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, cabezas o dimensiones. Lo que si se documenta es que el modelo es multimodal (pipeline image-text-to-text) e incluye una torre de vision, que en este checkpoint se mantiene en 8 bits (16,99 GiB totales) o puede reducirse a 4 bits (16,21 GiB).

El proceso de cuantizacion es post-entrenamiento (PTQ) a 4 bits sobre los pesos BF16 originales, con el formato compressed-tensors y soporte nativo en vLLM para GPU Ampere. La evaluacion de calidad se realizo offline contra el BF16 sobre 48 secuencias reservadas de 4.096 tokens, midiendo acuerdo top-1, cambio de perplejidad y divergencia KL. El checkpoint incluye soporte para decodificacion especulativa con un drafter INT4 (Muse-Glimmer-1.5-30B-INT4-assistant-vLLM, 1,67 GiB, 1,78 tokens por paso), lo que explica los incrementos de throughput en codigo (237 tok/s en cuatro tarjetas frente a 103 tok/s del BF16 con 15 draft tokens).

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 1M tokens segun las mediciones).
- Comprension de imagenes y texto (pipeline image-text-to-text), con torre de vision operativa.
- Generacion de codigo: 237 tok/s en cuatro RTX 3090 y 277 tok/s en dos tarjetas con decodificacion especulativa.
- Razonamiento matematico: GSM8K con 0,9727 de exactitud sobre 1.319 preguntas (dos tarjetas), practicamente identico al BF16 (0,9750).
- Soporte multilingue parcial: las evaluaciones cubren asistente, texto general y portugues de Brasil (PT-BR).
- Decodificacion especulativa mediante drafter INT4 separado (1,78 tokens por paso).
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente multimodal en local para dos GPU de 24 GB: el checkpoint ocupa 16,99 GiB con vision en 8 bits, por lo que cabe en dos RTX 3090 con un KV pool de 3,11M tokens, permitiendo conversaciones largas con imagenes sin depender de la nube.
- Atencion al cliente con contexto largo: la ventana de 1M tokens y el KV pool de 7,54M tokens en cuatro tarjetas permiten mantener historiales extensos de conversacion y documentacion adjunta en un unico contexto.
- Generacion de codigo en pipelines de desarrollo: con 237 tok/s en cuatro tarjetas y 277 tok/s en dos, es adecuado para autocompletado y generacion de fragmentos en entornos con GPU consumer, integrable via vLLM como endpoint compatible con OpenAI.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o formularios junto con texto, en despliegues on-premise donde no se permite enviar datos a terceros.
- Evaluacion de razonamiento matematico en entornos educativos o de investigacion: el rendimiento GSM8K (0,9727) lo hace util para tutoria automatizada de problemas aritmeticos en dos tarjetas.
- Servicio de inferencia en clústeres Ampere: al no depender de NVFP4 (exclusivo de Blackwell), es una opcion para organizaciones con A100, A6000 o RTX 3090 que quieran servir un modelo multimodal de 30B con vLLM.
- Prototipado de agentes conversacionales multilingues (castellano, portugues de Brasil, ingles): las metricas PT-BR muestran una degradacion controlada (92,45 % top-1 frente al BF16) que permite desplegar en mercados lusohablantes.

## Benchmarks y rendimiento

Los datos disponibles comparan este checkpoint con el BF16 original y con las cuantizaciones oficiales de Meta (NVFP4 e INT4), medidos offline sobre 48 secuencias de 4.096 tokens.

| Metrica | BF16 (original) | Meta NVFP4 | Meta INT4 | Este checkpoint (W4) |
|---|---|---|---|---|
| Tamano | 55,46 GiB | 16,21 GiB | 14,92 GiB | 16,99 GiB |
| Top-1 vs BF16 (asistente / texto / PT-BR) | 100 % | 94,19 % / 92,17 % / 91,59 % | 93,76 % / 90,13 % / 89,74 % | 95,14 % / 92,67 % / 92,45 % |
| Perplejidad vs BF16 (asistente / texto / PT-BR) | 0 | +5,4 % / +2,2 % / +3,8 % | -2,6 % / +2,6 % / +2,0 % | +0,6 % / +2,0 % / +1,5 % |
| KL vs BF16 (asistente / texto / PT-BR) | 0 | 0,0769 / 0,0492 / 0,0738 | 0,0720 / 0,0677 / 0,0867 | 0,0615 / 0,0430 / 0,0606 |
| GSM8K (1.319 preguntas) | 0,9750 | no medido | 0,9727 | 0,9727 (dos tarjetas) |
| 4x RTX 3090: prosa / codigo (tok/s) | 34-35 / 103 | no servido en Ampere | 82-83 / 203 | 80-84 / 237 |
| 2x RTX 3090: prosa / codigo (tok/s) | no cabe | no servido en Ampere | 79 / 324 | 99 / 277 |

Frente a Meta NVFP4 en comparacion emparejada, este checkpoint mejora +0,95 pt (asistente), +0,50 pt (texto) y +0,87 pt (PT-BR) en top-1, con reducciones de KL de -0,015 / -0,006 / -0,013. Las mediciones de velocidad se realizaron en un host con RTX 3090 sobre PCIe 3.0 sin NVLink, contexto de 1M tokens, siete draft tokens, KV cache FP8 en las capas globales y muestreo con temperatura 1,0, top_p 0,95 y top_k 64; diferencias inferiores al 10 % no se consideran resueltas.

## Requisitos de hardware

- VRAM estimada: 16,99 GiB de pesos con torre de vision en 8 bits (16,21 GiB si se cuantiza la vision a 4 bits), mas KV cache. Con cuatro tarjetas de 24 GB se logra un KV pool de 7,54M tokens; con dos tarjetas, 3,11M tokens.
- GPU recomendadas: RTX 3090 (clase Ampere de 24 GB), dos o cuatro unidades. El checkpoint esta disenado para Ampere y no depende de NVFP4 (Blackwell).
- Cabe en GPU consumer: si, en dos o cuatro RTX 3090 de 24 GB. No cabe en una sola tarjeta de 24 GB con vision activa y contexto util.
- Opciones de despliegue: vLLM con soporte compressed-tensors; compatible con decodificacion especulativa usando el drafter INT4-assistant-vLLM (1,67 GiB). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: en cuatro RTX 3090, 80-84 tok/s en prosa y 237 tok/s en codigo; en dos RTX 3090, 99 tok/s en prosa y 277 tok/s en codigo. El BF16 en cuatro tarjetas rinde 34-35 tok/s en prosa y 103 tok/s en codigo (con 15 draft tokens, KV BF16 y sin torre de vision, no directamente comparable).

## Comparativa con modelos similares

| Modelo | Tamano | Top-1 vs BF16 (asistente) | Perplejidad vs BF16 (asistente) | GSM8K | 4x RTX 3090: prosa / codigo (tok/s) | Licencia |
|---|---|---|---|---|---|---|
| Meta BF16 (original) | 55,46 GiB | 100 % | 0 | 0,9750 | 34-35 / 103 | Apache-2.0 |
| Meta NVFP4 (weight-only) | 16,21 GiB | 94,19 % | +5,4 % | no medido | no servido en Ampere | Apache-2.0 |
| Meta INT4 | 14,92 GiB | 93,76 % | -2,6 % | 0,9727 | no medido | Apache-2.0 |
| Muse-Glimmer-1.5-30B-INT4-vLLM | 15,51 GiB | 93,79 % | -2,6 % | no medido | 82-83 / 203 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-INT4-Hybrid | 16,64 GiB | 93,78 % | -3,1 % | 0,9719 | 74-104 / 193 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-W4 (este) | 16,99 GiB | 95,14 % | +0,6 % | 0,9727 | 80-84 / 237 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-W4W6 | 18,38 GiB | 95,76 % | 0,0 % (ns) | 0,9712 | 78-81 / 198 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-W6 | 23,47 GiB | 98,15 % | -0,3 % | 0,9735 | 72-81 / 178 | Apache-2.0 |
| Muse-Glimmer-1.5-30B-W8 | 29,39 GiB | 98,93 % | +0,1 % (ns) | 0,9750 | 61-64 / 126 | Apache-2.0 |

El checkpoint W4 ocupa una posicion intermedia: mejor fidelidad que las cuantizaciones INT4 y NVFP4 de Meta con un tamano ligeramente mayor, y mejor throughput en codigo que las variantes W6 y W8, que sacrifican velocidad a cambio de mayor precision.

## Limitaciones y advertencias

- Es una build comunitaria no oficial: no esta publicada, respaldada ni afiliada a Meta. Aunque los pesos derivan de un modelo Apache-2.0, se aplica la politica de uso de Meta (USAGE_POLICY.md), que puede restringir usos comerciales concretos.
- La cuantizacion introduce degradacion medible: la perplejidad en texto general aumenta un 2,0 % y el acuerdo top-1 baja al 92,67 % en texto y al 92,45 % en PT-BR, frente al 100 % del BF16.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad ni de tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Limitaciones de contexto: las mediciones se realizaron con contexto de 1M tokens, pero el rendimiento y la calidad en ventanas muy largas no estan evaluados de forma independiente.
- Idiomas: solo se evaluan asistente, texto general y portugues de Brasil; otros idiomas, incluido el castellano, no tienen metricas publicadas.
- Ampere es el objetivo: las mediciones de velocidad usan RTX 3090 sin NVLink; el rendimiento en otras arquitecturas (Hopper, Blackwell) no esta documentado.
- El checkpoint requiere vLLM con soporte compressed-tensors; no se confirma compatibilidad con llama.cpp, Ollama u otros runtimes.
- El modelo base y este checkpoint tienen 0 descargas y 0 likes en el momento de la consulta, sin historial de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W4
- Repositorio con codigo, parches, recetas y mediciones: https://github.com/guilhermedemelocabral/muse-glimmer-1.5-int4-vllm-ampere
- Modelo base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Meta NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Meta INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Variante INT4-vLLM: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-vLLM
- Variante INT4-Hybrid: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-Hybrid
- Variante W4W6: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W4W6
- Variante W6: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W6
- Variante W8: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-W8
- Drafter INT4 para decodificacion especulativa: https://huggingface.co/GuilhermeCBR/Muse-Glimmer-1.5-30B-INT4-assistant-vLLM
