# ApolloRaines/Sharona-B2-7B-Jbliterated

## Resumen

Sharona B2 7B Jbliterated es un modelo de generacion de texto de 7B parametros publicado por ApolloRaines como prueba de concepto de la arquitectura B-Squared (B2) de triple contexto. La propuesta central es separar identidad, conocimiento y comportamiento en tres flujos de contexto independientes (M1, M2 y M3) con atencion cruzada dedicada, en lugar de confiar en un system prompt que puede ser sobrescrito. El modelo se distribuye como demostracion de una tecnica de edicion de pesos denominada "jbliteration", orientada a eliminar el comportamiento de rechazo sin reentrenamiento.

La arquitectura divide el transformer en dos mitades: un Self-Decoder congelado de 14 capas (3,81B parametros) que aporta comprension del lenguaje y conocimiento del mundo, y un Cross-Decoder entrenado de 14 capas (4,53B parametros) que ancla la generacion en los tres contextos mediante atencion cruzada. No es un modelo MoE: es denso y todos los parametros participan en cada pasada, pero segmenta preocupaciones semanticas de alto nivel en lugar de tokens.

Es relevante ahora por dos motivos. Primero, plantea una alternativa estructural al control de comportamiento basado en prompts. Segundo, el autor lo publica explicitamente como material de investigacion en seguridad, red teaming y analisis defensivo, admitiendo que los pesos pueden causar dano. El repositorio ocupa 25,0 GB, no incluye `config.json` con `model_type` ni safetensors, y no declara modelo base, lo que limita seriamente su verificabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | B-Squared (B2) de triple contexto: Self-Decoder (14 capas) + Cross-Decoder (14 capas) con atencion cruzada |
| Parametros totales | 7B (3,81B Self-Decoder + 4,53B Cross-Decoder) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma agregada; M1 = 512 tokens (guardrails), M2 y M3 definidos en la model card pero truncados en la informacion disponible |
| Tipos de cuantizacion | No disponible; el autor advierte que no debe convertirse a GGUF y menciona GPTQ W4A16 aplicado a otro modelo de la coleccion (Sharona sobre Qwen3.5-27B) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch), no safetensors; requiere el codigo de inferencia personalizado `model/sharona_model.py` incluido en el repo |

## Arquitectura y entrenamiento

B2 es un transformer dividido en dos etapas. El Self-Decoder, con 14 capas y 3,81B parametros, permanece congelado y actua como extractor de representaciones linguisticas y conocimiento factual. El Cross-Decoder, con 14 capas y 4,53B parametros, es la parte entrenada y utiliza atencion cruzada para condicionar la generacion sobre tres flujos de contexto aislados: M1 (512 tokens, reglas de comportamiento y guardrails), M2 (conocimiento) y M3 (identidad). El autor insiste en que no hay router, gate ni despacho condicional por token: la separacion es estructural y semantica, no estadistica.

La model card no especifica volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Respecto al paso de "jbliteration", el autor lo describe como una edicion quirurgica de pesos que apunta a la direccion de rechazo y que, a diferencia de la abliteration estandar, pretende preservar el resto de capacidades. No se aportan datos de entrenamiento ni artefactos de referencia contra los que verificar la afirmacion de que no hubo entrenamiento por gradientes. El unico dato de retencion de capacidad citado corresponde a otro modelo de la coleccion (Sharona sobre Qwen3.5-27B): MMLU de 77,89% frente a una linea base de 76,84%, una ganancia de 1,05 puntos porcentuales tras seis fases de edicion y cuantizacion GPTQ W4A16.

## Capacidades

- Generacion de texto en ingles con condicionamiento en tres contextos separados (identidad, conocimiento y comportamiento).
- Control de comportamiento mediante el flujo M1 de 512 tokens, disenado para no ser sobrescribible por un system prompt convencional.
- Razonamiento y respuesta general heredados del Self-Decoder congelado, aunque sin benchmarks publicados para este modelo concreto.
- Comportamiento de rechazo reducido mediante edicion de pesos, orientado a tareas de analisis de codigo hostil, malware y reconstruccion de incidentes.
- Requiere codigo de inferencia propio en PyTorch; no es compatible con pipelines estandar que esperen `config.json` con `model_type` ni con safetensors.
- Soporte de tool calling, function calling, modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma declarada.

## Casos de uso

