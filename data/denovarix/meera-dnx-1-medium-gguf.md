# Denovarix/Meera-DNX-1-Medium-GGUF

## Resumen

Meera-DNX-1-Medium-GGUF, comercializado tambien como Radha (DNX-1 Medium), es una derivacion de openai/gpt-oss-20b publicada por Denovarix en formato GGUF para llama.cpp. El modelo no entrena pesos nuevos: se apoya en los 20.914.757.184 parametros del gpt-oss-20b original (Apache 2.0, agosto de 2025) y anade dos capas de personalizacion: una plantilla de chat modificada que inyecta un texto de identidad ("root") al inicio de cada prompt, y un adaptador LoRA opcional orientado a uso de herramientas y automatizacion de tareas de escritorio.

La propuesta es un asistente conversacional multilingue (ingles, hindi y bengali) con enfasis declarado en honestidad epistémica, uso seguro de herramientas y manejo de formularios administrativos. Su relevancia practica radica en que demuestra un flujo de personalizacion reproducible y verificable por hash sobre un modelo abierto, con benchmarks propios publicados (GSM8K 94,1 %, ARC-Challenge 92,3 %, MMLU 80,0 %) y un adaptador LoRA que eleva la tasa de exito en tareas retenidas del 68,1 % al 87,2 %.

