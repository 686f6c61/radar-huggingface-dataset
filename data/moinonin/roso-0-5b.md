# moinonin/roso-0.5b

## Resumen

Roso-0.5B es un modelo de lenguaje de 0,5 mil millones de parametros desarrollado por Karakana Labs (bajo el proyecto RSRC/Rosolver) y publicado en Hugging Face por el usuario moinonin. Se trata de un estudiante destilado y fusionado (merged weights) de Qwen/Qwen2.5-Coder-0.5B-Instruct, disenado especificamente para emitir llamadas a herramientas de Rosolver orientadas al analisis dimensional y la formulacion cientifica.

El modelo resuelve un problema muy acotado: la generacion de invocaciones de herramientas verificables en dominios de fisica, quimica, biologia y matematicas, con un enfasis en la precision estructural y dimensional mas que en la generacion de lenguaje general. Al ser un checkpoint fusionado, no requiere adaptadores LoRA ni politicas externas en inferencia, lo que simplifica su despliegue.

Su relevancia radica en que demuestra que un modelo de 0,5B puede alcanzar tasas altas de exito en tareas cientificas estructuradas cuando se especializa mediante destilacion sobre un corpus curado (489 filas en iter_02). No obstante, la evaluacion publicada es interna y no incluye benchmarks estandar como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, derivado de Qwen2.5-Coder-0.5B-Instruct) |
| Parametros totales | 494.032.768 (~0,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Roso-0.5B es un modelo denso de arquitectura transformer decoder-only Qwen2, obtenido mediante destilacion y fusion de adaptadores LoRA sobre el modelo base Qwen/Qwen2.5-Coder-0.5B-Instruct. El entrenamiento utilizo el corpus iter_02, compuesto por 489 filas (376 de destilacion y 113 de repeticion de datos gold), con LoRA de rango 32 y alpha 64, durante 3 epocas y con un peso de destilacion (kd_weight) de 0,5.

Los resultados de validacion reportados por el autor son una perdida final de validacion de 0,1665 y una precision final de tokens de validacion de 0,9452. El checkpoint distribuido es una fusion completa de pesos (standalone merged checkpoint, version roso-0.5b-0.1.0), por lo que no se necesita ningun adaptador ni politica "System One" en tiempo de inferencia. El motor Rosolver (version 0.6.0) y el arnes de evaluacion (version 2.7.0) forman parte del proyecto RSRC, aunque no se distribuyen con los pesos.

## Capacidades

- Generacion de llamadas a herramientas (tool calling) especificas de Rosolver para analisis dimensional y formulacion cientifica.
- Razonamiento cientifico estructurado en dominios como mecanica, termodinamica, electromagnetismo, quimica, biologia, acustica, circuitos, sistemas dinamicos, mecanica de fluidos, transferencia de calor, calculo y cuantica.
- Generacion de texto conversacional en ingles, heredada del modelo base.
- Capacidad de agente en un solo paso orientada a la emision de invocaciones de herramientas verificables.
- Modo de observacion libre (observation-free) para formulacion sin acceso a observaciones externas.
- No se reportan capacidades de vision, audio, razonamiento multi-paso general ni soporte multilingue fuera del ingles.

## Casos de uso

- Analisis dimensional automatizado en pipelines de ingenieria: el modelo emite llamadas a Rosolver que verifican consistencia dimensional de ecuaciones propuestas, adecuado por su entrenamiento especifico en dominios fisicos y su tasa de exito del 99,2% en el symbolic holdout v1.
- Asistencia en formulacion cientifica en entornos educativos: puede generar formulaciones en mecanica, termodinamica o electromagnetismo con verificacion estructural, aprovechando su ventana de contexto (no disponible) y su especializacion en observation-free.
- Integracion como componente de bajo coste en agentes cientificos: al ser un modelo de 0,5B con licencia Apache 2.0, puede desplegarse como sub-agente especializado en llamadas a herramientas dentro de un sistema mayor, reduciendo coste computacional frente a modelos de mayor tamano.
- Validacion de ecuaciones en cuadernos de laboratorio digitales: el modelo genera llamadas de verificacion dimensional sobre expresiones introducidas por el usuario, util en entornos de investigacion donde se requiere trazabilidad (el autor publica hashes sha256 por artefacto).
- Generacion de codigo de invocacion de herramientas en entornos de CI/CD cientifico: puede producir llamadas estructuradas a Rosolver que se ejecutan en pipelines de validacion de modelos fisicos, con la ventaja de no requerir adaptadores adicionales.
- Prototipado rapido de asistentes de resolucion de problemas de fisica en ingles: su entrenamiento en 12 dominios cientificos y su tamano reducido permiten ejecutarlo en hardware modesto para pruebas de concepto.
- Filtrado previo en sistemas de recuperacion cientifica: puede clasificar y formular consultas dimensionales antes de invocar modelos mayores, actuando como primera etapa de un pipeline.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a evaluaciones internas del proyecto Rosolver, no a benchmarks estandar. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

| Track | n | Aceptados | Tasa |
|---|---:|---:|---:|
| Agentic holdout (Gate 4) | 120 | 106 | 88,3% |
| Agentic sealed test (Gate 3) | 125 | 60 | 48,0% |
| Level-C extended 20 | 20 | 16 | 80,0% |
| Level-C bio/quantum 20 | 20 | 18 | 90,0% |
| Symbolic holdout v1 | 120 | 119 | 99,2% |

Desglose relevante del Agentic sealed test: sistemas dinamicos 30/30, mecanica 30/30, mecanica de fluidos 0/30 y termodinamica 0/35. El autor indica que la aceptacion Level-C es dimensional/estructural y no verificacion exacta de leyes, y que los controles subdeterminados se cuentan como inconclusos dentro de los denominadores.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1 GB para pesos (494M parametros x 2 bytes) mas overhead de activaciones y KV cache; en la practica, alrededor de 1,5-2 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,5-0,8 GB; en 4 bits: aproximadamente 0,3-0,5 GB (estimaciones basadas en el tamano de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090); tambien cabe en CPU con llama.cpp u Ollama.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: transformers (biblioteca declarada), text-generation-inference (tag endpoints_compatible), llama.cpp y Ollama mediante conversion a GGUF (no se distribuye GGUF oficial).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Roso-0.5B | 494M | No disponible | 88,3% agentic holdout; 99,2% symbolic holdout (evaluacion interna) | Apache 2.0 | Hugging Face (moinonin/roso-0.5b) |
| Qwen2.5-Coder-0.5B-Instruct | ~494M | 32.768 tokens (segun documentacion de Qwen, no verificada en esta ficha) | Benchmarks publicos de Qwen (no incluidos aqui) | Apache 2.0 | Hugging Face (Qwen/Qwen2.5-Coder-0.5B-Instruct) |
| SmolLM2-360M-Instruct | ~360M | No disponible | Benchmarks publicos del autor (no incluidos aqui) | Apache 2.0 | Hugging Face |

La comparativa con alternativas de la misma categoria (modelos de ~0,5B para razonamiento cientifico con tool calling) no esta disponible en la informacion proporcionada; Roso-0.5B se distingue por su especializacion en el protocolo Rosolver, no por capacidades generales.

## Limitaciones y advertencias

- El modelo esta especializado en un unico protocolo de herramientas (Rosolver) y no se ha evaluado en tool calling generico ni en benchmarks estandar.
- El Agentic sealed test muestra un 48,0% de exito global, con fallos totales en mecanica de fluidos (0/30) y termodinamica (0/35), lo que indica fragilidad en ciertos dominios.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La evaluacion es interna y no ha sido replicada por terceros; los hashes sha256 permiten reproducibilidad, pero no sustituyen una validacion independiente.
- La licencia Apache 2.0 cubre los pesos, pero el motor Rosolver y los adaptadores de entrenamiento son propietarios, y el corpus RSRC tiene licencia Elastic License 2.0; esto puede afectar a quien quiera reproducir el entrenamiento.
- Riesgo de alucinacion en formulaciones fuera de los dominios entrenados; el autor reporta controles subdeterminados como inconclusos, pero no hay analisis de sesgos.
- La longitud de contexto no esta documentada, lo que limita su uso en conversaciones largas o documentos extensos.
- El modelo tiene 1 descarga y 0 likes en el momento de la consulta, lo que refleja una adopcion practicamente nula y ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moinonin/roso-0.5b
- Proyecto RSRC / Rosolver: https://github.com/moinonin/rsrc
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
