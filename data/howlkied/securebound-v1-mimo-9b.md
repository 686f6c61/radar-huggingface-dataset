# howlkied/securebound-v1-mimo-9b

## Resumen

SecureBound v1 — MiMo-V2.6-Distill-Qwen-9B es una familia de 9 adaptadores LoRA orientados a operaciones de seguridad (SecOps) sobre el modelo base XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario howlkied bajo licencia MIT. Su objetivo es dotar de interpretación local de telemetría de seguridad a un appliance on-premise que se ejecuta sobre Raspberry Pi 5 o mini-PC, sin depender de la nube, integrando herramientas como nmap, Nuclei, enum4linux-ng, Wazuh y Suricata.

Cada adaptador cubre una tarea concreta: triaje de alertas Wazuh, explicación de alertas Suricata, inventariado de activos, análisis de parches y CVE, priorización de remediación, generación de reglas de detección, cumplimiento (SCA/CIS), redacción de informes y preguntas en lenguaje natural sobre los datos del appliance. Los adaptadores se distribuyen tanto como LoRA PEFT en safetensors (r=16, α=32) como en cuantizaciones GGUF Q3_K_M (~4,6 GB) y Q4_K_M (~5,6 GB) pensadas para equipos con 8–16 GB de RAM.

La relevancia de la propuesta radica en su enfoque de despliegue en el borde para un SOC doméstico o de pequeña oficina: modelos de 9B cuantizados que caben en un Raspberry Pi y producen salidas JSON estructuradas y verificables, con evaluación publicada sobre conjuntos de validación propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores LoRA sobre modelo base (MiMo-V2.6-Distill-Qwen-9B) |
| Parametros totales | 9B (modelo base); parametros LoRA: r=16, α=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | Q3_K_M (~4,6 GB), Q4_K_M (~5,6 GB), LoRA PEFT en safetensors |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (LoRA PEFT) y GGUF |

## Arquitectura y entrenamiento

La familia se construye mediante fine-tuning con LoRA (r=16, α=32, dropout 0, proyecciones de atención y MLP, 3 épocas, secuencia 2048, learning rate 2e-4) sobre el modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B. Cada uno de los 9 adaptadores especializa el modelo en un contrato de salida distinto, desde triaje de alertas hasta generación de reglas XML de Wazuh o firmas de Suricata. El entrenamiento se realizó con Unsloth sobre 2× RTX 3060 de 12 GB; posteriormente los pesos se fusionaron a 16 bits y se cuantizaron a Q3_K_M y Q4_K_M.

Los datos de entrenamiento son sintéticos, generados por profesor para alertas, salidas de escáneres e informes de redes domésticas y de pequeña oficina, con aproximadamente 350 ejemplos por tarea y sin datos de clientes. No se reporta el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Triaje de alertas Wazuh: conversión de JSON de alerta a JSON de triaje con veredicto, severidad, mapeo MITRE, explicación y acción recomendada.
- Explicación de alertas Suricata: interpretación de eve.json con probabilidad de falso positivo y sugerencias de ajuste de firma.
- Inventariado de activos: estructuración de salidas de nmap o escáneres en registros con clase de dispositivo, fabricante, rol, puertos y riesgo.
- Análisis de parches: identificación de CVE conocidas a partir de software y versión, evaluación de urgencia y acción de remediación.
- Priorización de remediación: ordenación razonada de hosts con software y roles.
- Generación de detección: creación de reglas XML de Wazuh o firmas de Suricata con justificación.
- Cumplimiento: interpretación de hallazgos SCA/CIS en JSON con estado, riesgo y acción.
- Redacción de informes: conversión de hechos semanales en prosa de sección de informe.
- Chat sobre el appliance: respuestas ancladas en lenguaje natural a preguntas sobre datos del equipo.
- Todos los adaptadores producen salidas JSON con esquema validado en la evaluación publicada.

## Casos de uso

