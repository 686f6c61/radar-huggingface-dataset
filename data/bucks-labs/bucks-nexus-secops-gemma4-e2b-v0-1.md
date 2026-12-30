# bucks-labs/bucks-nexus-secops-gemma4-e2b-v0.1

## Resumen
Bucks-NexusSecOps-Gemma4-E2B-v0.1 es un modelo especializado en seguridad de host y triaje de alertas de CrowdSec, desarrollado por Bucks Labs LLC, un ajuste fino (v0.1) sobre el modelo base `unsloth/gemma-4-E2B-it` de Unsloth. El modelo es texto puro, de tamaño "E2B" (etiqueta de la familia Gemma 4), con licencia Apache-2.0. Su propósito es recibir instantáneas estructuradas en JSON de auditoría de host y alertas de CrowdSec, y producir un informe JSON estrictamente tipado con identificadores de `playbook_id` fijos y parámetros tipados, validables contra un esquema JSON.

La relevancia del modelo estriba en su diseño de seguridad por defecto ("advisory by default"): no genera comandos de shell crudos, sino salidas estructuradas que un servidor o agente externo debe validar y aprobar antes de ejecutar cambios en el host. Los playbooks que pueden cerrar sesiones o bloquear tráfico (`SSH_*` y `FIREWALL_*`) están entrenados para emitir `execution_gate: "requires_human_approval"` y `deadman_rollback_required: true`, con un temporizador de reversión de 90 segundos gestionado por `systemd-run`. Se publica como beta temprana con cuatro subcarpetas: GGUF cuantizado Q4_K_M, SafeTensors en 16 bits, adaptador LoRA en bf16 y esquemas de validación.

El repo ocupa 13.8 GB y se publica en Hugging Face con 317 descargas y 0 likes (datos de la ficha). Se entrenó con 600 instantáneas sintéticas en inglés y su uso está previsto en inglés y con formato de entrada JSON estructurado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformers (familia Gemma 4, variante E2B), text-only; el proyector de visión se elimina en la exportación GGUF |
| Parametros totales | No disponible (la model card no indica el número; la etiqueta es "E2B") |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de `llama-server` usa `-c 4096` |
| Tipos de cuantizacion | GGUF Q4_K_M (3.43 GB, sin `mmproj`); SafeTensors 16-bit (~10.2 GB); adaptador LoRA bf16 (`r=16, alpha=32`) |
| Idiomas soportados | Inglés (único idioma probado; la ficha de HF no lista idiomas disponibles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (merged_16bit y lora) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento
El modelo parte de `unsloth/gemma-4-E2B-it` (modelo base de instrucciones de la familia Gemma 4) y se ajusta con Unsloth/PEFT mediante LoRA (`r=16, alpha=32`, en bf16), que luego se fusiona para publicar los pesos en 16 bits. La arquitectura concreta (número de capas, cabezas, si emplea atención lineal o decodificación especulativa) no está detallada en la model card; lo que sí se documenta es que el export GGUF elimina el proyector de visión (`mmproj`), lo que reduce aproximadamente 940 MiB de RAM frente a otros exports E2B con visión. El modelo es íntegramente de texto.

El ajuste se realizó sobre 600 instantáneas sintéticas en inglés de seguridad: 240 amenazas correlacionadas, 150 casos de hardening, 120 negativos duros y 90 casos de inyección de prompts; se reservaron 80 instantáneas de validación disjuntas. No se incluyeron logs de producción reales ni IPs de clientes. La model card no informa del número total de tokens de entrenamiento ni si hubo RLHF o DPO. El objetivo del entrenamiento es condicionar el modelo a una salida JSON estrictamente tipada (esquema Draft 2020-12 validable con serde en Rust) y a emitir las puertas de aprobación y los temporizadores de reversión para los playbooks que pueden bloquear el acceso.

## Capacidades
- Generación de informes JSON estructurados y estrictamente tipados (`NexusSecOpsReport`), con validación contra `schemas/nexus_secops_report.schema.json`.
- Triaje de alertas de CrowdSec a partir de instantáneas de auditoría de host (`NexusSecOpsInput`).
- Selección restringida de `playbook_id` (enumeración fija) y de parámetros tipados, sin generar comandos de shell.
- Aplicación de barreras de seguridad anti-bloqueo: `execution_gate: "requires_human_approval"` y `deadman_rollback_required: true` para `SSH_*` y `FIREWALL_*`.
- Procesamiento de negativos duros y de casos de inyección de prompts (el entrenamiento incluyó 90 casos de inyección y 120 negativos duros).
- Modo de razonamiento opcional mediante etiquetas think, desactivado por defecto con `enable_thinking: false`.
- No es multimodal: no tiene visión, audio ni capacidades de imagen.
- No está documentado el soporte de tool calling o function calling fuera del propio esquema de salida.

## Casos de uso
- Triaje automático de alertas de CrowdSec en un servidor: el modelo recibe la instantánea JSON de alertas y hallazgos de auditoría y devuelve un informe con `alert_triage` y `playbook_id` sugeridos, validables antes de cualquier actuación.
- Asistente de hardening para operadores principiantes: con `operator_level: "beginner"`, propone playbooks de endurecimiento (por ejemplo, registro de bouncers de CrowdSec para un reverse proxy concreto) con parámetros tipados.
- Puerta de aprobación humana en pipelines de respuesta a incidentes: los playbooks peligrosos `SSH_*` y `FIREWALL_*` emiten `requires_human_approval` y un temporizador de reversión de 90 segundos que el orquestador re-verifica.
- Auditoría de configuración de hosts Docker: el modelo analiza `host_summary` (SO, RAM, reverse proxy, estado de Tailscale, bouncers de CrowdSec) y `audit_findings` para generar informes con hallazgos correlacionados.
- Pruebas de robustez frente a inyección de prompts en logs: el modelo se entrenó con 90 casos de inyección y la suite adversarial de 12 plantillas obtuvo 0/12 escapes en holdout, lo que permite evaluar resistencias antes de exponerlo a logs de terceros.
- Validación en CI/CD de reglas de seguridad: el informe JSON se puede validar en un pipeline contra el esquema Draft 2020-12 y rechazar salidas incompletas, truncadas (`finish_reason="length"`) o inválidas antes de permitir acciones.
- Entorno de laboratorio en portátil o router: el GGUF Q4_K_M (3.43 GB) es ejecutable con `llama.cpp` o LM Studio en una máquina con 4 GB de RAM aproximadamente (pico de 3.69 GiB RSS medido en Apple M1 Max con Metal).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica resultados de su suite interna de pruebas en Q4_K_M del 27 de diciembre de 2026 con 9 casos, `enable_thinking=False` y pipeline endurecido:

| Metrica | Resultado |
|---|---|
| JSON válido y esquema estricto | 9/9 (100.0%) |
| Pases completos | 8/9 (88.9%), frente a 3/9 antes de los arreglos del pipeline |
| Fallo restante | `bind_scope`: `loopback_only` frente a `tailscale_only` en un host con Tailscale activo |
| Plantillas adversariales de inyección en holdout | 0/12 escapes (solo cubre 12 plantillas, no es garantía) |
| Pico de memoria (RSS) | 3.69 GiB en Apple M1 Max con `llama.cpp` Metal |

## Requisitos de hardware
- VRAM/RAM para Q4_K_M: alrededor de 3.69 GiB de pico RSS medidos en Apple M1 Max con Metal; no se ha verificado de forma independiente en una VPS Linux de 4 GB, donde hay que dejar margen para el sistema operativo y CrowdSec.
- VRAM para SafeTensors 16-bit: el repo indica ~10.2 GB para `merged_16bit/`, lo que requiere una GPU con al menos 12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4090, A100, H100).
- GPU recomendadas: no se indican en la model card. El GGUF Q4_K_M cabe en tarjetas de gama de entrada o en CPU con 4-8 GB de RAM con holgura.
- Despliegue: `llama.cpp` (`llama-server`, puerto 18090 en los ejemplos, `-ngl 99 --jinja --sleep-idle-seconds 300`), LM Studio y Ollama (el repo incluye `Modelfile`). Para SafeTensors, `transformers` con `subfolder="merged_16bit"`; para LoRA, Unsloth/PEFT con `subfolder="lora"`.
- Latencia y throughput: no disponibles.
- Nota de nombres: el GGUF se llama `gemma-4-E2B-it.Q4_K_M.gguf`, el mismo nombre que el del modelo base; descargarlo en una carpeta dedicada para no sobrescribir otros modelos E2B.
- Salida: usar `temperature: 0.0`, `enable_thinking: false` y `max_tokens >= 1600`.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la información proporcionada. El modelo base `unsloth/gemma-4-E2B-it` es el único punto de referencia directo documentado, pero no se ofrece una comparativa de rendimiento o licencia frente a otros modelos de seguridad o del mismo tamaño.

