# IteraCompute/IteraCoder-27B-v4-GGUF

## Resumen

IteraCoder-27B-v4-GGUF es la publicacion en formato GGUF del modelo IteraCoder-27B-v4 de IteraCompute, un modelo de generacion de texto especializado en programacion y uso de herramientas (tool-use) orientado a agentes de codigo. Deriva de Qwen/Qwen3.8-27B y se distribuye en tres niveles de cuantizacion (Q4_K_M, Q6_K y Q8_0) para facilitar su ejecucion local con Ollama, llama.cpp y LM Studio. El propio autor lo describe como su modelo insignia de la familia Qwen3.8-27B, con un objetivo de ejecucion en una unica GPU de 24 GB (RTX 4090) o en un Mac con 32 GB de memoria unificada.

El problema que aborda es el despliegue local de un modelo de 27.320.697.856 parametros con capacidades de codigo y llamada a funciones, sin depender de APIs propietarias. La model card declara resultados de Pass@1 del 91,67% y de Tool-Use del 91,67% en el modelo base, y afirma una mejora de 1,95x en velocidad, aunque no detalla en que condiciones se midieron. El lanzamiento es relevante como referencia de una linea (IteraCoder Adaptive Family, de 0,8B a 35B-A3B MoE) que cubre desde GPU consumer de gama alta hasta equipos de 2-4 GB, con licencia Apache 2.0.

El repo GGUF ocupa 68,5 GB y el modelo esta marcado como conversacional y con soporte de endpoints compatibles, lo que permite usarlo con clientes de la API de OpenAI. Los idiomas declarados son ingles y chino (en, zh); no se declara castellano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen/Qwen3.8-27B; transformador segun la nomenclatura del autor, sin detalle en la model card) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No disponible (no se declara modelo MoE en esta ficha) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Tamanos de los ficheros GGUF declarados en la model card:

