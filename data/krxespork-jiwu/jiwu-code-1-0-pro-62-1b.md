# KRxEspork-JiWu/JiWu-code-1.0-Pro-62.1b

## Resumen

JiWu-code-1.0-Pro-62.1b es un modelo de lenguaje de gran tamano orientado a generacion de codigo, desarrollado por el colectivo KRxEspork-JiWu. Se trata de un fine-tuning del modelo base JiWu-SysAgent-1.0-Pro-60b, un modelo de 60.000 millones de parametros especializado en tareas de agente de sistema, al que se ha anadido aproximadamente un 3,5 % de parametros adicionales hasta alcanzar los 62.100 millones. El modelo esta publicado en Hugging Face bajo licencia Apache 2.0 y acceso restringido (gated), lo que exige aceptar las condiciones del repositorio antes de descargar los pesos.

El modelo se presenta como una especializacion en generacion y razonamiento sobre codigo, con un enfoque declarado hacia el chino tradicional y el contexto de Taiwan, segun las etiquetas del repositorio. La informacion publica disponible es muy limitada: no se detallan la arquitectura interna, el numero de tokens de entrenamiento ni los resultados de benchmarks, por lo que esta ficha se limita a los datos verificables del repositorio y a estimaciones tecnicas claramente marcadas como tales.

Es relevante ahora porque representa una de las pocas iniciativas abiertas (licencia Apache 2.0) de modelos de mas de 60.000 millones de parametros orientados a codigo y con enfasis en chino tradicional, un nicho poco cubierto por los grandes laboratorios, que suelen priorizar chino simplificado e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada del base JiWu-SysAgent-1.0-Pro-60b) |
| Parametros totales | 62,1 B |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato nativo transformers; cuantizaciones de la comunidad no publicadas) |
| Idiomas soportados | zh (chino, con enfasis en chino tradicional y Taiwan) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio transformers; presumiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo. Por la nomenclatura y el tamano (62,1 B) y por su base (JiWu-SysAgent-1.0-Pro-60b, un modelo de agente de sistema de 60 B), cabe inferir una arquitectura transformer decoder-only de escala densa o, alternativamente, un modelo con componentes de mezcla de expertos, pero el repositorio no confirma ninguna de las dos opciones. Tampoco se especifican la longitud de contexto nativa, el tipo de atencion ni si incorpora innovaciones como atencion lineal o decodificacion especulativa.

Respecto al entrenamiento, no hay datos publicados sobre el numero de tokens, la composicion del dataset de codigo, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado adicionales sobre el modelo base. El incremento de parametros respecto al base (de 60 B a 62,1 B) sugiere una expansion del modelo o la incorporacion de modulos adicionales, pero se desconoce el mecanismo exacto. Toda la informacion de entrenamiento debe considerarse no disponible.

## Capacidades

- Generacion de codigo: el nombre del modelo y su base de agente de sistema indican especializacion en escritura, completado y explicacion de codigo.
- Razonamiento sobre codigo: capacidad inferida de su condicion de modelo "Pro" orientado a tareas de desarrollo.
- Soporte multilingue limitado: la etiqueta de idioma del repositorio es unicamente zh, con enfasis en chino tradicional y Taiwan; no se confirma soporte solido de ingles ni de otros idiomas.
- Tool calling / function calling: no confirmado en la informacion disponible, aunque el modelo base (SysAgent) sugiere capacidades de agente.
- Razonamiento multi-paso y uso como agente: probable por herencia del base SysAgent, pero no documentado.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito (thinking mode): no disponible.

## Casos de uso

- Asistencia a desarrolladores en chino tradicional: el modelo puede emplearse para generar, revisar y explicar codigo en entornos donde el idioma de trabajo es el chino de Taiwan, un nicho poco cubierto por modelos occidentales.
- Generacion de codigo en pipelines internos: integrado mediante la API de transformers, puede automatizar la creacion de fragmentos de codigo repetitivos en proyectos con documentacion en chino tradicional.
- Traduccion tecnica de documentacion: dado su enfoque en chino tradicional, puede apoyar la localizacion de documentacion tecnica y comentarios de codigo.
- Educacion y formacion: puede actuar como tutor de programacion para estudiantes taiwaneses, explicando conceptos en su variante linguistica.
- Revision de codigo asistida: con contexto suficiente (no confirmado), podria analizar diffs y proponer correcciones en proyectos de software.
- Prototipado rapido de scripts: util para generar utilidades y scripts en entornos de investigacion donde se prefiera un modelo abierto con licencia permisiva.
- Experimentacion academica: al ser Apache 2.0 y de gran tamano, sirve como base para investigacion sobre fine-tuning de modelos de codigo en chino tradicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 124 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica requiere multiples GPU.
- Cuantizacion a 8 bits: en torno a 62 GB de VRAM, viable en una unica A100 80 GB o H100 80 GB.
- Cuantizacion a 4 bits: en torno a 31-35 GB de VRAM, viable en una RTX 4090 (24 GB) solo con offloading parcial o en GPUs de 48 GB como A6000/L40S.
- GPU recomendadas: H100 80 GB, A100 80 GB, o configuraciones multi-GPU con 2x RTX 4090/A6000 para cuantizaciones agresivas.
- Cabe en GPU de consumo: solo con cuantizacion de 4 bits y offloading; no cabe en una RTX 4090 de forma holgada a precision completa.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para serving de alto throughput (compatibilidad no verificada), llama.cpp/Ollama solo si la comunidad publica GGUF (no disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| JiWu-code-1.0-Pro-62.1b | 62,1 B | no disponible | Apache 2.0 | Codigo, chino tradicional |
| Qwen2.5-Coder-32B | 32 B | 128 K | Apache 2.0 | Codigo, multilingue |
| DeepSeek-Coder-V2 | 236 B (21 B activos) | 128 K | DeepSeek License | Codigo, MoE |
| Codestral-22B | 22 B | 32 K | MNPL (no comercial) | Codigo, multilingue |

La comparativa con Qwen2.5-Coder-32B y DeepSeek-Coder-V2 es la mas directa por tamano y orientacion a codigo, pero no se dispone de datos de rendimiento del modelo JiWu que permitan una comparacion cuantitativa. La principal ventaja diferencial del modelo JiWu es su licencia Apache 2.0 combinada con su enfoque en chino tradicional, frente a la licencia no comercial de Codestral.

## Limitaciones y advertencias

- Informacion tecnica muy escasa: no se publican arquitectura, contexto, dataset ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede complicar despliegues automatizados.
- Soporte idiomatico limitado a zh: no se confirma buen rendimiento en castellano, ingles u otros idiomas.
- Riesgo de alucinacion: sin datos de evaluacion, no puede descartarse la generacion de codigo incorrecto o APIs inexistentes.
- Sesgos desconocidos: no hay documentacion sobre sesgos linguisticos o culturales, aunque el enfoque en Taiwan puede introducir sesgos regionales.
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated y la ausencia de garantias del autor exigen validacion propia antes de produccion.
- Sin cuantizaciones comunitarias publicadas, el despliegue en hardware de consumo es complejo.
- Modelo muy reciente (creado en noviembre de 2026) y sin adopcion (0 descargas, 0 likes), por lo que no hay evidencia practica de su robustez.

## Enlaces

- Hugging Face: https://huggingface.co/KRxEspork-JiWu/JiWu-code-1.0-Pro-62.1b
- Modelo base: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-1.0-Pro-60b
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
