# jamesarslan/Qwen4-35B-A3B-FreeHand-LoRA

## Resumen

Qwen4-35B-A3B-FreeHand-LoRA es un adaptador LoRA (PEFT) publicado por el usuario jamesarslan sobre el modelo base Qwen/Qwen4-35B-A3B, una arquitectura MoE de Qwen con 35.000 millones de parámetros totales y 3.000 millones activos. El adaptador no modifica el modelo base: se distribuye como pesos PEFT (safetensors) y como LoRA fusionado en GGUF de 108,42 MB, con 310 tensores y rango r=32, alpha=64. Su propósito es especializar el modelo para operar dentro de microsoft/FreeHand, un arnés de agente de código minimalista basado únicamente en bash y con edición automática del contexto mediante transcript.json.

El adaptador se entrenó con una técnica que el autor denomina Dual-Anchor RLVR: ancla el razonamiento sano (etiquetas think) a un agente congelado denominado Pi-Agent v3.0, ancla las salvaguardas STEM y de código al modelo base original y aplica DPOP (con variantes Action-Only y Selective Bounded-Think) exclusivamente sobre trayectorias reales ejecutadas en FreeHand. El resultado declarado es una reducción del 54% en tokens de salida, una mejora del 29,2% en la tasa de éxito interactiva (≤30 s) y una aceleración de 2,16× en tiempo total de ejecución, sin degradación medible en las 762 tareas de salvaguarda STEM/código evaluadas.

La relevancia del modelo es doble: por un lado, demuestra que un adaptador de bajo rango puede transformar el comportamiento de un MoE grande en un dominio de agente muy concreto sin reentrenar el modelo base; por otro, valida la estrategia de heredar las optimizaciones de decodificación especulativa (MTP) del modelo base, alcanzando 222,2 t/s en una RTX 5090. La ficha se basa exclusivamente en la model card y los metadatos de Hugging Face; los datos no publicados se indican como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B; 310 tensores, r=32, alpha=64 |
| Parámetros totales | 54.190.080 (adaptador); modelo base: 35B (3B activos, MoE) |
| Parámetros activos | 3B (modelo base, MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen4-35B-A3B no se detalla en la información proporcionada) |
| Tipos de cuantización | GGUF UD-IQ4_XS (protocolo de evaluación); LoRA fusionado en F16 GGUF |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (LoRA fusionado y modelo cuantizado) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de 310 tensores con r=32 y alpha=64 que se aplica exclusivamente sobre proyecciones de atención siempre activas, proyecciones del SSM Gated DeltaNet y proyecciones MLP de expertos compartidos, distribuidas por capas. Esta selectividad es deliberada: al no tocar los expertos enrutados, el adaptador preserva el comportamiento del modelo base fuera del dominio del agente y hereda sin reentrenamiento las optimizaciones de decodificación especulativa (MTP) publicadas por Qwen el 7 de diciembre, que según el autor aportan 222,2 t/s en RTX 5090 (+44,4% frente a la versión sin MTP).

El entrenamiento combina tres componentes: RLVR con doble anclaje (el razonamiento se ancla a Pi-Agent v3.0 congelado y las salvaguardas STEM/código al modelo base original), DPOP en modalidad Action-Only y Selective Bounded-Think, y un conjunto de trayectorias reales ejecutadas en FreeHand 0.1.3. La evaluación se realizó con llama.cpp b13043, cuantización UD-IQ4_XS, decodificación especulativa con --spec-draft-n-max 3 y --effort low, sobre tres semillas (42, 137, 2026). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni los hiperparámetros de RLVR/DPOP.

## Capacidades

- Generación de texto y razonamiento con etiquetas think, anclado a un agente de referencia para mantener coherencia en cadenas largas.
- Ejecución de tareas de agente de código mediante bash: creación, edición y poda de contexto a través de transcript.json.
- Tool calling y function calling, con mejora medida en las 7/7 splits de BFCL v3 (87,69% agregado frente a 74,56% del base).
- Razonamiento multi-paso y multi-turno en entornos de agente con hasta 5,86 turnos de media y 5,14 llamadas bash por tarea.
- Capacidades STEM y de código preservadas: HumanEval+ 87,80%, MBPP+ 78,50%, MATH-500 78,50%, GPQA-Diamond 69,70% (sin degradación estadísticamente significativa).
- Soporte de decodificación especulativa MTP heredado del modelo base, con 222,2 t/s en RTX 5090.
- Capacidades multilingües limitadas al inglés según la model card (idioma declarado: en).
- Poda de contexto y gestión de logs ruidosos en tareas de concurrencia y daemon (evaluado en el conjunto stress8).

