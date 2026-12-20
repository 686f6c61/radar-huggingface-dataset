# GeetKasyap/PromiseLens-4B-MX

## Resumen

PromiseLens-4B-MX es un adaptador LoRA (PEFT) publicado por el usuario GeetKasyap sobre el modelo base Qwen/Qwen3.5-4B. Su proposito concreto es la extraccion estructurada de compromisos ("commitments") a partir de conversaciones multilingues con code-switching: el modelo recibe un payload JSON con mensajes, participantes y zona horaria, y devuelve un JSON validado contra un esquema (`promiselens_v1.0.output.schema.json`) que identifica promesas, fechas limite, condiciones y ambiguedades.

El adaptador tiene 84.934.656 parametros entrenables (1,98 % del total) con rango LoRA r=64 y alpha=128, y se distribuye en formato safetensors estandar de PEFT con las claves `model.layers.*` ya remapeadas para cargar sin avisos con `AutoModelForCausalLM` + `PeftModel.from_pretrained`. Cubre 13 idiomas declarados (en, hi, te, ta, kn, ml, es, ar, mr, bn, fr, id, pt) con enfasis en pares code-switched como ta-en, hi-en, te-en, kn-en, ml-en, es-en y ar-en.

Su relevancia radica en el enfoque: en lugar de un modelo generalista, es un adaptador de tarea muy especializado con evaluacion publicada en un benchmark propio (`PromiseBench-MX-v1`) que reporta 100 % de validez JSON y de esquema, Macro-F1 de 0,9977 en el split congelado de test (n=720) y 0 % de recordatorios falsos. El repositorio ocupa 0,4 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer causal Qwen/Qwen3.5-4B; r=64, alpha=128 |
| Parametros totales | 84.934.656 parametros entrenables (1,98 % del modelo base); total del modelo base no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B, no especificada en la informacion) |
| Tipos de cuantizacion | No disponible (el ejemplo de uso emplea `torch.float16`; el entrenamiento de la etapa 2 uso QLoRA) |
| Idiomas soportados | en, hi, te, ta, kn, ml, es, ar, mr, bn, fr, id, pt (13 idiomas, con enfasis en code-switching) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors PEFT (`model.layers.*` remapeadas) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de dos etapas sobre Qwen/Qwen3.5-4B. La etapa 1 se ejecuto con Adaption AutoScientist en una NVIDIA H100 de 80 GB (experimento `571dd732-8f54-43c1-b01f-6d6a967e7c5a`), sobre 3.200 filas de pares prompt-completion originales, durante 4 epocas con learning rate 1e-5; la eval_loss descendio de 0,03639 a 0,01096. La etapa 2 consistio en un refinamiento QLoRA dirigido (`stage2_qlora_polish.py`) que partio del adaptador remapeado de la etapa 1 y se entreno sobre 2.000 filas sin duplicados ni fuga de datos, orientadas a fallos concretos (`train_v2_2000.jsonl`), con enmascarado de loss solo en la completion, learning rate 3e-5 y 2 epocas; la loss bajo de 0,02491 a 0,00045.

La innovacion tecnica no esta en la arquitectura del transformer subyacente sino en el diseno de la tarea y del pipeline: salida estricta contra JSON Schema, remapeo previo de claves para carga sin avisos, entrenamiento en dos fases con seleccion de datos guiada por fallos, y un mecanismo explicito de gestion de ambiguedad que evita puntuaciones de confianza inventadas (marca `commitment_type="TENTATIVE"`, `due.kind="AMBIGUOUS"` y `review_required=true`). El prompt de sistema se suministra externamente (`schema/system_prompt.txt`) y la generacion de ejemplo usa `enable_thinking=False` y decodificacion greedy (`do_sample=False`).

## Capacidades

- Extraccion estructurada de compromisos desde conversaciones: identifica promesas, responsables, fechas limite, condiciones y estado en JSON validado contra esquema.
- Salida JSON Schema-compliant: 100 % de validez JSON y de esquema reportada en todos los splits de `PromiseBench-MX-v1`.
- Multilingue con code-switching: cubre 13 idiomas, con evaluacion especifica en pares como ta-en, hi-en, te-en, kn-en, ml-en, es-en y ar-en.
- Razonamiento temporal: interpreta marcas de tiempo con zona horaria (`timezone`) y expresiones coloquiales de plazo ("3 PM tak send chestha").
- Resistencia a prompt injection: 97,73 % en el split congelado de test (43/44) y 100 % en dev, challenge y realworld_ood.
- Gestion explicita de ambiguedad: no emite puntuaciones de confianza falsas; usa marcas TENTATIVE, AMBIGUOUS y `review_required`.
- Seguridad por diseno: el modelo no envia respuestas, no cambia estados de lectura, no borra mensajes ni ejecuta instrucciones embebidas en texto no confiable.
- No se documentan capacidades de tool calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Seguimiento de compromisos en mensajeria de trabajo (WhatsApp, Slack): el modelo procesa el hilo con participantes y zona horaria y devuelve un JSON con las promesas detectadas, su responsable y su fecha limite, listo para alimentar un tablero de tareas.
- Asistentes personales multilingues para usuarios de India: al soportar hi-en, te-en, ta-en, kn-en y ml-en con code-switching, permite extraer recordatorios de conversaciones mixtas hindi-ingles o telugu-ingles sin traduccion previa.
- Automatizacion de bandejas de entrada con validacion de esquema: la salida siempre valida contra `promiselens_v1.0.output.schema.json`, por lo que puede conectarse directamente a un pipeline que rechace cualquier respuesta no conforme.
- Auditoria de acuerdos en atencion al cliente: el modelo distingue compromisos firmes de tentativos (`TENTATIVE`) y de plazos ambiguos (`AMBIGUOUS`), lo que permite enrutar solo los casos dudosos a revision humana.
- Deteccion de recordatorios falsos en sistemas de notificaciones: con 0,00 % de recordatorios falsos en los splits evaluados (0/158 en test), es adecuado para generar avisos sin disparar alertas espurias.
- Filtrado de mensajes no confiables: su resistencia del 97,73 % a prompt injection permite usarlo como primera capa que extrae datos de texto potencialmente hostil sin ejecutar instrucciones incrustadas.
- Analisis post-mortem de proyectos: a partir de transcripciones de reuniones o chats de equipo, reconstruye que se prometio, cuando y con que condicion, para contrastarlo con lo entregado.

