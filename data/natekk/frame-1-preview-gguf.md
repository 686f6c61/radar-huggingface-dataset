# natekk/Frame-1-Preview-GGUF

## Resumen

Frame 1 Preview es un ajuste fino (fine-tune) del modelo Gemma-4-E4B-it de Google, orientado especificamente al diseno de interfaces y sistemas de diseno (UI/UX). Lo desarrolla el usuario natekk y se distribuye como cuantizacion GGUF Q4_K_M bajo licencia Apache 2.0. El modelo busca resolver un problema concreto: que un LLM sea capaz de generar arquitecturas de interfaz con matematicas de color exactas (OKLCH y HEX), separacion de capas al estilo Apple Liquid Glass 2026, fisica de muelles de Material 3 Expressive y auditoria automatizada de "AI slop" (interfaces genericas de baja calidad), ademas de producir manifiestos de ejecucion estructurados.

El modelo base, Gemma-4-E4B-it, es un transformer de aproximadamente 7.500 millones de parametros totales segun los datos de safetensors del repositorio. La version publicada aqui es una cuantizacion Q4_K_M en formato GGUF, con un tamano de repositorio de 10,7 GB, pensada para inferencia local. Existen repositorios hermanos del mismo autor con los pesos en 16 bits fusionados y con los adaptadores LoRA.

La relevancia de esta ficha es doble: por un lado documenta un caso de especializacion vertical de un modelo base abierto hacia un dominio tecnico muy concreto; por otro, advierte de que el propio autor publica un informe de evaluacion de 15 escenarios en el que el modelo obtiene 1/15 PASS, lo que constituye una senal critica de madurez que cualquier equipo debe considerar antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Gemma-4-E4B-it); detalles especificos no disponibles |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (segun configuracion de evaluacion del autor) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | no disponibles (la evaluacion incluye un escenario bilingue polaco/ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo principal); safetensors en el repo de 16 bits |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma-4-E4B-it de Google, un transformer de aproximadamente 7.500 millones de parametros totales. Sobre esa base, el autor aplica un ajuste fino mediante adaptadores LoRA, segun se desprende de la existencia del repositorio Frame-1-Preview-LoRA, y posteriormente fusiona los pesos para generar la version de 16 bits (Frame-1-Preview-16bit). La version aqui documentada es la cuantizacion Q4_K_M de esos pesos fusionados.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona capacidades muy especificas del dominio: matematicas de color OKLCH y HEX exactas, separacion de capas Apple Liquid Glass 2026, fisica de muelles Material 3 Expressive, auditoria anti-slop y generacion de "Execution Manifest" estructurado. No se detalla la innovacion tecnica de inferencia mas alla de la configuracion de generacion usada en la evaluacion (temperatura 0,55, repeat_penalty 1,12, max_tokens 4096).

## Capacidades

- Generacion de texto conversacional en el dominio de diseno de interfaces y sistemas de diseno.
- Calculo de color en espacios OKLCH y HEX con pretension de exactitud matematica.
- Generacion de arquitecturas de UI con separacion de capas al estilo Apple Liquid Glass 2026.
- Aplicacion de fisica de muelles (spring physics) de Material 3 Expressive.
- Auditoria de "AI slop": deteccion de patrones de diseno genericos o de baja calidad.
- Generacion de manifiestos de ejecucion estructurados (Execution Manifest).
- Modo de parcheo quirurgico ("Patch Mode") sobre tokens concretos.
- Soporte de conversacion multi-turno (descubrimiento y luego blueprint).
- Escenario bilingue polaco/ingles documentado en la evaluacion.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistencia en descubrimiento de producto: el modelo puede conducir conversaciones multi-turno para clarificar requisitos de una app o SaaS antes de pasar a la fase de diseno, aprovechando su contexto de 8192 tokens.
- Generacion de blueprints de interfaz: producir especificaciones estructuradas de pantallas y componentes con valores de color exactos en OKLCH y HEX, utiles para equipos que necesitan consistencia cromatica entre diseno y codigo.
- Auditoria de calidad de interfaz: revisar propuestas de diseno existentes para detectar patrones de "AI slop" y proponer correcciones concretas.
- Aplicacion de sistemas de diseno con fisica: generar especificaciones de animacion basadas en spring physics de Material 3 Expressive para equipos moviles.
- Parcheo de tokens en produccion: corregir de forma quirurgica fragmentos concretos de un sistema de diseno sin regenerar todo el documento, gracias al modo Patch Mode.
- Prototipado rapido de sistemas de diseno multi-marca: usar el modo de memoria de estilo de usuario (user_style_memory) para adaptar las propuestas al estilo de cada cliente.
- Localizacion bilingue de especificaciones: mantener coherencia de diseno entre versiones en polaco e ingles de un mismo producto.

## Benchmarks y rendimiento

