# Gurawin/Ternary-Bonsai-2.5-27B-TH-GGUF

## Resumen

Ternary-Bonsai-2.5-27B-TH-GGUF es un ajuste fino en formato GGUF del modelo base prism-ml/Ternary-Bonsai-2.5-27B-GGUF, publicado por Gurawin el 23 de diciembre de 2026. El modelo deriva de una arquitectura Qwen3.8-27B cuantizada en formato ternario (1.58 a 2 bits) y su objetivo es corregir la fuga de caracteres chinos (CJK) y de otros alfabetos extranjeros que el modelo base producía al responder en tailandés. El ajuste aplica una técnica denominada parcheo en espacio de pesos alineado con Hadamard (Hadamard-aligned Rank-3 weight-space readout repair) que, según la model card, elimina el 100 % de las fugas no intencionadas de escritura extranjera en 200 de 200 consultas de benchmarking en tailandés.

El modelo conserva intactas las capacidades multimodal de visión (proyector mmproj en Q8_0) y la cabecera MTP (multi-token prediction) del modelo base. Se distribuye en dos cuantizaciones ternarias: PTQ1_0-mtp (7,31 GB) y PQ2_0-mtp (8,51 GB), ambas con licencia Apache 2.0. Está pensado para despliegue local en GPU de consumo con 12 a 16 GB de VRAM y para tareas de agente, chat, redacción y resumen en tailandés. Su relevancia radica en que aborda un problema concreto y medible de los modelos ternarios de bajo bit para idiomas de bajos recursos, donde la cuantización agresiva suele degradar la pureza lingüística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B, con cuantizacion ternaria (PTQ1_0 y PQ2_0) y cabecera MTP |
| Parametros totales | 27B (metadatos del Hub: 373,760; tamano del repo: 16,4 GB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en metadatos; en la guia de uso se emplea -c 16384 y -c 8192 en las pruebas |
| Tipos de cuantizacion | Ternaria PTQ1_0 y PQ2_0 (MTP); proyector de vision mmproj en Q8_0 |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Ternary-Bonsai-2.5-27B, un modelo de 27B basado en Qwen3.8 que Prism ML ha cuantizado a precision ternaria (1,58 a 2 bits) mediante cuantizacion post-entrenamiento. Sobre esa base, Gurawin aplica un parche en el espacio de pesos denominado Hadamard-aligned Rank-3 weight-space readout repair, alineado con Hadamard, que actua sobre la capa de lectura (readout) para corregir la deriva hacia caracteres CJK y alfabetos extranjeros observada en la cuantizacion ternaria. Segun la model card, el parche se aplica sobre las cuantizaciones PTQ1_0-mtp y PQ2_0-mtp con conservacion integra de la cabecera MTP y del proyector de vision.

Los datos de entrenamiento no se detallan en la informacion disponible (no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO). El procedimiento de parcheo se documenta como reproducible mediante los ficheros incluidos en el repositorio: prompt de calibracion, activaciones GGUF, script de parcheo y el conjunto de evaluacion de 100 consultas tailandesas con sus resultados. La tecnica de "weight-space programming" con alineamiento de Hadamard y rango bajo (Rank-3) es la innovacion distintiva del ajuste; tambien se menciona el soporte de decodificacion especulativa mediante un drafter DFlash 2 (z-lab/Qwen3.8-27B-DFlash2-GGUF, Q4_K_M, 1,14 GB).

## Capacidades

- Generacion de texto en tailandes e ingles con pureza linguistica medida tras el parcheo (0 fugas de caracteres CJK o de otros alfabetos en 200 de 200 consultas).
- Comprension de imagenes: el modelo admite entrada image-text-to-text mediante el proyector mmproj Q8_0.
- Razonamiento multi-paso y uso como agente (AI Agent): la model card lo presenta como modelo local para agentes y chat.
- Redaccion de texto largo (long-form writing), chat cotidiano, resumen de documentos, contenido tecnico y cientifico y tareas estructuradas de razonamiento.
- Cabecera MTP (multi-token prediction) conservada, util para decodificacion especulativa y velocidad de generacion.
- Uso en escenarios B2B y de negocio en tailandes.
- No se acredita soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Redaccion de articulos y contenido en tailandes: el modelo mantiene la pureza linguistica (así lo indica el benchmark de 0/100 fugas CJK frente a las 31 y 24 por cada 100 del modelo base) y dispone de ventana de contexto de hasta 16.384 tokens en la configuracion recomendada, adecuada para informes largos.
- Chatmultiturno en atención al cliente en tailandes: al corregir la fuga de caracteres extranjeros, las respuestas son legibles y coherentes en tailandes, y el modelo cabe en 12 a 16 GB de VRAM para despliegues locales con datos sensibles.
- Resumen de documentos y actas en ingles y tailandes: el soporte bilingue y la ventana de contexto permiten condensar informes extensos sin mezclar alfabetos.
- Asistencia B2B y documentacion tecnica: la model card cita explicitamente casos de negocio B2B y de artes graficas (impresion), donde la terminologia tailandesa precisa es critica.
- Analisis de imagenes con el proyector de vision (OCR o descripcion de capturas en tailandes): se puede cargar junto con --mmproj para respuestas image-text-to-text en local.
- Integracion como agente local de codigo o automatizacion: el tag ai-agent y el soporte de MTP, junto a la ejecucion en llama.cpp, permiten pipelines locales con decodificacion acelerada.
- Evaluacion y comparacion de metodos de cuantizacion ternaria: el repo incluye scripts, prompts de calibracion y resultados para reproducir el estudio de fugas lingüisticas.

## Benchmarks y rendimiento

Se han publicado resultados de un benchmark propio de 100 consultas en tailandes (Long-Form Writing 25, Everyday Thai 20, Tech & Science 20, B2B & Printing 20, Structured & Reasoning 15), ejecutado en AMD Radeon RX 9070 XT (16 GB VRAM, Vulkan) con temp=0,6, top_p=0,95, presence_penalty=1,5, min_p=0, max_tokens=1024 y -c 8192.

| Modelo | Estado | Consultas con fuga | Caracteres CJK | Otros alfabetos | Velocidad media |
|---|---|---|---|---|---|
| PTQ1_0-mtp | Antes del parche | 31/100 (31 %) | 118 | 28 | 63,14 tok/s |
| TH-PTQ1_0-mtp | Despues del parche | 0/100 (0 %) | 0 (-100 %) | 0 (-100 %) | 57,20 tok/s |
| PQ2_0-mtp | Antes del parche | 24/100 (24 %) | 87 | 12 | 59,01 tok/s |
| TH-PQ2_0-mtp | Despues del parche | 0/100 (0 %) | 0 (-100 %) | 0 (-100 %) | 53,21 tok/s |

Con decodificacion especulativa DFlash 2 en RX 9070 XT Vulkan se obtiene 57,07 tok/s frente a 57,20 tok/s en decodificacion sin borrador. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos PTQ1_0-mtp ocupan 7,31 GB y PQ2_0-mtp 8,51 GB; con el proyector de vision mmproj Q8_0 (629 MB) el uso total se mantiene dentro de 12 a 16 GB de VRAM, lo que coincide con las recomendaciones del autor.
- GPU recomendadas indicadas por el autor: AMD Radeon RX 9070 XT (16 GB VRAM, Vulkan). No se especifican otras GPU.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB de VRAM; no se detalla compatibilidad con tarjetas de menor capacidad.
- Opciones de despliegue: runtime PrismML-Eng/llama.cpp (build prism-b12389-d9963a7 o superior), con llama-server y --mmproj para vision. Ejemplo recomendado: -ngl 99, -c 16384, -np 1, -fa on, --min-p 0, --temp 0,6, --top-p 0,95, --presence-penalty 1,5.
- Decodificacion especulativa opcional con z-lab/Qwen3.8-27B-DFlash2-GGUF (Q4_K_M, 1,14 GB) y --spec-type draft-dflash.
- Rendimiento: 57,20 tok/s (TH-PTQ1_0-mtp) y 53,21 tok/s (TH-PQ2_0-mtp) en RX 9070 XT Vulkan; la latencia no se reporta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fugas CJK en benchmark tailandes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gurawin/Ternary-Bonsai-2.5-27B-TH-GGUF | 27B | No disponible (uso a 16k) | 0/100 (200/200 sin fuga) | Apache 2.0 | GGUF en Hugging Face |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF (base) | 27B | No disponible | 31/100 (PTQ1_0), 24/100 (PQ2_0) | Apache 2.0 | GGUF en Hugging Face |
| centillex/Qwen4-35B-A3B-TH-GGUF (referencia de parcheo Wisp) | 35B (parece MoE, no confirmado) | No disponible | No disponible | No disponible | GGUF en Hugging Face |
| z-lab/Qwen3.8-27B-DFlash2-GGUF (drafter especulativo) | 27B | No disponible | No disponible | No disponible | GGUF en Hugging Face |

## Limitaciones y advertencias

- El parcheo se ha validado solo sobre un conjunto de 100 consultas tailandesas en una unica GPU (RX 9070 XT, Vulkan); no hay garantia de que la pureza linguistica se mantenga en otros dominios o prompts.
- Riesgo de alucinacion no cuantificado en la informacion disponible; se trata de un modelo cuantizado ternario, con la perdida de precision que ello implica.
- Idiomas oficialmente soportados: tailandes e ingles; no se acredita soporte para castellano.
- Uso comercial permitido por la licencia Apache 2.0, pero se debe verificar el cumplimiento de las condiciones de atribucion y las licencias del modelo base y de los runtimes (llama.cpp de PrismML-Eng).
- Requiere un build especifico de PrismML-Eng/llama.cpp; es posible que otros inferidores GGUF no soporten las cuantizaciones ternarias PTQ1_0/PQ2_0 ni la cabecera MTP.
- La velocidad se ha medido en una sola configuracion; la latencia en produccion puede variar segun el backend y el hardware.
- El uso de la decodificacion especulativa con DFlash 2 no aporta mejora en las pruebas reportadas (57,07 frente a 57,20 tok/s).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gurawin/Ternary-Bonsai-2.5-27B-TH-GGUF
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Runtime llama.cpp (PrismML-Eng): https://github.com/PrismML-Eng/llama.cpp
- Drafter DFlash 2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2-GGUF
- Referencia de parcheo Wisp: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Repositorio Wisp: https://github.com/centillex-labs/wisp
- Wintertech: https://wintertech.co.th/
- Wintertech Thru: https://www.wtthru.co.th/th/
