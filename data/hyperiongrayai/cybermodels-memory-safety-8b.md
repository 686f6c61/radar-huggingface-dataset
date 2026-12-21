# HyperionGrayAI/cybermodels-memory-safety-8b

## Resumen

HyperionGrayAI/cybermodels-memory-safety-8b (v0.3) es un adaptador LoRA especializado en seguridad defensiva y programacion de sistemas con memoria segura (C, C++ y Rust), desarrollado por HyperionGrayAI sobre el modelo base Qwen/Qwen3-8B. Su proposito es mejorar la deteccion de vulnerabilidades de memoria, el uso de idiomas seguros, sanitizers y hardening de compiladores en entornos de sistemas.

El adaptador se entrena con una tecnica denominada GPUless native averaged MeZO + pTPU VNNI, con adaptacion sparse de rango 4 en `lm_head`, sin fuga de pasajes entre los splits de entrenamiento y evaluacion. Se publica como PEFT (safetensors) y como LoRA GGUF v3 para llama.cpp, acompanado de un indice de referencia SQLite FTS5 para recuperacion offline.

Su relevancia radica en que es un ejemplo de especializacion ligera y de bajo coste computacional sobre un modelo abierto de 8B, con evaluacion held-out documentada y enfocada estrictamente a conocimiento defensivo, lo que permite desplegarlo en entornos con restricciones de GPU o de conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-8B (transformer); adaptacion sparse de rango 4 en `lm_head` |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-8B; no especificada en la model card) |
| Tipos de cuantizacion | No disponible (se distribuye adaptador safetensors y LoRA GGUF v3) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT safetensors (`adapter_model.safetensors`, `adapter_config.json`) y GGUF v3 LoRA (`adapter.gguf`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (rango 4, sparse) sobre Qwen/Qwen3-8B, con adaptacion especifica en la capa `lm_head`. El entrenamiento utiliza una combinacion de MeZO nativo promediado en modo GPUless y pTPU VNNI, orientada a reducir requisitos de hardware durante el ajuste. La model card indica que se garantiza ausencia de fuga de pasajes entre los conjuntos de entrenamiento y de evaluacion held-out.

El dominio de entrenamiento es estrictamente defensivo: seguridad de memoria en C, C++ y Rust, deteccion de vulnerabilidades, idiomas seguros, sanitizers y hardening de compiladores. Se incluye un indice de referencia SQLite FTS5 fijado para recuperacion offline, lo que sugiere un flujo de evaluacion aumentado por recuperacion (RAG) documentado en la propia tarjeta.

## Capacidades

- Generacion de texto tecnico en ingles sobre seguridad defensiva y programacion de sistemas.
- Deteccion y analisis de vulnerabilidades de memoria en C, C++ y Rust.
- Recomendacion de idiomas seguros y patrones de codigo defensivo.
- Conocimiento sobre sanitizers (por ejemplo, ASan/UBSan) y hardening de compiladores.
- Soporte de recuperacion aumentada mediante indice FTS5 offline incluido en el repositorio.
- Integracion como adaptador PEFT sobre Qwen3-8B o como LoRA GGUF en llama.cpp.
- Capacidades generales de Qwen3-8B (razonamiento, codigo, tool calling, etiquetas think) heredadas del modelo base, no verificadas especificamente para este adaptador.

## Casos de uso

- Revision de codigo C/C++ en pipelines de CI: el adaptador puede senalar patrones inseguros (desbordamientos de buffer, use-after-free) y proponer alternativas seguras, apoyandose en el indice FTS5 para citar referencias tecnicas.
- Formacion de desarrolladores en Rust: generacion de explicaciones y ejemplos sobre ownership, lifetimes y patrones seguros, con respuestas fundamentadas en la base de conocimiento incluida.
- Asistente de triaje de hallazgos de sanitizers: interpretacion de informes de ASan/UBSan y sugerencia de correcciones concretas en el codigo afectado.
- Auditoria de configuraciones de compilador: recomendacion de flags de hardening (por ejemplo, stack protector, FORTIFY_SOURCE) segun el contexto del proyecto.
- Despliegue en entornos sin GPU: al publicarse como LoRA GGUF v3 y entrenarse con MeZO GPUless, es adecuado para estaciones de trabajo CPU-only con llama.cpp.
- Base para un asistente interno de seguridad defensiva con recuperacion offline: el indice SQLite FTS5 permite respuestas citadas sin conexion a internet.
- Evaluacion comparativa de modelos especializados: util como referencia metodologica por su evaluacion held-out documentada con metricas Top-1 y NLL.

## Benchmarks y rendimiento

Evaluacion held-out del autor (sin fuga de pasajes entre train y test):

| Condicion | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Solo pregunta (`test-closed`) | 251 | 46,22 % | 47,41 % | 5,729 | 5,659 |
| Con recuperacion FTS5 (`test-rag`) | 647 | 77,28 % | 77,43 % | 2,935 | 2,861 |

Las mejoras del adaptador sobre el modelo base son marginales en Top-1 (en torno a +1,2 puntos en cerrado y +0,15 en RAG) y ligeramente mayores en NLL. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; depende del modelo base Qwen3-8B y de la cuantizacion elegida.
- GPU recomendadas: no especificadas por el autor; el entrenamiento se realizo en modo GPUless (MeZO + pTPU VNNI).
- Compatibilidad con GPU de consumo: no confirmada; al ser un adaptador sobre un modelo de 8B, la viabilidad dependera de la cuantizacion aplicada al modelo base.
- Opciones de despliegue: PEFT sobre Qwen3-8B (transformers) y llama.cpp mediante el LoRA GGUF v3 incluido (`adapter.gguf`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de seguridad defensiva sobre modelos de 8B).

## Limitaciones y advertencias

- Alcance estrictamente defensivo: el autor declara que el modelo cubre solo seguridad defensiva e ingenieria de sistemas; no debe esperarse cobertura ofensiva ni temas generales.
- Solo ingles: el adaptador esta etiquetado unicamente para `en`; el rendimiento en castellano no esta evaluado.
- Mejoras marginales: en la evaluacion held-out del autor, la ganancia en Top-1 frente al modelo base es pequena (especialmente en modo RAG), por lo que conviene validar el beneficio en el caso de uso concreto.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir referencias o recomendaciones tecnicas incorrectas; el uso del indice FTS5 mitiga parcialmente este riesgo.
- Dependencia del modelo base: requiere cargar Qwen/Qwen3-8B junto con el adaptador; no es un modelo autonomo.
- Repositorio sin descargas ni likes en el momento de la consulta y con fecha de creacion futura respecto a la informacion habitual; conviene verificar la procedencia y el estado del artefacto antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de atribucion y las del modelo base Qwen3-8B.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-memory-safety-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
