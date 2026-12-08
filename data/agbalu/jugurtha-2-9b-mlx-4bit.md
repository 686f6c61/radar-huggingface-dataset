# agbalu/Jugurtha-2-9B-MLX-4bit

## Resumen

Jugurtha-2-9B-MLX-4bit es la version cuantizada a 4 bits en formato MLX del modelo Jugurtha-2-9B, un modelo fundacional de segunda generacion desarrollado por el usuario agbalu y orientado especificamente al idioma cabilio (taqbaylit, codigo ISO `kab`, escritura latina). Se trata de un modelo causal de generacion de texto con 8.953.803.264 parametros totales (aproximadamente 8,95 mil millones), construido sobre la arquitectura `qwen3_5` segun las etiquetas del repositorio, e integra razonamiento nativo en cadena de pensamiento (chain-of-thought) con modo dual.

La relevancia de esta publicacion reside en dos factores. Por un lado, es un ejemplo de "IA soberana" aplicada a una lengua minorizada: el modelo incorpora un system prompt completo en taqbaylit incrustado directamente en la configuracion del tokenizador, lo que reduce la friccion de uso para hablantes nativos. Por otro lado, la variante MLX-4bit esta optimizada para Apple Silicon (M1, M2, M3, M4), con un consumo de aproximadamente 5,5 GB de memoria unificada, lo que permite ejecutar un modelo de casi 9.000 millones de parametros en hardware de consumo de Apple.

El repositorio ocupa 5,1 GB, emplea safetensors como formato de pesos, se distribuye bajo licencia Apache-2.0 y declara soporte para tres idiomas: cabilio, ingles y frances. Esta ficha describe la variante cuantizada; los detalles completos de evaluacion y los pesos BF16 se remiten al repositorio principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (etiqueta `qwen3_5`); detalles completos no disponibles |
| Parametros totales | 8.953.803.264 (aprox. 8,95 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); el modelo base dispone de pesos BF16 |
| Idiomas soportados | cabilio (`kab`), ingles (`en`), frances (`fr`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 4 bits) |
| Tamano del repositorio | 5,1 GB |
| Memoria requerida (inferencia) | aprox. 5,5 GB de RAM unificada en Apple Silicon |
| Framework | MLX (`mlx-lm`) |
| Modelo base | agbalu/Jugurtha-2-9B |
| Modo de razonamiento | dual (thinking on/off mediante etiquetas think) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo se basa en una arquitectura transformer causal etiquetada como `qwen3_5`, con 8,95 mil millones de parametros. No se especifican en la model card el numero de capas, la dimension oculta, el numero de cabezas de atencion ni la longitud de contexto soportada. Tampoco se detalla la composicion del dataset de entrenamiento, el volumen de tokens utilizados ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion; estos datos deben consultarse en el repositorio del modelo base.

La innovacion tecnica mas destacable documentada es el modo dual de razonamiento: el modelo puede iniciar la generacion del asistente con una etiqueta think de apertura para deliberar internamente en taqbaylit antes de emitir la respuesta final, o bien cerrar inmediatamente el bloque de razonamiento para producir una respuesta conversacional directa. Ademas, el system prompt soberano completo en taqbaylit esta incrustado en la configuracion del tokenizador, lo que garantiza un comportamiento coherente en cabilio sin necesidad de inyectar instrucciones adicionales en cada peticion. La cuantizacion a 4 bits en formato MLX es una transformacion post-entrenamiento orientada a reducir el espacio de memoria y acelerar la generacion en hardware Apple.

## Capacidades

- Generacion de texto conversacional multi-turno en cabilio, ingles y frances.
- Razonamiento nativo en cadena de pensamiento (chain-of-thought) en taqbaylit, activable o desactivable mediante etiquetas think.
- Modo dual: deliberacion interna antes de responder o respuesta directa segun la configuracion del prompt.
- Capacidades matematicas basicas demostradas en los ejemplos de la model card (por ejemplo, multiplicaciones como 25 x 4).
- Comprension y generacion en tres idiomas con enfasis en cabilio como lengua principal.
- Soporte de plantilla de chat estilo ChatML (`<|im_start|>` / `<|im_end|>`) con `apply_chat_template`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte explicito de agentes o razonamiento multi-paso mas alla del modo thinking.
- No se documenta capacidad de vision ni de audio.
- Ejecucion local con `mlx_lm.generate`, `mlx_lm.server` y API Python de `mlx-lm`.

