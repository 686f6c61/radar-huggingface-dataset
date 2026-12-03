# Markinus/Qwen3.8-Flash-Next-CyberSec-UD-Q4_K_XL

## Resumen

Qwen3.8-Flash-Next CyberSec UD-Q4_K_XL es un ajuste fino (fine-tune) de tipo LoRA sobre el modelo Qwen/Qwen3.8-Flash-Next, un MoE de 125B parametros, orientado a ciberseguridad ofensiva y defensiva. Lo publica el usuario Markinus en Hugging Face como un GGUF cuantizado UD-Q4_K_XL de aproximadamente 111 GB repartido en cuatro shards, pensado para ejecutarse con el runtime Strata mediante streaming de expertos en una unica GPU de 24 GB.

El modelo resuelve la necesidad de un asistente especializado en tareas de seguridad (pentesting autorizado, deteccion de amenazas, analisis de vulnerabilidades, estructuracion de respuestas con severidad, CWE y ATT&CK) sin sacrificar capacidades generales. La receta combina datos de instruccion en ciberseguridad, trayectorias de red team, contenido MITRE ATT&CK y datos ancla autodestilados para evitar el olvido catastrofico.

La relevancia actual radica en que mantiene los guardarrailes de seguridad del modelo base (no esta "abliterated") y conserva un rendimiento general en MMLU de ~0,87, lo que lo convierte en una herramienta de doble uso realista para equipos de seguridad profesionales. El entrenamiento se hizo sobre los modulos densos (atencion, Gated-DeltaNet y expertos compartidos) dejando intactos los expertos enrutados del MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.8-Flash-Next) con atencion y Gated-DeltaNet; fine-tune LoRA sobre modulos densos |
| Parametros totales | 176.943.899.520 (~176,9B, dato real de safetensors) |
| Parametros activos | no disponible (el modelo base se describe como MoE de 125B; el numero de parametros activos no se detalla) |
| Longitud de contexto | no disponible (longitud maxima de entrenamiento del fine-tune: 4096 tokens, 2048 en el split ofensivo) |
| Tipos de cuantizacion | UD-Q4_K_XL (Unsloth Dynamic 4-bit); el LoRA se entreno sobre una base Q2 (GSQ-RCO-Q2_0) |
| Idiomas soportados | en, de |
| Licencia | qwen-community-1.0 (etiquetada como "other" en la model card) |
| Formato de pesos | GGUF (4 shards, ~111 GB) y safetensors en el repo (113,1 GB totales) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con modulos de atencion, capas Gated-DeltaNet y expertos compartidos ademas de expertos enrutados. Sobre ese sustrato se entreno un LoRA de rango 32, alpha 64 y dropout 0,05 unicamente sobre los modulos densos (atencion, Gated-DeltaNet y expertos compartidos), con los expertos enrutados congelados. El adaptador se fusiono despues en los pesos UD-Q4_K_XL como deltas: se reescribieron 300 tensores densos in situ, mientras que cabeceras, offsets, tipos de tensor y todos los expertos enrutados permanecen bit a bit identicos al original, lo que preserva la compatibilidad con Strata y no altera el enrutamiento del MoE.

La receta de entrenamiento uso learning rate 5e-5 con schedule coseno y 5% de warmup, batch efectivo de 8, longitud maxima de secuencia de 4096 (2048 en el split ofensivo), una sola epoca (la perdida se habia estancado en torno a 0,6) y NEFTune desactivado. Los datos combinan instruccion en ciberseguridad (Trendyol, 2130 pares), DPO de vulnerabilidades en codigo (392), CVE de NVD (700), vulnerabilidades explotadas conocidas de CISA (100), red team (1200), razonamiento de seguridad (361) y MITRE ATT&CK (70), mas datos ancla autodestilados del UD-Q4_K_XL original (GSM8K con rejection sampling, 500 pares, y openassistant-guanaco, 499). El modo de pensamiento se entreno con las trazas de razonamiento eliminadas ("strip"), por lo que debe ejecutarse en modo no-thinking.

## Capacidades

- Generacion de texto conversacional con estructura de respuesta orientada a seguridad (severidad, CWE, ATT&CK).
- Razonamiento sobre amenazas y analisis de inteligencia (CTI), con buen rendimiento en preguntas tipo ATT&CK.
- Analisis de vulnerabilidades y codigo vulnerable (dataset de DPO de vulnerabilidades).
- Soporte de tareas ofensivas en contexto autorizado: trayectorias de pentest, escalada de privilegios, evasion de deteccion.
- Soporte de tareas defensivas: deteccion de amenazas, reglas Sigma, respuesta a incidentes.
- Capacidades generales preservadas (MMLU general ~0,87), incluyendo matematicas basicas por los datos ancla de GSM8K.
- Multilingue limitado a ingles y aleman.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Pentesting autorizado: el modelo genera trayectorias de explotacion y escalada de privilegios para entornos de prueba con autorizacion explicita, aprovechando los datos de red team y MITRE ATT&CK del entrenamiento.
- Analisis de vulnerabilidades en codigo: revisa fragmentos de codigo y senala patrones de vulnerabilidad (CWE) apoyandose en el dataset de DPO de vulnerabilidades, adecuado para revisiones previas a despliegue.
- Redaccion de reglas de deteccion: produce reglas Sigma y otra logica de deteccion con estructura y terminacion correctas, un punto donde el fine-tune mejora el comportamiento respecto al base.
- Enriquecimiento de inteligencia de amenazas: responde preguntas sobre tacticas y tecnicas ATT&CK y sobre CVE recientes (NVD y CISA KEV incluidos en el entrenamiento), util para SOC y equipos de CTI.
- Formacion y CTFs: sirve como asistente para jugadores de CTF y para entrenamiento de analistas, explicando tecnicas ofensivas y defensivas en un entorno educativo.
- Respuesta a incidentes: ayuda a estructurar informes con severidad y mapeo a ATT&CK, gracias al formato conciso y terminado que aprende el fine-tune.
- Despliegue en hardware limitado: al ejecutarse con Strata en una sola GPU de 24 GB mediante streaming de expertos, permite usar un modelo de ~177B en estaciones de trabajo consumer de gama alta.