- SOC doméstico o de pequeña oficina con despliegue on-premise: ejecución de llama-server con el adaptador Wazuh en Raspberry Pi 5 de 16 GB y triaje automatizado de alertas sin salida a la nube.
- Enriquecimiento de alertas Suricata: integración en una tubería que consume eve.json y genera explicaciones de firma y avisos de falsos positivos para el analista.
- Inventariado continuo de la red local: procesado de salidas de nmap y enum4linux-ng para mantener una ficha estructurada de cada dispositivo.
- Gestión de vulnerabilidades en pymes: análisis de parches a partir de inventario de software y priorización razonada de hosts con mayor riesgo.
- Generación y mantenimiento de detecciones: creación asistida de reglas XML de Wazuh o firmas de Suricata a partir de una descripción de amenaza.
- Auditoría de cumplimiento CIS: transformación de hallazgos SCA en informes JSON con explicación de impacto y acción recomendada.
- Asistente conversacional interno: cuadro de mando con chat en lenguaje natural sobre datos del appliance, con respuestas ancladas en los datos disponibles.
- Informes periódicos: automatización de la redacción de secciones semanales a partir de hechos estructurados.

## Benchmarks y rendimiento

Evaluación publicada por el autor sobre conjuntos de validación de la primera ola (n=25 por tarea):

| Adaptador | JSON válido | Esquema correcto | Coincidencia de campos | Alucinación |
|---|---|---|---|---|
| compliance | 100 % | 100 % | 70 % | 0 % |
| detection | 100 % | 100 % | 90 % | 36 % |
| prioritize | 100 % | 100 % | 0 % (justificación libre; esquema válido) | 0 % |
| report | 100 % | 100 % | 100 % | 0 % |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q3_K_M ~4,6 GB y Q4_K_M ~5,6 GB de memoria para los pesos; con contexto de 2048 tokens se recomienda margen adicional de 1–2 GB.
- GPU recomendadas: no especificadas por el autor; el entrenamiento se realizó sobre 2× RTX 3060 de 12 GB. Un appliance con 24 GB o más GPU puede usar la línea sucesora Qwen4-35B-A3B.
- Consumer GPU: los pesos Q3_K_M y Q4_K_M están dimensionados para equipos con 8–16 GB de RAM en Raspberry Pi 5 / mini-PC, lo que permite su ejecución en GPUs de gama media tipo RTX 3060.
- Opciones de despliegue: llama.cpp (llama-server con -c 2048), formato GGUF para cuantizaciones; LoRA PEFT en safetensors para integración con cargadores compatibles.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SecureBound v1 MiMo-V2.6-Distill-Qwen-9B | 9B + 9 LoRA | 2048 | SecOps on-premise | MIT | Hugging Face (howlkied) |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9B | no disponible | Base generalista | MIT | Hugging Face |
| SecureBound Qwen4-35B-A3B (sucesor) | 35B-A3B | no disponible | SecOps on-premise | no disponible | Hugging Face (howlkied) |

## Limitaciones y advertencias

- Los datos de entrenamiento son sintéticos (~350 ejemplos por tarea); es necesario validar el comportamiento en la red propia antes de confiar en él.
- Cada adaptador tiene un contrato de salida distinto: se recomienda usar un solo adaptador por petición y enrutar de forma determinista en función de la tarea.
- El adaptador de detección muestra un 36 % de alucinación en su conjunto de validación, por lo que conviene revisión humana antes de aplicar reglas o firmas en producción.
- El adaptador de priorización no coincide en la justificación libre con la referencia aunque mantenga el esquema válido.
- La longitud de contexto de 2048 tokens limita el tamaño de las entradas de alerta, informes o inventarios.
- No se especifican los idiomas soportados; aunque el modelo base proviene de una familia multilingüe, la ficha no lo confirma.
- La licencia MIT del modelo no implica garantía sobre la idoneidad para uso comercial en entornos regulados; los adaptadores están marcados como superseded por la línea Qwen4-35B-A3B para máquinas con GPU de 24 GB o más.

## Enlaces

- Hugging Face: https://huggingface.co/howlkied/securebound-v1-mimo-9b
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Sucesor: https://huggingface.co/howlkied/securebound-qwen4-35b-a3b-adapters
