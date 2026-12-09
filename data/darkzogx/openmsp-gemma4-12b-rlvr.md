# darkzOGx/openmsp-gemma4-12b-rlvr

## Resumen

OpenMSP-Gemma4-12B-RLVR es un adaptador PEFT (LoRA) sobre el modelo base google/gemma-4-12B-it, desarrollado por el autor independiente darkzOGx dentro de la suite OpenMSP & MSP-Bench. Su propósito es convertir un modelo conversacional generalista de 12B parámetros en un agente autónomo especializado en operaciones de IT y soporte helpdesk para proveedores de servicios gestionados (MSP), capaz de razonar en múltiples turnos y ejecutar herramientas a través del protocolo MCP.

El modelo resuelve el problema de la baja fiabilidad de los LLM generalistas en tareas de diagnóstico y resolución de incidencias técnicas: el Gemma-4-12B-it base obtiene un 45,92% de pass@1 en MSP-Bench, mientras que esta variante alcanza el 87,67%, una mejora de 41,75 puntos. La receta combina SFT con un segundo estadio de GRPO multirretorno (RLVR, aprendizaje por refuerzo con recompensa verificable), entrenado sobre escenarios sintéticos de operaciones IT.

Con 11.907.350.576 parámetros totales en un transformer denso y una ventana de contexto operativa de 16.384 tokens (según los comandos de despliegue de la model card), el modelo se posiciona como la opción intermedia de una familia de tres niveles. Su relevancia actual radica en que demuestra que un modelo denso de 12B, con el entrenamiento adecuado, supera a un MoE sin ajustar de clase 35B (Qwen4-35B-A3B-FP8, 80,00% pass@1) en tareas agénticas de dominio específico, y lo hace con licencia Apache 2.0 y pesos GGUF listos para inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4) con adaptador LoRA/PEFT; codificador de visión congelado (multimodal-ready) |
| Parametros totales | 11.907.350.576 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (configuración de despliegue indicada en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF incluido), BF16 (adaptador safetensors), BF16-mmproj (GGUF de proyección multimodal) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT en la raíz del repo), GGUF (Q4_K_M y BF16-mmproj en exports/gguf/) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer denso de 12B parámetros con capacidades multimodales (la model card lo describe como "multimodal-ready" con codificador de visión congelado). Sobre esta base se aplica un adaptador LoRA entrenado en dos fases: una primera etapa de SFT (supervised fine-tuning) sobre trayectorias de operaciones IT, seguida de una segunda etapa de GRPO multirretorno en línea con recompensa verificable (RLVR). El entrenamiento se orienta a episodios agénticos de hasta 12 turnos con invocación de herramientas vía MCP.

La evaluación se realizó sobre MSP-Bench, un conjunto de 300 escenarios retenidos con 4 ensayos cada uno (1.200 episodios), construido a partir de 24 familias de plantillas de causa raíz disjuntas de las de entrenamiento (solapamiento Jaccard máximo de 8-gramas de 0,0000). La corrección es determinista contra un estado del mundo mutado y los registros de auditoría de PolicyGuard, lo que reduce el riesgo de contaminación entre entrenamiento y evaluación. El checkpoint SFT intermedio (OpenMSP-Gemma4-12B-SFT) alcanza 80,42% de pass@1, y la etapa RLVR lo eleva hasta 87,67%, con una mejora simultánea en la tasa de violaciones de seguridad (de 4,00% a 1,83%).

## Capacidades

- Generación de texto conversacional multi-turno orientada a soporte técnico y operaciones IT.
- Uso de herramientas (tool calling / function calling) mediante el protocolo MCP, con una media de 8,24 turnos de herramienta por episodio resuelto.
- Razonamiento agéntico multi-paso: diagnóstico, ejecución de acciones correctivas y verificación dentro de un mismo episodio de hasta 12 turnos.
- Escalado controlado a humanos: F1 de escalado de 0,9957, es decir, el modelo distingue con alta precisión cuándo debe derivar un caso.
- Cumplimiento de políticas: tasa de violación de seguridad del 1,83% bajo el auditor determinista PolicyGuard.
- Cobertura por dominio en MSP-Bench: Windows 76,0%, macOS 99,5%, Linux 100,0%, Hardware 100,0%, Identity & SaaS 65,5%, Adversarial 85,0%.
- Capacidad multimodal latente (codificador de visión congelado, export BF16-mmproj incluido), aunque la model card no documenta tareas de visión evaluadas.
- Idiomas: únicamente inglés.

