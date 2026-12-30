# IteraCompute/IteraCoder-0.8B-v3-GGUF

## Resumen

IteraCoder-0.8B-v3-GGUF es la distribucion oficial en formato GGUF del checkpoint IteraCompute/IteraCoder-0.8B-v3, un modelo de generacion de texto orientado a programacion y uso de herramientas (tool calling) y disenado para inferencia en el borde ("edge"). Lo desarrolla IteraCompute y deriva del modelo base Qwen/Qwen3.5-0.8B, sobre el que aplica un ajuste fino con una receta propia de ORPO de baja intensidad ("low-ORPO") entrenada en TPU.

El checkpoint completo tiene 772.845.888 parametros (unos 0,8B) y una licencia Apache-2.0 permisiva. El repositorio GGUF ofrece tres cuantizaciones (Q4_K_M, Q6_K y Q8_0) que ocupan entre 522,0 MiB y 795,0 MiB, lo que permite ejecutarlo en GPU integradas, portatiles, moviles o CPU con llama.cpp, Ollama y LM Studio.

Su relevancia actual radica en que consigue mejoras notables en generacion de codigo respecto al modelo base (EvalPlus HumanEval+ de 11,60 % a 27,40 %, +15,80 puntos) manteniendo el rendimiento en tool calling (BFCL v3: 70,24 %), con una reduccion media del 50,6 % en los tokens de las etiquetas think y una aceleracion media de 1,87x. Es una opcion util para entornos con menos de 1 GB de memoria de GPU y con restricciones de cuota de razonamiento o de latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante especifica; derivado de Qwen/Qwen3.5-0.8B; no es MoE) |
| Parametros totales | 772.845.888 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (formato GGUF); el checkpoint padre esta en BF16 y existe tambien una version FP8 externa |
| Idiomas soportados | en (ingles), zh (chino) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors/BF16 para el checkpoint padre) |

Tamano de los ficheros GGUF oficiales:

| Fichero | Cuantizacion | Tamano | Hardware recomendado |
|---|---|---|---|
| IteraCoder-0.8B-v3-Q4_K_M.gguf | Q4_K_M | 522,0 MiB (0,51 GiB) | GPU edge < 1 GB / portatil / movil |
| IteraCoder-0.8B-v3-Q6_K.gguf | Q6_K | 616,6 MiB (0,60 GiB) | GPU edge 1-2 GB / portatil |
| IteraCoder-0.8B-v3-Q8_0.gguf | Q8_0 | 795,0 MiB (0,78 GiB) | GPU edge 2 GB / portatil |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer denso de unos 0,77B de parametros, y se ajusta posteriormente mediante una receta ORPO ("low-ORPO") ejecutada sobre TPU:V6E1. IteraCompute no publica en la model card el numero total de tokens de entrenamiento ni la composicion del dataset; si detalla que el ajuste esta concebido para preservar el comportamiento de tool calling del modelo base mientras mejora la generacion de codigo y reduce el numero de tokens dedicados al razonamiento (etiquetas think).

La evaluacion del checkpoint BF16 padre se realizo de forma nativa en vLLM (vllm_half, greedy, max_new_tokens=4096, Tesla T4) sobre 1.404 tareas de terceros: 164 de EvalPlus HumanEval+ y 1.240 de BFCL v3 (incluyendo la particion irrelevance). La conversion a GGUF se realiza directamente desde el checkpoint BF16, de modo que las cuantizaciones disponibles no proceden de una segunda ronda de ajuste. No se especifican innovaciones como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de codigo y resolucion de tareas de programacion: el ajuste incrementa HumanEval+ de 11,60 % a 27,40 %.
- Tool calling / function calling en formato AST: 70,24 % en BFCL v3, con mejoras en todos los subconjuntos de llamada (simple 81,50 %, multiple 80,50 %, parallel 72,00 %, parallel_multiple 66,50 %).
- Modo de razonamiento con etiquetas think, con un 50,6 % menos de tokens de razonamiento de media que el modelo base.
- Conversacion multi-turno en modo conversacional (el repositorio incluye la etiqueta conversational).
- Capacidad multilingue limitada a ingles y chino (no se declara soporte de espanol).
- Compatibilidad con flujos de agentes y razonamiento de varios pasos mediante llamadas encadenadas a herramientas (el propio autor la orienta a escenarios de agente).
- No se declaran capacidades de vision, audio ni generacion de imagenes.

