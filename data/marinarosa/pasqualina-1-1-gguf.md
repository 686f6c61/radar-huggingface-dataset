# marinarosa/pasqualina-1.1-GGUF

## Resumen

Pasqualina 1.1 (GGUF) es la exportacion cuantizada en formato GGUF del modelo marinarosa/pasqualina-1.1, un especialista de 1.080.632.832 parametros (1,08B) basado en LlamaForCausalLM y derivado de openbmb/MiniCPM5-1B-Base. Lo desarrolla la autora marinarosa y su proposito es actuar como corrector editorial de minimo cambio de ingles americano, orientado a textos escritos por hablantes nativos de portugues de Brasil (calcos del portugues al ingles) tanto en frases sueltas como en parrafos de 2 a 5 frases.

Su valor diferencial esta en la restriccion quirurgica de edicion: aplica el menor numero posible de cambios y copia literalmente las frases que ya son ingles americano natural. Los GGUF permiten ejecutar el modelo en CPU o GPU local mediante llama.cpp y llama-cpp-python, con un peso de entre 688 MB (Q4_K_M) y 2,17 GB (F16), lo que lo hace desplegable en portatiles.

La relevancia actual radica en que ofrece una licencia Apache-2.0 de uso comercial, un conjunto de cuantizaciones verificadas con paridad frente a F16 sobre una suite congelada de 1.805 elementos, y una guia de inferencia deterministico (temperature=0.0, repeat_penalty=1.0) que reduce reescrituras innecesarias en texto ya limpio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal), base openbmb/MiniCPM5-1B-Base |
| Parametros totales | 1.080.632.832 (1,08B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso fija n_ctx=1024 |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M y F16 |
| Idiomas soportados | ingles (en) y portugues, orientado a portugues de Brasil (pt, pt-br) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (convertido con llama.cpp b13729: convert_hf_to_gguf.py + llama-quantize) |

Tamano del repositorio en el Hub: 4,8 GB. Tamano por archivo GGUF: Q8_0 1.153,5 MB, Q5_K_M 786,9 MB, Q4_K_M 688,1 MB, F16 2.166,5 MB.

## Arquitectura y entrenamiento

El modelo es un transformer causal de 1,08B parametros con cabeza de lenguaje, implementado como LlamaForCausalLM y construido sobre openbmb/MiniCPM5-1B-Base. La tarea se formula como generacion de texto condicionada por instrucciones (system prompt y turno de usuario), donde la salida esperada es el texto editado con el minimo numero de cambios. El prompting de referencia antepone un mensaje de sistema que instruye a editar la gramatica e idioma del ingles americano con el menor cambio posible y a devolver el texto literal si no hace falta cambiar nada.

La model card declara que el ajuste se realizo exclusivamente con conjuntos de datos y profesores/criticos sinteticos de permisividad comercial plena, lo que sostiene la licencia Apache-2.0. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. La exportacion GGUF se realizo con llama.cpp (b13729) y se verifico frente a la referencia F16 en los ocho slices (1.805 elementos) de la Eval Suite v2 con temperatura 0,0 y repeat_penalty 1,0, envuelta en la funcion guard_edit_v2 del repositorio.

## Capacidades

- Edicion de texto en ingles americano con minimo cambio, orientada a corregir calcos del portugues de Brasil.
- Correccion gramatical y de idioma (GEC) en frases sueltas.
- Edicion de parrafos de 2 a 5 frases, preservando literalmente las frases hermanas ya correctas.
- Preservacion de texto limpio: el modelo esta disenado para no reescribir frases que ya son ingles natural.
- Generacion de texto conversacional (tag conversational) con formato de system/user.
- Ejecucion local mediante llama.cpp y llama-cpp-python, compatible con endpoints.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision, audio: no disponible.

## Casos de uso

- Revision de articulos y posts de desarrolladores brasileños que escriben en ingles: el modelo corrige calcos y errores de idioma frase a frase sobre parrafos de 2 a 5 frases, manteniendo el texto ya natural sin reescrituras.
- Integracion en pipelines de documentacion tecnica: se puede llamar al GGUF desde llama-cpp-python en un paso previo al commit o en CI para normalizar ingles de READMEs, comentarios y textos de interfaz escritos por equipos lusofonos.
- Correccion de emails y mensajes de atencion al cliente en portugues de Brasil traducidos al ingles: la preservacion de frases limpias evita alterar plantillas ya aprobadas, mientras se corrigen los calcos.
- Post-edicion de traducciones automaticas: el modelo actua como segunda pasada tras un traductor generico, aplicando el minimo cambio necesario para que el ingles suene natural en vez de reescribir el texto.
- Normalizacion de contenido para plataformas de publicacion: en un flujo por lotes se procesan parrafos de 2 a 5 frases con Q5_K_M o Q8_0 y se envuelve la salida en las guardas de guards.py (normalizacion de mayusculas, enmascarado de codigo, URLs y correos, y preservacion de digitos).
- Despliegue en entornos sin GPU: al caber en 688 MB con Q4_K_M, se puede ejecutar en portatiles y servidores modestos para editar texto en local sin enviar datos a servicios en la nube.
- Evaluacion offline de calidad editorial: la suite congelada de 1.805 elementos y las metricas F0.5 permiten comparar cuantizaciones y versiones del modelo en un entorno reproducible.

## Benchmarks y rendimiento

La model card publica resultados de la Eval Suite v2 (8 slices, 1.805 elementos) frente a la referencia F16. No se incluyen benchmarks genericos tipo MMLU, HumanEval o GSM8K.

| Metrica | F16 | Q8_0 | Q5_K_M | Q4_K_M |
|---|---:|---:|---:|---:|
| Paridad completa vs F16 (1.805 items) | 100,00% (ref.) | 97,01% | 88,86% | 83,88% |
| Paridad no-CoEdit (1.320) | 100,00% | 99,55% | 96,82% | 95,08% |
| PT-BR Sent F0.5 | 86,33 | 86,98 | 87,43 | 86,31 |
| PT-BR Para F0.5 | 88,85 | 88,85 | 89,31 | 88,52 |
| Preservacion de frases limpias PT-BR Para | 98,39% | 98,39% | 98,39% | 98,39% |
| Hard-Negative Sent FPR | 2,86% | 2,86% | 4,29% | 2,86% |
| Hard-Negative Para FPR | 0,00% | 0,00% | 0,00% | 0,00% |
| CoEdit F0.5 | 40,84 | 40,56 | 40,43 | 37,52 |

Resumen de referencia FP16 sobre la suite congelada: calcos PT-BR a EN en frases (n=450, 18 categorias) con 86,30 F0.5 (macro 86,53, peor categoria 72,53); parrafos PT-BR a EN (n=90, 2 a 5 frases) con 88,75 F0.5 y 98,39% de preservacion de frases limpias; FPR en parrafos hard-negative (n=25) del 0,00%; FPR en frases hard-negative (n=70) del 4,29% en FP16 y 2,86% en F16/Q8_0/Q4_K_M; FPR en parrafos AmE limpios (n=150) del 13,33% en FP16 y del 10,67% en Q8_0 y Q5_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB con Q4_K_M (688 MB), 0,8 GB con Q5_K_M (787 MB), 1,15 GB con Q8_0 y 2,2 GB con F16, mas la memoria de contexto (n_ctx=1024 en el ejemplo).
- GPU recomendadas: no disponible. El modelo cabe holgadamente en cualquier GPU consumer moderna (por ejemplo RTX 3060, RTX 4060 o RTX 4090) y tambien en GPU de datacenter (A100, H100).
- Cabe en GPU consumer: si, en todas las cuantizaciones, incluido el F16.
- Despliegue: llama.cpp y llama-cpp-python; el tag endpoints_compatible indica compatibilidad con el entorno de endpoints del Hub. No se mencionan vLLM, Ollama ni TGI en la model card.
- Latencia y throughput estimados: no disponibles. Los parametros de generacion sugeridos son max_tokens=384, temperature=0.0, repeat_penalty=1.0 y stop=["</s>", "<|im_end|>", "\nuser:", "\nsystem:"].

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento descrito | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Pasqualina 1.1 GGUF (Q8_0/Q5_K_M/Q4_K_M/F16) | 1,08B | no disponible | PT-BR Sent F0.5 86,98-87,43; Para 88,85-89,31; paridad 97,01% en Q8_0 | Apache-2.0 | GGUF en Hugging Face; base F16 en marinarosa/pasqualina-1.1 |
| Pasqualina 1.1 (no cuantizado) | 1,08B | no disponible | 86,30 F0.5 Sent FP16; 98,39% de preservacion | Apache-2.0 | Hugging Face |
| openbmb/MiniCPM5-1B-Base (modelo base) | no disponible (base de 1B) | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos comparativos publicados frente a otros correctores GEC de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en ingles americano y en calcos del portugues de Brasil; para portugues europeo o para otros idiomas no hay evaluacion disponible. No se garantiza cobertura multilingue.
- Riesgo de falsos positivos en texto limpio: el FPR en parrafos AmE limpios es del 13,33% en FP16 y del 10,67% en Q8_0 y Q5_K_M, por lo que puede introducir cambios innecesarios.
- Riesgo de falsos positivos en frases hard-negative: 4,29% en FP16 y 2,86% en F16/Q8_0/Q4_K_M.
- Q4_K_M pierde 3,3 puntos F0.5 en parrafos CoEdit con multiples ediciones; la autora recomienda Q8_0 o Q5_K_M para produccion.
- Debe fijarse repeat_penalty=1.0 y temperature=0.0; con el valor por defecto de llama.cpp (1.1) se producen reescrituras innecesarias en texto limpio.
- El modelo requiere envoltura en guardas para produccion (normalizacion de mayusculas, enmascarado de codigo en linea, URLs, correos y @handles, preservacion de digitos y eliminacion de etiquetas de rol).
- Limitacion de contexto: la model card solo fija n_ctx=1024 en el ejemplo; la longitud maxima no se declara, y el caso de uso se limita a parrafos de 2 a 5 frases.
- Alucinacion: no se publican metricas especificas de alucinacion; en tareas de edicion el riesgo se manifiesta como reescritura excesiva o alteracion de contenido.
- Licencia Apache-2.0: permite uso comercial; no obstante, la autoria declara que el entrenamiento uso solo datos y profesores sinteticos con permisividad comercial plena, y remite a ATTRIBUTIONS.md para la procedencia completa.
- La utilidad fuera de la tarea de edicion editorial no ha sido evaluada; no se recomienda su uso como modelo de proposito general.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/marinarosa/pasqualina-1.1-GGUF
- Modelo base en Hugging Face: https://huggingface.co/marinarosa/pasqualina-1.1
- Modelo origen: https://huggingface.co/openbmb/MiniCPM5-1B-Base
- Repositorio GitHub: https://github.com/amphetamarina/pasqualina-1
- Guardas de produccion: https://github.com/amphetamarina/pasqualina-1/blob/main/src/pasqualina/guards.py
- Atribuciones y procedencia: https://github.com/amphetamarina/pasqualina-1/blob/main/ATTRIBUTIONS.md
