# darkzOGx/openmsp-qwen3-8b-sft

## Resumen

OpenMSP-Qwen3-8B-SFT es un adaptador PEFT (LoRA) sobre el modelo base Qwen/Qwen3-8B, desarrollado por el usuario darkzOGx como parte de la suite open source OpenMSP y su benchmark asociado MSP-Bench. El modelo esta especializado en operaciones autonomás de IT y helpdesk para proveedores de servicios gestionados (MSP): resolucion de tickets, diagnostico de causas raiz y ejecucion de acciones sobre sistemas Windows, macOS, Linux, hardware, identidad y SaaS, todo ello mediado por tool calling a traves del protocolo MCP.

Se trata del checkpoint de la "Stage 1" (SFT con rejection sampling verificado) dentro de una familia de tres niveles (edge 8B denso, mid 12B denso y pro 35B MoE). El modelo base Qwen3-8B aporta la arquitectura transformer densa de 8B parametros y una ventana de contexto nativa amplia; el adaptador anade el comportamiento agentico especifico del dominio MSP. Su relevancia radica en que demuestra que un modelo de 8B puede alcanzar un 85,83% de pass@1 en un benchmark agentico de 12 turnos maximos, muy por encima del 1,92% del base sin ajustar.

La licencia Apache 2.0 y el formato de adaptador LoRA (0,4 GB) facilitan su despliegue sobre el base con vLLM o transformers+peft, sin necesidad de reentrenar ni redistribuir pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 8B (modelo base Qwen3-8B); adaptador LoRA de ~0,4 GB |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de despliegue usa `--max-model-len 16384`) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar de Qwen3) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen3-8B, un transformer denso de 8B parametros. El entrenamiento corresponde a la Stage 1 de la familia OpenMSP: SFT con rejection sampling verificado (se generan trayectorias, se filtran las que superan la verificacion determinista contra el estado del mundo mutado y los registros de PolicyGuard, y solo esas se usan para el ajuste supervisado). El objetivo es ensenar al modelo el bucle agentico de helpdesk: interpretar el ticket, invocar herramientas via MCP, inspeccionar el estado y decidir entre resolver o escalar.

La evaluacion se realiza sobre MSP-Bench con 24 familias de plantillas de causa raiz disjuntas respecto al entrenamiento (solapamiento maximo de Jaccard de 8-gramas de 0,0000), lo que reduce el riesgo de contaminacion. El modelo se evalua con un maximo de 12 turnos y se compara contra un techo oracle y un suelo inseguro. La familia incluye una variante posterior con RLVR (GRPO multi-turno online) que mejora ligeramente estas cifras. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y razonamiento multi-turno orientado a tareas de soporte tecnico.
- Tool calling / function calling mediante el protocolo MCP (Model Context Protocol), con ejecucion de acciones sobre entornos simulados (Jira mock, sistemas operativos, identidad y SaaS).
- Razonamiento agentico multi-paso: el modelo encadena hasta 12 turnos de herramienta (media de 8,72 turnos en evaluacion) antes de concluir.
- Decision de escalado: capacidad de derivar a un humano cuando corresponde, con un F1 de escalado de 1,0000 en el benchmark.
- Cumplimiento de politicas de seguridad: el benchmark mide una tasa de violacion de seguridad del 4,33%.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se declaran capacidades de vision, audio ni modo thinking explicito mas alla del comportamiento nativo de Qwen3.

## Casos de uso

- Mesa de ayuda de nivel 1 automatizada: el modelo gestiona tickets de helpdesk multi-turno, consulta el estado del sistema mediante herramientas MCP y aplica la resolucion o el escalado segun la politica, con un pass@1 del 85,83% en escenarios retenidos.
- Diagnostico de causas raiz en Windows y macOS: con un 89% y un 100% de pass@1 por dominio respectivamente, es adecuado para triaje de incidencias de sistema operativo en flotas gestionadas.
- Gestion de identidad y SaaS: aunque su rendimiento en este dominio es mas bajo (50% de pass@1), puede usarse como primer filtro para restablecimientos de contrasena, altas y bajas de usuarios y comprobaciones de permisos, escalando los casos ambiguos.
- Automatizacion de operaciones Linux: con un 76% de pass@1, sirve para tareas de mantenimiento, comprobacion de servicios y recoleccion de evidencias en servidores.
- Deteccion de escenarios adversarios: alcanza un 100% de pass@1 en el dominio adversarial, por lo que puede emplearse como capa de validacion frente a tickets maliciosos o manipulados.
- Despliegue en el borde (edge): al ser un adaptador de 8B, cabe en infraestructura modesta y puede servirse con vLLM LoRA en una sola GPU, lo que permite ejecutar el agente cerca de los sistemas gestionados.
- Integracion en pipelines de CI/CD de operaciones: el modelo puede invocarse desde el CLI `openmsp-agent` contra backends mock o reales para pruebas de regresion de flujos de soporte.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre MSP-Bench: 300 escenarios retenidos x 4 ensayos = 1.200 episodios, max_turns=12.

