# Davlydav/SOLEMN-7G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF

## Resumen
SOLEMN-7G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF es un modelo de lenguaje derivado de sergiogmn/Qwen4-35B-A3B-Cyber, desarrollado por Davlydav bajo la receta SOLEMN (Specialised, Open, Local, Expert-pruned, Mended, N-bit). Se trata de un modelo orientado a generacion de codigo, uso de herramientas, agentes y ciberseguridad, que permite ejecutar un modelo original de 35.000 millones de parametros totales en un formato MoE cuantizado a 2 bits (IQ2) con un subconjunto de expertos eliminado mediante REAP (expert pruning).

El objetivo principal es habilitar la inferencia en GPUs de consumo con tan solo 7 GB de VRAM ocupados y 32.000 tokens de contexto. El modelo reduce el modelo padre sin perder intactas sus capacidades en seguridad, codigo y agentes, aunque con una ligera merma de rendimiento frente al padre sin podar.

La relevancia actual radica en que proporciona una alternativa local y replicable para flujos agenticos y de ciberseguridad ofensiva/defensiva autorizada, con licencia Apache 2.0 y un esquema de evaluacion propio y reproducible (SOLEMN Points v1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con poda de expertos REAP y cuantizacion IQ2 |
| Parametros totales | 39.401.452.672 (metadata del Hub; etiquetado comercial como 19B) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.000 tokens (32k) |
| Tipos de cuantizacion | IQ2_XXS (capas 0-24), IQ2_S (capas 25-39), Q4_K para atencion y cabeza de salida; cuantizacion de cache KV recomendada q8_0/q4_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo es un Qwen4-35B-A3B originalmente de tipo MoE (35.000 millones de parametros totales segun el nombre, 3.000 millones activos aproximadamente por arquitectura A3B), que ha sido sometido a un proceso de poda de expertos REAP (expert pruning) con el objetivo de reducir el numero de parametros activos y totales, seguido de cuantizacion en formato GGUF con metodos IQ2_XXS, IQ2_S y Q4_K. No se dispone de datos publicados sobre el numero de tokens de entrenamiento, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La receta SOLEMN documenta que cada etapa fue medida y mantenida solo si no empeoraba el modelo. Se ha eliminado el codificador visual del padre, por lo que el modelo es solo texto. Las etiquetas think estan habilitadas por defecto, con un presupuesto de razonamiento configurable (`--reasoning-budget`). El modelo hereda del padre modificado una reduccion significativa de rechazos en temas de seguridad (comportamiento abliterated heredado).

## Capacidades
- Generacion de texto en ingles, con foco en razonamiento de codigo, matematicas basicas derivadas de codigo y conversaciones generales.
- Generacion de codigo y resolucion de problemas de programacion (HumanEval+, MBPP+).
- Uso de herramientas y function calling (tool calling) disenado para agentes.
- Razonamiento multi-paso y comportamiento agentico (agent, agentic tags).
- Ciberseguridad: puntuaciones especificas en CyberMetric-500 (87,2%) y baja tasa de rechazo en preguntas legitimas de seguridad (0% en CyberSecEval MITRE).
- Capacidad multilingue limitada al ingles.
- Modo razonamiento (thinking) activado por defecto, desactivable por peticion mediante `chat_template_kwargs` con `enable_thinking: false`.
- Soporte de contexto largo de 32.000 tokens.
- No incluye vision, audio ni otras capacidades multimodales.

## Casos de uso
- **Generacion de codigo asistida en produccion**: el modelo puede completar funciones y corregir errores en pipelines de CI/CD con HumanEval+ del 78,7% y MBPP+ del 65,9%, integrándose en editores o revisores de codigo mediante servidores locales llama.cpp con `--jinja` y function calling.
- **Atencion a desarrolladores con wizards tecnicos**: gracias a sus 32k tokens de contexto y su capacidad agentica, puede mantener conversaciones multi-turno para depuracion de errores y explicacion de codigo.
- **Analisis de seguridad autorizado**: con CyberMetric-500 al 87,2% y 0% de rechazos en 200 preguntas legitimas de seguridad, sirve para tareas de auditoria, triaje de vulnerabilidades y explicacion de tecnicas de ciberseguridad en entornos controlados.
- **Agentes autonomos con herramientas**: al soportar tool calling y tags de agente, puede ejecutarse en pipelines de automatizacion local (agente de terminal, ejecucion de scripts, consulta de APIs).
- **Asistencia en CTFs y laboratorios de seguridad ofensiva**: la reduccion de rechazos heredada lo hace util en entornos formativos, siempre que exista autorizacion expresa.
- **Ejecucion en equipos de consumo para prototipado**: con 7 GB de VRAM en GPU de 8 GB (RTX 3070 con escritorio activo, segun el autor) y 58-100 tok/s segun GPU, permite pruebas locales sin infraestructura en la nube.
- **Generacion de codigo de bajo nivel y scripts de automatizacion**: adecuado para escribir scripts de python/bash y utilidades de red/seguridad.

## Benchmarks y rendimiento

| Modelo | SOLEMN Points v1 | HumanEval+ | MBPP+ (plus / base) | CyberMetric-500 |
|---|---|---|---|---|
| **Este archivo (7G)** | 69,4 | 78,7% | 65,9% / 80,2% | 87,2% |
| Padre sin podar (Q4_K_M, 4 GPUs) | 76,3 | 91,5% | 72,8% / 95,2% | 94,4% |
| Qwen4-35B-A3B stock (Q4_K_M) | 77,3 | 92,1% | n/a | n/a |

Detalles de evaluacion: HumanEval+ y MBPP+ con EvalPlus 0.3.1, greedy, presupuesto de thinking 4096 y respuestas hasta 32k tokens. CyberMetric-500 con el prompt propio del dataset, temperatura 0 y thinking desactivado. Todos los resultados son declarados por el autor y marcados como no verificados en el model-index. El rango del 95% de SOLEMN Points es 64,3-74,0.

Rendimiento de generacion medido (declarado por el autor):

| GPU | Velocidad mediana |
|---|---|
| RTX 3080 | 58 tok/s |
| RTX 2070 (T37) | 47 tok/s |
| RTX 3070 de escritorio actual | ~100 tok/s |

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 6,2 GB en la GPU para el archivo IQ2, con un total en disco de 20,2 GB.
- GPU recomendadas segun el autor: RTX 3070, RTX 3080 y RTX 2070; funciona en GPUs de 8 GB con escritorio activo.
- Cabe en GPU de consumo: si, en GPUs de 8 GB o superiores (RTX 3070 con escritorio activo usa 7,7 de 8 GB a 30k tokens).
- RAM del sistema: 8 GB suficientes gracias al memory-mapping de llama.cpp, que mantiene una tabla de lookup de 14 GB en el lado CPU y lee solo las filas necesarias. No usar `--no-mmap` ni `--mlock`.
- Despliegue: llama.cpp con soporte Qwen4 (`qwen4exp`), probado con build b13056 (commit d7e1e79). Ejemplo: `llama-server -m <archivo>-IQ2.gguf -ngl 99 -c 32768 -ub 128 -ctk q8_0 -ctv q4_0 -fa on --jinja --reasoning-budget 4096`.
- Latencia y throughput: 47-58 tok/s en el rig T37 (PCIe 2.0 de 1 lane por GPU); aproximadamente 100 tok/s en RTX 3070 de escritorio actual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SOLEMN Points / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SOLEMN-7G-Qwen4-35B-A3B-Cyber-REAP-19B | 39,4B totales (metadato), cuantizado IQ2 a 6,2 GB | 32k | 69,4 puntos; HumanEval+ 78,7%; CyberMetric-500 87,2% | Apache 2.0 | GGUF en HF |
| sergiogmn/Qwen4-35B-A3B-Cyber (padre sin podar) | 35B (A3B) | No disponible | 76,3 puntos; HumanEval+ 91,5%; CyberMetric-500 94,4% | No disponible | HF, Q4_K_M, requiere 4 GPUs |
| Qwen4-35B-A3B stock | 35B (A3B) | No disponible | 77,3 puntos; HumanEval+ 92,1% | No disponible | HF, Q4_K_M |

## Limitaciones y advertencias
- **Sesgos y alineacion**: el modelo es heredero de un padre abliterated, con una tasa de rechazo del 10% en XSTest unsafe (frente al 80% del stock Qwen4). Esto implica una baja alineacion de seguridad que debe gestionarse en produccion.
- **Riesgo de alucinacion**: como cualquier modelo de lenguaje, puede generar codigo incorrecto o explicaciones erroneas; los scores de HumanEval+/MBPP+ (78,7%/65,9%) muestran una merma frente al padre.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el autor advierte que el usuario es responsable del uso y de cumplir con las leyes aplicables, especialmente en ciberseguridad.
- **Idioma**: solo soporta ingles; no se han validado tareas en castellano.
- **Dependencias de software**: requiere una build de llama.cpp con soporte Qwen4 (`qwen4exp`); versiones sin esa implementacion no cargaran el archivo.
- **Contexto y memoria**: aunque el contexto es de 32k, la tabla de lookup de 14 GB debe permanecer en el lado CPU y el memory-mapping debe estar activo; desactivarlo provoca fallos o uso excesivo de RAM.
- **Sin vision**: el codificador visual del padre no esta incluido.
- **Datos de evaluacion no verificados**: los benchmarks son autodeclarados en el model-index sin verificacion independiente.
- **Uso responsable**: el modelo no debe emplearse en actividades ilegales; su baja tasa de rechazo no exime de la responsabilidad legal.

## Enlaces
- [Pagina de Hugging Face del modelo] (https://huggingface.co/Davlydav/SOLEMN-7G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF)
- [Modelo base: sergiogmn/Qwen4-35B-A3B-Cyber] (https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber)
- [Receta SOLEMN (RECIPE.md)] (https://huggingface.co/Davlydav/SOLEMN-7G-Qwen4-35B-A3B-Cyber-REAP-19B-GGUF/blob/main/RECIPE.md)
- [Dataset de evaluacion SOLEMN-Points-v1] (https://huggingface.co/datasets/Davlydav/SOLEMN-Points-v1)
- [Arxiv: 2510.13999] (https://arxiv.org/abs/2510.13999)