| Fichero | Cuantizacion | Tamano |
|---|---|---:|
| `IteraCoder-27B-v4-Q4_K_M.gguf` | Q4_K_M | 16.217,6 MiB (15,84 GiB) |
| `IteraCoder-27B-v4-Q6_K.gguf` | Q6_K | 21.391,9 MiB (20,89 GiB) |
| `IteraCoder-27B-v4-Q8_0.gguf` | Q8_0 | 27.701,5 MiB (27,05 GiB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen/Qwen3.8-27B (numero de capas, dimension oculta, tipo de atencion ni si incorpora mecanismos de atencion lineal o decodificacion especulativa). Tampoco se publica el numero de tokens de entrenamiento ni la composicion del dataset.

Si se detalla el esquema de entrenamiento de la familia IteraCoder, que el autor describe como un pipeline en tres fases: `rsLoRA+ SFT`, seguido de `ORPO` y una fase final de `Online GRPO-RLVR`. Sobre esta base, la model card menciona mejoras de 19,4 puntos porcentuales en Pass@1 respecto a la version v3 y un aumento de 50 puntos porcentuales en tareas SWE (hasta el 75,0%). La version v3 se describe con `ORPO + 18-Step RLVR`, mientras que la v4 indica metadatos de entrenamiento en el grafico de evaluacion ("Training & 36-Task Deterministic Benchmark"), sin detalle adicional en el texto. No se menciona un proceso explicito de RLHF con retroalimentacion humana.

## Capacidades

- Generacion de texto conversacional (pipeline texto a texto, etiqueta `conversational`).
- Generacion de codigo y tareas de programacion, con resultados declarados de Pass@1 y de ejecucion de tareas SWE.
- Tool calling y function calling, con un 91,67% declarado de Tool-Use en el modelo base.
- Uso en agentes y razonamiento multi-paso, segun la orientacion del modelo hacia agentes de codigo.
- Capacidad de calculo y resolucion matematica, con un 91,7% declarado en la comparativa de la familia.
- Capacidades multilingues limitadas a ingles y chino.
- Etiquetas think de razonamiento interno (la model card de la familia menciona la reduccion del uso de etiquetas think en otros modelos de la linea: -73,5% y -72,0% en los modelos 4B y 2B).
- Compatibilidad con clientes de endpoints compatibles con las APIs de OpenAI.
- No se declara soporte de vision ni de audio.

## Casos de uso

- Autocompletado y generacion de codigo en local para desarrolladores con un unico equipo: con la cuantizacion Q4_K_M (15,84 GiB) encaja en una RTX 4090 de 24 GB, lo que permite trabajar sin enviar codigo propietario a una nube.
- Agentes de codigo con llamada a herramientas: el modelo esta entrenado para tool-use (91,67% declarado) y puede conectarse a editores, terminales o servidores MCP dentro de un bucle de varios pasos.
- Integracion en pipelines de CI/CD: su empaquetado GGUF y el soporte de endpoints compatibles con OpenAI facilitan la exposicion tras un servidor local en la red interna.
- Asistentes de revision de codigo y refactorizacion: se invoca por fichero o por bloque en un script que envia diffs y recibe sugerencias, con control total sobre los datos.
- Ejecucion en portatiles Mac: con 32 GB de memoria unificada puede cargar Q4_K_M (15,84 GiB) y trabajar sin GPU dedicada, segun el objetivo declarado por el autor.
- Despliegues en entornos con restricciones de soberania de datos: la licencia Apache 2.0 y el formato GGUF permiten ejecutar el modelo offline en infraestructura propia sin dependencia de terceros.
- Prototipado de agentes con Ollama o LM Studio: el comando `ollama run hf.co/IteraCompute/IteraCoder-27B-v4-GGUF:Q4_K_M` habilita un banco de pruebas rapido antes de comprometer hardware.

## Benchmarks y rendimiento

La informacion proporcionada incluye cifras agregadas de la model card del modelo base y de la linea IteraCoder, sin detalle de las suites ni de los modelos de comparacion:

| Metrica | Resultado declarado |
|---|---|
| Pass@1 | 91,67% |
| Tool-Use | 91,67% |
| Mejora de velocidad | 1,95x (respecto al modelo base, segun el autor) |
| SWE (familia v3) | 75,0% (+50,0 puntos porcentuales) |
| Math (familia v3) | 91,7% |

No se publican resultados de benchmarks en formato de tabla comparativa con MMLU, HumanEval o GSM8K en la informacion disponible. Los datos de Pass@1 y Tool-Use provienen de la descripcion del autor y no se acompanan de la composicion exacta de la suite ni de las condiciones de evaluacion; deben tratarse como cifras de parte.

## Requisitos de hardware

- VRAM estimada para inferencia (Q4_K_M, 15,84 GiB de pesos): entre 17 y 19 GB en la practica, contando cache KV y contexto.
- VRAM estimada para Q6_K (20,89 GiB de pesos): en torno a 22-24 GB, dependiendo del contexto.
- VRAM estimada para Q8_0 (27,05 GiB de pesos): en torno a 29-31 GB; no cabe en una GPU de 24 GB.
- GPU recomendadas: un unico acelerador de 24 GB (RTX 4090) para Q4_K_M y Q6_K; GPU de 32 GB o mas (A100 40 GB, H100) para Q8_0.
- Equipos Apple: Mac con 32 GB de memoria unificada, segun el objetivo declarado por el autor.
- Opciones de despliegue: Ollama, llama.cpp (comando `llama-cli -hf`), LM Studio y servidores compatibles con la API de OpenAI.
- Latencia y throughput: no disponibles; el autor menciona una mejora de 1,95x frente al modelo base pero no publica tokens por segundo ni latencias en una configuracion concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-27B-v4-GGUF | 27,3B | No disponible | 91,67% Pass@1; 91,67% Tool-Use | Apache 2.0 | GGUF (Q4_K_M, Q6_K, Q8_0) |
| IteraCoder-27B-v3-GGUF | 27,3B (Qwen3.8-27B) | No disponible | 86,1% Pass@1; 91,7% Math | Apache 2.0 | GGUF, 15,84-20,89 GiB |
| IteraCoder-9B-v2 | 9B | No disponible | 91,7% Pass@1; 83,3% Math | No indicada en la ficha | GGUF de 5,43-9,11 GiB |
| IteraCoder-4B-v2 | 4B | No disponible | 69,4% Pass@1 | No indicada en la ficha | GGUF de 2,62 GiB |

El modelo base Qwen/Qwen3.8-27B es la referencia principal, pero la informacion disponible no aporta sus metricas ni las de modelos externos comparables, por lo que no se puede evaluar la ganancia frente a terceros.

## Limitaciones y advertencias

- Las cifras de rendimiento (Pass@1, Tool-Use, Math) proceden del autor y no se especifica la suite, el numero de tareas ni el procedimiento de evaluacion; el propio texto del autor menciona un "36-Task Deterministic Benchmark", lo que sugiere un banco de evaluacion pequeno y no estandarizado.
- Solo se declaran capacidades en ingles y chino; el rendimiento en castellano no esta documentado.
- No se publica la longitud de contexto, dato critico para agentes que acumulan historial y salidas de herramientas.
- No se detalla la arquitectura interna, los datos de entrenamiento ni el numero de tokens, lo que limita la auditoria tecnica.
- Riesgo de alucinacion no cuantificado: no se han publicado tasas de error ni evaluaciones de fidelidad, especialmente relevantes en tool-use, donde una llamada mal formada rompe el bucle.
- La licencia Apache 2.0 permite uso comercial, pero conviene heredar las condiciones del modelo base Qwen/Qwen3.8-27B, que no se detallan en la ficha.
- Ocho0 y Q6_K no caben en 24 GB; el despliegue en RTX 4090 debe usar Q4_K_M.
- El repo se creo el 27 de diciembre de 2026 y no registra descargas ni "likes" en los metadatos, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/IteraCompute/IteraCoder-27B-v4-GGUF
- Modelo base IteraCoder-27B-v4: https://huggingface.co/IteraCompute/IteraCoder-27B-v4
- Modelo base Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Version anterior GGUF: https://huggingface.co/IteraCompute/IteraCoder-27B-v3-GGUF
- Coleccion de la familia: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Coleccion de cuantizaciones: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Organizacion IteraCompute: https://huggingface.co/IteraCompute
- Web de IteraCompute: https://iteracompute.com/
- Plataforma de API: https://api.iteracompute.com/v1
- Repositorio IteraBot-Releases: https://github.com/IteraCompute/IteraBot-Releases
- Repositorio qwen4-35b-a3b-quant: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Repositorio iteracoder-4b-adaptive: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Repositorio agent-skills-mcp: https://github.com/IteraCompute/agent-skills-mcp
