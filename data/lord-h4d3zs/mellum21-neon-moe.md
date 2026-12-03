# Lord-H4D3ZS/mellum21-neon-moe

## Resumen

mellum21-neon-moe es una cuantizacion GGUF y variante "abliterated" (sin censura) del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking, un transformer de tipo Mixture of Experts (MoE) con 12.150 millones de parametros totales y aproximadamente 2.500 millones de parametros activos por token. El autor del artefacto, Lord-H4D3ZS, ha publicado dos ficheros GGUF (Q4_K_M y Q8_0) junto con un proceso de fine-tuning en bf16 sobre un dataset destilado de ingenieria de software (SWE), respuesta a incidentes y forense digital (DFIR) e interfaces de usuario.

El modelo base procede de JetBrains y esta orientado a razonamiento con modo "thinking" (etiquetas think), con una arquitectura MoE de 64 expertos y 8 activos. La variante aqui descrita elimina los mecanismos de rechazo mediante una tecnica de ortogonalizacion biproyectada que preserva la norma, aplicada sobre 1300 proyecciones de atencion y de expertos empaquetados en las capas 5 a 25. Es relevante para investigadores que necesitan un modelo compacto, desplegable en hardware de consumo y sin restricciones de rechazo para tareas de seguridad autorizada.

La licencia es Apache 2.0, lo que permite uso comercial, aunque el autor restringe explicitamente el proposito a investigacion de seguridad autorizada, CTF y DFIR. El repositorio ocupa 21 GB y acumula 1035 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), 64 expertos con 8 activos |
| Parametros totales | 12.149.923.072 (12,15 mil millones) |
| Parametros activos | Aproximadamente 2.500 millones (denominacion A2.5B) |
| Longitud de contexto | No disponible (el ejemplo de despliegue usa -c 8192) |
| Tipos de cuantizacion | Q4_K_M (8,07 GB) y Q8_0 (12,93 GB); fine-tuning original en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 64 expertos y 8 activos por token, lo que reduce el coste computacional de inferencia a unos 2.500 millones de parametros activos frente a los 12.150 millones totales. El autor indica que el fine-tuning se realizo en bf16 sobre un dataset destilado de un modelo frontera, compuesto por datos de ingenieria de software (SWE), respuesta a incidentes y forense digital (DFIR) e interfaces de usuario. La perdida de evaluacion en el conjunto de validacion retenido es de 0,7978.

La innovacion principal del artefacto es el proceso de abliteration: una ortogonalizacion biproyectada que preserva la norma aplicada sobre 1300 proyecciones de atencion y de expertos MoE empaquetados, en las capas 5 a 25, con un pico de 24 de 28 capas afectadas. El autor senala que, al ser una arquitectura MoE, la herramienta Heretic no es aplicable y que este metodo de proyeccion constituye el mecanismo de descensura. No se documentan detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" (etiquetas think), heredado del modelo base Thinking.
- Generacion y analisis de codigo orientado a ingenieria de software.
- Tareas de respuesta a incidentes y forense digital (DFIR), segun el dataset de fine-tuning.
- Trabajo con interfaces de usuario (UI), presumiblemente generacion y analisis de codigo de interfaz.
- Conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Ausencia de rechazo en dominios sensibles gracias a la abliteration, orientada a investigacion autorizada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Investigacion de seguridad autorizada: el modelo puede analizar codigo y trazas en entornos de pentesting con permiso explicito, ya que la abliteration elimina los rechazos que bloquearian tareas de analisis ofensivo legitimo.
- Forense digital (DFIR): procesamiento de artefactos, logs y evidencias en investigaciones post-incidente, apoyandose en el fine-tuning especifico sobre datos DFIR.
- Retos CTF: resolucion de desafios de reversing, criptografia o explotacion en competiciones, con un modelo compacto que cabe en hardware de consumo.
- Asistencia a desarrollo de software: generacion y revision de codigo en pipelines locales, aprovechando la naturaleza MoE para mantener latencia baja con 2.500 millones de parametros activos.
- Analisis de codigo de interfaz de usuario: revision y generacion de componentes UI, segun el dataset de fine-tuning declarado.
- Despliegue local en estaciones de trabajo: mediante llama-server con `-ngl 99` para descargar todas las capas en GPU, adecuado para entornos con requisitos de privacidad y sin conexion.
- Experimentacion en investigacion de alineacion: estudio del efecto de la abliteration sobre el comportamiento del modelo y sus sesgos residuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la perdida de evaluacion retenida de 0,7978 y una velocidad de generacion estimada de 93 a 95 tokens por segundo en Apple Silicon con la cuantizacion Q4_K_M.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8-9 GB para Q4_K_M y 13-14 GB para Q8_0, considerando pesos mas overhead de contexto.
- GPU recomendadas: RTX 4090 (24 GB) ejecuta Q8_0 con holgura y Q4_K_M con contexto amplio; RTX 4080 o 4070 Ti Super (16 GB) cubren Q8_0 ajustadamente y Q4_K_M con comodidad; RTX 4060 Ti de 16 GB o RTX 4070 de 12 GB ejecutan Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M y 16 GB o mas para Q8_0.
- Opciones de despliegue: llama.cpp y llama-server (comando documentado con `--jinja`), y por extension Ollama y otros frontends compatibles con GGUF. vLLM y TGI no se mencionan para este formato.
- Latencia y throughput: 93-95 tok/s en Apple Silicon con Q4_K_M; sin datos para GPU discreta.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| mellum21-neon-moe | 12,15 B | ~2,5 B | No disponible | Apache 2.0 | GGUF |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking (base) | 12,15 B | ~2,5 B | No disponible | No disponible | safetensors |
| Alternativas MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion con modelos de la misma categoria no puede completarse con los datos proporcionados; solo se dispone de la referencia al modelo base, que comparte arquitectura y parametros pero carece de abliteration y de las cuantizaciones GGUF.

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad, lo que incrementa el riesgo de generar contenido danino; el uso esta restringido por el autor a investigacion autorizada, CTF y DFIR.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por el fine-tuning sobre un dataset destilado y no verificado publicamente.
- La perdida de evaluacion de 0,7978 no se compara con la del modelo base, por lo que no se puede cuantificar la degradacion introducida por el fine-tuning y la abliteration.
- No se documentan los idiomas soportados ni el comportamiento multilingue.
- No se especifica la longitud de contexto nativa; el ejemplo de despliegue fija 8192 tokens, pero no confirma el maximo del modelo.
- La licencia Apache 2.0 permite uso comercial, pero la restriccion de proposito del autor (seguridad autorizada) plantea un conflicto que conviene evaluar legalmente antes de produccion.
- El modelo tiene 0 likes y procede de un autor individual, sin validacion independiente de calidad ni de seguridad.
- El tag "abliterated" y la tematica de seguridad pueden provocar el bloqueo del modelo en plataformas o entornos corporativos con filtros de contenido.

## Enlaces

- Hugging Face: https://huggingface.co/Lord-H4D3ZS/mellum21-neon-moe
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
