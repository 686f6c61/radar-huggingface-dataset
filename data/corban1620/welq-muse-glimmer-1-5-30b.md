# Corban1620/WELQ-Muse-Glimmer-1.5-30B

## Resumen

WELQ-Muse-Glimmer-1.5-30B es una cuantización ultra-baja precisión del modelo denso Muse-Glimmer-1.5-30B (30 000 millones de parámetros) desarrollada por Corban1620 mediante el método WELQ v1.0.0 en su tier Ultra. El repositorio distribuye cuatro ramas de pesos bloqueados en formato `.safetensors` sin pickle, con tasas de 2,0, 2,25, 2,5 y 3,0 bits por peso (bpw), pensadas para reducir la huella de memoria del modelo base hasta en un 85 % respecto a BF16.

La relevancia de esta ficha radica en que permite ejecutar un modelo denso de 30B en GPUs de consumo con 8-16 GB de VRAM manteniendo una fidelidad alta frente al profesor BF16: la rama de 3,0 bpw alcanza un 94,89 % de acuerdo Top-1 y 0,0528 nats/token de KLD medio en la suite de evaluación de 11 dominios del autor. La rama de 2,5 bpw incluye además un draft assistant DFlash-2 de 4,0 bpw para decodificación especulativa.

El modelo está orientado a generación de texto en inglés y cubre dominios de código, matemáticas, chat multi-turno y uso de herramientas (tool calling), con licencia "other" que remite a las licencias upstream del modelo base y a AGPL-3.0 para el motor WELQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B) con asistente de borrador DFlash-2 para decodificación especulativa |
| Parametros totales | 30B (modelo base); pesos cuantizados entre 9,91 y 13,09 GB según rama |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | WELQ v1.0.0 tier Ultra; ramas de 2,0 / 2,25 / 2,5 / 3,0 bpw; método `ultra (32-step TB_circ)` y `ultra (32-step TB_circ, Col256)` |
| Idiomas soportados | Inglés (en) |
| Licencia | Other (motor WELQ bajo AGPL-3.0; pesos base sujetos a licencia upstream) |
| Formato de pesos | safetensors zero-pickle (`welq_muse_safetensors_v1`), ramas separadas por bpw; asistente `muse_assistant_welq.safetensors` (4,0 bpw) en la rama 2.5bpw |

## Arquitectura y entrenamiento

El modelo subyacente es Muse-Glimmer-1.5-30B, un transformer denso de 30 000 millones de parámetros. Sobre él se aplica WELQ v1.0.0 en tier Ultra, una cuantización de pesos con pasos de optimización `32-step TB_circ` (y `Col256` en las ramas 2,0, 2,25 y 3,0 bpw). La rama de 2,5 bpw incorpora además un modelo asistente DFlash-2 cuantizado a 4,0 bpw destinado a decodificación especulativa, lo que reduce la latencia de generación a costa de un pequeño consumo adicional de memoria.

No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, uso de RLHF o DPO) ni sobre innovaciones de atención o arquitectura más allá de lo indicado. Toda la evaluación publicada se centra en la fidelidad de la cuantización frente al profesor BF16 mediante la suite de 11 dominios del autor (KLD en nats/token, PPL y acuerdo Top-1).

## Capacidades

- Generación de texto en inglés con fidelidad medida del 82,29 % al 98,81 % Top-1 según dominio y rama.
- Razonamiento matemático: 97,34 % Top-1 en la rama 2,5bpw y 98,23 % en 3,0bpw.
- Generación y edición de código: 95,94 % y 95,77 % Top-1 respectivamente en 2,5bpw.
- Codificación agéntica (agentic coding): 91,07 % Top-1 en 2,5bpw, 94,43 % en 3,0bpw.
- Tool calling en cuatro modos evaluados: llamada única (95,10 %), paralela (93,34 %), multi-paso (98,26 %) y decisión de no llamar (90,53 %) en 2,5bpw.
- Conversación multi-turno y chat corto: 86,81 % y 82,29 % Top-1 en 2,5bpw.
- Decodificación especulativa mediante asistente DFlash-2 de 4,0 bpw (solo rama 2,5bpw).
- No se declaran capacidades de visión, audio ni modos de razonamiento extendido.

