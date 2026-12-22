# infosave/Embryo-340M-cmf

## Resumen

Embryo-340M-cmf es un modelo de lenguaje pequeno (340 millones de parametros) desarrollado por infosave, disenado especificamente para function calling, uso de herramientas y consultas sobre tablas en lenguaje natural. Pertenece a la familia CMF (Constant Memory Framework) y se ejecuta exclusivamente mediante el motor `cortiq`, escrito en Rust, que separa el razonamiento del modelo (seleccion de operacion y columna) del calculo aritmetico (realizado por el propio motor). Esto permite que un modelo de 340M parametros resuelva tareas de agregacion sobre tablas con precision superior a modelos mucho mayores.

La propuesta tecnica se apoya en dos innovaciones: atencion "o1" con enrutamiento por resonancia y un "task router" que decide que habilidad aplicar. El modelo mantiene un estado de dialogo de 20,1 MB constante para contextos de entre 512 y 131.072 tokens, lo que lo hace adecuado para entornos con memoria limitada. Incluye un modo de razonamiento con etiquetas think cuyo contenido se devuelve separado como `reasoning_content`.

Su relevancia actual radica en demostrar que modelos de menos de 500M parametros pueden competir en tareas estructuradas (tool calling, consultas tabulares) cuando la arquitectura y el runtime estan co-disenados, reduciendo drasticamente los requisitos de hardware frente a alternativas de 7B o superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion "o1", resonance routing y task router (CMF) |
| Parametros totales | 340M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (estado de 20,1 MB constante) |
| Tipos de cuantizacion | q8_2f (formato CMF propietario, 1.049 MB) |
| Idiomas soportados | en, ru (identidad declarada en 7 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | CMF (formato propietario, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de 16 capas con dos mecanismos diferenciados: atencion "o1" con resonance routing, que selecciona patrones de atencion segun la tarea, y un task router que enruta la peticion hacia la habilidad adecuada (function calling, consulta tabular, identidad, chat). El estado de dialogo se mantiene en 20,1 MB independientemente de si el contexto tiene 512 o 131.072 tokens, lo que sugiere un mecanismo de memoria de longitud constante en lugar de un KV cache clasico.

El entrenamiento se complementa con una "quantity skill" (DTG-MA): una mascara suave de 245 KB sobre las neuronas de las 16 capas que distingue entre cantidades ("cuantas filas", "cuantas por fila", "cuantas en total") sin modificar los pesos. El modelo tambien soporta aprendizaje en contexto de nuevas tablas: con un unico ejemplo, el motor guarda el metodo (suma, minimo, maximo, agrupaciones, producto) en el propio archivo CMF (crece unos 300 bytes) sin almacenar los datos de la tabla. No se han publicado detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y ruso.
- Function calling y tool use: 37,9% en BFCL v4 (1.298 tareas) y 267/300 llamadas exactas en Hermes Agent.
- Consultas sobre tablas en lenguaje natural: selecciona operacion y columna; el motor cortiq realiza la aritmetica.
- Aprendizaje en contexto de nuevas tablas con un solo ejemplo (metodos: sum, smallest, largest, which has the least, which has the most, over groups, units per group, product).
- Razonamiento con etiquetas think (el bloque se devuelve como `reasoning_content`).
- Identidad y metadatos sobre si mismo en 7 idiomas (283/322 aciertos en preguntas no vistas).
- Rechazo explicito de preguntas con condiciones no aplicables (86/86 declinadas).
- Segunda via de herramientas para Hermes Agent.
- Memoria de estado constante (20,1 MB) para contextos largos.

## Casos de uso

- Consultas analiticas sobre tablas CSV: el usuario pega una tabla y pregunta "que escuela tiene mas alumnos en total"; el modelo elige la operacion y columna, y cortiq calcula. Adecuado porque separa razonamiento de calculo y evita errores aritmeticos.
- Integracion en agentes con function calling: el modelo puede actuar como planificador ligero en pipelines de agentes (Hermes Agent, clientes OpenAI-compatibles) gracias a su soporte de tool calling y su servidor compatible con la API de OpenAI.
- Atencion al cliente con consultas sobre datos tabulares: hoteles, teatros, escuelas o huertos (proyectos incluidos en el archivo) permiten responder preguntas agregadas sin exponer la tabla al modelo.
- Despliegue en hardware modesto: con 1.049 MB de pesos y 768 tok/s en RTX 3060, es viable en portatiles, Raspberry Pi o entornos edge para tareas de extraccion y agregacion.
- Clasificacion y enrutado de tareas: el task router interno puede reutilizarse para decidir si una peticion requiere consulta tabular, llamada a herramienta o respuesta conversacional.
- Procesamiento multilingue EN/RU en back-office: empresas con documentacion en ingles y ruso pueden usar un unico modelo para consultas sobre tablas en ambos idiomas sin reentrenar.
- Aprendizaje rapido de dominios nuevos: con un ejemplo y `cortiq memory learn`, un equipo puede ensenar al modelo un esquema tabular nuevo (panaderias, inventarios) en minutos sin reentrenamiento.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Preguntas nuevas sobre tablas (tras 1 ejemplo por metodo) | 204/234 correctas, 30 declinadas, 0 incorrectas |
| Preguntas con condicion no aplicable | 86/86 declinadas |
| BFCL v4 (function calling, 1.298 tareas) | 37,9% |
| Preguntas sobre si mismo (7 idiomas, formulaciones no vistas) | 283/322 correctas; 0/1.400 comandos confundidos |
| Hermes Agent tool calls (300 pasos held-out) | 267/300 exactas (version previa: 13/300) |
| Quantity skill DTG-MA (80 preguntas fuera de dominio) | 63 correctas, 4 incorrectas, 13 declinadas |
| Generacion (RTX 3060 / M4 GPU / M4 CPU) | 768 / 342 / 225 tok/s |

## Requisitos de hardware

- VRAM estimada: ~1 GB para el archivo q8_2f (1.049 MB); con `CMF_EMBRYO_RESIDENT=1` los pesos se mantienen en GPU.
- GPU recomendadas: RTX 3060 (768 tok/s), Apple M4 GPU (342 tok/s), Apple M4 CPU (225 tok/s). Cualquier GPU con backend Vulkan/wgpu o CUDA.
- Cabe en cualquier GPU consumer moderna e incluso en CPU pura (`CMF_GPU=0`).
- Despliegue: exclusivamente mediante `cortiq` (CLI en Rust, `cargo install cortiq-cli --version 0.9.60 --features gpu`), con servidor compatible con OpenAI (`cortiq serve`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI porque el formato CMF es propietario.
- Latencia y throughput: 768 tok/s en RTX 3060, 342 tok/s en M4 GPU, 225 tok/s en M4 CPU. Estado de dialogo constante de 20,1 MB hasta 131.072 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Runtime |
|---|---|---|---|---|---|
| Embryo-340M-cmf | 340M | 131.072 | Function calling + tablas | Apache 2.0 | cortiq (propietario) |
| Qwen2.5-0.5B-Instruct | 500M | 32.768 | Chat general + tools | Apache 2.0 | Transformers, GGUF, vLLM |
| SmolLM2-360M-Instruct | 360M | 8.192 | Chat general | Apache 2.0 | Transformers, GGUF |
| Functionary-small | 7B | 32.768 | Function calling | MIT | vLLM, llama.cpp |

Embryo-340M destaca en contexto (131K frente a 8-32K) y en precision tabular gracias a la separacion modelo/motor, pero su ecosistema es cerrado (solo cortiq) y su BFCL v4 (37,9%) es inferior a modelos de 7B especializados. SmolLM2 y Qwen2.5 ofrecen mayor portabilidad de runtime pero menor rendimiento en tareas estructuradas.

## Limitaciones y advertencias

- El modelo solo funciona con el motor cortiq; no es cargable con Transformers, llama.cpp ni vLLM. Esto limita su integracion en stacks existentes.
- El archivo pesa 11,8 GB en el repo, aunque el peso q8_2f individual es de 1.049 MB; verificar el archivo descargado con el SHA-256 publicado.
- El aprendizaje en contexto guarda nombres y metodos en texto plano dentro del archivo CMF: no publicar copias con nombres privados.
- Declina sistematicamente preguntas con condiciones que la tabla no puede aplicar ("asientos rojos", "en las dos primeras escuelas"); no es una limitacion del modelo sino del diseno del motor.
- Idiomas soportados oficialmente: en y ru; la identidad multilingue (7 idiomas) no implica capacidad conversacional en esos idiomas.
- Riesgo de alucinacion en function calling: 37,9% en BFCL v4 deja margen amplio de error; validar siempre las llamadas antes de ejecutarlas en produccion.
- La quantity skill DTG-MA es una mascara de 245 KB que se activa por pregunta; su comportamiento fuera de dominio (4 errores en 80) requiere monitorizacion.
- Licencia Apache 2.0 permite uso comercial, pero el runtime cortiq tiene su propia licencia y dependencias en Rust que deben revisarse.
- No hay datos publicados sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infosave/Embryo-340M-cmf
- Demo en navegador: https://infosave-embryo-340m.hf.space/?lang=en
- Descarga directa del archivo q8_2f: https://huggingface.co/infosave/Embryo-340M-cmf/resolve/main/embryo-340m-alpha-tools-q8_2f.cmf
- Documentacion de memoria tabular (FIELD.md): https://github.com/infosave2007/cmf/blob/master/docs/hf/embryo-340m/FIELD.md
- Documentacion de instalacion y formato (ONE.md): https://github.com/infosave2007/cmf/blob/master/docs/hf/embryo-340m/ONE.md
- Repositorio CMF: https://github.com/infosave2007/cmf
- Releases de cortiq: https://github.com/infosave2007/cmf/releases
- Crate cortiq-core: https://crates.io/crates/cortiq-core
- Paper de referencia: arXiv:2612.17348