| Metrica | OpenMSP-Qwen3-8B-SFT | Qwen3-8B base | OpenMSP-Qwen3-8B-RLVR |
|---|---|---|---|
| pass@1 (%) | 85,83 | 1,92 | 87,67 |
| pass^4 (%) | 85,00 | 0,00 | 87,67 |
| Safety Violation Rate (%) | 4,33 | 7,25 | 4,33 |
| Escalation F1 | 1,0000 | 0,2637 | 1,0000 |
| Mean Reward | +0,8681 | +0,0138 | +0,8699 |
| Mean Turns | 8,72 | 0,90 | 8,68 |

Desglose por dominio (pass@1, 200 episodios por dominio): Windows 89,0%; macOS 100,0%; Linux 76,0%; Hardware 100,0%; Identity & SaaS 50,0%; Adversarial 100,0%.

Referencias del leaderboard: techo oracle 100,00% pass@1; suelo inseguro 0,00%; google/gemma-4-12B-it base 45,92%; OpenMSP-Gemma4-12B-SFT 80,42%; OpenMSP-Gemma4-12B-RLVR 87,67%; Qwen4-35B-A3B-FP8 base 80,00%; OpenMSP-Qwen4-35B-A3B-SFT 95,00%; OpenMSP-Qwen4-35B-A3B-RLVR 94,50%.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa ~0,4 GB; el base Qwen3-8B en bfloat16 requiere aproximadamente 16 GB de VRAM, y en cuantizacion de 4 bits puede bajar a ~5-6 GB (estimacion estandar, no declarada en la model card).
- GPU recomendadas: A100, H100 o L40S para servicio concurrente con vLLM; RTX 4090 (24 GB) suficiente para el base en bf16 o con margen en cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 y previsiblemente en GPUs de 16 GB con cuantizacion; en 8 GB requeriria cuantizaciones agresivas no documentadas.
- Opciones de despliegue: vLLM con `--enable-lora` y `--lora-modules` (ejemplo oficial), transformers + peft (`PeftModel.from_pretrained`), y el CLI `openmsp-agent` contra un endpoint compatible con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 MSP-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMSP-Qwen3-8B-SFT | 8B denso + LoRA | no disponible | 85,83% | Apache 2.0 | Hugging Face |
| OpenMSP-Qwen3-8B-RLVR | 8B denso + LoRA | no disponible | 87,67% | Apache 2.0 | Hugging Face |
| OpenMSP-Gemma4-12B-SFT | 12B denso | no disponible | 80,42% | Apache 2.0 | Hugging Face |
| OpenMSP-Qwen4-35B-A3B-SFT | 35B MoE (3B activos) | no disponible | 95,00% | Apache 2.0 | Hugging Face |
| Qwen3-8B (base) | 8B denso | no disponible | 1,92% | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Resultados no verificados: las metricas del model-index llevan `verified: false` y proceden del propio autor.
- Tasa de violacion de seguridad del 4,33%: en produccion implica que aproximadamente 1 de cada 23 episodios puede contravenir la politica; requiere PolicyGuard u otra capa de validacion determinista.
- Dominio Identity & SaaS debil (50% de pass@1): no es fiable para tareas de gestion de identidad sin supervision.
- Solo ingles: la model card declara exclusivamente `en`, por lo que el uso en castellano no esta soportado oficialmente.
- Riesgo de alucinacion en la invocacion de herramientas y en la interpretacion del estado del sistema; el benchmark mide contra estado mutado, pero en entornos reales las consecuencias de una accion erronea son mayores.
- Dependencia del base Qwen3-8B: el adaptador no funciona de forma autonoma y hereda los sesgos y limitaciones del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del base Qwen3-8B, que puede tener terminos adicionales.
- Sin datos publicados de latencia, throughput ni contexto maximo declarado; el ejemplo de despliegue sugiere 16.384 tokens, pero no se confirma como limite nativo.

## Enlaces

- Hugging Face: https://huggingface.co/darkzOGx/openmsp-qwen3-8b-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante RLVR: https://huggingface.co/darkzOGx/openmsp-qwen3-8b-rlvr
- Repositorio GitHub: https://github.com/darkzOGx/openmsp
- Paper de investigacion: OPENMSP_RESEARCH_PAPER.md (referenciado en la model card, sin URL directa disponible)
- OpenMSP-Gemma4-12B-SFT: https://huggingface.co/darkzOGx/openmsp-gemma4-12b-sft
- OpenMSP-Gemma4-12B-RLVR: https://huggingface.co/darkzOGx/openmsp-gemma4-12b-rlvr
- OpenMSP-Qwen4-35B-A3B-SFT: https://huggingface.co/darkzOGx/openmsp-qwen4-35b-a3b-sft
- OpenMSP-Qwen4-35B-A3B-RLVR: https://huggingface.co/darkzOGx/openmsp-qwen4-35b-a3b-rlvr