## Casos de uso

- Autocompletado y asistencia de codigo en IDE: en una maquina portatil con GPU integrada se puede cargar la version Q4_K_M (0,51 GiB) y servir peticiones de completado en local, reduciendo el coste respecto a APIs remotas y manteniendo el codigo del usuario dentro del equipo.
- Agente de desarrollo en pipelines de CI/CD: su soporte de tool calling (70,24 % en BFCL v3) permite integrarlo como ejecutor de pasos como abrir issues, lanzar builds o consultar el registro de cambios usando las llamadas definidas por la herramienta.
- Enrutado de peticiones a herramientas en asistentes de codigo: la combinacion de codigo y tool calling permite que un mismo modelo decida que herramienta invocar y a la vez redactar la respuesta, simplificando la arquitectura del asistente.
- Despliegue en dispositivos moviles o embebidos: con 522,0 MiB en Q4_K_M se puede ejecutar en un telefono o un dispositivo IoT con menos de 1 GB de memoria de GPU, por ejemplo para tareas de asistencia a la programacion en editores moviles o en herramientas de configuracion de dispositivos.
- Generacion de codigo en produccion de bajo presupuesto: la licencia Apache-2.0 y el reducido tamano permiten incluirlo en servicios contenedorizados con CPU o GPU muy pequenas para validacion de expresiones, generacion de plantillas de configuracion o transformaciones de codigo repetitivas.
- Moderacion y clarificacion de peticiones en un asistente de programacion: cuando el sistema ya dispone de un clasificador previo de intenciones, el modelo puede reescribir o descomponer peticiones ambiguas y decidir si necesita llamar a una herramienta.
- Pruebas locales y experimentacion academica: su tamano permite iterar rapidamente con llama.cpp o Ollama sin necesidad de GPUs de datacenter, lo que lo hace adecuado para investigar tecnicas de ORPO, ajuste fino o evaluacion de tool calling en modelos pequenos.

## Benchmarks y rendimiento

Resultados oficiales reportados por el autor, evaluados sobre el checkpoint BF16 padre en vLLM (vllm_half, greedy, max_new_tokens=4096, Tesla T4). No son medidas del propio GGUF; las cuantizaciones pueden variar ligeramente.

| Benchmark | Tareas | Qwen/Qwen3.5-0.8B Base | IteraCoder-0.8B-v3 (BF16) | Delta | Tokens think (media) | Tasa de cierre | Aceleracion |
|---|---:|---:|---:|---:|---:|---:|---:|
| EvalPlus HumanEval+ | 164 | 11,60 % | 27,40 % | +15,80 pp | 3.393,7 -> 1.652,5 (-51,3 %) | 20,73 % -> 67,68 % | 1,97x |
| BFCL v3 (Tool-Use AST) | 1.240 | 70,40 % | 70,24 % | -0,16 pp | 238,3 -> 142,5 (-40,2 %) | 98,15 % -> 99,03 % | 1,27x |

Desglose por particion de BFCL v3:

| Particion | Resultado | Delta frente al base |
|---|---:|---:|
| simple | 81,50 % | +2,50 pp |
| multiple | 80,50 % | +1,00 pp |
| parallel | 72,00 % | +4,50 pp |
| parallel_multiple | 66,50 % | +2,50 pp |
| irrelevance | 44,58 % | -11,67 pp |

