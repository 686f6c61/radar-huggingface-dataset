# Chris0105/Inkling-2-Mini-AntiLoop-LoRA

## Resumen

Inkling-2-Mini-AntiLoop-LoRA es un adaptador LoRA de PEFT desarrollado por el usuario Chris0105 sobre el modelo base thinkingmachines/Inkling-2-Mini (y transferible de forma zero-shot al derivado nokeepai/Inkling-2-Mini-Unbound). Su proposito concreto es corregir el comportamiento de "bucle" (looping) en modelos de razonamiento y agentes, es decir, la tendencia a repetir pasos de razonamiento, invocaciones de herramientas o texto estructurado de forma redundante, sin degradar el rendimiento en matematicas, ciencia, codigo o seguimiento de instrucciones.

Se trata de un adaptador puro de una sola etapa, en BF16, restringido a las capas de atencion, con rango r=32 y lora_alpha=32.0, entrenado desde cero (init=0) sobre el modelo oficial. El autor declara que no hay mezcla multi-LoRA ni escalado posterior, y que los pesos de los expertos enrutados (NVFP4/MXFP8), la vision, el drafter DSpark y el tokenizer permanecen byte a byte identicos. El adaptador ocupa unos 34 MB y el repositorio completo 0.4 GB, incluyendo scripts de fusion y una suite de evaluacion reproducible.

La relevancia actual del proyecto reside en su enfoque de ingenieria: en lugar de reentrenar o cuantizar de nuevo el modelo completo, aplica una fusion FP64 con empalme in-place en BF16 que actualiza solo 120 tensores de atencion, preservando la cuantizacion nativa de los expertos. Esto permite desplegar el adaptador sobre un MoE de gran tamano sin perder precision en los pesos cuantizados, algo poco habitual en el ecosistema PEFT. La licencia es apache-2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE; adaptador limitado a capas de atencion |
| Parametros totales | No disponible para el adaptador (34 MB en BF16); el modelo base no declara cifra en la informacion disponible |
| Parametros activos | No disponible (el modelo base es MoE con 1.124 expertos enrutados, segun la model card) |
| Longitud de contexto | No disponible para el adaptador; el script de conversion del autor referencia --max-ctx 1048576 (1M tokens) para el modelo base |
| Tipos de cuantizacion | Adaptador en BF16; el modelo base usa expertos NVFP4/MXFP8 y se convierte a receta i8 (rad-convert) con kv-cache i8 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | adapter_model.safetensors (PEFT), lora_antiloop_v3.pt (checkpoint PyTorch), .rad (formato del motor radiance) |

## Arquitectura y entrenamiento

El adaptador es un LoRA estandar de PEFT con rango r=32 y lora_alpha=32.0, aplicado exclusivamente a las capas de atencion del modelo base y entrenado desde cero con inicializacion a cero. El autor enfatiza que es una etapa unica sin mezcla de multiples LoRA ni reescalado posterior, con un merge_scale nativo de 1.00. El entrenamiento combina tecnicas de DPO y de unlikelihood (penalizacion de tokens improbables) orientadas a suprimir la generacion repetitiva y los bucles en razonamiento y en invocaciones de herramientas; los tags del repositorio confirman dpo y unlikelihood como metodos.

La innovacion tecnica principal no esta en el entrenamiento sino en el procedimiento de aplicacion: el script merge_and_splice.py realiza una fusion en FP64 y un empalme in-place byte-exacto en safetensors BF16, actualizando solo 120 tensores de atencion sin recuantizar los expertos NVFP4/MXFP8, los pesos de vision, el drafter DSpark ni el tokenizer. El autor incluye una auditoria de contaminacion con exact=0 y 13-gram=0 sobre 1.463 preguntas de Tier 1, y una suite de evaluacion reproducible (eval_public_tier1.py, eval_tool_loops.py, eval_v8_prod_smoke.py). No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Razonamiento matematico de competicion: el autor reporta resultados elevados en AIME 2024+2025 con decodificacion a temperatura 0.0 y 0.6.
- Razonamiento cientifico de nivel doctorado: evaluado en GPQA Diamond.
- Generacion de codigo: evaluado en HumanEval y HumanEval+ con el grader oficial evalplus.
- Seguimiento de instrucciones estrictas: evaluado en IFEval con metricas strict y loose.
- Uso de herramientas (tool calling) y recuperacion de bucles agenticos multi-turno: la suite eval_tool_loops mide la capacidad de salir de bucles de invocacion de herramientas.
- Extraccion estructurada en modo no-thinking (effort=0.0) sin fugas de formato de herramienta, segun el autor.
- Capacidades multilingues limitadas a ingles y chino.
- Transferencia zero-shot del adaptador entre el modelo oficial y la variante Unbound.
- Soporte de vision heredado del modelo base (el script de conversion permite anadir vision), no entrenado por el adaptador.

## Casos de uso

