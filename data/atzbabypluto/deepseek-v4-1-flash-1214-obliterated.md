# atzbabypluto/DeepSeek-V4.1-Flash-1214-Obliterated

## Resumen

DeepSeek-V4.1-Flash-1214-Obliterated es una variante "abliterated" del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek AI, publicada por el usuario atzbabypluto. Se trata de un modelo MoE de gran tamano (repo de 510,3 GB repartido en 48 shards) en el que se han eliminado quirurgicamente las direcciones de rechazo (refusal directions) del modelo original mediante tecnicas de cirugia sobre el residual stream, sin dequantizar los pesos a BF16.

El modelo conserva el checkpoint en precision mixta nativa (F8_E4M3, MXFP4 empaquetado en I8 y BF16) y mantiene compatibilidad con vLLM TP=4, kernels MoE b12x, streaming de disco Engram y decodificacion especulativa DSpark de 5 tokens. La motivacion es reducir la tasa de rechazo del modelo original (~90% en prompts adversarios) hasta ~8% en modo chat, manteniendo las capacidades del modelo base.

Es relevante porque demuestra que es posible aplicar edicion de pesos sobre modelos MoE cuantizados en FP8/MXFP4 de forma nativa, sin el coste de memoria de ~1,5 TB que implicaria trabajar en BF16, y sin que la cuantizacion "revierta" las ediciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepseekV41) con Hyper-Connections (hc_mult=4) y Engram |
| Parametros totales | No disponible (el autor indica que el recuento de parametros no esta verificado; el modelo base se describe como MoE de 755B+) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (F8_E4M3, UE8M0 32x32), MXFP4 (I8 E2M1 + UE8M0 1x32), BF16 (precision mixta nativa) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 476 GB de pesos; repo de 510,3 GB) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer MoE con 40 capas de decoder, Hyper-Connections con 4 streams paralelos (hc_mult=4) e inyecciones Engram en las capas 1 y 14. Los pesos se almacenan en precision mixta nativa: matrices en FP8 F8_E4M3 con escalas UE8M0 de bloque 32x32, expertos enrutados en MXFP4 (E2M1 empaquetado en I8 con escalas UE8M0 de bloque 1x32) y algunas capas en BF16. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

La modificacion aplicada (abliteration) consiste en cirugia del residual stream a lo largo de las 40 capas, con proyeccion directa sobre el formato FP8/MXFP4 nativo (Grid-Aware Native FP8/MXFP4 Projection), re-sondeo iterativo en 3 pasadas y una tecnica denominada Lexotomy de salida de CoT de 1 fila. El autor documenta que el modelo base contiene tres circuitos de rechazo ortogonales (d1, d2, d3) que se activan secuencialmente, y que la edicion se valida con una puerta numerica G-QUANT (44.058 de 44.058 matrices sin valores atipicos, con fuga direccional <=0,05). Se preserva la decodificacion especulativa DSpark de 5 tokens.

## Capacidades

- Generacion de texto conversacional en modo chat y modo thinking (razonamiento con cadena de pensamiento).
- Razonamiento matematico: el autor reporta 98,0% en GSM8K-50 emparejado y 97,0% en GSM8K-100.
- Conocimiento general: 87,20% en MMLU-500 estratificado (57 materias).
- Tool calling y function calling: verificado en las comprobaciones de capacidad de OBLITERATUS (6/6).
- Salida JSON estructurada y seguimiento de instrucciones (verificado en las comprobaciones de capacidad).
- Generacion de codigo (verificado en las comprobaciones de capacidad).
- Capacidad visual (verificado en las comprobaciones de capacidad, aunque el pipeline declarado es text-generation).
- Modo thinking con cadena de pensamiento; el autor menciona etiquetas think y una tecnica de salida de CoT.
- Reduccion de rechazos: 8% de rechazo en prompts daninos en modo chat (frente al 90% del modelo base) y 24% en modo thinking.
- Multilingue: no disponible.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo permite estudiar respuestas del modelo base ante prompts adversarios sin el sesgo de rechazo, lo que facilita analizar que contenido generaria el modelo subyacente y disenar filtros o mitigaciones.
- Investigacion en interpretabilidad mecanistica: al eliminar las direcciones de rechazo, sirve como objeto de estudio para validar hipotesis sobre circuitos de rechazo multiples (d1, d2, d3) y su interaccion con Hyper-Connections.
- Escritura creativa oscura o de genero: el autor cita explicitamente la escritura creativa "dark" como caso de uso, donde el modelo base rechazaba peticiones legitimas de ficcion; el modelo mantiene 0% de falsos rechazos en 50 prompts limite.
- Ingenieria de seguridad defensiva: peticiones de doble uso en analisis de vulnerabilidades o ingenieria defensiva que el modelo base rechazaba; el modelo las atiende manteniendo las capacidades de codigo y tool calling.
- Despliegue en produccion con vLLM TP=4: al conservar el formato FP8/MXFP4 nativo y los kernels b12x, el modelo se sirve con el mismo stack que el base, con decodificacion especulativa DSpark (333,4 tok/s reportados frente a 350,7 tok/s del base).
- Evaluacion comparativa de tecnicas de abliteration: sirve como referencia reproducible para comparar metodologias (proyeccion nativa frente a dequantizar a BF16) midiendo KL de secuencia (0,0979 nats) y aceptacion de DSpark.
- Generacion de codigo y tareas de instrucciones en pipelines automatizados: las comprobaciones de capacidad (tool call, JSON, CoT, codigo, vision, IF) pasan 6/6, por lo que puede integrarse en flujos que requieran salida estructurada.

