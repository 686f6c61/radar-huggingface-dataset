# Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-LoRA

## Resumen
Qwen4-35B-A3B-Ungarbled-v2-LoRA es un adaptador LoRA de tipo PEFT desarrollado por Cold-Serve Labs que corrige el sangrado multilingue (code-switching no deseado) del modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de la familia Qwen4. El adaptador fusiona por concatenacion de bloques de bajo rango dos LoRAs previos: el Ungarbled v1 del propio laboratorio y el German-Fix-LoRA de Max77788990, ambos bajo licencia Apache-2.0, en un unico adaptador drop-in de 311 modulos PEFT y 62,60 M de parametros.

El problema que resuelve es concreto: el Qwen4-35B-A3B base filtra tokens en otros idiomas (sobre todo chino simplificado, japones y hangul) en respuestas en aleman, frances, japones y polaco, especialmente en modo Thinking-HIGH. Segun la model card, Ungarbled-v2 reduce esas fugas de un 64,0 % a un 9,1 % en modo Thinking-HIGH y de un 60,8 % a un 15,2 % en Thinking-OFF, con cero fugas entre sistemas de escritura (CJK/Hangul) en las respuestas evaluadas.

La relevancia actual esta en que ofrece una correccion multilingue verificada sin reentrenar el modelo base: los 256 expertos enrutados del MoE, la tabla PLE de n-gramas de 20,5 B, la torre de vision y la cabeza MTP quedan congelados al 100 %. El adaptador se publica tambien en formato GGUF-LoRA y existe una variante GSQ-RCO GGUF autosuficiente para despliegue de baja VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B |
| Parametros totales | 62,60 M en el adaptador (311 modulos PEFT); el modelo base tiene 35 B nominales, A3B activos |
| Parametros activos | No aplica al adaptador; el base es MoE con 3 B activos por token (segun nomenclatura A3B) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen4-35B-A3B) |
| Tipos de cuantizacion | GGUF-LoRA (251 pares / 502 tensores, 153,25 MiB); variante GSQ-RCO GGUF en Q2_K_XL, IQ3_XXS e IQ3_S |
| Idiomas soportados | de, fr, ja, pl, nl, en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (gguf-lora) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango bajo construido mediante concatenacion de bloques de bajo rango en CPU (coste 0 $) de dos adaptadores: Ungarbled v1 de Cold-Serve Labs y German-Fix-LoRA de Max77788990, ambos a escala 1,0x. Segun la model card, la operacion de concatenacion de rangos tiene un error de aproximacion de truncamiento de 0,000000 en FP32, lo que equivale a preservar integramente las actualizaciones de atencion y Gated-DeltaNet de ambos adaptadores. El resultado son 311 modulos PEFT que se aplican sobre el modelo base Qwen4-35B-A3B.

El modelo base es un transformer MoE con 256 expertos enrutados, una tabla PLE (probabilistic lookup embedding) de n-gramas de 20,5 B, torre de vision y cabeza de borrador MTP (multi-token prediction). Todos estos componentes permanecen congelados al 100 % durante la construccion del adaptador. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni la composicion del dataset de los LoRAs originales, ni si hubo RLHF o DPO. La innovacion tecnica destacable es el metodo de concatenacion exacta de bloques de bajo rango, que segun la model card supera a mezclas parciales (0,5x v1 + 1,0x German-Fix dio 18,0 % Clean Any frente al 9,1 % de la concatenacion exacta) y a divisiones por capas (lm_head + shared_expert: 27,0 %; solo lm_head: 31,0 %).

## Capacidades
- Generacion de texto multilingue en aleman, frances, japones, polaco, neerlandes, ingles y chino.
- Supresion de fugas entre sistemas de escritura (CJK/Hangul/Cirilico) en respuestas europeas y japonesas: 0,0 % de fugas cross-script en las 99 respuestas evaluadas en Thinking-HIGH.
- Razonamiento en modo Thinking-HIGH y Thinking-OFF heredado del base Qwen4-35B-A3B.
- Generacion de codigo: mantiene HumanEval en 164/164 sin regresion estadisticamente significativa.
- Razonamiento matematico: GSM8K con empate exacto al 94,0 % (n=100) frente al base.
- Seguimiento de instrucciones: IFEval (n=200) sin regresion significativa.
- Generacion creativa HTML/Three.js sin regresion.
- Capacidad zero-shot en polaco no visto durante el ajuste: reduce fugas de 70,0 % a 10,0 % en Thinking-HIGH.
- Capacidades multimodales heredadas del base (torre de vision congelada), aunque no se detallan en la informacion disponible.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso
- Atencion al cliente en aleman y frances: el adaptador elimina practicamente las palabras en ingles o chino que el base filtraba en respuestas europeas (5,0 % y 0,0 % de fugas limpias respectivamente en Thinking-HIGH), lo que reduce respuestas incoherentes en produccion.
- Generacion de contenido en japones: con 0,0 % de fugas limpias en Thinking-HIGH (n=20) frente al 50,0 % del base, es adecuado para redaccion de articulos, descripciones de producto y correos en japones nativo.
- Localizacion al polaco sin datos de entrenamiento especificos: la evaluacion zero-shot muestra una reduccion de fugas del 70,0 % al 10,0 %, util para mercados de Europa del Este con recursos limitados.
- Despliegue de baja VRAM: la variante GSQ-RCO GGUF en Q2_K_XL, IQ3_XXS e IQ3_S permite ejecutar el modelo sin flag --lora en entornos con memoria limitada, integrable en llama.cpp.
- Pipelines de generacion de codigo: al mantener HumanEval en 164/164 y sin regresion en IFEval, puede usarse en asistentes de programacion que ya funcionaban con el base, anadiendo soporte multilingue limpio.
- Razonamiento matematico en contextos multilingues: GSM8K se mantiene en el 94,0 %, por lo que sirve para tutoria o resolucion de problemas en aleman, frances o japones sin degradar la precision aritmetica.
- Generacion creativa web (HTML/Three.js): la model card confirma ausencia de regresion en renderizado creativo, lo que permite usarlo en herramientas de prototipado visual sin perder calidad.