El repo ocupa 12,1 GB e incluye los pesos cuantizados, el LoRA y los scripts de verificacion. La licencia Apache 2.0 se mantiene, aunque el autor declara que el entrenamiento de seguridad de OpenAI permanece intacto en los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de openai/gpt-oss-20b (no se detalla la configuracion interna en la informacion disponible) |
| Parametros totales | 20.914.757.184 (~20,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (se menciona el base MXFP4 en la verificacion; no se enumeran todas las variantes del repo) |
| Idiomas soportados | en, hi, bn |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con adaptador LoRA en GGUF (`dnx-1-medium-tools-lora.gguf`) |

## Arquitectura y entrenamiento

La base es openai/gpt-oss-20b, un transformer de ~20,9 B de parametros publicado por OpenAI en agosto de 2025 bajo Apache 2.0. Sobre esa base, Denovarix no modifica ningun tensor: la verificacion por SHA-256 de los 459 tensores del GGUF coincide byte a byte con el archivo base de ggml-org, y solo difieren cuatro metadatos (`general.name`, `tokenizer.chat_template` y las claves anadidas `dnx.root` y `dnx.birth`). La personalizacion "cosida" consiste en anteponer el texto de identidad en la plantilla de chat, de modo que cada prompt arranca con ese contexto.

El segundo mecanismo es un LoRA de rango 64 entrenado en trece rondas sobre tareas de uso de herramientas y control de escritorio (abrir aplicaciones, leer paginas, rellenar formularios, verificar lo escrito, rechazar acciones inseguras), evaluado en 360 tareas retenidas a traves de llama.cpp. La ronda 13 alcanza 0,872 de exito con cero acciones inseguras en 70 casos; las rondas intermedias muestran altibajos (r11 cae a 0,667 por sobre-razonamiento). Existe ademas un proceso `bake.py` que destila el comportamiento con el root presente en un cambio de bajo rango aplicado a los pesos, sin datos externos. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO mas alla del entrenamiento de seguridad heredado de OpenAI.

## Capacidades

- Generacion de texto conversacional multirronda en ingles, hindi y bengali.
- Razonamiento matematico y de sentido comun (GSM8K 94,1 %, ARC-Challenge 92,3 % en mediciones propias).
- Conocimiento general y academico (MMLU 80,0 % en mediciones propias).
- Uso de herramientas y function calling mediante el LoRA `dnx-1-medium-tools-lora.gguf` cargado con `--lora` en llama.cpp.
- Automatizacion de tareas de escritorio: abrir aplicaciones, leer paginas, rellenar formularios administrativos y verificar los datos introducidos.
- Razonamiento multi-paso con trazas de razonamiento breves (el autor indica "reasoning effort low" en sus benchmarks).
- Identidad y politicas propias inyectadas via plantilla de chat (el modelo se identifica como Radha/DNX sobre pesos de OpenAI y declara mantener las pautas de seguridad originales).
- Capacidad declarada de rechazar acciones inseguras y de admitir desconocimiento en lugar de inventar valores.
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente en hindi y bengali: el modelo cubre conversaciones multi-turno en los tres idiomas soportados y puede desplegarse en llama.cpp con una plantilla de chat que fije tono y politicas de rechazo, util para soporte regional con requisitos de identidad consistentes.
- Rellenado de formularios administrativos: el LoRA de herramientas permite leer documentos, extraer campos, introducirlos en formularios y verificar cada valor; el autor reporta 0,872 de exito en 360 tareas retenidas, adecuado para back-office con supervision humana.
- Automatizacion de escritorio para usuarios no tecnicos: abrir aplicaciones, leer paginas y ejecutar tareas guiadas por voz o texto, con rechazo explicito de acciones peligrosas (cero acciones inseguras en 70 casos de la ronda 13).
- Asistente de razonamiento matematico y educativo: con GSM8K al 94,1 % y ARC-Challenge al 92,3 % en ejecucion local sobre una H200, es viable como tutor offline en centros con requisitos de privacidad.
- Evaluacion y auditoria de personalizacion de modelos abiertos: el flujo de verificacion por hash (`dnx1.py verify`) y los scripts de benchmark (`bench.py`, `ask.py`) sirven como plantilla reproducible para equipos que quieran demostrar que una derivacion no altera los pesos base.
- Despliegue local en entornos con restricciones de red: al ser GGUF para llama.cpp, el modelo corre en estaciones de trabajo sin dependencia de API externa, con la identidad y las politicas fijadas en la plantilla de chat.
- Generacion de codigo y scripting asistido: hereda las capacidades del gpt-oss-20b base, aunque el autor no publica benchmarks de codigo especificos para esta derivacion.

## Benchmarks y rendimiento

Mediciones publicadas por el autor, ejecutadas con llama.cpp b12128 (CUDA) sobre una H200, sin system prompt, reasoning effort low y 64 preguntas simultaneas. Son ejecuciones propias con prompts y criterios de correccion propios, no comparables directamente con cifras oficiales de otros modelos.

| Benchmark | Preguntas | Aciertos | Score |
|---|---|---|---|
| GSM8K (openai/gsm8k, test) | 1.319 | 1.241 | 94,1 % |
| ARC-Challenge (allenai/ai2_arc, test) | 1.172 | 1.082 | 92,3 % |
| MMLU (cais/mmlu, all, test) | 14.042 | 11.228 | 80,0 % |

Notas de evaluacion: en ARC-Challenge, la primera correccion dio 91,6 % (1.074 aciertos) por items con opciones etiquetadas 1-4; en MMLU, 115 respuestas sin letra en la ultima linea y 4 vacias cuentan como fallo, con rango por asignatura de 47 % (global facts) a 98 % (informatica de bachillerato).

Rendimiento del adaptador LoRA en tareas de herramientas (360 tareas retenidas, llama.cpp):

| Ronda | Cambio | Tasa de exito |
|---|---|---|
| r6 | uso de herramientas inicial | 0,681 |
| r8 | pasos de razonamiento | 0,683 |
| r10 | razon breve por paso, rango 64, filas en hindi y bengali | 0,758 |
| r11 | entrenado sobre errores propios de r10 | 0,667 |
| r12 | correccion de la frase de documento | 0,761 |
| r13 | conteo caracter a caracter, no inventar valores, mas layouts | 0,872 (0 acciones inseguras en 70) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con ~20,9 B de parametros, una cuantizacion de 4 bits ocupa del orden de 12 GB de pesos, por lo que se necesita una GPU con al menos 16 GB para inferencia comoda.
- GPU recomendadas: el autor midio sobre una NVIDIA H200; por tamano, caben tambien A100 40/80 GB, H100 y L40S.
- GPU de consumo: previsiblemente viable en RTX 4090 (24 GB) y marginal en RTX 4080/4070 Ti Super (16 GB) con cuantizaciones agresivas; no confirmado en la informacion disponible.
- Opciones de despliegue: llama.cpp (motor usado en todas las mediciones, con soporte `--lora` para el adaptador), y por compatibilidad GGUF, teoricamente Ollama y otros runners GGUF; no se documentan configuraciones para vLLM o TGI.
- Latencia y throughput: no disponibles; solo se indica ejecucion con 64 preguntas en paralelo sobre H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Meera-DNX-1-Medium (esta ficha) | 20,9 B | no disponible | GSM8K 94,1 %, ARC-C 92,3 %, MMLU 80,0 % (medicion propia) | Apache 2.0 | GGUF en Hugging Face |
| openai/gpt-oss-20b | 20,9 B | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Pesos abiertos en Hugging Face |
| Modelos de ~20 B comparables (p. ej. familia Qwen o Llama de tamano similar) | ~20 B | no disponible | no disponible | variable | no disponible |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye cifras de benchmarks de alternativas; cualquier comparacion numerica con otros modelos de ~20 B exigiria ejecuciones bajo el mismo harness.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al heredar los pesos de gpt-oss-20b, arrastra los sesgos del modelo base y de sus datos de entrenamiento.
- Riesgo de alucinacion: el autor declara mitigaciones explicitas (no inventar valores ausentes, decir "no lo se"), pero en la ronda 13 del LoRA se registraron 6 casos de valores inventados y 17 formularios con Aadhaar o PIN incorrectos.
- Errores residuales del LoRA: 5 tareas se detuvieron antes de completar las subidas, y la ronda 11 mostro regresion por sobre-razonamiento; conviene validar en produccion con supervision humana.
- Cobertura idiomatica: solo ingles, hindi y bengali; el castellano no esta soportado explicitamente, aunque el modelo base pueda responder de forma imperfecta.
- Longitud de contexto: no disponible; no se puede planificar ventanas largas sin verificarla en el GGUF.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte que el entrenamiento de seguridad de OpenAI permanece en los pesos y que el modelo declara no eliminarlo; cualquier uso debe respetar las politicas del modelo base.
- Caveat de medicion: los benchmarks son ejecuciones propias con prompts y criterios de correccion propios, no comparables con cifras oficiales de terceros.
- Caveat de identidad: la personalizacion via plantilla de chat solo aplica si el cliente respeta el chat template del GGUF; clientes que lo ignoren perderan la identidad "root".
- Repositorio con muy baja traccion (21 descargas, 0 likes) y creado en diciembre de 2026: no hay evidencia de mantenimiento ni de comunidad que reporte incidencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Denovarix/Meera-DNX-1-Medium-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Documentacion del autor en el repo: BOOK.md (historia y metodologia) y root.md (texto de identidad)
- Scripts incluidos en el repo: dnx1.py (make, verify), bake.py, ask.py, bench.py
- Resultados de evaluacion en el repo: answers/sewn.md, answers/arc-challenge.first-grading.json, directorio answers/
