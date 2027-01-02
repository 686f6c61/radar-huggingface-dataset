# collapse-666/ClassicalChinese-V2

## Resumen

ClassicalChinese-V2 es un modelo de generacion de texto de tipo causal LM especializado en chino clasico (wenyanwen), desarrollado por el usuario collapse-666. Emplea la arquitectura del decodificador de texto Muse-Glimmer, con un total de 74.860.032 parametros (aproximadamente 0,075B), lo que lo situa en la gama de modelos ultraligeros. Su proposito es la generacion y el dialogo en chino clasico, con soporte de lectura en chino tradicional y simplificado y respuestas preferentemente en chino tradicional clasico.

El modelo resuelve un nicho muy concreto: la generacion de texto en wenyanwen con un modelo pequeno que puede ejecutarse en hardware muy modesto, incluyendo CPU. La model card menciona que el chat template incorpora automaticamente una instruccion para responder en chino tradicional clasico. Es relevante para proyectos de divulgacion, educacion, preservacion linguistica o experimentacion con modelos caracter-level en un idioma de baja representacion en los corpus principales.

El repositorio contiene los pesos en safetensors (formato F32, 299.455.688 bytes, 147 tensores) y codigo de modelo personalizado de Transformers que requiere `trust_remote_code=True`. Existe una version GGUF alojada en un repositorio separado. La licencia es AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Muse-Glimmer (decodificador de texto, implementacion `MuseGlimmerHFForCausalLM`) |
| Parametros totales | 74.860.032 (aprox. 0,075B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con prefijo `ClassicalChinese-V2-Q*` en repositorio separado; pesos originales en F32 |
| Idiomas soportados | chino clasico (wenyanwen), chino tradicional y chino simplificado; tag de idioma `zh` |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (F32, 147 tensores, 299.455.688 bytes) y GGUF en repositorio externo |

## Arquitectura y entrenamiento

El modelo utiliza la arquitectura del decodificador de texto Muse-Glimmer, implementada como una clase personalizada `MuseGlimmerHFForCausalLM` incluida en el repositorio (`hf_model.py`, `model.py`). Se trata de un modelo causal de generacion de texto con un vocabulario y un tokenizador propios (`tokenizer.json`, `tokenizer_config.json`, `vocab.json`, `merges.txt`), orientado a la generacion a nivel de caracter en chino clasico. La model card no detalla el numero de capas, la dimension oculta, el numero de cabezas de atencion ni la longitud maxima de contexto.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion alternativa. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto en chino clasico (wenyanwen), orientada a preguntas, definiciones y conversaciones breves.
- Comprension de lectura en chino tradicional y chino simplificado.
- Respuesta en chino tradicional clasico, con una instruccion automatica insertada por el chat template.
- Soporte de chat multi-turno mediante chat template de Transformers.
- Generacion determinista compatible con `do_sample=False`.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni uso como agente.

## Casos de uso

- Consultas y definiciones en wenyanwen: el modelo responde a preguntas como "que es la benevolencia" en chino clasico, util para herramientas educativas de introduccion al chino clasico.
- Generacion de frases y parrafos breves en chino clasico: puede emplearse en proyectos de escritura creativa o ejercicios de estilo que requieran texto en wenyanwen.
- Procesamiento y lectura de textos en chino tradicional o simplificado: sirve como base experimental para tareas de comprension de lectura en estos registros.
- Chatbot tematico de nicho: con 74,8 millones de parametros puede desplegarse como asistente conversacional ligero centrado en chino clasico, ejecutandose incluso en CPU.
- Experimentacion academica con modelos caracter-level: adecuado para investigacion sobre tokenizacion y generacion en idiomas de baja representacion.
- Prototipado y pruebas de pipelines de Transformers: al incluir codigo personalizado y safetensors F32, es util para validar integraciones con `trust_remote_code=True` y con versiones GGUF para llama.cpp.
- Demo educativa en entornos sin GPU: su tamano reducido permite ejecutarlo en portatiles o entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F32: los pesos ocupan aproximadamente 0,3 GB (299,5 MB) mas el estado de activaciones; es viable en cualquier GPU consumer con 2 GB o mas de VRAM y tambien en CPU.
- En cuantizacion GGUF Q4/Q5/Q8 el peso efectivo se reduce aun mas; la model card enlaza un repositorio GGUF con ficheros `ClassicalChinese-V2-Q*.gguf`.
- GPU recomendadas: no se requiere una GPU de datacenter; cualquier RTX 3060 o superior, iGPU moderna o incluso CPU son suficientes.
- Cabe en GPU consumer: si, con un margen muy amplio dado su tamano de 0,075B.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y `dtype=torch.float32`; llama.cpp u Ollama mediante la version GGUF alojada en el repositorio externo; los frameworks estandar de inferencia dependen de la compatibilidad con el codigo personalizado Muse-Glimmer.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ClassicalChinese-V2 | 74.860.032 (0,075B) | no disponible | AGPL-3.0 | Chino clasico, arquitectura Muse-Glimmer, requiere `trust_remote_code=True` |
| ClassicalChinese-V1 | no disponible | no disponible | no disponible | Version anterior del mismo autor, repositorio separado |

No se dispone de modelos comparables publicados con arquitectura y dominio equivalentes en la informacion proporcionada. La comparativa con modelos genericos de tamano similar (por ejemplo, modelos de 0,1B-0,5B) no resulta significativa para la tarea de generacion en wenyanwen, y no se dispone de benchmarks para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ser un modelo de dominio restringido, su comportamiento fuera del chino clasico es impredecible.
- Riesgo de alucinacion: la propia model card advierte de que no garantiza conocimientos modernos, razonamiento largo ni exactitud historica.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto; las entradas en chino vernaculo o en otros idiomas pueden producir respuestas inestables.
- Restricciones de licencia: AGPL-3.0 impone obligaciones de copyleft; el uso en productos y servicios en red requiere evaluar la distribucion del codigo fuente bajo esta licencia.
- Caveat de produccion: requiere `trust_remote_code=True` para cargar el codigo personalizado, lo que implica ejecutar codigo del repositorio del autor.
- El modelo es de nivel caracter y muy pequeno, por lo que no es adecuado para tareas complejas de razonamiento o generacion extensa.
- La version GGUF se aloja en un repositorio externo, por lo que la disponibilidad y la coherencia con los pesos safetensors no estan garantizadas en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/collapse-666/ClassicalChinese-V2
- Repositorio GGUF: https://huggingface.co/collapse-python/ClassicalChinese-v2-GGUF
- Version V1: https://huggingface.co/collapse-python/ClassicalChinese-V1