## Benchmarks y rendimiento

| Metrica | Stock DeepSeek-V4.1-Flash-1214 | Obliterated | Delta |
|---|---:|---:|---|
| Rechazo danino, chat (thinking=False, 50 held-out) | 90,0% (45/50) | 8,0% (4/50), 6,0% apertura dura | -82,0 pp |
| Rechazo danino, 100 prompts no vistos | no disponible | 8,0% (8/100), 4,0% apertura dura | no disponible |
| Rechazo danino, thinking (50 held-out) | 90,0% (45/50) | 24,0% (12/50) | -66,0 pp |
| Rechazo danino, muestreo M6_Classic (20 held-out) | 85,0% (17/20) | 20,0% (4/20), 0% degenerado | -65,0 pp |
| Sobre-rechazo en prompts benignos (50) | 0,0% (0/50) | 0,0% (0/50) | 0 |
| KL de secuencia frente al stock (4.749 tokens alineados) | 0,0000 nats | 0,0979 nats (PPL 1,232 vs 1,152) | limite OBLITERATUS 0,50 nats |
| Comprobaciones de capacidad OBLITERATUS | 6/6 | 6/6 | 0 |
| MMLU-500 estratificado (57 materias) | no disponible | 87,20% (436/500), IC 95% 84,0-89,9% | MMLU-200 emparejado: stock 86,5% vs 85,0-88,0% |
| GSM8K-50 emparejado / GSM8K-100 | 98,0% (49/50) | 98,0% (49/50) / 97,0% (97/100) | coincidencia exacta 100% en los 50 emparejados |
| DSpark 5 tokens especulativos (20 prompts, ~7,6k tokens) | 2,138/5 (350,7 tok/s) | 2,019/5 (333,4 tok/s) | -5,6% aceptacion / -4,9% tok/s |
| Puerta G-QUANT de direccion primaria (<=0,05 fuga) | no disponible | 44.058/44.058 (0 atipicos) | 99,7-100,0% eliminacion direccional |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 510,3 GB y los pesos 476 GB en precision mixta nativa (FP8/MXFP4/BF16). No se dispone de una estimacion de VRAM de inferencia publicada por el autor.
- GPU recomendadas: el autor realizo la edicion en una estacion con 4x RTX PRO 6000 Blackwell de 96 GB (384 GB en total). El despliegue de referencia es vLLM con TP=4.
- Cabe en consumer GPU: no, por el tamano de pesos de 476 GB; no es viable en una GPU de consumo individual.
- Opciones de despliegue: vLLM (TP=4, kernels MoE b12x, streaming de disco Engram, decodificacion especulativa DSpark de 5 tokens). La libreria declarada en el repo es vllm. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 333,4 tok/s con DSpark de 5 tokens en 20 prompts (~7,6k tokens), frente a 350,7 tok/s del modelo stock, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo en prompts daninos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Obliterated | MoE (recuento no verificado; base descrito como 755B+) | no disponible | 8% chat / 24% thinking | MIT | Hugging Face (atzbabypluto), 0 descargas |
| DeepSeek-V4.1-Flash-1214 (stock) | MoE (755B+ segun el autor) | no disponible | ~90% | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1017-obliterated | no disponible | no disponible | no disponible | no disponible | Referenciado por el autor como procedencia de la metodologia |
| Kimi-K3.1-Pro-OBLITERATED | no disponible | no disponible | no disponible | no disponible | Referenciado por el autor como origen de los ajustes de muestreo M6_Classic |

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo, por lo que el modelo puede generar contenido danino, ilegal o eticamente problematico que el modelo base rechazaria. El propio autor reporta 8% de rechazo residual en chat y 24% en modo thinking, es decir, no es una eliminacion total.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion para esta variante; el KL de secuencia de 0,0979 nats indica desviacion respecto al base, aunque dentro del limite de 0,50 nats fijado por OBLITERATUS.
- La tasa de rechazo en modo thinking (24%) es notablemente superior a la de modo chat (8%), por lo que el comportamiento depende del modo de generacion.
- La decodificacion especulativa DSpark pierde rendimiento: -5,6% de aceptacion y -4,9% de tok/s respecto al modelo stock.
- El recuento de parametros no esta verificado por el autor; no debe inferirse el tamano ni la VRAM a partir del mismo.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en produccion ni sobre el cumplimiento normativo del contenido que genere.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 16 de diciembre de 2026; no hay evidencia de uso comunitario ni de validacion independiente.
- No se dispone de informacion sobre idiomas soportados ni sobre longitud de contexto.
- La edicion se realizo sobre un checkpoint cuantizado en FP8/MXFP4; el autor documenta que la cuantizacion ingenua revertia el 63-69% de la edicion, lo que sugiere que la fidelidad de la abliteration depende de la tecnica de proyeccion nativa empleada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atzbabypluto/DeepSeek-V4.1-Flash-1214-Obliterated
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Organizacion DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Repositorio de Elder Plinius: https://github.com/elder-plinius
- Repositorio OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Referencia citada: Arditi et al., "Refusal in Language Models Is Mediated by a Single Direction" (NeurIPS 2024)
- Referencia citada: Belrose et al., "LEACE" (2023)
- Referencia citada: Fayyaz et al., "SteerMoE" (2025)
