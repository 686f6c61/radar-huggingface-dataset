# abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw

## Resumen

Inkling 2 Mini es un modelo de lenguaje multimodal de arquitectura mixta de expertos (MoE) desarrollado por Thinking Machines, con 26,39 mil millones de parametros totales, 128 expertos enrutados por capa (8 seleccionados por token) y una ventana de contexto configurada de 1.048.576 tokens. Acepta texto e imagenes como entrada, por lo que el pipeline declarado en el Hub es `image-text-to-text`.

Lo que aqui se reseña no es el modelo original, sino una cuantizacion: `abiiter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw` parte de la version "abliterated" de 3MPER0RR (un ajuste que reduce la tasa de rechazos) y la recomprime con el formato FITQ 2.0 a 3,5 bits por peso (bpw). Segun la model card, el checkpoint reporta una perplejidad de 5,4853 frente a la referencia BF16 de 5,5891 y un KLD medio de 0,0394, sobre 9.360 matrices de texto cuantizadas.

Su relevancia es practica: permite ejecutar un MoE de 26,7B con contexto de 1M en GPU de consumo de 16 GB o en Apple Silicon, con shards safetensors portables y kernels especificos para ExLlamaV3, CUDA y Metal. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped-MoE), 128 expertos enrutados por capa, 8 activos por token |
| Parametros totales | 26,39B en el modelo base; 5.733.239.184 en los metadatos del Hub para este repo |
| Parametros activos | 8 expertos de 128 por token (cifra absoluta no disponible) |
| Longitud de contexto | 1.048.576 tokens (configurada en el base); evaluacion NIAH a 16K reportada |
| Tipos de cuantizacion | FITQ 2.0 a 3,5 bpw (3-bit, codigos `fitq_t4`, `fitq_fq2`, `fitq_fq3`); base BF16 disponible por separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ExLlamaV3 / EXL3), 7 archivos grandes, 28 archivos totales, 10,77 GiB |

## Arquitectura y entrenamiento

El modelo base es un MoE con capas recurrentes o "con bucle" (`inkling2_loop` segun los tags), con 128 expertos enrutados por capa de expertos y 8 activos por token. El pipeline es multimodal (`image-text-to-text`): acepta texto e imagenes. La ventana de contexto configurada es de 1.048.576 tokens. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

Sobre esa base, la huella de esta ficha es de ingenieria de cuantizacion. FITQ 2.0 (Fewest-Instruction Trellis Quantisation, formato abierto de Morrowmake) aplica una asignacion en trellis a 9.360 matrices de texto a 3,5 bpw; 24 matrices quedan sin cuantizar. El resultado son shards safetensors canonicos con `measurements.json`, hash de traza y `SHA256SUMS`, compatibles con ExLlamaV3 CUDA, constructores nativos, TensorFold v1.4.10 (Metal, Apple Silicon) y runtimes HIP en AMD. La variante `-BASALT` anade DFlash2 para mejorar rendimiento de decodificacion.

Es importante senalar que el upstream es un build "abliterated" de 3MPER0RR, una modificacion que reduce la tasa de rechazo del modelo; eso altera el comportamiento de alineacion respecto al original de Thinking Machines y no se han publicado detalles del procedimiento de ablation.

## Capacidades

- Generacion de texto y razonamiento de varios pasos, con contexto de hasta 1.048.576 tokens.
- Entrada multimodal: texto e imagen (`image-text-to-text`).
- Resolucion de problemas matematicos: la model card reporta 10/10 en MATH en su evaluacion uniforme de 4K.
- Evaluacion formativa: 9/10 en IFEval en la misma bateria.
- Codigo: 6/10 en LiveCodeBench segun la card (resultado modesto, no es una de sus fortalezas declaradas).
- Conocimiento general: 10/10 en MMLU en la bateria reportada.
- Reduccion de rechazos por el ajuste abliterated del base: la card indica 0,0% de rechazo en juez LLM frente a 10,8% parcial en un control MLX.
- Multiples motores de ejecucion: ExLlamaV3 (CUDA), constructores nativos, TensorFold Metal (Apple Silicon) y `.faf`/STRATA sobre HIP en AMD Strix Halo.
- Capacidad de tool calling, function calling y comportamiento agentico: no disponible de forma explicita en la informacion proporcionada (los tags incluyen `conversational`, no `tool-calling`).

