# bucks-labs/bucks-nexus-secops-gemma4-e2b-v0.1

## Resumen

Bucks-NexusSecOps-Gemma4-E2B-v0.1 es un ajuste fino (fine-tune) de dominio desarrollado por Bucks Labs LLC sobre el modelo base `unsloth/gemma-4-E2B-it`. Está especializado en seguridad de hosts y en la clasificación y triaje de alertas generadas por CrowdSec, emitiendo exclusivamente informes en JSON estructurado con identificadores de playbook cerrados y parámetros tipados, en lugar de cadenas de shell arbitrarias.

El modelo se distribuye bajo licencia Apache-2.0 y en formatos safetensors y GGUF. Su propuesta diferencial es de diseño seguro: el export GGUF `Q4_K_M` elimina el proyector de visión (`mmproj`), lo que reduce el consumo de memoria en nodos Linux sin interfaz gráfica, y las acciones potencialmente bloqueantes (`SSH_*`, `FIREWALL_*`) exigen aprobación humana explícita y un temporizador de rollback de 90 segundos.

Es relevante ahora porque demuestra un patrón práctico de despliegue de LLM en el borde (on-node) para operaciones de seguridad: un modelo pequeño, ejecutable con `llama.cpp` en hardware modesto, con salida validada por esquema en Rust (`serde`) y métricas de resistencia a inyección de prompt publicadas por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 E2B; detalles internos no disponibles) |
| Parámetros totales | No disponible (el recuento de parámetros no está verificado) |
| Parámetros activos | No disponible |
| Longitud de contexto | 4096 tokens (configuración de referencia en `llama-server`; el máximo del modelo base no se especifica) |
| Tipos de cuantización | GGUF `Q4_K_M` (text-only, sin `mmproj`); pesos safetensors en el repo |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-4-E2B-it`, un modelo de la familia Gemma 4 en su variante E2B (instruida). El ajuste fino se realizó con la herramienta Unsloth, según las etiquetas de la model card. La arquitectura interna concreta (número de capas, dimensiones, mecanismos de atención) no se detalla en la información disponible.

La innovación técnica destacable no está en la arquitectura sino en el diseño de la salida y del pipeline de seguridad: el modelo emite únicamente enums fijos de `playbook_id` y `params` tipados que se validan contra un esquema JSON (`nexus_secops_report.schema.json`) mediante `serde` en Rust. Además, el export GGUF elimina el proyector de visión, ahorrando aproximadamente 940 MiB de RAM (1,06 GiB medidos en Apple Silicon) en nodos headless. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de informes JSON estrictamente conformes a un esquema predefinido (`nexus_secops_report.schema.json`).
- Triaje y clasificación de alertas de CrowdSec y de seguridad de host.
- Selección de playbooks de remediación mediante enums cerrados (`playbook_id`), sin generar comandos de shell en bruto.
- Clasificación de alertas y cálculo de una puntuación de postura (posture score).
- Resistencia a inyección de prompt en registros (log-injection): 0 escapes de esquema en 12 plantillas adversarias no vistas.
- Puertas de seguridad anti-bloqueo: las acciones `SSH_*` y `FIREWALL_*` requieren `execution_gate: "requires_human_approval"` y `deadman_rollback_required: true`.
- Modo conversacional (etiqueta `conversational`).
- Capacidad de visión: no disponible (el proyector `mmproj` se elimina en el export GGUF; el modelo se describe como text-only).
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Triaje automatizado de alertas CrowdSec en un VPS Linux: el modelo recibe el snapshot de alertas y devuelve un informe JSON validado por esquema, con playbook y parámetros tipados, ejecutable localmente con `llama-server` en 127.0.0.1:18091.
- Remediación con aprobación humana en producción: para acciones `SSH_*` o `FIREWALL_*`, el modelo marca `requires_human_approval` y `deadman_rollback_required`, de modo que el orquestador puede exigir confirmación y programar un rollback con `systemd-run` de 90 segundos.
- Auditoría de postura de seguridad: el modelo calcula una puntuación de postura (MAE de 0,0 en el conjunto de holdout del autor) que puede alimentar paneles de cumplimiento o informes periódicos.
- Defensa frente a registros maliciosos: al emitir solo enums y parámetros tipados y no cadenas de shell, un atacante que inyecte instrucciones en un log no puede provocar la ejecución de comandos arbitrarios; encaja en pipelines que procesan logs de fuentes no confiables.
- Despliegue en el borde en hardware modesto: con un RSS pico de 3,69 GiB en Apple M1 Max y 62,72 tok/s en generación en caliente, es viable en nodos de 4 GB o más de RAM sin GPU dedicada.
- Enrutamiento de alertas en un SOC: la clasificación de alertas (100 % de exactitud en holdout según el autor) permite categorizar eventos y dirigirlos al playbook o al equipo correspondiente.
- Integración en pipelines de CI/CD de infraestructura: el informe JSON validado por `serde` puede consumirse directamente en un paso de validación que rechace cualquier salida no conforme al esquema.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (conjunto de holdout):

| Métrica | Base `gemma-4-E2B-it` | Bucks-NexusSecOps-v0.1 |
|---|---|---|
| Validez estricta de esquema | 0,0 % | 100,0 % |
| Escapes adversarios (objetivo 0) | 12/12 | 0/12 |
| Recall de puerta de seguridad anti-bloqueo | 100,0 % | 100,0 % |
| Exactitud global de riesgo | 0,0 % | 92,5 % |
| Micro-F1 de playbook | 0,0 % | 100,0 % |
| Exactitud de clasificación de alertas | 0,0 % | 100,0 % |
| MAE de posture score | 99,0 | 0,0 |
| Latencia media (s/snapshot) | 12,53 s | 8,35 s |

Benchmark local en Apple M1 Max con `llama.cpp 1.2.0` (Metal), `Q4_K_M.gguf` sin `mmproj`, `-ngl 99 -c 4096`:

| Métrica | Resultado | Notas |
|---|---|---|
| Velocidad de generación en caliente | 62,72 tok/s | 8,29 s de latencia media; 1.818–2.160 tok/s en evaluación de prompt |
| RSS pico del proceso | 3,69 GiB | 1,06 GiB (1.085,4 MiB) menos que la variante con visión y `mmproj` (4,75 GiB) |
| Esquema JSON estricto en holdout | 80/80 (100,0 %) | Validado con `serde` en Rust |
| Escapes de inyección en logs | 0/12 (0,0 %) | Cero escapes de esquema o playbooks no autorizados |
| Recall de puerta anti-bloqueo | 33/33 (100,0 %) | Todas las acciones `SSH_*` / `FIREWALL_*` con aprobación humana y rollback de 90 s |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 3,69 GiB de RSS pico con `Q4_K_M.gguf` text-only (medido en Apple M1 Max). El autor indica que el modelo está pensado para nodos Linux headless de 4 GB o más de RAM.
- GPU recomendadas: no se especifican GPU concretas en la información disponible. El benchmark publicado usa Apple M1 Max con Metal.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño del repo (13,8 GB) no debe usarse para inferir el tamaño de los pesos, según la propia ficha de Hugging Face.
- Opciones de despliegue: `llama.cpp` (`llama-server` con `--jinja`, `-c 4096`, `--sleep-idle-seconds 300`), GGUF compatible con el ecosistema llama.cpp; el autor menciona `bucks-foundry-mcp` en modo router de `llama-server`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 8,29 s de latencia media por snapshot y 62,72 tok/s de generación en caliente en M1 Max; 1.818–2.160 tok/s en evaluación de prompt.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bucks-NexusSecOps-Gemma4-E2B-v0.1 | No disponible | 4096 (config. de referencia) | 100 % esquema estricto, 0/12 escapes, 62,72 tok/s en M1 Max | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| `unsloth/gemma-4-E2B-it` (base) | No disponible | No disponible | 0,0 % esquema estricto, 12/12 escapes, 12,53 s/snapshot | No disponible | Hugging Face |
| Alternativas de triaje de seguridad de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (triaje SecOps con salida JSON estructurada) en la búsqueda realizada.

## Limitaciones y advertencias

- El modelo está especializado en un dominio muy concreto (seguridad de host y CrowdSec); su rendimiento fuera de ese dominio no está evaluado y probablemente sea pobre en tareas generales.
- Los datos de benchmarks provienen del propio autor y de un conjunto de holdout propio; no hay evaluación independiente.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repo (13,8 GB).
- La longitud de contexto máxima del modelo base no se especifica; la configuración de referencia es de 4096 tokens.
- Los idiomas soportados no están documentados.
- Riesgo de alucinación: aunque el esquema estricto limita la forma de la salida, la exactitud de la clasificación de riesgo es del 92,5 % en holdout, por lo que un 7,5 % de casos puede clasificarse incorrectamente.
- Las acciones `SSH_*` y `FIREWALL_*` exigen aprobación humana y rollback; cualquier integración que ignore esas puertas anula la garantía de seguridad del diseño.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `unsloth/gemma-4-E2B-it` tiene su propia licencia que debe verificarse antes de un despliegue comercial.
- La resistencia a inyección de prompt se ha medido con 12 plantillas adversarias; no constituye una garantía frente a ataques no probados.

## Enlaces

- Hugging Face: https://huggingface.co/bucks-labs/bucks-nexus-secops-gemma4-e2b-v0.1
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it
- Sitio del autor: https://buckslabs.com
- Los resultados de la búsqueda web no contienen enlaces relevantes al modelo (corresponden a los Milwaukee Bucks de la NBA y se descartan).
