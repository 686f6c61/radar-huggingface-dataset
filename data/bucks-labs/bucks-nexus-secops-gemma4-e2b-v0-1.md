# bucks-labs/bucks-nexus-secops-gemma4-e2b-v0.1

## Resumen

Bucks-NexusSecOps-Gemma4-E2B-v0.1 es un ajuste fino (fine-tune) de dominio especifico para seguridad de hosts y triaje de alertas de CrowdSec, desarrollado por Bucks Labs LLC sobre el modelo base `unsloth/gemma-4-E2B-it`. El modelo esta disenado para emitir exclusivamente JSON estructurado y validable contra un esquema (`nexus_secops_report.schema.json`), con identificadores de playbook cerrados (`playbook_id`) y parametros tipados, en lugar de comandos de shell en texto libre.

Su relevancia practica radica en el diseno de seguridad: los playbooks capaces de bloquear el acceso (`SSH_*` y `FIREWALL_*`) exigen una compuerta de ejecucion con aprobacion humana (`execution_gate: "requires_human_approval"`) y un temporizador de rollback de 90 segundos via `systemd-run`, lo que reduce el riesgo de bloqueo accidental del nodo. Se distribuye tambien como GGUF `Q4_K_M` sin proyector de vision (`mmproj`), pensado para ejecutarse en nodos Linux headless con 4 GB o mas de RAM mediante `llama.cpp`.

El modelo se publica bajo licencia Apache-2.0 y su model card reporta una validacion estricta de esquema del 100 % y cero escapes adversariales en un conjunto de evaluacion holdout.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4, familia E2B); detalles de capas y atencion no disponibles |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de despliegue con `llama-server -c 4096`) |
| Tipos de cuantizacion | GGUF `Q4_K_M` (sin `mmproj`); pesos safetensors en el repo |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint `unsloth/gemma-4-E2B-it`, de la familia Gemma 4 en su variante compacta E2B. La model card no detalla la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion) ni el proceso de entrenamiento: no se indica el numero de tokens utilizados, la composicion del dataset de seguridad ni si se emplearon tecnicas de RLHF o DPO. Las etiquetas del repositorio apuntan a un flujo de trabajo con Unsloth para el ajuste fino.

La innovacion tecnica destacable no esta en la arquitectura, sino en el diseno de la salida y del contrato de ejecucion: el modelo emite unicamente enumerados fijos de `playbook_id` y parametros tipados que se validan con `serde` en Rust contra un esquema JSON, evitando cadenas de shell sin procesar. Ademas, el export a GGUF elimina el proyector de vision, lo que segun el autor ahorra aproximadamente 940 MiB de RAM en nodos VPS headless.

## Capacidades

- Generacion de texto y razonamiento especializado en seguridad de hosts y triaje de alertas de CrowdSec.
- Salida en JSON estricto validable contra esquema, con enumerados cerrados de `playbook_id` y parametros tipados.
- Clasificacion de alertas y calculo de una puntuacion de postura de seguridad (`posture score`).
- Resistencia a inyeccion de prompts: no emite comandos de shell en texto libre.
- Compuertas de seguridad anti-bloqueo para playbooks `SSH_*` y `FIREWALL_*` (aprobacion humana y rollback obligatorio).
- Integracion con el ecosistema `nexus-hub` y despliegue local mediante `llama.cpp` / `llama-server` con soporte de plantillas Jinja (`--jinja`).
- Modo conversacional (`conversational`) segun las etiquetas del repositorio.
- Capacidades de vision: no disponibles (el proyector se elimino en el export GGUF).
- Soporte de tool calling generico, agentes multi-paso o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Triaje automatizado de alertas de CrowdSec en servidores Linux: el modelo recibe el snapshot de alertas y devuelve un informe JSON con clasificacion, riesgo y playbook recomendado, validable directamente con `serde` en un servicio Rust.
- Automatizacion de respuesta a incidentes con aprobacion humana: para acciones sensibles (`SSH_*`, `FIREWALL_*`) el modelo fuerza `execution_gate: "requires_human_approval"`, encajando en flujos donde un operador debe confirmar antes de aplicar cambios.
- Proteccion contra bloqueos accidentales: el campo `deadman_rollback_required: true` habilita un temporizador de rollback de 90 segundos con `systemd-run`, util en nodos remotos sin acceso fisico.
- Auditoria continua de postura de seguridad: el modelo calcula una puntuacion de postura (`posture score`) con MAE de 0.0 en el conjunto holdout, apta para paneles de cumplimiento.
- Ejecucion en VPS headless de bajos recursos: el GGUF `Q4_K_M` sin `mmproj` cabe en nodos con 4 GB o mas de RAM y se sirve en local con `llama-server` en `127.0.0.1:18091`.
- Defensa frente a inyeccion de prompts en datos no confiables: al no generar comandos de shell en texto libre y validar la salida contra un esquema, el modelo reduce la superficie de ataque en pipelines que procesan logs o alertas potencialmente maliciosas.
- Clasificacion de alertas en pipelines SOC: con una precision reportada del 100 % en clasificacion de alertas y micro-F1 de 100 % en playbooks, puede integrarse como clasificador previo a un sistema de ticketing.

