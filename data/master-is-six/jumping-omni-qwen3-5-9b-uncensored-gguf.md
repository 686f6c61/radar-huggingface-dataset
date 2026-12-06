# master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Jumping-Omni-Qwen3.5-9B-Uncensored, desarrollado por el usuario master-is-six sobre la base del Qwen3.5-9B oficial. Se trata de un modelo de vision-lenguaje (VLM) de aproximadamente 8.950 millones de parametros, orientado a tareas de computer-use, grounding de interfaces graficas (GUI grounding) y conversacion general sin censura. Su relevancia radica en que ofrece un rendimiento agregado ligeramente superior al modelo base oficial (75,87 % frente a 75,06 % en promedio de seis benchmarks completos) manteniendo cero rechazos en las respuestas.

El repositorio incluye cuantizaciones generadas con llama.cpp e imatrix calibrado con datos disjuntos de codigo, JSON de tool-calls, prosa bilingue y matematicas, ademas de un proyector multimodal mmproj-F16 necesario para habilitar la vision. El modelo esta pensado para ejecutarse en hardware de consumo, con variantes que caben en 6-8 GB de VRAM, lo que lo convierte en una opcion practica para despliegues locales de agentes que leen pantalla y ejecutan acciones.

La licencia es Apache 2.0 y los idiomas declarados son ingles y chino. El modelo base es la variante sin cuantizar del mismo autor, y el pipeline declarado es image-text-to-text con soporte conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) basada en Qwen3.5; no se detalla la variante exacta de atencion |
| Parametros totales | 8.953.803.264 (~8,95 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix; se mencionan DP-5GB, Q4_K_M, Q8_0 y BF16 (en el modelo base) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj-F16.gguf para vision |

## Arquitectura y entrenamiento

El modelo es una adaptacion multimodal del Qwen3.5-9B, con un proyector de vision separado (mmproj-F16) que se carga junto al modelo de lenguaje para habilitar tareas de imagen-texto. La model card no especifica la arquitectura interna exacta del encoder visual ni el mecanismo de atencion del backbone, mas alla de identificarlo como VLM de la familia Qwen3.5. El numero de tokens de entrenamiento, la composicion del dataset y el uso de RLHF o DPO no se detallan en la informacion disponible.

La innovacion principal documentada es el ajuste fino orientado a eliminar rechazos y mejorar el rendimiento en tareas de grounding de interfaz (ScreenSpot-v2 y ScreenSpot-Pro), codigo (HumanEval+) e instrucciones con formato estricto (IFEval). Las cuantizaciones se construyeron con llama.cpp estandar y se calibraron con un imatrix multidominio disjunto, y cada binario publica su checksum en SHA256SUMS.txt. No se documentan tecnicas como decodificacion especulativa ni attention linear.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico: GSM8K 87,87 % en la evaluacion completa.
- Generacion de codigo: HumanEval 84,15 % y HumanEval+ 78,66 %.
- Vision y comprension de imagenes mediante el proyector mmproj-F16.
- GUI grounding: localizacion de elementos en pantallas de escritorio, movil y web (ScreenSpot-v2 94,42 %).
- Computer-use: interaccion con interfaces profesionales y software especializado (ScreenSpot-Pro 52,56 %).
- Seguimiento de instrucciones con formato estricto (IFEval 80,59 %).
- Modo sin censura: cero rechazos declarados en las evaluaciones.
- Soporte de tool calling y function calling: mencionado en el calibrado del imatrix (JSON de tool-calls) y en las etiquetas del repositorio (endpoints_compatible).
- Capacidad de agente multi-paso: implicita en las tareas de computer-use y grounding.

## Casos de uso

- Automatizacion de escritorio y RPA: el modelo puede localizar botones y campos en capturas de pantalla (ScreenSpot-v2 94,42 %) para pilotar flujos de trabajo en aplicaciones de escritorio sin scripting manual.
- Agentes de computer-use en movil: con 95,81 % en la categoria movil de ScreenSpot-v2, es adecuado para asistentes que navegan apps Android o iOS mediante instrucciones en lenguaje natural.
- Testing de interfaces web: el 90,85 % en la categoria web permite usarlo para validar la accesibilidad y la localizacion de elementos en pipelines de QA automatizado.
- Asistente de programacion local: con HumanEval 84,15 % y soporte de tool calling, puede integrarse en editores o pipelines de CI/CD para generar y verificar codigo en maquinas con 6-8 GB de VRAM.
- Tutoria y resolucion de problemas matematicos: GSM8K 87,87 % lo hace util para asistentes educativos que resuelven problemas paso a paso en ingles o chino.
- Despliegue de chatbot sin filtros en hardware de consumo: la cuantizacion DP-5GB cabe en GPUs de 6-8 GB, lo que permite ejecutar un VLM conversacional local sin depender de la nube.
- Analisis de documentacion tecnica con capturas: la combinacion de vision y contexto conversacional permite extraer informacion de manuales, diagramas o interfaces en un solo paso.

## Benchmarks y rendimiento

Resultados oficiales sobre el 100 % del conjunto de test, medidos con vLLM 0.34.0 en BF16 sobre el modelo base sin cuantizar, comparados con Qwen/Qwen3.5-9B:

| Benchmark | Qwen3.5-9B oficial | Este modelo | Delta |
|---|---|---|---|
| IFEval (N=541) | 84,47 % | 80,59 % | -3,88 pp |
| GSM8K (N=1.319) | 83,85 % | 87,87 % | +4,02 pp |
| ARC-Challenge (N=1.172) | 56,06 % | 61,09 % | +5,03 pp |
| HumanEval+ (N=164) | 79,88 % | 78,66 % | -1,22 pp |
| ScreenSpot-v2 (N=1.272) | 93,24 % | 94,42 % | +1,18 pp |
| ScreenSpot-Pro (N=1.581) | 52,88 % | 52,56 % | -0,32 pp |

Desglose de ScreenSpot-v2: escritorio 97,01 %, movil 95,81 %, web 90,85 %. Desglose de ScreenSpot-Pro: Office 71,74 %, investigacion 62,60 %, desarrollo 55,18 %, CAD/3D 33,7 %. Promedio agregado de los seis benchmarks: 75,87 % frente a 75,06 % del modelo oficial (+0,81 pp). Estos resultados corresponden al modelo BF16 de origen; las cuantizaciones GGUF pueden presentar variaciones no documentadas.

## Requisitos de hardware

- VRAM estimada: la cuantizacion DP-5GB esta pensada para 6-8 GB de VRAM; Q8_0 requiere aproximadamente 12 GB; BF16 necesita alrededor de 18-20 GB.
- GPU recomendadas: RTX 3060 12 GB o RTX 4070 para Q8_0; RTX 4060 Ti 8 GB o RTX 3070 para DP-5GB; A100 o H100 para BF16 en servidor.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas usando DP-5GB, y en 12 GB con Q8_0.
- Despliegue: llama.cpp (formato nativo), Ollama y servidores compatibles con endpoints (etiqueta endpoints_compatible). Para vision es obligatorio cargar mmproj-F16.gguf junto al modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScreenSpot-v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.5-9B-Uncensored | ~8,95 B | No disponible | 94,42 % | Apache 2.0 | GGUF + BF16 |
| Qwen/Qwen3.5-9B | ~9 B | No disponible | 93,24 % | No disponible | No disponible |
| UI-TARS-1.5-7B | ~7 B | No disponible | 91,6 % | No disponible | No disponible |
| GUI-Actor-7B | ~7 B | No disponible | 92,5 % | No disponible | No disponible |

El modelo supera a las alternativas especializadas en grounding de 7B en ScreenSpot-v2 y mantiene un rendimiento cercano al oficial en ScreenSpot-Pro, con la ventaja adicional de estar disponible en GGUF para ejecucion local.

## Limitaciones y advertencias

- IFEval 80,59 % frente a 84,47 % del oficial: el seguimiento de formatos estrictos es un 3,88 pp inferior, lo que puede afectar a pipelines que dependen de salidas con estructura fija.
- ScreenSpot-Pro en CAD/3D solo alcanza 33,7 %: los iconos pequenos y densos requieren ampliacion o localizacion multi-paso.
- ARC-Challenge queda 2,8 pp por debajo del modelo hermano Omni-Agent-9B (63,91 %), por lo que no es la mejor opcion para ciencia de opcion multiple pura.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano.
- Modelo sin censura: puede generar contenido no filtrado, lo que exige supervision y politicas de uso en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- La longitud de contexto no esta publicada, lo que impide planificar cargas de documentos largos con precision.
- Los benchmarks se midieron en BF16; el rendimiento de las cuantizaciones GGUF no esta verificado en la model card.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base upstream antes de uso comercial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored
- Coleccion 9B multimodal y agentes: https://huggingface.co/collections/master-is-six/9b-multimodal-and-agent-series-qwen35-9b-6b15a8d6a6e51ed5b8d52ff3
- Coleccion 35B-A3B MoE: https://huggingface.co/collections/master-is-six/35b-a3b-moe-flagship-series-qwen4-35b-a3b-6b15a8d88661322c185ab9df
- Archivo de iteraciones legacy: https://huggingface.co/collections/master-is-six/legacy-and-early-iterations-archive-6b15a8db251a3378e05eb214
- Trazas de evaluacion completas: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored/tree/main/eval_artifacts/full_benchmarks
- Checksums de los binarios: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF/blob/main/SHA256SUMS.txt
