# cortex-ai-nova/flint-v1.1-GGUF

## Resumen

Flint v1.1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Recursive, disenado especificamente para agentes de codigo. Cuenta con 39.800 millones de parametros totales y aproximadamente 2.500 millones activos por token, lo que lo situa en la categoria "40B-A2.5B". El modelo esta pensado para investigar bases de codigo, corregir errores, implementar funcionalidades y escribir tests, con soporte de razonamiento y uso de herramientas multi-turno.

Esta ficha corresponde a la version cuantizada en GGUF publicada por cortex-ai-nova, generada con el pipeline Unsloth Dynamic 3.0 a partir del checkpoint base RecursiveSI/flint-v1.1. La relevancia de esta publicacion radica en que permite ejecutar un modelo orientado a agentes de codigo en hardware mas modesto mediante cuantizacion, manteniendo segun el autor una degradacion reducida del rendimiento (1,2 puntos en 4-bit NVFP4 simulado frente a 3,4 puntos en la version anterior).

El modelo base incorpora una ventana de contexto documentada de 262.144 tokens, atencion hibrida con capas de ventana deslizante y capas de atencion completa, y un vocabulario de 150.144 tokens. Su enfasis en la generalizacion entre distintos arneses de agente (Pi, Mini-SWE-Agent, Claude Code, Cline, Codex) lo diferencia de modelos generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mixture-of-experts |
| Parametros totales | 39.800 millones (39.785.287.456) |
| Parametros activos | Aproximadamente 2.500 millones por token (cuerpo activo ~2.200 millones) |
| Longitud de contexto | 262.144 tokens (prompt + salida generada) |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic 3.0); variantes para NVIDIA y Apple Silicon preparadas por separado; NVFP4 en el modelo base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repositorio); safetensors BF16 en el modelo base |

## Arquitectura y entrenamiento

Flint v1.1 es un transformer decoder-only con arquitectura MoE. Consta de 49 capas: 2 capas densas seguidas de 47 capas MoE. Cada capa MoE contiene 256 expertos enrutados, de los cuales se seleccionan 6 por token, mas un experto compartido siempre activo. La atencion combina 35 capas de ventana deslizante (513 tokens: el actual y 512 precedentes) con 14 capas de atencion completa. Emplea 32 cabezas de consulta y 4 cabezas de clave/valor con dimension de cabeza 128, normalizacion QK RMSNorm por cabeza y sumideros de atencion aprendidos por cabeza. La codificacion posicional usa RoPE en las capas de ventana deslizante y ninguna codificacion posicional en las capas de atencion completa.

El modelo base se distribuye en BF16 con configuracion, tokenizer, plantilla de chat y un kit de servicio SGLang. El corte de conocimiento declarado es junio de 2026. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. La version GGUF de este repositorio se genero con Unsloth Dynamic 3.0, que aplica cuantizacion selectiva por capas orientada a preservar la precision en los componentes mas sensibles.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de ingenieria de software.
- Investigacion de bases de codigo, correccion de errores, implementacion de funcionalidades y escritura de tests.
- Uso de herramientas multi-turno (tool calling) con baja tasa de errores inejecutables (≤0,4% en seis arneses de agente).
- Generalizacion entre arneses de agente: Pi, Mini-SWE-Agent (incluido con argumentos de herramienta renombrados), Claude Code, Cline y Codex.
- Razonamiento multi-paso para tareas agenticas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision ni de audio; la entrada y salida es exclusivamente texto.

## Casos de uso