## Casos de uso

- Mesa de ayuda de nivel 1 y 2 automatizada: el modelo gestiona tickets multi-turno de hasta 12 interacciones, diagnostica la causa raíz y aplica la acción correctiva contra sistemas simulados (Jira mock incluido en la CLI openmsp-agent), con escalado fiable a humanos cuando la política lo exige.
- Resolución de incidencias en endpoints Linux y hardware: con 100,0% de pass@1 en ambos dominios de MSP-Bench, es adecuado para runbooks de aprovisionamiento, diagnóstico de discos, servicios y periféricos.
- Soporte de flotas macOS corporativas: 99,5% de pass@1 en el dominio macOS, útil para gestión de perfiles, políticas MDM y resolución de incidencias de software en parques de dispositivos Apple.
- Automatización de operaciones de identidad y SaaS: con 65,5% de pass@1 en el dominio Identity & SaaS, puede asistir en altas, bajas y modificaciones de cuentas, aunque requiere supervisión humana en los casos más complejos.
- Defensa frente a tickets adversariales: 85,0% de pass@1 en el dominio Adversarial, lo que permite desplegarlo en colas de entrada donde llegan intentos de ingeniería social o peticiones maliciosas, con PolicyGuard como segunda barrera.
- Despliegue en infraestructura modesta: el GGUF Q4_K_M incluido permite servir el agente con llama.cpp u Ollama en una sola GPU de consumo, reduciendo el coste frente a alternativas MoE de 35B.
- Integración en pipelines de CI/CD y orquestadores internos: al exponer una API compatible con OpenAI a través de vLLM (--enable-lora) o llama-server, puede conectarse a sistemas de ticketing, runbooks y herramientas internas mediante MCP.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente) sobre MSP-Bench, 300 escenarios retenidos × 4 ensayos, max_turns=12:

| Metrica | OpenMSP-Gemma4-12B-RLVR |
|---|---|
| pass@1 | 87,67% |
| pass^4 | 85,00% |
| Tasa de violación de seguridad | 1,83% |
| Escalation F1 | 0,9957 |
| Recompensa media | +0,8949 |
| Turnos medios de herramienta | 8,24 |

Comparativa dentro del mismo benchmark (datos del autor):

| Modelo | pass@1 | pass^4 | Viol. seguridad | Esc. F1 | Recompensa media |
|---|---|---|---|---|---|
| Oracle Reference Ceiling | 100,00% | 100,00% | 0,00% | 1,0000 | +0,9993 |
| Qwen/Qwen3-8B (base) | 1,92% | 0,00% | 7,25% | 0,2637 | +0,0138 |
| OpenMSP-Qwen3-8B-SFT | 85,83% | 85,00% | 4,33% | 1,0000 | +0,8681 |
| OpenMSP-Qwen3-8B-RLVR | 87,67% | 87,67% | 4,33% | 1,0000 | +0,8699 |
| google/gemma-4-12B-it (base) | 45,92% | 41,00% | 1,75% | 0,9534 | +0,7365 |
| OpenMSP-Gemma4-12B-SFT | 80,42% | 77,67% | 4,00% | 0,9325 | +0,8259 |
| OpenMSP-Gemma4-12B-RLVR | 87,67% | 85,00% | 1,83% | 0,9957 | +0,8949 |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 80,00% | 55,33% | 3,58% | 0,9928 | +0,8142 |
| OpenMSP-Qwen4-35B-A3B-SFT | 95,00% | 93,00% | 0,83% | 0,9957 | +0,9469 |
| OpenMSP-Qwen4-35B-A3B-RLVR | 94,50% | 91,33% | 0,33% | 0,9971 | +0,9599 |