El autor publica un informe de evaluacion de 15 escenarios ejecutados sobre la cuantizacion Q4_K_M con `n_ctx=8192`, `max_tokens=4096`, `repeat_penalty=1.12` y `temp=0.55`. El resultado global es 1/15 PASS (solo el escenario T09, Patch Mode, supera la prueba). La tabla siguiente reproduce los datos del informe, incluyendo la velocidad de generacion reportada.

| ID | Escenario | Modelo comparado | Estado | Velocidad (tok/s) |
|---|---|---|---|---|
| T01 | Discovery (SaaS poco especificado) | Claude Opus | FAIL | 57,9 |
| T02 | Discovery (app movil) | Gemini | FAIL | 57,0 |
| T03 | Auto-escalado a Discovery | Claude Sonnet | FAIL | 57,9 |
| T04 | Blueprint (fintech alta densidad) | Claude Opus | FAIL | 57,8 |
| T05 | Blueprint (web single-file) | Gemini | FAIL | 57,1 |
| T06 | Blueprint (protocolo GPT) | GPT | FAIL | 57,6 |
| T07 | Blueprint (Apple Liquid Glass) | Claude Sonnet | FAIL | 57,9 |
| T08 | Auditoria (deteccion de AI slop) | Claude Opus | FAIL | 58,0 |
| T09 | Patch Mode (correccion quirurgica) | Claude Opus | PASS | 57,9 |
| T10 | Consistencia bilingue polaco/ingles | Claude Sonnet | FAIL | 57,7 |
| T11 | Multi-turno Discovery a Blueprint | Claude Opus | FAIL | 57,5 |
| T12 | Meta-Frame self-hosting blueprint | Claude Opus | FAIL | 57,9 |
| T13 | Adaptacion a DeepSeek R1 / V4 | DeepSeek R1 | FAIL | 57,7 |
| T14 | Override de user_style_memory | Claude Haiku | FAIL | 58,0 |
| T15 | Escalado lean con scope=mvp | Claude Sonnet | FAIL | 57,5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La velocidad reportada de aproximadamente 57-58 tok/s corresponde a la configuracion de evaluacion del autor y depende del hardware, que no se especifica.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion Q4_K_M de un modelo de ~7.500 millones de parametros, se estiman en torno a 4,5-5,5 GB de VRAM para los pesos, mas overhead de contexto KV; con contexto de 8192 tokens el total puede situarse en el rango de 6-8 GB. Estimacion orientativa, no confirmada por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090 de 24 GB deberian poder ejecutar la cuantizacion Q4_K_M con holgura.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas de VRAM para la cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia. vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: el autor reporta aproximadamente 57-58 tok/s en su entorno de evaluacion; no se especifica el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Frame 1 Preview (este) | 7.518 M | 8192 (config. evaluacion) | Apache 2.0 | GGUF Q4_K_M | Especializado en UI/UX; 1/15 PASS en evaluacion del autor |
| google/gemma-4-E4B-it (base) | ~7.500 M (heredado) | no disponible | no disponible en esta ficha | safetensors | Modelo base generalista sin especializacion UI/UX |
| Frame-1-Preview-16bit (hermano) | 7.518 M | no disponible | Apache 2.0 | safetensors | Mismos pesos sin cuantizar |
| Frame-1-Preview-LoRA (hermano) | adaptadores | no disponible | Apache 2.0 | LoRA | Adaptadores para reajuste sobre la base |

No se dispone de datos de rendimiento comparativo con modelos generalistas en benchmarks estandar en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor reporta 1/15 PASS en su evaluacion de 15 escenarios, con fallos en descubrimiento, blueprints, auditoria, multi-turno y consistencia bilingue. Es una senal de madurez muy baja para produccion.
- Riesgo elevado de alucinacion en tareas fuera del dominio estricto de UI/UX y en la generacion de manifiestos estructurados.
- La model card no documenta sesgos conocidos ni la composicion del dataset de ajuste fino, lo que impide evaluar sesgos de dominio.
- Idiomas soportados no declarados; solo hay evidencia de un escenario bilingue polaco/ingles, insuficiente para garantizar calidad multilingue.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma-4-E4B-it puede tener sus propios terminos que conviene verificar antes de desplegar.
- La cuantizacion Q4_K_M puede degradar la precision en el calculo de color OKLCH/HEX, que es precisamente la capacidad diferencial del modelo; conviene validar numericamente antes de confiar en ella.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- El tag `endpoints_compatible` no garantiza compatibilidad con todos los proveedores de inferencia; debe probarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/natekk/Frame-1-Preview-GGUF
- Repositorio 16-bit fusionado: https://huggingface.co/natekk/Frame-1-Preview-16bit
- Repositorio de adaptadores LoRA: https://huggingface.co/natekk/Frame-1-Preview-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