## Benchmarks y rendimiento
Resultados de la model card sobre unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_XL, llama.cpp b13032, seed=20261207, T=0,6, top_p=0,95, top_k=20, presence_penalty=0,0). M1 = fuga cross-script; Clean Any excluye abreviaturas latinas benignas y fragmentos de prestamos tecnicos.

| Benchmark | Base Qwen4-35B-A3B | Ungarbled v1 | German-Fix LoRA | Ungarbled-v2 |
|---|---:|---:|---:|---:|
| Thinking-HIGH, Clean Any agrupado 4 idiomas | 64,0 % | 19,0 % | 19,0 % | 9,1 % |
| Thinking-HIGH, M1 agrupado 4 idiomas | 22,0 % | 3,0 % | 4,0 % | 0,0 % |
| Thinking-HIGH, aleman Clean EN (n=40) | 40,0 % | 20,0 % | 2,5 % | 5,0 % |
| Thinking-HIGH, frances Clean (n=20) | 50,0 % | 10,0 % | 20,0 % | 0,0 % |
| Thinking-HIGH, polaco zero-shot (n=20) | 70,0 % | 35,0 % | 20,0 % | 10,0 % |
| Thinking-HIGH, japones Clean (n=20) | 50,0 % | 5,0 % | 25,0 % | 0,0 % |
| Thinking-OFF, aleman Clean (n=50) | 48,0 % | no disponible | no disponible | 18,0 % |
| HumanEval | 164/164 | no disponible | no disponible | 164/164 |
| GSM8K (n=100) | 94,0 % | no disponible | no disponible | 94,0 % |
| IFEval (n=200) | sin regresion | no disponible | no disponible | sin regresion |

Significacion estadistica frente al base: McNemar p < 0,0001, IC 95 % [-60,6, -39,4] pp en los 4 idiomas agrupados. En Thinking-OFF aleman, McNemar p = 0,0015 con delta de -30,0 pp.

## Requisitos de hardware
- El adaptador LoRA en si ocupa 0,4 GB (repo) y 153,25 MiB en formato GGUF-LoRA; los requisitos de VRAM vienen determinados por el modelo base Qwen4-35B-A3B.
- VRAM estimada para el base: no disponible en la informacion proporcionada; depende de la cuantizacion (la variante GSQ-RCO ofrece Q2_K_XL, IQ3_XXS e IQ3_S para baja VRAM).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Despliegue: llama.cpp (evaluado con b13032) y PEFT para el adaptador; la variante GSQ-RCO GGUF no requiere flag --lora. Otras opciones como vLLM, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Fugas multilingues (Thinking-HIGH Clean Any) | Disponibilidad |
|---|---|---:|---|---:|---|
| Qwen4-35B-A3B (base) | 35 B MoE, 3 B activos | no disponible | Apache-2.0 | 64,0 % | Hugging Face |
| Qwen4-35B-A3B-Ungarbled v1 | LoRA sobre base | no disponible | Apache-2.0 | 19,0 % | Hugging Face |
| Qwen4-35B-A3B-German-Fix-LoRA | LoRA sobre base | no disponible | Apache-2.0 | 19,0 % | Hugging Face |
| Qwen4-35B-A3B-Ungarbled-v2-LoRA | 62,60 M (LoRA) | no disponible | Apache-2.0 | 9,1 % | Hugging Face |

## Limitaciones y advertencias
- Requiere fijar presence_penalty=0.0 de forma obligatoria: el preset por defecto de Qwen4 usa 1,5, lo que penaliza tokens gramaticales nativos y empuja la probabilidad hacia tokens en ingles o chino simplificado, arruinando la correccion multilingue.
- Los resultados de evaluacion se obtuvieron con llama.cpp b13032 sobre UD-Q4_K_XL; el comportamiento en otras cuantizaciones o motores de inferencia no esta documentado.
- El adaptador no ha sido evaluado en neerlandes ni en chino en los benchmarks presentados, aunque ambos idiomas figuran como soportados.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; persiste el del modelo base.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- La correccion se centra en fugas de idioma; no se abordan otras limitaciones del base como contexto maximo, tool calling o rendimiento en tareas de agente.
- Licencia Apache-2.0 permite uso comercial, pero el adaptador depende de los terminos del modelo base Qwen4-35B-A3B, que deben verificarse por separado.
- El modelo fue creado el 2026-12-07 y cuenta con 0 descargas y 0 likes, por lo que no hay validacion independiente de la comunidad.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-LoRA
- Variante GSQ-RCO GGUF: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-GSQ-RCO-GGUF
- LoRA v1 (Ungarbled): https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-LoRA
- German-Fix-LoRA de Max77788990: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del base usado en evaluacion: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Investigacion de Cold-Serve Labs: https://coldservelabs.com/research
- Sitio del laboratorio: https://coldservelabs.com
- GitHub: https://github.com/Cold-Serve-Labs
- X (Twitter): https://x.com/Coldservelabs
- Ko-fi: https://ko-fi.com/coldservelabs
