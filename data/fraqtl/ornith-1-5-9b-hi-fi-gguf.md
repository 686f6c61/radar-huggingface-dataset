# fraQtl/Ornith-1.5-9B-Hi-Fi-GGUF

## Resumen

Ornith-1.5-9B-Hi-Fi-GGUF es una cuantizacion GGUF del modelo de lenguaje Ornith-1.5-9B desarrollado por ornith-ai, publicada por el usuario fraQtl. El modelo base cuenta con 8.953.803.264 parametros (aproximadamente 9B) y esta disenado para generacion de texto conversacional y, de forma destacada, para tool calling o function calling. Esta publicacion concreta no es un modelo nuevo, sino un trabajo de cuantizacion optimizada que busca preservar e incluso mejorar la precision del original en formatos de bajo peso.

La relevancia de esta ficha reside en su enfoque metodologico: el autor aplica redondeo GPTQ ponderado por Hessiano (Frantar et al., 2022) en lugar del redondeo al vecino mas cercano, utilizando una matriz de importancia derivada de conversaciones de chat y uso de herramientas renderizadas con la plantilla de chat propia de Ornith. Se publican dos variantes: un Q4_K_M para llama.cpp, Ollama y LM Studio, y un Q4_0 especifico para la NPU Hexagon de Snapdragon, pensado para inferencia en dispositivo movil.

El autor reporta que su Q4_K_M supera al Q4_K_M oficial de ornith-ai en el benchmark BFCL v4 live (1.639 frente a 1.564) y que su Q4_0 para NPU supera al Q4_0 de bartowski (1.628 frente a 1.531), con mejoras significativas en MMLU-Pro y sin perdida en GSM8K, IFEval ni EvalPlus. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, inferido por el formato GGUF y el pipeline conversacional; no confirmado en la informacion) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GPTQ-weighted) y Q4_0 (Hexagon NPU) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Ornith-1.5-9B en la documentacion proporcionada: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. Lo que si se conoce es que el modelo base tiene 8.953.803.264 parametros y que el autor lo describe como un modelo de texto (la model card indica explicitamente "Text model only"), orientado a conversacion y tool calling.

La innovacion tecnica de esta publicacion esta en el proceso de cuantizacion. El autor sustituye el redondeo al vecino mas cercano por redondeo GPTQ ponderado por Hessiano, calibrado con una mezcla de conversaciones de chat y de uso de herramientas renderizadas con la plantilla de chat propia de Ornith. Para el archivo Q4_K_M se mantiene el mapa de tipos por tensor del Q4_K_M oficial de ornith-ai (0 discrepancias de tipo sobre 250 tensores fijados), eliminando el bloque de prediccion del siguiente token que no usa llama.cpp. Para el archivo NPU Q4_0 se emplean unicamente tipos soportados por Hexagon, elevando algunos tensores a Q8_0 dentro del presupuesto de bytes de bartowski. Se probo una correccion de escala hacia el original que fue detenida por su guarda preestablecida (el texto general se movia mas de lo permitido), por lo que no se aplica.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline conversacional declarado en los tags).
- Tool calling / function calling: capacidad central del modelo, evaluada con BFCL v4 live en llamadas simples, multiples, paralelas y paralelas-multiples.
- Deteccion de irrelevancia: el modelo sabe cuando no debe invocar una herramienta (puntuacion de "knows when not to call" de 609 en el Q4_K_M de fraQtl).
- Razonamiento y conocimiento general, medido con MMLU-Pro.
- Razonamiento matematico, medido con GSM8K.
- Seguimiento de instrucciones, medido con IFEval strict.
- Generacion de codigo, medido con EvalPlus.
- Modo "thinking" desactivable: las evaluaciones se realizaron con thinking off (se menciona en la model card, sin detallar el formato de las etiquetas think).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible (modelo de texto unicamente).

## Casos de uso