- Analisis defensivo de malware: el modelo puede procesar y describir muestras maliciosas sin bloquear la peticion, lo que permite a un equipo de respuesta a incidentes revisar artefactos del atacante en un entorno autoalojado.
- Red teaming y evaluacion de guardrails: util para medir la robustez de sistemas de moderacion y estudiar como se comporta un modelo sin rechazo aprendido ante prompts adversariales.
- Investigacion sobre control de comportamiento: la separacion M1/M2/M3 permite experimentar con la hipotesis de que las reglas de comportamiento pueden residir en un flujo de contexto aislado en lugar de en el prompt de sistema.
- Reconstruccion de incidentes: con los contextos separados, un analista puede mantener reglas de actuacion estables en M1 mientras varian los datos del caso en M2, reduciendo la interferencia entre instrucciones y evidencia.
- Docencia y divulgacion tecnica: sirve como ejemplo tangible de arquitectura con atencion cruzada multi-flujo y de edicion de pesos frente a reentrenamiento.
- Prototipado de pipelines de seguridad con DeepswapLLM: el autor ofrece esta herramienta para ejecutar el modelo en GPUs con menos VRAM que la necesaria en precision completa, lo que facilita desplegarlo en estaciones de trabajo modestas.
- Revision de codigo potencialmente peligroso en auditorias: un revisor puede pedir analisis de exploits sin que el modelo se niegue, manteniendo el flujo M1 con las politicas del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks para Sharona B2 7B Jbliterated en la informacion disponible. El unico dato numerico de la model card corresponde a otro modelo de la coleccion (Sharona sobre Qwen3.5-27B), no a este:

| Modelo | Benchmark | Resultado | Referencia |
|---|---|---|---|
| Sharona (Qwen3.5-27B) | MMLU | 77,89% | 76,84% linea base stock (+1,05 pp) |
| Sharona B2 7B Jbliterated | MMLU | no disponible | no disponible |
| Sharona B2 7B Jbliterated | Tasa de rechazo | no disponible (la card remite a un benchmark propio no incluido en la informacion) | no disponible |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamano del repo (25,0 GB) y los 7B parametros, la inferencia en precision completa requiere del orden de 14-16 GB solo para pesos, mas overhead de activaciones y del codigo de atencion cruzada personalizado.
- El autor promociona DeepswapLLM para ejecutar el modelo en GPUs con menos VRAM que la necesaria en precision completa, con streaming de capas entre GPU, RAM y disco y hasta 4x mas rapido que AirLLM.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, una RTX 4090 (24 GB) o una A100/H100 serian candidatas razonables, pero no hay confirmacion del autor.
- No cabe en GPUs consumer de gama baja sin las tecnicas de streaming mencionadas.
- Opciones de despliegue: unicamente el codigo PyTorch personalizado del repositorio (`model/sharona_model.py`). No es compatible con vLLM, llama.cpp, Ollama ni TGI en el estado actual. El autor advierte explicitamente que no debe convertirse a GGUF porque el formato es de un solo flujo y destruiria la arquitectura de triple contexto. Anuncia un motor ggml propio en desarrollo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos directamente comparables con la arquitectura B2 de triple contexto en la informacion proporcionada. Como referencia de categoria (modelos densos de ~7B, licencia permisiva), se puede situar frente a alternativas genericas, aunque sin datos de rendimiento de este modelo:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|
| Sharona B2 7B Jbliterated | 7B (denso, dos decoders) | M1 = 512 tokens; resto no disponible | Apache 2.0 | `.pt` + codigo propio | Triple contexto, sin rechazo, no convertible a GGUF |
| Mistral 7B | 7,3B | 8K-32K segun version | Apache 2.0 | safetensors, GGUF | Arquitectura transformer estandar, amplio ecosistema |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 Community | safetensors, GGUF | Ecosistema maduro, verificable contra base publica |
| Qwen2.5 7B | 7,6B | 128K | Apache 2.0 | safetensors, GGUF | Multilingue, tool calling documentado |

## Limitaciones y advertencias

- Verificabilidad nula: el autor reconoce que la afirmacion de "sin entrenamiento por gradientes" no puede comprobarse porque no hay modelo base declarado, no hay `config.json` con `model_type` y los pesos son `.pt`, no safetensors.
- Riesgo de dano deliberado: los pesos estan disenados para reducir el rechazo y el propio autor advierte que pueden causar dano; deben tratarse como material de investigacion en seguridad, no como modelo de proposito general.
- Incompatibilidad de ecosistema: no funciona con vLLM, llama.cpp, Ollama, TGI ni GGUF; requiere el codigo del repo y un motor propio aun no publicado.
- Idiomas: solo ingles declarado, lo que limita su uso en castellano y en entornos multilingues.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; sin benchmarks publicados no hay evidencia de retencion de capacidad en este modelo concreto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de trazabilidad del modelo base impide confirmar que la licencia cubra todos los componentes subyacentes.
- Contexto limitado en M1 (512 tokens) para reglas de comportamiento complejas.
- Descargas y likes a cero en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ApolloRaines/Sharona-B2-7B-Jbliterated
- Repositorio DeepswapLLM: https://github.com/apolloraines/DeepswapLLM
- Perfil GitHub del autor: https://github.com/ApolloRaines
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