## Casos de uso

- Atencion al cliente en cabilio: el modelo puede gestionar conversaciones multi-turno en taqbaylit con el system prompt soberano ya incrustado, lo que permite desplegar un asistente local en una maquina Apple sin depender de servicios en la nube y preservando la privacidad de las conversaciones.
- Preservacion y ensenanza del idioma: generacion de textos, ejercicios y explicaciones en cabilio con razonamiento transparente activado, util para docentes que quieran mostrar el proceso de razonamiento del modelo a los estudiantes.
- Traduccion asistida kab/en/fr: al cubrir los tres idiomas declarados, puede emplearse como borrador de traduccion entre cabilio y las lenguas coloniales de referencia, con revision humana posterior.
- Prototipado en Apple Silicon: gracias a sus aproximadamente 5,5 GB de memoria unificada, sirve para desarrollar y probar rapidamente aplicaciones de PLN en cabilio en portatiles M1-M4 sin GPU dedicada.
- Investigacion en IA soberana: util como caso de estudio reproducible de adaptacion de un modelo de ~9 B a una lengua minorizada con licencia permisiva Apache-2.0.
- Generacion de contenido divulgativo: redaccion de articulos breves, resumenes y material educativo en taqbaylit con el modo thinking desactivado para respuestas agiles.
- Servidor local de chat: mediante `mlx_lm.server` se puede levantar un endpoint HTTP compatible con chat web para uso personal o en pequenos equipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite explicitamente al repositorio principal (agbalu/Jugurtha-2-9B) para las evaluaciones completas en FLORES+, SIB-200 y BPC, pero no incluye cifras en esta variante cuantizada.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 5,5 GB de memoria unificada para la variante 4 bits MLX.
- Hardware objetivo: Apple Silicon M1, M2, M3 y M4 (optimizacion nativa mediante MLX).
- No esta pensado para GPU NVIDIA ni para ejecucion en CUDA; para ese hardware habria que recurrir a los pesos BF16 del modelo base y a otros formatos de cuantizacion.
- Cabe en equipos Apple con 8 GB de memoria unificada o superior, aunque se recomienda 16 GB para margen del sistema y contexto largo.
- Despliegue: `mlx-lm` (API Python, CLI `mlx_lm.generate` y servidor `mlx_lm.server`).
- Latencia y throughput: no se proporcionan cifras concretas; la model card solo indica "alta velocidad de generacion de tokens" y "huella de memoria minima".
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato/hardware |
|---|---|---|---|---|---|
| Jugurtha-2-9B-MLX-4bit | 8,95 B | no disponible | kab, en, fr | Apache-2.0 | MLX 4 bits / Apple Silicon |
| Jugurtha-2-9B (base) | 8,95 B | no disponible | kab, en, fr | Apache-2.0 | safetensors BF16 / GPU generica |
| Alternativas de ~9 B en cabilio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de tamano similar especializados en cabilio en la documentacion proporcionada. La comparacion mas directa es con el propio modelo base Jugurtha-2-9B en BF16, que ofrece mayor precision numerica a costa de mas memoria y de no estar optimizado para Apple Silicon.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la calidad de generacion respecto a los pesos BF16 del modelo base, especialmente en tareas de razonamiento complejo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la model card no documenta evaluaciones de factualidad.
- Cobertura limitada a tres idiomas (kab, en, fr); el rendimiento fuera de ellos no esta garantizado.
- No se especifica la longitud de contexto, lo que impide planificar casos de uso con documentos largos.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- El modelo esta atado al ecosistema MLX y a hardware Apple Silicon; no es portable directamente a CUDA sin reconversion.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse presumiblemente con datos de internet, es esperable sesgo linguistico y cultural.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el repositorio base por si hubiera condiciones adicionales sobre los datos de entrenamiento.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publica del rendimiento real.

## Enlaces

- Repositorio Hugging Face (variante MLX-4bit): https://huggingface.co/agbalu/Jugurtha-2-9B-MLX-4bit
- Repositorio del modelo base: https://huggingface.co/agbalu/Jugurtha-2-9B
- Framework MLX: https://github.com/ml-explore/mlx
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
