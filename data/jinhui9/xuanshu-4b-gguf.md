# jinhui9/XuanShu-4B-GGUF

## Resumen
XuanShu-4B-GGUF es la version cuantizada en formato GGUF de XuanShu-4B, un ajuste fino derivado de Qwen/Qwen3.5-4B especializado en medicina tradicional china (TCM), publicado por el usuario jinhui9. El modelo esta orientado a lectura de textos clasicos, analisis de casos clinicos historicos, razonamiento de sindromes y consulta de conocimiento medico, con soporte de idiomas chino e ingles.

Se distribuye en tres niveles de cuantizacion (Q8_0, Q6_K y Q4_K_M) pensados para ejecucion en local con Ollama, LM Studio o llama.cpp, lo que reduce el requisito de GPU a un rango de 4 a 8 GB de VRAM. Su relevancia radica en que ofrece un modelo medico especializado en una ventana de contexto corta (8192 tokens por defecto, ampliable a 16384) y con pesos ligeros que caben en hardware de consumo.

La licencia Apache 2.0 y la compatibilidad con herramientas de inferencia habituales facilitan su integracion en prototipos y flujos de investigacion. El autor insiste expresamente en que no es un dispositivo medico y no debe emplearse para diagnostico o prescripcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B), con cuantizacion GGUF |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens por defecto; hasta 16384 en tareas de lectura larga |
| Tipos de cuantizacion | Q8_0 (8-bit, ~4,2 GB), Q6_K (6-bit, ~3,3 GB), Q4_K_M (4-bit, ~2,6 GB) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido desde bf16 con llama.cpp); repo de 10,7 GB |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del checkpoint base Qwen/Qwen3.5-4B y se publica como conversion y cuantizacion en GGUF mediante llama.cpp. La model card no detalla el proceso de ajuste fino, el volumen de tokens empleados, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; toda esa informacion figura como no disponible.

La unica informacion tecnica adicional procede de la propia model card: el autor indica que los pesos incorporan un concepto de identidad propio ("XuanShu") y una "capacidad de doble modo" (dual-mode), sin especificar su implementacion. Se recomienda una configuracion de muestreo concreta (temperature 0,3; top_p 0,85; repeat_penalty 1,06; num_ctx 8192) orientada a evitar repeticiones en respuestas largas de razonamiento.

## Capacidades
- Generacion de texto en chino e ingles con enfoque en dominio medico.
- Razonamiento sobre sindromes y diferenciacion de patrones (bian zheng) en terminologia de la medicina tradicional china.
- Interpretacion y lectura de textos clasicos y literatura medica.
- Analisis de casos y registros clinicos (yi an).
- Respuesta a preguntas sobre conocimiento medico especializado.
- Conversacion multiturno con contexto de 8192 tokens por defecto.
- Ejecucion local en Ollama, LM Studio y llama.cpp mediante GGUF.
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion aportada).
- Capacidades multimodales (vision, audio): no disponible.
- Capacidades de agente y razonamiento multipaso: no detalladas; el autor menciona un "modo de pensamiento lento" orientado a razonamiento, sin especificaciones tecnicas.

## Casos de uso
- Estudio de textos clasicos de medicina china: el modelo puede resumir y explicar pasajes con terminologia especializada, apoyandose en su contexto de 8192 tokens para parrafos largos o capitulos completos.
- Preparacion de casos clinicos academicos: analisis de registros historicos para identificar sintomatologia, patrones y tratamientos propuestos, util como apoyo docente.
- Asistente de investigacion bibliografica: consulta y comparacion de definiciones, sindromes y formulas dentro de un corpus medico en chino.
- Prototipos de interfaz conversacional sanitaria: integracion en aplicaciones con Ollama o LM Studio para pruebas internas de interaccion con lenguaje medico, dentro de un entorno de desarrollo.
- Documentacion y traduccion tecnica zh-en: generacion de glosarios y notas de estudio bilingues sobre terminos de la medicina tradicional china.
- Formacion y soporte a estudiantes: consultas repetidas y explicaciones graduadas de conceptos, desplegables en una maquina de desarrollo sin GPU dedicada (con Q4_K_M caben 2,6 GB).
- Exploracion de pipelines de razonamiento "slow thinking": evaluacion de la calidad de explicaciones largas con parametros de muestreo recomendados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: Q8_0 ~4,2 GB (8 GB de VRAM o 16 GB de RAM); Q6_K ~3,3 GB (6 GB de VRAM o 8 GB de RAM); Q4_K_M ~2,6 GB (4 GB de VRAM u 8 GB de RAM).
- GPU recomendadas: el modelo cabe en tarjetas consumer de gama media (por ejemplo, RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 12 GB). No requiere A100 ni H100.
- Ejecucion en CPU: viable con Q4_K_M y Q6_K segun el autor; Q8_0 tambien es posible con RAM suficiente (16 GB o mas).
- Despliegue: Ollama (via Modelfile provistos), LM Studio y llama.cpp. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible; dependera del hardware y de la cuantizacion seleccionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| XuanShu-4B-GGUF | ~4,2 B | 8.192 (hasta 16.384) | Apache 2.0 | Cuantizacion GGUF, dominio medicina tradicional china |
| Qwen/Qwen3.5-4B | ~4 B | no disponible | Apache 2.0 | Modelo base generalista; punto de partida del ajuste fino |
| Alternativas medicas GGUF de ~4 B | no disponible | no disponible | no disponible | No se aportan modelos comparables en la informacion disponible |

## Limitaciones y advertencias
- No es un dispositivo medico: el autor prohibe de forma explicita su uso como base para diagnostico o prescripcion; los resultados son solo materiales de estudio y de investigacion academica.
- Riesgo de alucinacion en contenidos medicos: la model card no documenta metodos de mitigacion (por ejemplo, verificacion contra fuentes) y el dominio es sensible a fabricaciones.
- Cobertura linguistica limitada a chino e ingles; el espanol no figura entre los idiomas soportados.
- Contexto efectivo de 8192 tokens por defecto; ampliarlo a 16384 debe hacerse de forma explicita y puede degradar la calidad.
- No se han publicado evaluaciones de sesgos ni de alineacion; se desconoce el comportamiento frente a debates o preguntas sensibles.
- No hay informacion detallada sobre el procedimiento de cuantizacion (perdida de calidad solo clasificada por el autor como "casi sin perdida" para Q8_0) ni sobre el ajuste de parametros de muestreo.
- El repositorio consta de 10,7 GB para tres archivos GGUF; conviene comprobar el tamaño final antes de descargarlo en entornos con almacenamiento limitado.
- Licencia Apache 2.0: permite uso comercial, pero sujeta al aviso medico arriba descrito.

## Enlaces
- Hugging Face: https://huggingface.co/jinhui9/XuanShu-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
- Paper, blog y demos adicionales: no disponible en la informacion aportada.