- Agente de correccion de errores en produccion: el modelo puede recibir un repositorio y un informe de fallo, explorar el codigo con tool calling y proponer un parche, gracias a su entrenamiento especifico en SWE-bench y su ventana de 262.144 tokens para contexto de repositorio amplio.
- Automatizacion de implementacion de funcionalidades: integrado en un arnes tipo Claude Code o Cline, puede leer issues, localizar los ficheros relevantes y generar cambios verificables, con una tasa de exito del 91,0%-93,5% en tareas de codigo segun el autor.
- Generacion y mantenimiento de tests: el modelo esta disenado para escribir tests; se usaria en pipelines de CI para generar pruebas unitarias a partir de diffs o especificaciones.
- Revision de codigo asistida: con contexto largo puede analizar pull requests completos y senalar regresiones, apoyandose en su capacidad de razonamiento multi-paso.
- Despliegue local en estaciones de trabajo: la version GGUF permite ejecutar el modelo en hardware de consumo o Apple Silicon mediante llama.cpp u Ollama, util para equipos que no pueden enviar codigo a la nube.
- Busqueda y recuperacion agentica: su rendimiento en WideSearch (66,6% Item F1) lo hace adecuado para agentes que combinan busqueda web con sintesis de codigo.
- Servicio de agentes de codigo a escala: el modelo base con SGLang cabe en una GPU B300 o H200 por replica, lo que permite desplegar multiples instancias para plataformas de agentes.

## Benchmarks y rendimiento

Resultados publicados por el autor para Flint 1.1 (temperatura 1.0, top-p 0.95, top-k 20):

| Benchmark | Resultado |
|---|---|
| Terminal-Bench 2.1 | 64,5% |
| SWE-bench Pro v2 | 91,5% |
| SWE-bench Verified | 76,6% |
| MCP-Atlas (filtrado, 407/500) | 66,8% |
| WideSearch (Item F1) | 66,6% |
| IFEval | 96,2% |

En generalizacion de tool calling sobre seis arneses (200 tareas cada uno, un intento), el modelo mantiene tasas de resolucion del 91,0%-93,5% con errores de herramienta inejecutables ≤0,4%. En robustez a cuantizacion, la cuantizacion 4-bit NVFP4 simulada reduce la tasa de resolucion 1,2 puntos (92,0% → 90,8%), con errores de tool call de 0,1% en BF16 y 0,0% en 4-bit. No se proporcionan resultados de benchmarks especificos para esta version GGUF mas alla de las graficas de KLD y top-1 frente a tamano.

## Requisitos de hardware

- El modelo base BF16 requiere una GPU B300 o H200 por replica segun el kit SGLang del autor.
- La version GGUF permite inferencia en hardware mas modesto; el repositorio ocupa 283,7 GB, lo que sugiere multiples niveles de cuantizacion (desde alta precision hasta Q4 y menores).
- VRAM estimada: no disponible de forma exacta; para un modelo de 39,8B en Q4 se situaria tipicamente en el rango de 20-25 GB, aunque el dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: B300 o H200 para el checkpoint BF16; para GGUF, GPUs consumer de gama alta (RTX 4090, 3090) y Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp, Ollama, SGLang (modelo base), y runtimes compatibles con endpoints (tag endpoints_compatible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Flint 1.1 (este) | 39,8B totales / 2,5B activos | 262.144 | Agentes de codigo | Apache 2.0 |
| Flint (version anterior) | 39,8B totales / 2,5B activos | No disponible | Agentes de codigo | Apache 2.0 |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma categoria para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo esta especializado en codigo y agentes; su rendimiento en tareas generales de texto no esta documentado.
- No se detallan sesgos conocidos ni composicion del dataset de entrenamiento, lo que limita la evaluacion de riesgos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en contextos de codigo puede generar APIs o funciones inexistentes.
- El corte de conocimiento declarado es junio de 2026; informacion posterior no estara cubierta.
- Idiomas soportados no disponibles; el soporte multilingue no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base en el enlace de licencia del autor.
- Esta version GGUF es una cuantizacion no oficial del checkpoint base; la fidelidad respecto al BF16 depende del nivel de cuantizacion elegido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/cortex-ai-nova/flint-v1.1-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Licencia del modelo base: https://huggingface.co/RecursiveSI/flint-v1.1/blob/main/LICENSE
- Guia de ejecucion de Flint (Unsloth): https://unsloth.ai/docs/models/flint
- Benchmarks de cuantizacion Unsloth Dynamic 3.0: https://unsloth.ai/docs/basics/unsloth-dynamic-v3.0-gguf
- Repositorio Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- Motor local de Recursive: https://github.com/recursive-oss/rec
- Documentacion de Recursive: https://docs.recursive.com/getting-started
- Organizacion en Hugging Face: https://huggingface.co/RecursiveSI