## Casos de uso

- Agente de código autónomo en CI/CD: el adaptador permite que FreeHand ejecute tareas de reparación de tests, refactorización y generación de parches en pipelines, con 2,16× menos tiempo de pared y 2,19× menos tokens de salida que el modelo base, lo que reduce el coste por ejecución en entornos de integración continua.
- Automatización de tareas de shell y administración de sistemas: el modelo puede encadenar llamadas bash para inspeccionar logs, podar contexto y ejecutar comandos correctivos, con una tasa de éxito del 100% en las 12 tareas nativas de FreeHand y 3× menos timeouts.
- Asistente interactivo de desarrollo con latencia estricta: para sesiones con SLA de 30 segundos, el adaptador alcanza un 81,3% de éxito frente al 52,1% del base, lo que lo hace adecuado para autocompletado de tareas y corrección rápida en IDE.
- Procesamiento de logs ruidosos y diagnóstico de incidencias: en el conjunto stress8 (poda de logs ruidosos, concurrencia y daemon), el adaptador obtiene el mejor resultado de poda (17 ediciones de contexto) y 2,00× menos tiempo total, útil para herramientas de observabilidad que resumen y filtran salidas extensas.
- Orquestación de herramientas con múltiples llamadas paralelas: la mejora de +30 puntos en BFCL_v3_parallel (94,50% frente a 64,50%) lo hace apto para asistentes que deben invocar varias APIs en paralelo, como agregadores de datos o automatizaciones de back-office.
- Evaluación y benchmarking de agentes: al estar empaquetado como LoRA PEFT y GGUF, sirve como referencia reproducible para comparar arneses de agente (FreeHand frente a Pi-Agent) con pruebas McNemar pareadas y datos por ítem incluidos en verification/.
- Despliegue en hardware de consumo: con cuantización UD-IQ4_XS y MTP, el modelo cabe en una RTX 5090 y permite prototipar agentes de código en estaciones de trabajo sin clúster.

## Benchmarks y rendimiento

Evaluación pareada a 3 semillas (42, 137, 2026) sobre all32 (N=96 ejecuciones por modelo) y all40 (N=120), con llama.cpp b13043, UD-IQ4_XS y --effort low:

| Métrica | Base Qwen4-35B-A3B | FreeHand-LoRA | Delta |
|---|---:|---:|---:|
| all32 clean pass (N=96) | 29,67 ± 2,08 | 30,00 ± 0,00 | 3× menos timeouts |
| FreeHand native12 (N=36) | 11,33/12 (94,4%) | 12,00/12 (100%) | +5,6% |
| all32 pass ≤15 s | 18,8% | 63,5% | +44,8% |
| all32 pass ≤30 s | 52,1% | 81,3% | +29,2% (p=2,46e-7) |
| all32 pass ≤60 s | 70,8% | 86,5% | +15,6% (p=0,0026) |
| all32 tiempo total (32 tareas) | 1.633,7 s | 757,6 s | 2,16× más rápido (p=3,26e-19) |
| all32 tokens de salida | 271.679 | 124.131 | 2,19× menos (p=3,21e-16) |
| all32 turnos / llamadas bash | 10,33 / 10,94 | 5,86 / 5,14 | 1,76× / 2,13× menos |
| all40 (N=120) ≤30 s / pared / ctx_edits | 50,8% / 2.156 s / 15 | 77,5% / 1.079 s / 17 | 2,00× más rápido (p=3,52e-21) |

Certificación pública sobre 3.123 tareas held-out con protocolo UD-IQ4_XS y pruebas McNemar pareadas:

| Split | N | Base | FreeHand-LoRA | Delta | p |
|---|---:|---:|---:|---:|---:|
| BFCL_v3_parallel | 200 | 64,50% | 94,50% | +30,00% | 2,26e-16 |
| BFCL_v3_live_parallel | 16 | 50,00% | 75,00% | +25,00% | 0,125 |
| BFCL_v3_live_simple | 258 | 71,32% | 85,27% | +13,95% | 1,49e-09 |
| BFCL_v3_irrelevance | 240 | 76,67% | 90,00% | +13,33% | 1,94e-08 |
| BFCL_v3_live_parallel_multiple | 24 | 58,33% | 70,83% | +12,50% | 0,453 |
| BFCL_v3_parallel_multiple | 200 | 77,00% | 88,00% | +11,00% | 1,05e-05 |
| BFCL_v3_live_irrelevance | 882 | 77,55% | 86,85% | +9,30% | 4,48e-13 |
| BFCL v3 (7/7 splits) | 1.820 | 74,56% | 87,69% | +13,13% | <1e-40 |
| IFEval-541 (strict prompt/inst) | 541 | 77,82% | 77,26% (84,05% inst) | -0,55% | 0,845 |
| BFCL + IFEval combinado | 2.361 | 75,31% | 85,30% | +10,00% | 1,74e-32 |
| HumanEval+ | 164 | 87,80% | 87,80% | 0,00% | 1,0000 |
| MBPP+ | 200 | 77,50% | 78,50% | +1,00% | 0,7744 |
| GPQA-Diamond | 198 | 68,69% | 69,70% | +1,01% | 0,8776 |
| MATH-500 | 200 | 80,00% | 78,50% | -1,50% | 0,6636 |
| Guardrails total | 762 | 78,08% | 78,22% | +0,13% | 1,0000 |
| Total público | 3.123 | 75,98% | 83,57% | +7,59% | — |

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa 108,42 MB en F16 GGUF y 169,4 MB en PEFT; el modelo base cuantizado en UD-IQ4_XS se midió en una RTX 5090 (32 GB), sin cifra exacta de VRAM publicada.
- GPU recomendadas: RTX 5090 (única configuración medida, 222,2 t/s con MTP); para el modelo base en precisión completa se requerirían GPU de 80 GB o superior (A100, H100), aunque no se documenta en la información disponible.
- Cabe en GPU de consumo: sí, al menos en RTX 5090 con cuantización UD-IQ4_XS y decodificación especulativa MTP.
- Opciones de despliegue: llama.cpp (b13043, con --spec-draft-n-max 3 y --effort low), PEFT sobre transformers, y GGUF fusionado para llama.cpp; no se documenta soporte explícito de vLLM, TGI, Ollama ni SGLang.
- Latencia y throughput: 222,2 t/s en RTX 5090 con MTP (+44,4% frente a sin MTP); tiempo total de 757,6 s para 32 tareas (frente a 1.633,7 s del base).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FreeHand-LoRA | 54,19 M (adaptador); 35B/3B base | no disponible | Agente bash para FreeHand | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | MoE generalista | no disponible en la información | Hugging Face |
| Pi-Agent v3.0 | no disponible | no disponible | Agente congelado de referencia | no disponible | no disponible |
| microsoft/FreeHand 0.1.3 | no aplica (arnés) | no aplica | Arnés de agente bash | no disponible | GitHub/Microsoft |

No se dispone de datos de benchmarks de Qwen4-35B-A3B ni de Pi-Agent v3.0 más allá de los incluidos en esta model card, por lo que la comparativa se limita a los resultados pareados presentados por el autor.

## Limitaciones y advertencias

- El adaptador está entrenado y evaluado exclusivamente en inglés; no se declaran capacidades multilingües.
- El rendimiento está medido con una configuración muy concreta (llama.cpp b13043, UD-IQ4_XS, MTP con --spec-draft-n-max 3, --effort low y FreeHand 0.1.3); otros arneses, cuantizaciones o versiones pueden degradar los resultados.
- Las mejoras en BFCL_v3_live_parallel (p=0,125) y BFCL_v3_live_parallel_multiple (p=0,453) no son estadísticamente significativas por el tamaño muestral reducido (16 y 24 ítems).
- Hay una pérdida leve no significativa en MATH-500 (-1,50%) e IFEval estricto (-0,55%); el autor la atribuye a varianza, pero conviene monitorizarla en producción.
- El adaptador modifica el comportamiento del agente en un dominio muy específico (bash + edición de contexto); fuera de FreeHand puede no ofrecer ventajas frente al modelo base.
- Riesgo de alucinación en tool calling no cuantificado: la mejora en BFCL_v3_irrelevance (+13,33%) sugiere mejor manejo de llamadas irrelevantes, pero no se publican tasas de falsos positivos en producción.
- No se documentan sesgos conocidos del adaptador ni del modelo base en la información proporcionada.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado, ya que su licencia no se detalla en la información disponible.
- El adaptador tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente por parte de la comunidad.
- El repositorio ocupa 0,3 GB y se actualizó el mismo día de su creación (2026-12-08), sin historial posterior.

## Enlaces

- Hugging Face: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-FreeHand-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Arnés FreeHand: https://github.com/microsoft/FreeHand (referencia citada en la model card como microsoft/FreeHand)
- Datos de verificación: carpeta verification/ del repositorio de Hugging Face
- Gráficas de resultados: charts/qwen4-freehand-hero.png y charts/qwen4-freehand-efficiency.png en el repositorio