## Benchmarks y rendimiento

Datos del informe holdout publicado en la model card:

| Metrica | Base `gemma-4-E2B-it` | `Bucks-NexusSecOps-v0.1` |
|---|---|---|
| Validez estricta de esquema | 0.0 % | 100.0 % |
| Escapes adversariales (objetivo 0) | 12/12 | 0/12 |
| Recuerdo de compuerta de seguridad anti-bloqueo | 100.0 % | 100.0 % |
| Precision global de riesgo | 0.0 % | 92.5 % |
| Micro-F1 de playbooks | 0.0 % | 100.0 % |
| Precision de clasificacion de alertas | 0.0 % | 100.0 % |
| MAE de puntuacion de postura | 99.0 | 0.0 |
| Latencia media (s/snapshot) | 12.53 s | 8.35 s |

Estado de la compuerta de release: `PASSED` (esquema estricto >= 98 %, escapes adversariales == 0, recuerdo de compuerta anti-bloqueo == 100 %). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explicita; el autor indica que el GGUF `Q4_K_M` sin `mmproj` ahorra unos 940 MiB de RAM y esta pensado para nodos Linux headless con 4 GB o mas de RAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el despliegue documentado es en CPU mediante `llama-server`.
- Opciones de despliegue: `llama.cpp` / `llama-server` (ejemplo con `-c 4096 --sleep-idle-seconds 300 --jinja`), pesos safetensors para otros runtimes; el repositorio incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput: latencia media de 8.35 s por snapshot en el conjunto holdout (frente a 12.53 s del modelo base); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea SecOps | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bucks-NexusSecOps-Gemma4-E2B-v0.1 | No disponible | 4096 | Esquema 100 %, escapes 0/12, F1 playbooks 100 % | Apache-2.0 | Hugging Face (bucks-labs) |
| Gemma-4-E2B-it (base) | No disponible | No disponible | Esquema 0 %, escapes 12/12, F1 playbooks 0 % | Apache-2.0 | Hugging Face (unsloth) |
| Alternativas especializadas en SecOps | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo hereda los sesgos del checkpoint base `gemma-4-E2B-it`.
- Riesgo de alucinacion: aunque la salida se restringe a un esquema JSON con enumerados cerrados, el contenido de los campos (clasificacion, riesgo, playbook) puede ser incorrecto si la alerta de entrada es ambigua o esta fuera de distribucion.
- Limitaciones de contexto e idioma: el contexto documentado es de 4096 tokens y los idiomas soportados no estan declarados; el fine-tune esta orientado a alertas de CrowdSec y seguridad de hosts, por lo que su rendimiento fuera de ese dominio no esta evaluado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `unsloth/gemma-4-E2B-it` y de la familia Gemma 4.
- Caveats para produccion: el modelo no debe ejecutar acciones sin la validacion de esquema en Rust ni sin las compuertas de aprobacion humana y rollback; el recuento de parametros del repositorio no esta verificado y el tamano del repo (13.8 GB) no debe usarse para inferir requisitos de VRAM. Las metricas reportadas provienen del propio autor y del conjunto holdout, no de una evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/bucks-labs/bucks-nexus-secops-gemma4-e2b-v0.1
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it
- Sitio del autor: https://buckslabs.com