Resumen agregado: reduccion media de tokens think del 50,6 % y aceleracion media de 1,87x.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB con Q4_K_M (522,0 MiB de pesos), entre 1 y 2 GB con Q6_K (616,6 MiB) y aproximadamente 2 GB con Q8_0 (795,0 MiB); hay que anadir espacio para el contexto KV y el runtime.
- GPU recomendadas: cualquier GPU edge o portatil con 2 GB o mas; Tesla T4 (usada por el autor para evaluar) con 16 GB es holgada. No se requiere A100 ni H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU integrada o discreta moderna (por debajo de 1 GB en Q4_K_M), y tambien en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama, LM Studio; vLLM para el checkpoint BF16/FP8. El repositorio incluye el tag endpoints_compatible.
- Latencia y throughput: no se han publicado valores absolutos de latencia ni de tokens por segundo; solo la aceleracion relativa media de 1,87x frente al modelo base en la evaluacion en vLLM.
- Comandos de ejemplo oficiales:
  - `ollama run hf.co/IteraCompute/IteraCoder-0.8B-v3-GGUF:Q4_K_M`
  - `llama-cli -hf IteraCompute/IteraCoder-0.8B-v3-GGUF:Q4_K_M -cnv`

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-0.8B-v3 (este) | 772,8 M | no disponible | HumanEval+ 27,40 %; BFCL v3 70,24 % | apache-2.0 | GGUF (Q4_K_M, Q6_K, Q8_0), BF16 y FP8 en Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B (no se detalla) | no disponible | HumanEval+ 11,60 %; BFCL v3 70,40 % | no disponible | BF16 en Hugging Face |
| IteraCoder-0.8B-v3-FP8 | 772,8 M | no disponible | Mismas metricas que el checkpoint padre, en principio (no se detallan diferencias) | apache-2.0 | FP8 (1,16 GiB) en Hugging Face |
| Alternativas de codigo sub-1B de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas informativa es con el modelo base: IteraCoder-0.8B-v3 multiplica por mas de dos el resultado en HumanEval+ a costa de una caida minima en el agregado de BFCL v3 (-0,16 pp), con un deterioro claro en la particion irrelevance (44,58 % frente al 70,40 % base implicito, es decir, -11,67 pp).

## Limitaciones y advertencias

- Sesgos conocidos: no se publica analisis de sesgos; al derivar de Qwen3.5-0.8B, hereda los sesgos del modelo base, que no se han documentado en la informacion disponible.
- Riesgo de alucinacion: en un modelo de menos de 1B de parametros el riesgo de generar codigo o llamadas a herramientas plausibles pero incorrectas es elevado; no se han publicado evaluaciones de factualidad.
- Abstencion ante peticiones irrelevantes: la particion irrelevance de BFCL v3 cae 11,67 puntos frente al modelo base (44,58 %), una tasa de rechazo inaceptable si la aplicacion enruta peticiones sin un clasificador previo. El autor recomienda explicitamente usar un "refusal guard" o un router anterior.
- Contexto: no se indica la longitud de ventana soportada; conviene fijarla y verificarla en la practica con llama.cpp/vLLM antes de usarla en produccion.
- Idiomas: solo ingles y chino; no se declara espanol, por lo que la calidad en castellano no esta garantizada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; no hay restriccion adicional documentada en la model card.
- Caveat de cuantizacion: los benchmarks se midieron sobre BF16; los valores de Q4_K_M, Q6_K y Q8_0 pueden ser ligeramente inferiores y no se han publicado evaluaciones de las cuantizaciones.
- Madurez del proyecto: el repositorio se creo el 2026-12-30 y no tiene descargas ni likes en la informacion disponible; no hay evidencia de adopcion externa ni de auditoria independiente.
- Seguridad de codigo: no se declara una evaluacion de seguridad (por ejemplo, generacion de codigo vulnerable); como el modelo es pequeno, no debe usarse como unica barrera de validacion en pipelines de despliegue automatico.

## Enlaces

- Repositorio GGUF: https://huggingface.co/IteraCompute/IteraCoder-0.8B-v3-GGUF
- Checkpoint BF16 padre: https://huggingface.co/IteraCompute/IteraCoder-0.8B-v3
- Version FP8 del padre: https://huggingface.co/IteraCompute/IteraCoder-0.8B-v3-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Catalogo de modelos de IteraCompute: https://iteracompute.com/models/
- Plataforma API de IteraCompute: https://iteracompute.com/
- Documentacion de API: https://iteracompute.com/docs.html
- Enrutado automatico: https://iteracompute.com/auto/
- Precios: https://iteracompute.com/pricing/
- IteraBot (asistente de escritorio): https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- IteraBot Releases (GitHub): https://github.com/IteraCompute/IteraBot-Releases
- Toolkit de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Pipeline IteraCoder: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Agent Skills MCP: https://github.com/IteraCompute/agent-skills-mcp
- Coleccion de la familia IteraCoder Adaptive: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-35b-a3b-moe-55-repos-6b18fca94c0b2c3f98c2