## Casos de uso

- Despliegue local en GPU de consumo: la rama 2,0bpw ocupa 9,91 GB y la 2,5bpw 11,58 GB, lo que permite servir un 30B denso en tarjetas de 12-16 GB con el runtime WELQ.
- Asistentes de código integrados en IDE: la rama 3,0bpw mantiene 97,29 % Top-1 en edición de código y 97,59 % en generación, adecuada para completado y refactorización con contexto de repositorio.
- Agentes de tool calling multi-paso: los resultados de Tools (Multi-Step) de hasta 98,81 % Top-1 en 3,0bpw y 98,26 % en 2,5bpw permiten orquestar cadenas de llamadas a APIs con baja probabilidad de error de formato.
- Atención al cliente y chat multi-turno: pese a la caída de fidelidad en Short Chat (82,29 % en 2,5bpw), el modelo conserva 86,81 % en conversaciones largas, útil para soporte con historial.
- Razonamiento matemático en pipelines de análisis: 97,34 % Top-1 a 2,5bpw con PPL de 1,887 permite resolver problemas aritméticos y simbólicos en entornos sin acceso a GPU de datacenter.
- Inferencia acelerada con decodificación especulativa: la rama 2,5bpw empareja el asistente DFlash-2 para reducir el coste por token en despliegues con presupuesto de memoria ajustado.
- Evaluación comparativa de cuantizaciones: las métricas por dominio de las cuatro ramas permiten elegir el punto de operación (bpw frente a fidelidad) según el caso de uso.

## Benchmarks y rendimiento

Resultados de la suite de evaluación de 11 dominios del autor (KLD en nats/token, PPL y acuerdo Top-1 frente al profesor BF16):

| Dominio | 2,0 bpw Top-1 | 2,25 bpw Top-1 | 2,5 bpw Top-1 | 3,0 bpw Top-1 |
|---|---:|---:|---:|---:|
| Agentic Coding | 90,02 | 90,44 | 91,07 | 94,43 |
| Code Editing | 94,44 | 95,74 | 95,77 | 97,29 |
| Code Generation | 94,73 | 95,43 | 95,94 | 97,59 |
| General Chat | 86,87 | 88,15 | 89,70 | 92,04 |
| Mathematics | 96,14 | 97,03 | 97,34 | 98,23 |
| Multi-Turn Chat | 83,54 | 84,33 | 86,81 | 89,91 |
| Short Chat | 76,99 | 78,31 | 82,29 | 85,80 |
| Tools (Multi-Step) | 97,94 | 98,22 | 98,26 | 98,81 |
| Tools (No-Call) | 87,12 | 89,33 | 90,53 | 94,00 |
| Tools (Parallel) | 91,12 | 92,16 | 93,34 | 94,94 |
| Tools (Single) | 93,28 | 94,68 | 95,10 | 96,74 |
| **Mean / Overall** | **90,68** | **91,74** | **92,72** | **94,89** |

Métricas medias adicionales por rama:

| Rama | KLD medio (nats/token) | PPL medio | Top-1 medio (%) | Bytes de texto |
|---|---:|---:|---:|---:|
| 2,0 bpw | 0,149245 | 2,2572 | 90,68 | 9 914 984 320 |
| 2,25 bpw | 0,123837 | 2,2479 | 91,74 | 10 745 653 120 |
| 2,5 bpw | 0,091895 | 2,3317 | 92,72 | 11 577 705 728 |
| 3,0 bpw | 0,052843 | 2,2715 | 94,89 | 13 094 102 912 |

