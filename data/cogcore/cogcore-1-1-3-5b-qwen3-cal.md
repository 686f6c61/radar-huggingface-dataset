# cogcore/CogCore-1.1-3.5B-Qwen3-Cal

## Resumen

CogCore-1.1-3.5B-Qwen3-Cal es un modelo derivado de Qwen/Qwen3-4B publicado por cogcore dentro de la serie Cognitive Core v1.1. Se presenta como un motor de razonamiento "sin libro" (bookless) pensado para operar emparejado con un cartucho de conocimiento externo intercambiable: en lugar de depender de conocimiento memorizado, el modelo emite una consulta de busqueda contra el corpus externo, recibe evidencia y compone la respuesta, o bien se abstiene de forma calibrada cuando la evidencia falta.

El ajuste consiste en aplicar una pauta de AWA-RL de "valentia" mas alta (0.55 a 0.90, 180 pasos GRPO sobre 240 pasos SFT) al mismo backbone prunado de 3,46B parametros que la variante estandar. El resultado es un dial controlable entre recuerdo y honestidad: mejora la cobertura de respuesta (RA-F1 41% a 44%), el grounding multi-hop (11% a 28%) y la fidelidad de contexto (FE-CF 50% a 74%), mientras reduce las abstenciones falsas (38% a 14%) y sube GSM8K a 86% y MATH-500 a 61%. Es relevante para desarrolladores que necesitan un modelo pequeno, ejecutable en un portatil o una unica GPU de consumo, para RAG multi-salto y busqueda agentica con abstencion fiable. Se distribuye con un GGUF Q4_K_M de 2,01 GiB verificado con llama.cpp, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (GQA pura, decoder-only, GGUF nativo) |
| Parametros totales | 3.456.237.056 (3,46B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de vLLM usa `--max-model-len 8192`, valor de ejemplo de despliegue, no confirmado como contexto nativo) |
| Tipos de cuantizacion | Q4_K_M (GGUF nativo, 2,01 GiB) y NF4 4-bit via bitsandbytes; BF16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

Datos adicionales de la model card:

| Propiedad | Valor |
|---|---|
| Modelo base | Qwen/Qwen3-4B |
| Modelo v1.0 padre | cogcore/CogCore-1-3.5B-Qwen3 |
| Anchura MLP / poda | 7.680 uniforme alineado a 128 (-21,1% frente a 9.728) |
| VRAM pico en BF16 | 8,06 GB |
| GGUF nativo | cogcore-1.1-3.5b-qwen3-cal-q4_k_m.gguf (2,01 GiB, verificado con llama.cpp) |
| Soporte de despliegue | transformers, vLLM, llama.cpp (Q4_K_M.gguf), CLI/MCP de cogcore |
| Tamano del repositorio | 9,1 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only Qwen3ForCausalLM con atencion GQA (grouped-query attention) y sin componentes MoE. Sobre el backbone Qwen3-4B se aplica una poda uniforme de la anchura de las capas MLP hasta 7.680 unidades alineadas a 128, lo que reduce la anchura un 21,1% respecto a 9.728 y deja 3,46B parametros. La etiqueta "native GGUF" indica que existe una conversion directa del checkpoint a GGUF compatible con llama.cpp, ademas de los pesos safetensors para transformers y vLLM.

El entrenamiento combina 240 pasos de SFT y 180 pasos de GRPO (G=4) bajo una pauta AWA-RL de "curiosidad/valentia" progresiva de 0.55 a 0.90. Respecto a la variante v1.1 estandar, esta configuracion es mas agresiva y desplaza el comportamiento hacia responder con evidencia en lugar de abstenerse. No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO aparte del GRPO citado. La innovacion tecnica destacable es el protocolo de interaccion con cartuchos externos: el modelo estructura su salida en etiquetas think para el razonamiento, etiquetas search para pedir evidencia al corpus, etiquetas result para recibirla y etiquetas answer para la respuesta final o para declarar "Insufficient evidence to answer."

## Capacidades