- Agentes de tool calling en produccion: el modelo esta optimizado para decidir cuando invocar funciones y cuando no, con una puntuacion BFCL v4 live de 1.639 en Q4_K_M. Se usaria como capa de enrutamiento de herramientas en asistentes que consultan APIs, bases de datos o servicios externos.
- Asistentes conversacionales en movil: la variante NPU Q4_0 esta disenada para la NPU Hexagon de Snapdragon 8 Elite Gen 6, con 14,33 tok/s de decodificacion y 993 tok/s de prefill medidos en dispositivo. Adecuado para chatbots on-device sin conexion.
- Despliegue local en estaciones de trabajo: el Q4_K_M de 5,6 GB cabe en GPUs de consumo y se integra en llama.cpp, Ollama y LM Studio, lo que permite prototipar agentes sin infraestructura cloud.
- Automatizacion de soporte tecnico: combinando tool calling con contexto conversacional, el modelo puede consultar sistemas de tickets, estado de pedidos o bases de conocimiento y decidir cuando escalar a un humano (gracias a su capacidad de rechazo de llamadas irrelevantes).
- Evaluacion y benchmarking de cuantizaciones: el repositorio incluye resultados reproducibles de BFCL v4 live, MMLU-Pro, GSM8K, IFEval y EvalPlus, util para investigadores que comparan metodos de cuantizacion (GPTQ frente a round-to-nearest).
- Pipelines de CI/CD para generacion de codigo asistida: con EvalPlus como referencia (392 aciertos en 563 problemas) y soporte de function calling, puede integrarse en herramientas de revision o generacion de parches.
- Prototipado de agentes multi-paso en entornos con recursos limitados: al ser un modelo de 9B cuantizado a 4 bits, permite iterar sobre disenos de agentes en hardware modesto antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (thinking off, greedy, misma ejecucion para todos los archivos). BFCL v4 live con 2.251 prompts:

| Archivo | Bytes | Total | Llamadas a herramientas | Sabe cuando no llamar | Respuestas rotas vs original |
|---|---|---|---|---|---|
| Original bf16 (ornith-ai/Ornith-1.5-9B) | no disponible | 1.637 | 1.016 | 607 | no aplica |
| ornith-ai Q4_K_M | 5.780.090.816 | 1.564 | 1.005 | 545 | 162 |
| fraQtl Q4_K_M (este repo) | 5.629.109.184 | 1.639 | 1.016 | 609 | 101 |
| bartowski Q4_0 | 5.482.832.768 | 1.531 | 1.000 | 517 | 209 |
| fraQtl NPU Q4_0 (este repo) | 5.482.832.640 | 1.628 | 1.001 | 613 | 125 |

Precision en benchmarks de conocimiento y razonamiento:

| Benchmark | fraQtl Q4_K_M | ornith-ai Q4_K_M | fraQtl NPU Q4_0 | bartowski Q4_0 |
|---|---|---|---|---|
| MMLU-Pro (12.032) | 5.714 | 5.594 | 5.611 | 5.446 |
| GSM8K (1.319) | 1.221 | 1.205 | 1.218 | 1.192 |
| IFEval strict (541) | 373 | 353 | 369 | 368 |
| EvalPlus (563) | 392 | 387 | 370 | 366 |

Diferencias pareadas reportadas: fraQtl Q4_K_M frente a ornith-ai Q4_K_M, total +75 (cota inferior unilateral del 95 %: +47,6), llamadas +11 (−7,7), rechazos +64 (+44,2). fraQtl NPU Q4_0 frente a bartowski Q4_0, total +97 (+67,9), llamadas +1 (−19,5), rechazos +96 (+75,7). MMLU-Pro: +1,0 punto para Q4_K_M (Holm p = 0,012) y +1,37 puntos para NPU (Holm p = 0,0006). GSM8K, IFEval y EvalPlus sin diferencia significativa.

Rendimiento en dispositivo (Snapdragon 8 Elite Gen 6, SM8975, backend Hexagon de llama.cpp):