El autor incluye notas honestas en la model card: NemoChonk 2.50 presenta fallos en WT2 PPL/mediana de KL frente a sc260 y PPL WT2 frente a v146; Cascade-3 pierde frente a Honkware SC en calidad aunque su escalera de KL medio pase; y Muse-Glimmer pierde en PPL frente a Honkware pero gana en KL medio/mediana y Top-1. No hay resultados publicados de benchmarks estándar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada en inferencia: ~9,9 GB (2,0 bpw), ~10,7 GB (2,25 bpw), ~11,6 GB (2,5 bpw) y ~13,1 GB (3,0 bpw) para los pesos; a añadir KV cache y overhead del runtime (no cuantificado en la información disponible). La rama 2,5bpw suma el asistente DFlash-2 de 4,0 bpw.
- GPU recomendadas: RTX 4090 24 GB, RTX 4080 16 GB o A100/H100 para mayor throughput y contexto largo; cualquier GPU con 12 GB puede alojar las ramas 2,0 y 2,25 bpw.
- Cabe en GPU de consumo: sí, desde 12 GB con las ramas 2,0 y 2,25 bpw, y 16 GB con la rama 2,5bpw más asistente.
- Opciones de despliegue: runtime WELQ (`welq serve`), comando de descarga `hf download Corban1620/WELQ-Muse-Glimmer-1.5-30B --revision 2.5bpw`. La información disponible no menciona integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras; la decodificación especulativa con DFlash-2 está orientada a reducir la latencia, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Fidelidad (Top-1 medio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WELQ-Muse-Glimmer-1.5-30B 3,0bpw | 30B denso | WELQ Ultra | 94,89 % | other | Repo HF, 0 descargas |
| WELQ-Muse-Glimmer-1.5-30B 2,5bpw | 30B denso | WELQ Ultra | 92,72 % | other | Repo HF |
| WELQ-Muse-Glimmer-1.5-30B 2,0bpw | 30B denso | WELQ Ultra | 90,68 % | other | Repo HF |
| NemoChonk 2.50 | No disponible | No disponible | No disponible | No disponible | Mencionado en notas del autor |
| Cascade-3 | No disponible | No disponible | No disponible | No disponible | Mencionado en notas del autor |
| Honkware SC | No disponible | No disponible | No disponible | No disponible | Mencionado en notas del autor |

Los modelos de comparación proceden exclusivamente de las notas del autor y carecen de ficha en la información proporcionada; no se dispone de datos verificables para una comparativa externa.

## Limitaciones y advertencias

- Solo inglés: no se declara soporte multilingüe.
- La mayor caída de fidelidad se da en Short Chat (82,29 % Top-1 a 2,5bpw, 76,99 % a 2,0bpw): los turnos cortos son el dominio más degradado por la cuantización.
- Riesgo de alucinación inherente al modelo base; la cuantización ultra-baja amplifica errores acumulados en conversaciones multi-turno (KLD de 0,196 a 0,332 nats/token).
- Contexto máximo no declarado: no es posible planificar usuarios de contexto largo sin verificar el modelo base.
- Licencia "other": el uso comercial depende de la licencia del modelo base Muse-Glimmer-1.5-30B, no especificada en la información disponible; el motor WELQ se distribuye bajo AGPL-3.0, con obligaciones de copyleft en caso de modificar o distribuir el runtime.
- Ecosistema limitado: la librería `welq` no es estándar; no hay soporte declarado en vLLM, llama.cpp, Ollama ni TGI, y el repositorio no reporta descargas ni likes.
- Métricas de evaluación autorreportadas por el creador (suite privada de 11 dominios) y sin benchmarks estándar públicos; las comparativas con NemoChonk, Cascade-3 y Honkware son internas y no verificables.
- Los pesos están bloqueados y no se modificaron tras la release; no se documenta el procedimiento de cuantización reproductor ni el dataset de calibración.

## Enlaces

- https://huggingface.co/Corban1620/WELQ-Muse-Glimmer-1.5-30B
- Repositorio WELQ, evidencia de release: `exp_opt/exp_opt166/README.md` y `RELEASE_v1.0.md` (sin URL directa en la información disponible)
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (sin URL directa en la información disponible)