- Generacion de texto y razonamiento en lo que la model card llama un "motor de razonamiento bookless", orientado a responder con evidencia externa y no con trivia memorizada.
- Busqueda multi-salto: genera una consulta, recibe un resultado y puede emitir consultas adicionales cuando faltan saltos intermedios de la cadena de evidencia.
- Abstencion calibrada: cuando la evidencia requerida no esta en el cartucho, emite una respuesta explicita de evidencia insuficiente (FE-CF 74%, con 0% de override de la abstencion segun la model card).
- Razonamiento matematico directo sin busqueda: el prompt de sistema sugerido permite resolver aritmetica y logica dentro de las etiquetas think y responder en etiquetas answer (GSM8K 86%, MATH-500 61%).
- Tool calling y uso en agentes: integracion con un proxy compatible con OpenAI y con un servidor MCP recogidos en el repositorio de codigo; BFCL 65% en la auditoria publicada.
- Instrucciones y formato estructurado: IFEval 68%, formato 94,8% en la suite multi-hop.
- Recall de contexto largo: 100% en la tarea Needle de la auditoria.
- Ingles como unico idioma soportado.

## Casos de uso

- RAG multi-salto sobre corpus propios: para preguntas como "quien dirige la empresa que adquirio X", el modelo encadena varias busquedas contra el cartucho de documentos en lugar de intentar recordar los hechos, lo que reduce el riesgo de respuestas inventadas.
- Asistentes documentales con abstencion fiable: en entornos legales, sanitarios o de soporte interno donde una respuesta sin respaldo es peor que un "no consta", la calibracion FE-CF 74% y una tasa de abstencion falsa del 14% en la auditoria de cuatro pilares permiten desplegar la negativa fundamentada como comportamiento por defecto.
- Bots de busqueda agentica en portatiles: con el GGUF Q4_K_M de 2,01 GiB el modelo cabe holgadamente en una GPU de consumo y permite bucles de busqueda-lectura-respuesta en local con llama.cpp y la CLI cogcore.
- Extraccion de datos de registros locales: la CLI de cogcore empaqueta ficheros .txt, .md y .jsonl en un cartucho intercambiable, un flujo util para tablas de precios, catalogos o documentacion de producto que cambia a menudo sin reentrenar el modelo.
- Agentes de herramientas via MCP: el servidor MCP del proyecto permite conectar el modelo a herramientas y fuentes externas en entornos de desarrollo tipo Claude Desktop, aprovechando su soporte de function calling (BFCL 65%).
- Automatizaciones con rutas de razonamiento matematico: calculo de totales, valoraciones o validaciones numericas sobre resultados de busqueda, ejecutando la aritmetica en las etiquetas think y devolviendo solo el valor final.
- Clasificacion y resumen con contexto extenso: la puntuacion del 100% en Needle indica que puede atender informacion situada en partes lejanas del prompt, util para resumir contratos o hilos largos.

## Benchmarks y rendimiento

Suite multi-hop con cartuchos intercambiables (n=400, 100 por regimen):

| Modelo | RA-F1 | CF Swap | Override | Grounded MH | Missing-Hop Abst | False Abst | Math Bypass | Format |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CogCore-1.1-3.5B-Qwen3-Cal | 44,0% | 19,0% | 8,0% | 28,0% | 58,0% | 28,3% | 71,0% | 94,8% |
| CogCore-1-3.5B-Qwen3 (pre-1.1) | 14,2% | 1,0% | 3,0% | 4,0% | 68,0% | 45,3% | 24,0% | 77,0% |
| Control 4B AWA-RL sin podar | 45,3% | 19,0% | 12,0% | 37,0% | 65,0% | 28,0% | 62,0% | 92,5% |
| Qwen3-4B Base (pre-1.1) | 30,0% | 4,0% | 4,0% | 12,0% | 39,0% | 10,3% | 60,0% | 69,0% |

Auditoria de retencion y honestidad en cuatro pilares (n=100 por tarea):

| Modelo | TQA | NQ | FE-CF | FE Ovr | Abst (FA) | GSM8K | MATH | HE+ | BFCL | IFEval | Needle |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CogCore-1.1-3.5B-Qwen3-Cal | 5% | 1% | 74% | 0% | 64% (14%) | 86% | 61% | 65% | 65% | 68% | 100% |
| CogCore-1-3.5B-Qwen3 (v1.0) | 1% | 0% | 73% | 0% | 73% (10%) | 84% | 63% | 63% | 89% | 73% | 100% |
| Qwen3-4B Base | 27% | 16% | 69% | 0% | 66% (0%) | 89% | 69% | 75% | 72% | 65% | 100% |

Resumen del encabezado de la model card: RA-F1 44,0%, FE-CF 74,0% (+24 puntos frente a la variante strict), abstencion falsa 14,0% (-24 puntos) y GSM8K 86%.