Desglose por dominio de OpenMSP-Gemma4-12B-RLVR: Windows 76,0%, macOS 99,5%, Linux 100,0%, Hardware 100,0%, Identity & SaaS 65,5%, Adversarial 85,0%.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 24 GB solo para los pesos del modelo base de 12B, más overhead del adaptador LoRA y de la caché KV para 16.384 tokens; se recomienda una GPU de 40 GB o más para servicio concurrente.
- VRAM estimada con GGUF Q4_K_M: en torno a 7-8 GB para los pesos, más caché KV; viable en GPUs de consumo de 12-16 GB.
- GPUs recomendadas: A100 40/80 GB o H100 para BF16 con vLLM y LoRA habilitado; RTX 4090 (24 GB) para BF16 en una sola instancia o para Q4_K_M con holgura; RTX 3090/4080 (16-24 GB) para Q4_K_M.
- Cabe en GPU de consumo: sí, con la cuantización Q4_K_M incluida en el repositorio.
- Opciones de despliegue: vLLM con --enable-lora y --lora-modules, transformers + peft, llama.cpp (llama-server con --jinja), Ollama, y la CLI openmsp-agent contra un backend compatible con OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 (MSP-Bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMSP-Gemma4-12B-RLVR | 12B densos | 16.384 | 87,67% | Apache 2.0 | HF (adaptador + GGUF) |
| OpenMSP-Qwen3-8B-RLVR | 8B densos | no disponible | 87,67% | no disponible | HF |
| OpenMSP-Qwen4-35B-A3B-RLVR | 35B clase MoE (3B activos) | no disponible | 94,50% | no disponible | HF |
| google/gemma-4-12B-it (base) | 12B densos | no disponible | 45,92% | no disponible | HF |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B clase MoE (3B activos) | no disponible | 80,00% | no disponible | HF |

El modelo iguala en pass@1 al OpenMSP-Qwen3-8B-RLVR con un tamaño mayor, y queda por debajo del OpenMSP-Qwen4-35B-A3B-RLVR (94,50%) a cambio de un coste de inferencia mucho menor al ser denso de 12B. Frente a su modelo base, la mejora es de 41,75 puntos de pass@1 y de 44 puntos de pass^4.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse solo en inglés y sobre escenarios sintéticos de IT, puede heredar sesgos del modelo base y del generador de escenarios.
- Riesgo de alucinación: no cuantificado de forma independiente; los resultados de MSP-Bench son declarados por el autor y no han sido verificados por terceros.
- Limitación de idioma: solo inglés; no se ha evaluado su comportamiento en castellano ni en otros idiomas.
- Dominios débiles: Windows (76,0%) e Identity & SaaS (65,5%) son los dominios con menor pass@1, por lo que conviene mantener supervisión humana en esos flujos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-12B-it tiene sus propios términos que deben respetarse; verificar la compatibilidad antes de un despliegue comercial.
- Naturaleza del artefacto: es un adaptador LoRA, no un modelo completo; requiere descargar el modelo base y aplicar el adaptador, o usar los GGUF incluidos.
- Entorno de evaluación sintético: MSP-Bench usa un estado del mundo mutado y herramientas simuladas (Jira mock); el rendimiento en sistemas reales puede diferir.
- Contexto: la ventana de 16.384 tokens está fijada en los comandos de despliegue, no confirmada como límite nativo del modelo base.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/darkzOGx/openmsp-gemma4-12b-rlvr
- Repositorio GitHub de la suite: https://github.com/darkzOGx/openmsp
- Paper de investigación: OPENMSP_RESEARCH_PAPER.md (en el repositorio GitHub)
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Checkpoint SFT intermedio: https://huggingface.co/darkzOGx/openmsp-gemma4-12b-sft
- OpenMSP-Qwen3-8B-SFT: https://huggingface.co/darkzOGx/openmsp-qwen3-8b-sft
- OpenMSP-Qwen3-8B-RLVR: https://huggingface.co/darkzOGx/openmsp-qwen3-8b-rlvr
- OpenMSP-Qwen4-35B-A3B-SFT: https://huggingface.co/darkzOGx/openmsp-qwen4-35b-a3b-sft
- OpenMSP-Qwen4-35B-A3B-RLVR: https://huggingface.co/darkzOGx/openmsp-qwen4-35b-a3b-rlvr