## Casos de uso

- Analisis de documentos extensos por lotes: la ventana de 1M tokens permite procesar libros completos o expedientes enteros sin trocear; a 3,5 bpw cabe en 16 GB, lo que hace viable abaratar el coste por documento frente a un modelo BF16.
- Asistencia sobre imagenes en movil o portatil: con la entrada `image-text-to-text` y un peso de 10,77 GiB, puede ejecutarse en un equipo de escritorio con GPU de 16 GB para describir capturas, transcribir interfaces o responder preguntas sobre diagramas tecnicos sin enviar datos a la nube.
- Prototipado de asistentes conversacionales con contexto largo: con 1M de tokens configurados y una perplejidad cuantizada de 5,4853 (mejor que la referencia BF16 declarada), el modelo mantiene coherencia en conversaciones multi-turno extensas para pruebas de producto.
- Generacion y revision de codigo asistida con razonamiento: util en tareas de MATH y MMLU; para LiveCodeBench el resultado reportado es 6/10, asi que es mas adecuado para explicar codigo, revisar cambios y generar scripts que para resolver problemas competitivos complejos.
- Evaluacion de sistemas de alineacion: la variante abliterated permite investigar el efecto de eliminar rechazos en un MoE de 26,7B comparando contra el modelo original, algo que en modelos propietarios no es posible.
- Inferencia en Apple Silicon con Metal: TensorFold v1.4.10 y Metal 4 NAX habilitan un MoE con 1M de contexto en portatiles Apple, un escenario donde FP16 no seria viable; la card marca este runtime como no testado en este repo.
- Despliegue en AMD Strix Halo con memoria unificada de 128 GB: los paquetes `.faf` y `-STRATA` HIP permiten ejecutar hasta batch 16 con throughput de 176,3 tok/s en esa plataforma, util para servidores domesticos multiusuario.

## Benchmarks y rendimiento

La model card reporta resultados de una bateria propia (evaluacion uniforme de 4K con juez LLM) y metricas de fidelidad de cuantizacion, sin comparativas contra modelos de terceros.

| Metrica | Resultado reportado |
|---|---|
| Perplejidad (PPL) | 5,4853 (referencia BF16: 5,5891) |
| KLD medio / mediano / p90 | 0,0394 / 0,0173 / 0,0898 |
| Bateria uniforme de 4K | 87,5% (35/40), 0 interrupciones |
| MATH / MMLU / IFEval / LiveCodeBench | 10/10 · 10/10 · 9/10 · 6/10 |
| Rechazo (juez LLM) | 0,0% frente a 10,8% parcial en control MLX |
| Throughput RTX 5070 Ti (s8) | 199,1 / 215,7 tok/s (B=8: 344,1 tok/s) |
| Throughput RTX 5060 Ti (s8) | 128,2 / 134,6 tok/s (B=8: 198,3 tok/s) |
| Throughput DGX Spark GB10 | 61,2 / 79,8 tok/s (C12: 201,8 tok/s) |
| NIAH 16K (5070 Ti) | 1.998 tokens de prompt por segundo |
| AMD Strix Halo (`.faf`) | 95,0% · 52,6/81,0 tok/s · B=16: 176,3 tok/s |
| Ancho de banda verificado | 1.283 GB/s (5070 Ti/5060 Ti); 495,9 / 678,1 GB/s en GB10/3090 |

Advertencia de la propia card: no hay ninguna ejecucion de este repositorio registrada en su registro; las cifras estan heredadas de una revision anterior y deben tratarse como no verificadas.

## Requisitos de hardware