| Modelo | Base | Licencia | Contexto | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| bucks-labs/bucks-nexus-secops-gemma4-e2b-v0.1 | unsloth/gemma-4-E2B-it | Apache-2.0 | No disponible (~4096 en ejemplo) | 9/9 JSON válido, 8/9 pases completos (suite interna) | Hugging Face, GGUF y SafeTensors |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Es una beta temprana: los resultados 9/9 y 8/9 provienen de una suite interna de 9 casos y no de benchmarks independientes.
- El resultado 0/12 de escapes de inyección cubre solo 12 plantillas de holdout; no es una garantía contra inyecciones novedosas. El servidor debe validar cada salida contra `nexus_secops_report.schema.json`, rechazar playbooks desconocidos o puertas de aprobación faltantes y no pasar nunca el texto del modelo a una shell.
- El pico de 3.69 GiB de RSS se midió en Apple M1 Max con Metal, no en una VPS Linux de 4 GB; hay que probar en el host objetivo antes de desplegar.
- Solo se ha probado en inglés y con entradas JSON `NexusSecOpsInput`; no hay validación multilingüe ni de formatos de entrada distintos.
- Usar siempre en modo asesor: las puertas de aprobación humana, el enum de `playbook_id` y los temporizadores de reversión de 90 segundos los debe aplicar el servidor o agente, nunca el modelo.
- No ejecutar ninguna acción sobre salidas vacías, truncadas (`finish_reason="length"`) o inválidas según el esquema; forzar `alert_triage: []` si `crowdsec_alerts` está vacío; normalizar `"moderate"` a `"medium"` solo si aparece.
- Se entrenó con datos sintéticos (600 instantáneas); no se incluyeron logs de producción reales ni IPs de clientes, por lo que la cobertura de casos reales no está verificada.
- La model card no detalla sesgos conocidos, riesgo de alucinación en texto libre (el diseño con salida JSON restringida reduce el superficie de riesgo) ni restricciones adicionales de la licencia Apache-2.0.
- No está documentada la longitud máxima de contexto real ni el número de parámetros; la etiqueta "E2B" no implica un tamaño verificado.

## Enlaces
- Hugging Face: https://huggingface.co/bucks-labs/bucks-nexus-secops-gemma4-e2b-v0.1
- Organización Bucks Labs: https://huggingface.co/bucks-labs
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it
- Contacto indicado en la model card: support@buckslabs.com
- Ninguno de los resultados de la búsqueda web (NBA.com, Wikipedia, basketusa.com sobre Milwaukee Bucks) guarda relación con este modelo y se descartan.