- Agentes con tool calling en produccion: el adaptador esta disenado especificamente para reducir bucles de invocacion de herramientas; se aplicaria sobre el modelo base fusionado para pipelines de agentes donde la recuperacion tras un fallo de herramienta es critica, con una tasa declarada de 36/36 en eval_tool_loops.
- Razonamiento matematico asistido: para sistemas de resolucion de problemas de competicion o tutoria matematica, el adaptador reporta un 95,00% en AIME 2024+2025 a temperatura 0.0, lo que lo hace adecuado en escenarios que requieren respuestas deterministas.
- Generacion de codigo en CI/CD: con HumanEval+ al 93,29% y soporte de tool calling, puede integrarse en pipelines de revision o generacion de parches donde la salida debe ser ejecutable y no entrar en bucles de reintento.
- Extraccion estructurada de documentos: en modo effort=0.0 el autor declara cero fugas de formato de herramienta, lo que lo hace util para tareas de parsing y extraccion JSON sin razonamiento extenso.
- Evaluacion cientifica automatizada: con un 81,82% en GPQA Diamond, sirve para asistentes de revision de literatura o generacion de hipotesis en dominios de fisica, quimica y biologia.
- Despliegue sobre modelos cuantizados: gracias al empalme in-place que preserva los expertos NVFP4/MXFP8, es adecuado para servir el modelo en infraestructura con cuantizacion nativa sin perder la mejora del adaptador.
- Investigacion en mitigacion de degeneracion: la suite de evaluacion y la auditoria de contaminacion lo convierten en una base reproducible para estudiar bucles en modelos de razonamiento.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor y se evaluaron sobre el motor radiance con effort=0.9 y sin tope de pensamiento de 4.096 tokens. No se han verificado de forma independiente.

| Benchmark | Official Original | Unbound v2.1 Orig | Unbound v3 (Prime) | Official + AntiLoop v3 | Unbound + AntiLoop v3 (0-shot) |
|---|---:|---:|---:|---:|---:|
| eval_tool_loops (36) | 22/36 | 20/36 | 30/36 | 36/36 (100%) | 35/36 |
| GPQA Diamond (198) | 63,64% | 62,63% | 78,28% | 81,82% | 80,30% |
| HumanEval (164) | No disponible | No disponible | No disponible | 98,78% | 97,56% |
| HumanEval+ (164) | No disponible | No disponible | No disponible | 93,29% | 92,68% |
| IFEval strict (541) | No disponible | No disponible | 86,88% | 91,13% | 92,05% |
| MATH-500 (500) | No disponible | No disponible | No disponible | 98,60% | 98,40% |
| AIME 24+25 T=0.0 (60) | No disponible | No disponible | No disponible | 90,00% | 95,00% |
| AIME 24+25 T=0.6 avg@4 (240) | 87,9% | No disponible | 90,0% | 94,17% | No disponible |

La model card incluye ademas resultados de AIME 2025 con maj@4 del 100,0% en la variante Unbound + AntiLoop v3, y una tasa de acierto no-cap del 98,2% en Official. No se han publicado resultados de benchmarks independientes fuera de la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador (34 MB); el modelo base es un MoE con 1.124 expertos enrutados y cuantizacion NVFP4/MXFP8, cuyo peso completo no se detalla en la informacion proporcionada.
- GPU recomendadas: no disponibles de forma explicita; el autor menciona el motor radiance con receta i8 y kv-cache i8, lo que sugiere despliegue en GPU de datacenter.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el tamano del modelo base y la cuantizacion NVFP4/MXFP8 hacen improbable su ejecucion en GPU de consumo sin cuantizacion adicional.
- Opciones de despliegue: motor radiance mediante rad-convert (receta inkling2-mini-i8.recipe), con soporte opcional de vision y drafter DSpark v2; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME 24+25 T=0.0 | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini + AntiLoop v3 | No disponible (base MoE) | No disponible (1M referenciado) | 90,00% (Official) / 95,00% (Unbound) | 81,82% (Official) / 80,30% (Unbound) | apache-2.0 | Hugging Face |
| Inkling-2-Mini (Official Original) | No disponible | No disponible | No disponible | 63,64% | No disponible | Hugging Face |
| Inkling-2-Mini-Unbound v3 (Prime) | No disponible | No disponible | No disponible | 78,28% | No disponible | Hugging Face |
| Inkling-2-Mini-Unbound v2.1 Original | No disponible | No disponible | No disponible | 62,63% | No disponible | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base documentadas por el autor, ya que no se proporcionan datos de modelos de otros desarrolladores con los que contrastar.

## Limitaciones y advertencias

- Los benchmarks proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente; deben tratarse como cifras declaradas.
- El adaptador solo modifica las capas de atencion; no altera los expertos enrutados, la vision ni el tokenizer, por lo que las limitaciones del modelo base en esos componentes persisten.
- Idiomas soportados limitados a ingles y chino; no se declara soporte de castellano ni de otros idiomas.
- Riesgo de alucinacion inherente al modelo base, no evaluado de forma especifica en la informacion disponible.
- La evaluacion se realizo sobre el motor radiance con una receta de cuantizacion concreta (i8); el comportamiento puede diferir en otros motores de inferencia.
- El procedimiento de fusion requiere el script merge_and_splice.py y un empalme byte-exacto; una aplicacion incorrecta puede corromper los pesos cuantizados del modelo base.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.
- La licencia apache-2.0 del adaptador no exime de verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini, que no se detalla en la informacion disponible.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Chris0105/Inkling-2-Mini-AntiLoop-LoRA
- Modelo fusionado sobre Official: https://huggingface.co/Chris0105/Inkling-2-Mini-AntiLoop
- Modelo fusionado sobre Unbound: https://huggingface.co/Chris0105/Inkling-2-Mini-Unbound-AntiLoop
- Modelo base oficial: thinkingmachines/Inkling-2-Mini (referenciado en la model card, sin URL directa en la informacion disponible)
- Modelo base Unbound: nokeepai/Inkling-2-Mini-Unbound (referenciado en la model card, sin URL directa en la informacion disponible)
- Paper, blog o demo: no disponibles en la informacion proporcionada.