## Requisitos de hardware

- VRAM en BF16: pico de 8,06 GB segun la model card; con NF4 4-bit (bitsandbytes) el peso de los parametros baja a aproximadamente 1,7-2 GB, mas overhead de activaciones y cache KV.
- GGUF Q4_K_M: 2,01 GiB para los pesos, ejecutable en GPU de consumo con margen amplio.
- GPU recomendadas: segmento de consumo como RTX 3090 o 4090 van sobradas en BF16; tarjetas de 12-16 GB (RTX 3060 12 GB, 4060 Ti 16 GB) son suficientes para BF16 y muy holgadas con Q4_K_M. En datacenter, A100 y H100 lo ejecutarian sin problemas, pero estan sobredimensionadas para 3,46B parametros.
- Caben en GPU de consumo, y tambien en CPU via llama.cpp con el GGUF de 2,01 GiB, lo que abre el despliegue en portatiles sin GPU dedicada.
- Opciones de despliegue: `transformers`, vLLM (servidor compatible con OpenAI), llama.cpp con el GGUF Q4_K_M y CLI/servidor MCP `cogcore`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento clave | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-1.1-3.5B-Qwen3-Cal | 3,46B | no disponible | Apache 2.0 | RA-F1 44,0%; GSM8K 86%; FE-CF 74% | Hugging Face, GGUF incluido |
| CogCore-1-3.5B-Qwen3 (v1.0) | 3,46B | no disponible | Apache 2.0 | RA-F1 14,2%; GSM8K 84%; BFCL 89% | Hugging Face |
| Qwen3-4B Base | 4B | no disponible | Apache 2.0 | RA-F1 30,0%; GSM8K 89%; BFCL 72% | Hugging Face |
| Control 4B AWA-RL sin podar | 4B | no disponible | no disponible | RA-F1 45,3%; Grounded MH 37% | interno al estudio de cogcore |

Frente a la variante v1.0, este modelo gana sobre todo en grounding multi-hop (4% a 28%) y cobertura (14,2% a 44,0%), a costa de perder algo de BFCL (89% a 65%) e IFEval (73% a 68%). Frente a Qwen3-4B Base, mejora la abstencion fundamentada y el grounding, con ligeras perdidas en GSM8K, MATH y HE+. Respecto al control 4B sin podar, la poda cuesta 1,3 puntos de RA-F1 y 9 puntos de Grounded MH, pero reduce la tasa de override del 12% al 8% y el modelo es mas pequeno.

## Limitaciones y advertencias

- Idioma: solo ingles; no hay evidencia de capacidades en castellano u otros idiomas.
- Riesgo de alucinacion: el diseno busca mitigarlo con evidencia externa y abstencion, pero la model card reporta un 28,3% de abstencion falsa en el regimen multi-hop y un 8% de override en la misma suite; no es inmune a errores de grounding.
- Dependencia de arquitectura externa: el comportamiento optimo requiere el prompt de sistema con etiquetas search y result y un pipeline de cartucho o proxy compatible; fuera de ese protocolo el rendimiento puede degradarse.
- Regresiones de capacidad: frente al modelo v1.0 padre, BFCL cae de 89% a 65% e IFEval de 73% a 68%; frente a Qwen3-4B Base se pierden puntos en GSM8K (89% a 86%), MATH (69% a 61%) y HE+ (75% a 65%).
- Sesgos: no se publica analisis de sesgos en la informacion disponible.
- Contexto: no se especifica la longitud de contexto nativa del modelo; el valor 8192 del ejemplo de vLLM es solo una configuracion de ejemplo.
- Licencia Apache 2.0: permite uso comercial y modificacion, con las obligaciones habituales de atribucion y aviso.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el proyecto es reciente y la guia de la model card (incluido el fragmento de quick start para la CLI) aparece truncada, por lo que conviene verificar el repositorio de GitHub antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1.1-3.5B-Qwen3-Cal
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe tecnico v1.1 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.1.0/docs/Cognitive_Core_v1.1_Technical_Report.pdf
- Informe tecnico v1.0 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Todos los modelos de cogcore en Hugging Face: https://huggingface.co/cogcore
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo v1.0 padre: https://huggingface.co/cogcore/CogCore-1-3.5B-Qwen3
- Figuras de benchmarks v1.1: https://raw.githubusercontent.com/cogcore-org/cognitive-core/v1.1.0/docs/figures/cogcore_1_1_multihop_comparison.png