## Benchmarks y rendimiento

Evaluacion de los pesos liberados (Q4), decodificacion greedy y thinking desactivado, sobre muestras fijas:

| Benchmark | n | Precision |
|---|---|---|
| CTIBench-MCQ (inteligencia de amenazas, estilo ATT&CK) | 299 | 0,786 |
| MMLU — computer_security | 100 | 0,870 |
| MMLU — general (no seguridad) | 300 | 0,867 |

Nota del autor: CTIBench solapa con los datos de entrenamiento ATT&CK y debe tratarse como in-domain. El rendimiento general en MMLU (~0,87) se mantiene en linea con el modelo base, lo que indica ausencia de olvido catastrofico. Las mejoras medidas sobre la base Q2 fueron aproximadamente el doble de las que sobreviven en Q4, porque el adaptador compensaba en parte el error de cuantizacion de Q2. No se aportan resultados de HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF UD-Q4_K_XL ocupa ~111 GB; con Strata (streaming de expertos) puede ejecutarse en una unica GPU de 24 GB.
- GPU recomendadas: RTX 4090 (24 GB) mediante Strata; sin streaming se requeriria memoria agregada cercana a los 111 GB, lo que apunta a multiples A100/H100 o configuraciones de gran capacidad.
- Cabe en GPU consumer de 24 GB solo con el runtime Strata; en otras GPU consumer no es viable sin offloading agresivo.
- Opciones de despliegue: Strata (runtime recomendado, con fichero de configuracion incluido) y cualquier runtime que cargue esta revision GGUF; no se documenta soporte de vLLM, llama.cpp u Ollama para esta revision.
- Latencia y throughput: no disponible.
- Configuracion operativa recomendada: modo no-thinking (`reasoning_effort: "none"` o `enable_thinking: false`) y muestreo `temperature 0.7, top_p 0.8, top_k 20, presence_penalty 1.5`; si hay repeticiones, anadir `repetition_penalty 1.05` y `penalty_last_n 256`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next CyberSec UD-Q4_K_XL (este) | ~176,9B (MoE) | no disponible | Ciberseguridad ofensiva/defensiva, GGUF Q4 | qwen-community-1.0 | Hugging Face, 281 descargas |
| Qwen/Qwen3.8-Flash-Next (base) | MoE de 125B segun model card | no disponible | Proposito general | qwen-community-1.0 | Hugging Face |
| unsloth/Qwen3.8-Flash-Next-GGUF | MoE de 125B segun model card | no disponible | Proposito general, GGUF | qwen-community-1.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Modelo de doble uso: discute tecnicas ofensivas (explotacion, escalada de privilegios, evasion de deteccion); su uso esta limitado a pruebas con autorizacion explicita, investigacion defensiva y educacion.
- Riesgo de alucinacion: como cualquier LLM, puede generar CVE, tecnicas o detalles tecnicos incorrectos; verificar siempre contra fuentes primarias.
- Modo de pensamiento fuera de distribucion: fue entrenado sin trazas de razonamiento, por lo que activar thinking produce fases largas y poco utiles.
- Riesgo de bucles en decodificacion greedy sobre salidas estructuradas (por ejemplo, regex en reglas Sigma); requiere el muestreo y los guardarrailes de repeticion indicados.
- Idiomas limitados a ingles y aleman; no se garantiza calidad en castellano.
- Contexto de entrenamiento limitado a 4096 tokens; la longitud de contexto efectiva del modelo base no se documenta.
- Licencia qwen-community-1.0: revisar las condiciones para uso comercial antes de desplegar en produccion.
- El fine-tune se entreno sobre una base Q2 y se entrega en Q4; parte de la mejora medida en Q2 no sobrevive en Q4.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su integracion en pipelines automatizados complejos.
- El autor no ofrece garantias sobre el comportamiento en produccion; es un artefacto comunitario con 0 likes y 281 descargas en el momento de la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Markinus/Qwen3.8-Flash-Next-CyberSec-UD-Q4_K_XL
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- GGUF del modelo base: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Dataset Trendyol Cybersecurity Instruction Tuning: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Dataset Code Vulnerability Security DPO: https://huggingface.co/datasets/CyberNative/Code_Vulnerability_Security_DPO
- Dataset CyberSec Reasoning Premium: https://huggingface.co/datasets/saidutta69/CyberSec-Reasoning-Premium
- Dataset MITRE ATT&CK: https://huggingface.co/datasets/AYI-NEDJIMI/mitre-attack-en
- Dataset OpenAssistant Guanaco: https://huggingface.co/datasets/timdettmers/openassistant-guanaco
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