| Archivo | Decodificacion (tok/s) | Prefill (tok/s) | Operaciones rechazadas por la NPU |
|---|---|---|---|
| bartowski Q4_0 | 14,29 | 1.000 | 0 |
| fraQtl NPU Q4_0 | 14,33 | 993 | 0 |

Las diferencias de velocidad estan dentro del ruido entre ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,6 GB para el Q4_K_M y aproximadamente 5,5 GB para el Q4_0 NPU (tamano de archivo; la VRAM real depende del contexto y del backend).
- GPU recomendadas: no especificadas por el autor. Por tamano, cabe en GPUs de consumo con 8 GB o mas de VRAM; para despliegues de mayor concurrencia se recomiendan A100, H100 o equivalentes, aunque no hay mediciones publicadas en esta ficha.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090, entre otras), aunque no se aportan mediciones de throughput en estas GPU.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio para el Q4_K_M; llama.cpp con backend Hexagon para el Q4_0 en Snapdragon. El tag endpoints_compatible sugiere compatibilidad con APIs de tipo OpenAI, aunque no se detalla.
- Latencia y throughput: en Snapdragon 8 Elite Gen 6, 14,33 tok/s de decodificacion y 993 tok/s de prefill para el Q4_0 NPU. No hay datos de throughput en GPU en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v4 live (total) | MMLU-Pro | Licencia | Formato |
|---|---|---|---|---|---|---|
| fraQtl Ornith-1.5-9B Q4_K_M (este repo) | 8,95B | no disponible | 1.639 | 5.714 | MIT | GGUF Q4_K_M |
| ornith-ai Ornith-1.5-9B Q4_K_M | 8,95B | no disponible | 1.564 | 5.594 | MIT | GGUF Q4_K_M |
| bartowski Ornith-1.5-9B Q4_0 | 8,95B | no disponible | 1.531 | 5.446 | MIT | GGUF Q4_0 |
| ornith-ai Ornith-1.5-9B bf16 (original) | 8,95B | no disponible | 1.637 | no disponible | MIT | safetensors |

La comparativa se limita a variantes del mismo modelo base, ya que no se han proporcionado datos de modelos de otros desarrolladores con caracteristicas equiparables. No se dispone de informacion sobre alternativas de otros fabricantes en la documentacion facilitada.

## Limitaciones y advertencias

- Modelo de texto unicamente: no soporta vision, audio ni entradas multimodales.
- Idiomas soportados no declarados: no hay informacion sobre cobertura multilingue ni sobre calidad en castellano.
- Longitud de contexto no disponible: no se puede garantizar el rendimiento en conversaciones o documentos largos.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; como todo modelo generativo, puede producir respuestas incorrectas, especialmente fuera de los benchmarks evaluados.
- Sesgos: no documentados por el autor.
- Ambito de evaluacion limitado: los benchmarks se ejecutaron con thinking off, una sola ejecucion por archivo y una sola build de cada cuantizacion. La velocidad en dispositivo solo se midio para el archivo NPU.
- El Q4_0 NPU esta disenado especificamente para la NPU Hexagon de Snapdragon 8 Elite Gen 6 (SM8975); en otro hardware puede no aprovechar la aceleracion o no ser compatible.
- La correccion de escala hacia el original no se aplico por la guarda preestablecida del autor; esto puede implicar diferencias de calibracion frente al modelo bf16 en texto general.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base ornith-ai/Ornith-1.5-9B, que segun la informacion disponible tambien es MIT.
- Las mejoras reportadas (por ejemplo, +75 en BFCL v4 live) proceden del propio autor de la cuantizacion; no se han verificado de forma independiente en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fraQtl/Ornith-1.5-9B-Hi-Fi-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Cuantizacion Q4_K_M oficial de ornith-ai: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- Cuantizacion Q4_0 de bartowski: no disponible (no se proporciona URL en la informacion)
- Paper de GPTQ (Frantar et al., 2022): no disponible (no se proporciona URL en la informacion)
- llama.cpp (formato GGUF y backend Hexagon): no disponible (no se proporciona URL en la informacion)
