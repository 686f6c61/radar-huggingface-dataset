# InVRAM-Labs/Qwen4-27B-Dense-Gauss8D-12GB-1M

## Resumen

Qwen4-27B-Dense-Gauss8D-12GB-1M es una distribucion comprimida del modelo denso Qwen/Qwen3.8-27B de Alibaba Qwen Team, publicada por InVRAM Labs. El modelo mantiene el backbone denso de 27.000 millones de parametros y una ventana de contexto de 1.048.576 tokens, pero lo empaqueta en un unico fichero `.g8d` de 13,91 GiB que, segun el autor, se sirve con un pico de VRAM de 11,28-11,43 GiB y sin offload a CPU.

La propuesta de valor es ejecutar un modelo denso de 27B con contexto de 1M en una GPU consumer de 12 GB (RTX 3060, 4070 o 5070), algo que en BF16 requeriria unos 52 GiB, es decir, una A100 u H100 de 80 GB. El autor defiende que los modelos densos ofrecen mayor consistencia en codigo y fiabilidad en tool calling que los MoE de activacion dispersa, al activar todos los parametros en cada token y evitar varianza de enrutamiento.

El fichero incorpora un cabezal de Multi-Token Prediction (MTP) sin perdida para decodificacion especulativa, y se sirve mediante el runtime propietario `invram-run` (version >= 0.2.12), con endpoints compatibles con OpenAI y Anthropic. La licencia del formato y del binario es propietaria (InVRAM Binary License, con patente pendiente), mientras que los pesos base subyacentes son Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con cabezal MTP embebido (decodificacion especulativa) |
| Parametros totales | 27B (modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Formato propietario `.g8d` (Gauss8D); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Pesos base: Apache-2.0. Formato `.g8d` y binario `invram-run`: InVRAM Non-Converting Free Local / Commercial Binary License (patente pendiente) |
| Formato de pesos | `.g8d` (fichero unico de 13,91 GiB; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27.000 millones de parametros derivado de Qwen/Qwen3.8-27B. No se ha publicado informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovacion principal de esta release no esta en el entrenamiento, sino en la compresion y el empaquetado: InVRAM Labs aplica su esquema Gauss8D (`.g8d`), que reduce el peso en disco de unos 52 GiB en BF16 a 13,91 GiB, una ratio de compresion aproximada de 3,7x, manteniendo, segun el autor, calidad equivalente a BF16 (perplejidad WT2-8K de 6,239 frente a 6,79 del stock BF16).

El fichero incluye un cabezal de Multi-Token Prediction (MTP) sin perdida que actua como modelo borrador para decodificacion especulativa. Segun la model card, la aceptacion del MTP es mayor en codigo estructurado y JSON que en prosa abierta, lo que se traduce en velocidades de decodificacion de 105,70 tok/s en codigo, 87,24 tok/s en JSON y 76,13 tok/s en prosa sobre una RTX PRO 6000 Blackwell dentro de un envelope de 11,35 GiB. El prefill se situa entre 1.143,3 y 1.184,5 tok/s para prompts de 4K y 16K. No se documenta el mecanismo interno de compresion (por ejemplo, si es cuantizacion de pesos, baja precision o una combinacion con compresion sin perdida), por lo que no es posible evaluar su reproducibilidad fuera del runtime propietario.

## Capacidades

- Generacion de texto y razonamiento general, con soporte de contexto largo de hasta 1.048.576 tokens (NIAH 12/12 en 8K, 16K y 32K).
- Generacion de codigo: HumanEval-32 con 32/32 (100% pass@1) segun el autor.
- Razonamiento matematico: GSM8K-40 con 32/40 (80%).
- Tool calling y function calling en JSON: 10/10 (100%) en AgentSmoke-50.
- Flujos de agente multi-turno y multi-step: 20/20 (100%) en higiene de parada y agente multi-turno.
- Code grounding: 9/10 (90%) en AgentSmoke-50.
- Decodificacion especulativa integrada mediante MTP sin perdida.
- Compatibilidad con clientes OpenAI (endpoint `/v1`) y Anthropic (por ejemplo, Claude Code).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Agentes de codigo en local: el modelo puede servir como backend de Claude Code, Cursor, Codex, Cline o Antigravity conectandose a `http://127.0.0.1:8088`, lo que permite flujos de edicion y refactorizacion sin salida de datos a la nube y con un modelo denso de 27B en una GPU de 12 GB.
- Generacion de codigo en produccion con tool calling: la puntuacion de 10/10 en JSON tool calling y 20/20 en higiene de parada lo hace apto para pipelines que requieran llamadas a funciones estrictas, aunque la formacion de diffs unificados estrictos es mas debil (6/10 estricto, 9/10 semantico).
- Analisis de repositorios y documentos largos: con 1M de contexto y 12/12 en NIAH hasta 32K, es adecuado para resumir, buscar y razonar sobre codebases o contratos extensos en una sola pasada.
- Atencion al cliente automatizada multi-turno: los resultados de 20/20 en agente multi-turno y la ventana de 1M permiten mantener conversaciones largas con historial completo sin truncado agresivo.
- Despliegue en entornos air-gapped o con requisitos de retencion cero: el fichero unico autocontenido, sin dependencia de CPU Engram ni offload, simplifica el despliegue en estaciones de trabajo aisladas con GPUs de 12-16 GB.
- Prototipado e investigacion en una sola GPU consumer: permite experimentar con un modelo denso de 27B y contexto de 1M en una RTX 3060 12GB, 4070 o 5070, sin necesidad de alquilar A100 u H100.
- Razonamiento matematico asistido: con un 80% en GSM8K-40, es util para asistencia en problemas aritmeticos de nivel escolar, aunque no para matematicas avanzadas sin validacion adicional.

## Benchmarks y rendimiento

| Metrica | Stock Qwen/Qwen3.8-27B BF16 (52,0 GiB) | InVRAM Qwen4-27B-Dense-12GB-1M (13,91 GiB `.g8d`) |
|---|---|---|
| GPU minima | 1x 80 GB (A100 / H100) | 1x 12 GB (RTX 3060 / 4070 / 5070) |
| Pico de VRAM a 1M contexto | OOM | 11,28 GiB alloc / 11,31 GiB peak |
| Overhead de CPU RAM | No disponible | 0 MB |
| HumanEval-32 (pass@1) | No disponible | 32/32 (100,0%) |
| AgentSmoke-50 (estricto / semantico) | No disponible | 45/50 (90,0%) / 48/50 (96,0%) |
| JSON tool calling | No disponible | 10/10 (100%) |
| Higiene de parada y agente multi-turno | No disponible | 20/20 (100%) |
| Code grounding | No disponible | 9/10 (90%) |
| GSM8K-40 | No disponible | 32/40 (80,0%) |
| NIAH (8K / 16K / 32K) | 4/4 (8K) | 12/12 (100,0%) |
| Suite de depuracion y codigo (6 tareas) | No disponible | 16/16 checks (6/6 tareas, 0 bucles) |
| Perplejidad WT2-8K | 6,79 | 6,239 (WT2-4K: 6,3152) |
| Decodificacion (codigo / JSON / prosa, MTP) | No disponible | 105,70 / 87,24 / 76,13 tok/s (RTX PRO 6000) |
| Prefill (4K / 16K) | No disponible | 1.143,3-1.184,5 tok/s (RTX PRO 6000) |

Los datos de throughput se midieron en una RTX PRO 6000 Blackwell con un pico de 11,35-11,43 GiB. El autor indica que en tarjetas consumer de 12 GB el rendimiento escala proporcionalmente al ancho de banda de memoria. No se han publicado resultados independientes ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,28 GiB de asignacion y 11,31 GiB de pico a 1M de contexto segun el autor; 11,35-11,43 GiB en las mediciones de throughput.
- GPU recomendadas: RTX PRO 6000 Blackwell para las cifras publicadas; el autor cita RTX 3060 12GB, RTX 4070 y RTX 5070 como minimo funcional. Con 16 GB o mas hay margen adicional.
- Cabe en GPU consumer: si, en tarjetas de 12 GB (11,63 GiB utilizables en RTX 3060 12GB), aunque con margen muy ajustado si el escritorio o el navegador consumen VRAM.
- Opciones de despliegue: exclusivamente `invram-run >= 0.2.12` (comandos `invram-run setup --repo qwen4-27b-12gb` y `invram-run serve --model ./Qwen4-27B-Dense-12GB-1M --host 127.0.0.1 --port 8088`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al ser un formato propietario `.g8d`.
- Latencia y throughput: decodificacion de 105,70 tok/s en codigo, 87,24 tok/s en JSON y 76,13 tok/s en prosa; prefill de 1.143,3-1.184,5 tok/s en 4K/16K, medidos en RTX PRO 6000 Blackwell.
- Overhead de CPU: 0 MB de CPU Engram y 0 capas offloaded segun el autor.
- Integridad: el repositorio incluye `SHA256SUMS` para verificar la descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-27B-Dense-Gauss8D-12GB-1M | 27B denso | 1.048.576 | `.g8d`, 13,91 GiB | Pesos base Apache-2.0; formato y runtime propietarios | Hugging Face, runtime `invram-run` |
| Qwen/Qwen3.8-27B (stock) | 27B denso | No disponible | BF16, 52,0 GiB | Apache-2.0 | Hugging Face |
| MoE de activacion dispersa de tamano comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion mas directa es con el modelo base Qwen/Qwen3.8-27B en BF16: mismo backbone y misma ventana de contexto, pero el stock exige una GPU de 80 GB mientras que la version `.g8d` cabe en 12 GB. No se dispone de datos sobre modelos MoE concretos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Margen de VRAM muy ajustado: el pico activo de 11,28-11,43 GiB deja poco espacio en tarjetas de 12 GB; el autor recomienda cerrar aplicaciones que consuman GPU o usar tarjetas de 16 GB o superiores.
- Formato y runtime propietarios: el fichero `.g8d` solo se sirve con `invram-run`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y la integracion en stacks estandar.
- Licencia restrictiva en el formato y el binario: la InVRAM Binary License no otorga concesion de patentes Apache-2.0 ni MIT, es gratuita solo para uso personal, investigacion y uso interno en una sola GPU, y el uso comercial en produccion o enterprise requiere contacto con el proveedor (Crusher Pro).
- Riesgo de alucinacion: no se han publicado evaluaciones de tasas de alucinacion; los benchmarks del autor son de tamano reducido (HumanEval-32, GSM8K-40, AgentSmoke-50, NIAH 12/12) y no sustituyen a evaluaciones independientes.
- Formacion de diffs unificados estricta debil: 6/10 estricto y 9/10 semantico en el subconjunto de diffs de AgentSmoke-50, por lo que no es fiable para pipelines que exijan parches con formato exacto sin validacion.
- Razonamiento matematico limitado: 80% en GSM8K-40, insuficiente para matematicas avanzadas sin verificacion.
- Rendimiento dependiente del ancho de banda: la decodificacion escala con la memoria de la GPU y con la predecibilidad del prompt; en prosa abierta la aceptacion del MTP es menor (76,13 tok/s frente a 105,70 tok/s en codigo).
- Idiomas soportados no documentados: no se puede confirmar cobertura multilingue mas alla de lo que herede el modelo base.
- Resultados no verificados de forma independiente: todos los benchmarks y cifras de VRAM proceden de la model card del autor; no se han publicado replicaciones externas.
- Patente pendiente: el formato y el runtime estan sujetos a una solicitud de patente en tramite, lo que anade incertidumbre legal para adopcion empresarial.

## Enlaces

- Hugging Face: https://huggingface.co/InVRAM-Labs/Qwen4-27B-Dense-Gauss8D-12GB-1M
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio del autor: https://invram.ai
- Contacto enterprise: enterprise@invram.ai
- Ficheros de licencia en el repo: LICENSE, APACHE-2.0-UPSTREAM-LICENSE.txt, AGENTS.md, SHA256SUMS