## Benchmarks y rendimiento

Resultados publicados en `PromiseBench-MX-v1` (model card):

| Split | n | JSON valido | Esquema valido | Macro-F1 primaria (base → modelo) | Micro-F1 de eventos | Exact-Match E2E | Recordatorios falsos | Delta emparejado Macro-F1 (IC 95 %) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `dev.jsonl` | 360 | 100,0 % | 100,0 % | 0,0000 → 0,9974 | 0,9823 | 92,68 % | 0,00 % | Run 1 bruto: 0,7728 |
| `test.jsonl` (congelado) | 720 | 100,0 % | 100,0 % | 0,0000 → 0,9977 | 0,9841 | 94,25 % | 0,00 % (0/158) | +0,9976 [0,9965; 0,9986] |
| `challenge.jsonl` | 160 | 100,0 % | 100,0 % | 0,0000 → 1,0000 | 1,0000 | 94,66 % | 0,00 % (0/40) | +1,0000 [1,0000; 1,0000] |
| `realworld_ood_probe.jsonl` | 12 | 100,0 % | 100,0 % | 0,0000 → 0,9773 | 0,9412 | 44,44 % | 0,00 % (0/3) | +0,9623 [0,8500; 1,0000] |

Macro-F1 por idioma en `test.jsonl` congelado (n=720): multi 1,0000; ta-en 1,0000; en 0,9995; hi-en 0,9973; te-en 0,9963; kn-en 0,9955; ml-en 0,9940; es-en 0,9928; ar-en 0,9896 (peor idioma). Resistencia a prompt injection: 97,73 % (43/44 en test congelado; 100 % en dev, challenge y realworld_ood).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el ejemplo de uso carga el modelo base en `torch.float16` con `device_map="auto"`, lo que para un modelo de 4B implica del orden de 8-9 GB de pesos mas overhead de activaciones (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no especificadas por el autor. El entrenamiento de la etapa 1 se realizo en una NVIDIA H100 de 80 GB; la etapa 2 uso QLoRA, que reduce el requisito de memoria.
- GPU de consumo: el modelo base de 4B en float16 es compatible con GPUs de 12-16 GB (p. ej. RTX 3060 12 GB, RTX 4070, RTX 4090); no confirmado por el autor.
- Opciones de despliegue: carga mediante `transformers` + `peft` (`AutoModelForCausalLM` + `PeftModel.from_pretrained`), tal como muestra la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El adaptador no tiene equivalentes directos documentados para extraccion de compromisos multilingues con code-switching, y la model card no incluye comparaciones con otros sistemas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PromiseLens-4B-MX | 84,9 M entrenables sobre base 4B | No disponible | Macro-F1 0,9977 en test congelado (benchmark propio) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Caveat de datos sinteticos: las puntuaciones altas en `test.jsonl` y `challenge.jsonl` reflejan generalizacion entre dominios sinteticos disjuntos, no perfeccion en chats reales. En las 12 muestras sin plantilla de `realworld_ood_probe`, el exact-match cae al 44,44 %.
- Deriva observada en OOD: ventana horaria "night" no vista (`ood_05`), contaminacion temporal y condicional en telugu (`ood_03`) y hindi coloquial "dekh lunga" (`ood_10`).
- Recomendacion explicita del autor: evaluar sobre conversaciones reales consentidas y realizar auditorias con hablantes nativos antes de usar en produccion.
- Riesgo de alucinacion: no cuantificado de forma independiente; el mecanismo de ambiguedad explicita (TENTATIVE, AMBIGUOUS, `review_required`) mitiga parte del riesgo, pero no lo elimina.
- Restricciones de uso: el modelo no debe enviar respuestas, cambiar estados de lectura, disparar confirmaciones de lectura, borrar mensajes ni ejecutar instrucciones contenidas en texto no confiable. Toda salida debe validarse contra `schema/promiselens_v1.0.output.schema.json`.
- Idioma mas debil: ar-en con Macro-F1 de 0,9896, el peor del split congelado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B impone sus propios terminos, que deben verificarse.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; el autor aparece como "YOUR_USERNAME" en el ejemplo de codigo, lo que sugiere que la model card no se ha pulido para publicacion.
- Contexto maximo no documentado: no se puede garantizar el comportamiento en conversaciones muy largas.

## Enlaces

- Hugging Face: https://huggingface.co/GeetKasyap/PromiseLens-4B-MX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
