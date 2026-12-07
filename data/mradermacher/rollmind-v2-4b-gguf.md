# mradermacher/RollMind-v2-4b-GGUF

## Resumen

RollMind-v2-4b es un modelo de lenguaje afinado (fine-tuned) orientado a Dungeons & Dragons y juegos de rol de mesa (tabletop RPG), desarrollado por el usuario ostamand y cuantizado a formato GGUF por mradermacher. Se construye sobre una base de la familia Gemma (etiquetada como "gemma4" en los tags del repositorio) y está especializado en contenido de D&D 2024, incluyendo reglas, narrativa y mecánicas de juego de rol.

El modelo se distribuye principalmente como una colección de cuantizaciones GGUF estáticas (desde Q2_K hasta f16), pensadas para ejecución local con llama.cpp y herramientas compatibles. El repositorio declara 7.463.013.674 parámetros en los tensores safetensors, aunque el nombre del modelo indica "4b"; esta discrepancia entre el nombre comercial y el recuento real de parámetros debe tenerse en cuenta al planificar el despliegue.

Su relevancia radica en ser un modelo especializado y ligero para un nicho concreto (rol de mesa), con licencia Apache 2.0 que permite uso comercial, y con cuantizaciones que lo hacen viable en hardware de consumo. La información pública disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma, segun tag "gemma4"); detalles no disponibles |
| Parametros totales | 7.463.013.674 (segun safetensors); el nombre indica "4b" |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un fine-tune sobre ostamand/RollMind-v2-4b, que a su vez se apoya en una arquitectura de tipo transformer de la familia Gemma (el tag "gemma4" sugiere una base Gemma de cuarta generacion, aunque no se detalla la version exacta). No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los tags indican especializacion en D&D 2024, RPG y tabletop, lo que sugiere un ajuste supervisado sobre corpus de reglas y narrativa de rol.

La innovacion principal del repositorio es la propia cuantizacion: mradermacher proporciona cuantizaciones estaticas generadas con llama.cpp, ademas de una variante con imatrix (i1) alojada en un repositorio separado para quienes prefieren cuantizaciones ponderadas. No se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a partidas de rol y narrativa de D&D.
- Conocimiento especializado de reglas y mecanicas de D&D 2024 y sistemas tabletop.
- Asistencia en la creacion de personajes, tramas, encuentros y descripciones narrativas.
- Conversacion multi-turno (tag "conversational").
- Compatibilidad declarada con vLLM y con el ecosistema transformers.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Asistente de mesa para dungeon master: el modelo puede generar descripciones de escenas, PNJ y encuentros coherentes con las reglas de D&D 2024, aliviando la carga de preparacion del master.
- Generacion de personajes y trasfondos: crear fichas de personaje con historia, motivaciones y estadisticas coherentes con el sistema, en una sola conversacion multi-turno.
- Simulacion de PNJ en partidas por texto: mantener dialogos en personaje con memoria del contexto de la sesion, adecuado por su naturaleza conversacional.
- Creacion de contenido homebrew: proponer clases, objetos magicos y aventuras respetando el equilibrio mecanico del sistema.
- Herramienta educativa para nuevos jugadores: explicar reglas y resolver dudas sobre mecanicas de D&D 2024 en lenguaje natural.
- Prototipado de videojuegos o chatbots de rol: integrar el modelo via llama.cpp u Ollama en un backend ligero para generar narrativa dinamica en tiempo de ejecucion.
- Despliegue local en hardware modesto: las cuantizaciones Q4_K_M (5,4 GB) permiten ejecucion en GPUs de consumo, util para demos y pruebas offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q2_K ~4,5 GB; Q4_K_M ~5,4 GB; Q5_K_M ~5,8 GB; Q6_K ~6,3 GB; Q8_0 ~8,1 GB; f16 ~15,0 GB. Anadir margen para el contexto KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones altas; A100/H100 solo si se busca throughput elevado o f16.
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones Q4-Q8 caben en GPUs con 8-16 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; vLLM para el modelo base en safetensors; TGI no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| RollMind-v2-4b (este) | 7,46 B (segun safetensors) | no disponible | Apache 2.0 | Rol / D&D |
| Gemma base (familia) | variable (2B/7B/9B segun version) | variable | Gemma license | Generalista |
| Modelos generalistas 7-8B (p. ej. Llama 3.1 8B, Mistral 7B) | 7-8 B | 8K-128K | licencias variables | Generalista |

La comparacion cuantitativa con alternativas especializadas en rol no esta disponible en la informacion proporcionada. Frente a modelos generalistas del mismo orden de parametros, la ventaja de RollMind es su especializacion en D&D 2024 y su licencia Apache 2.0 permisiva; la desventaja es la falta de datos publicos de rendimiento y su limitacion al ingles.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara soporte de castellano ni otros idiomas.
- Riesgo de alucinacion en reglas concretas de D&D 2024: el modelo puede inventar mecanicas o citar reglas incorrectas, por lo que conviene verificar en el manual oficial.
- Discrepancia entre el nombre "4b" y los 7,46 B parametros reales de safetensors; verificar el tamano efectivo antes de dimensionar hardware.
- No hay informacion publica sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma puede imponer condiciones adicionales que conviene revisar.
- Sin datos de benchmarks ni de contexto maximo, lo que dificulta estimar su calidad frente a alternativas.
- Al ser una cuantizacion estatica, las versiones Q2/Q3 pueden degradar notablemente la coherencia; se recomienda Q4_K_M o superior para produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/RollMind-v2-4b-GGUF
- Modelo base: https://huggingface.co/ostamand/RollMind-v2-4b
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/RollMind-v2-4b-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#RollMind-v2-4b-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