- Descarga: 10,77 GiB (11.565.919.287 bytes) en 7 archivos grandes, sin contar cache de contexto ni buffers del motor, que se suman por encima.
- GPU de consumo de 16 GB: probado en RTX 5070 Ti y RTX 5060 Ti (`sm_120`) con `exllamav3_ext` / `opt2`; 199,1/215,7 tok/s y 128,2/134,6 tok/s respectivamente con s8.
- Gran demanda: DGX Spark GB10 y RTX 3090 (`sm_121a`/`sm_86`) con `.so` CUDA `opt2` afinado, verificado a nivel de kernel con paridad 18/18 y 0 spills.
- Apple Silicon (macOS/iOS/iPadOS): runtime TensorFold v1.4.10 Metal, marcado como no probado; el desempache binario se verifico offline y soporta Metal 4 NAX.
- AMD Strix Halo con 128 GB UMA: paquetes `.faf` / `-STRATA` HIP, probados; `.faf` a 95,0% y hasta 176,3 tok/s con B=16.
- Motores de despliegue: ExLlamaV3 (principal, libreria declarada), TensorFold Metal, runtimes HIP, constructores nativos de FITQ 2.0. No hay soporte anunciado para llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia: no disponible; solo se publican cifras de throughput con decodificacion especulativa DFlash2 activada (el paquete canonico no la lleva).
- Para el rendimiento de 199,1/215,7 tok/s la card remite explicitamente al paquete `-BASALT`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini Abliterated FITQ2 3,5 bpw (este) | 26,39B totales, MoE 8/128 activos | 1.048.576 | safetensors FITQ 2.0 3-bit, 10,77 GiB | Apache 2.0 | Hugging Face, 221 descargas |
| Inkling 2 Mini BF16 Abliterated (3MPER0RR) | 26,39B | 1.048.576 | BF16 | Apache 2.0 | Hugging Face, modelo base |
| Inkling 2 Mini Abliterated FITQ2 3,5 bpw `-BASALT` | 26,39B | 1.048.576 | FITQ 2.0 + DFlash2 | Apache 2.0 | Hugging Face, paquete de motor |

No hay datos en la informacion disponible para comparar con alternativas fuera de la familia Inkling 2 (por ejemplo, otros MoE cuantizados a 3 bits): los resultados de benchmark publicados son internos a la propia card.

## Limitaciones y advertencias

- Ausencia de validacion: la propia model card declara que no hay ninguna ejecucion de este repositorio en su registro y que las cifras provienen de una revision anterior. Trate como no verificados los datos de rendimiento y calidad.
- Ajuste abliterated: el modelo upstream elimina o reduce los mecanismos de rechazo; no es adecuado para aplicaciones donde se requieran salvaguardas de alineacion estrictas y no se han documentado los efectos secundarios del procedimiento.
- Alucinacion: como cualquier LLM, puede inventar informacion; con contexto de 1M tokens el riesgo de atencion difusa y de perdida de informacion intermedia aumenta, y solo se reporta NIAH a 16K.
- Idiomas: no disponible; no hay confirmacion de soporte multilingue ni de calidad fuera del ingles.
- Licencia: Apache 2.0 permite uso comercial, pero la condicion abliterated invita a revisar implicaciones legales y de responsabilidad propias del caso de uso.
- Formato propietario de cuantizacion: FITQ 2.0 exige kernels y runtimes especificos (ExLlamaV3 CUDA, TensorFold Metal, HIP). No es portable a llama.cpp/Ollama, y la decodificacion especulativa DFlash2 solo esta en el paquete `-BASALT`, no en este checkpoint canonico.
- Testado incompleto: la ruta Apple Silicon y Metal figura como no testada en esta revision.
- Consistencia de parametros: los metadatos del Hub indican 5,73B en un campo de pesos completos mientras la card habla de 26,39B totales del MoE; conviene verificar el conteo de expertos antes de planificar infraestructura.
- Codigo: LiveCodeBench 6/10, por debajo de sus resultados en MATH y MMLU; no es una buena eleccion para tareas de programacion competitiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw
- Revision de archivos: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw/tree/70402522f9e3703fad72c6908bf718bad528e8d8
- Modelo base: https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated
- Revision del modelo base: https://huggingface.co/3MPER0RR/Inkling-2-mini-BF16-3MPER0RR-Abliterated/tree/2ec62abb06
- Paquete `-BASALT`: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw-BASALT
- Coleccion FITQ2: https://huggingface.co/collections/abliter8-ai/fitq2-qwen-38-and-inkling-2-6b2e6164acf6dcaacef2426a
- Formato FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- `AGENTS.md`: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw/blob/main/AGENTS.md
- `card.json`: https://huggingface.co/abliter8-ai/Inkling-2-Mini-abliterated-FITQ2-3.5bpw/blob/main/card.json
- Miniatura: https://artifacts.abliter8.ai/a8-github/fitq2-card-inkling2.png
