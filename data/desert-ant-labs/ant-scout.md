# desert-ant-labs/ant-scout

## Resumen

Desert Ant Scout es un modelo de 2.000 millones de parámetros derivado mediante ajuste fino de Qwen/Qwen3.5-2B, desarrollado por desert-ant-labs. No es un modelo de propósito general: es un modelo auxiliar (companion) diseñado específicamente para el CLI Desert Ant (`da`), donde se ejecuta junto a un modelo principal local mucho mayor y se encarga de tareas de gestión de contexto: condensar salidas ruidosas de herramientas antes de que consuman la ventana del modelo principal, reparar anclas de edición cuando una edición de fichero se desvía, y auditar cambios finales del espacio de trabajo contra reglas y requisitos.

La relevancia técnica está en su entrenamiento especializado y en su huella: el artefacto compilado de pesos en formato `.antk` (NL4, 4 bits) ocupa 1,10 GB, lo que permite cargarlo en proceso en Apple silicon, NVIDIA CUDA, Vulkan y CPU sin servidor adicional. Con soporte multilingüe declarado, emparejado con modelos primarios de 4 bits (Muse Glimmer 1.5, Qwen4 35B-A3B, Inkling-2-Mini), el autor reporta incrementos notables de tasa de éxito de extremo a extremo en tareas de documentación pública multilingüe.

El modelo está en estado beta, licenciado bajo Apache-2.0, y su distribución está atada al CLI Desert Ant: no hay pipeline estándar de Hugging Face ni wrappers para SDK de Android, iOS o JavaScript.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen/Qwen3.5-2B (ajuste fino) |
| Parametros totales | 2B (clase 2B según el modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; 32.768 por defecto en servicio |
| Tipos de cuantizacion | NL4 de 4 bits (formato propietario `.antk`); no se publican otros niveles de cuantización |
| Idiomas soportados | Multilingüe (evaluado en 32 idiomas y 9 familias de escritura) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.antk` compilado (1,10 GB) + `tokenizer.json` (20,0 MB) |

## Arquitectura y entrenamiento

No se publica arquitectura propia: Desert Ant Scout se presenta explícitamente como un ajuste fino (finetune) de Qwen/Qwen3.5-2B, un transformer denso de clase 2B con tokenizador Qwen. El autor declara soporte nativo de hasta 262.144 tokens de contexto, con un contexto de servicio por defecto de 32.768 tokens en `da serve`. La distribución de pesos es un artefacto compilado en formato `.antk` con cuantización NL4 de 4 bits de 1,10 GB, verificado por SHA-256 en la descarga del CLI.

Los datos de entrenamiento no están detallados en la información disponible (ni número de tokens, ni composición del dataset, ni uso declarado de RLHF o DPO). Lo que sí se documenta es la evaluación: 960 ejemplos retenidos repartidos en cinco tareas (condensación, recuperación de anclas de edición, auditoría de comprobaciones, notas de traspaso y planificación de tareas), cada una con 192 ejemplos, repartidos entre 32 idiomas y 9 familias de escritura, con un balance 50/50 entre casos limpios y defectuosos en la auditoría. Las ganancias frente al modelo base en estas tareas son muy marcadas, lo que sugiere un ajuste fino fuertemente especializado en esas cinco habilidades.

## Capacidades

- Condensación de salidas de herramientas: comprime texto ruidoso proveniente de herramientas antes de que ocupe la ventana de contexto del modelo principal.
- Reparación de anclas de edición: corrige anclas exactas de edición cuando una modificación de fichero se desplaza de su posición esperada.
- Auditoría independiente de comprobaciones: evalúa cambios ya realizados en el espacio de trabajo contra reglas y requisitos, con evaluación balanceada de casos limpios y defectuosos.
- Notas de traspaso (handover): generación de notas de contexto para continuar tareas entre sesiones.
- Planificación de tareas (tasking): descomposición de tareas dentro de flujos de trabajo de múltiples pasos.
- Multilingüe: soporte declarado en 32 idiomas y 9 familias de escritura.
- Ejecución local multi-plataforma: macOS, Linux y Windows, sobre Apple silicon, NVIDIA CUDA, Vulkan y CPU.
- Integración in-process con el CLI Desert Ant: carga bajo demanda cuando hay margen de memoria libre, con opción de servidor compartido (`da serve`) y control por variables de entorno (`DESERTANT_NO_SCOUT`, `DESERTANT_HELPER_URL`, `DESERTANT_CRITIC_URL`).
- Capacidades *no* declaradas: no es un modelo de propósito general, no es unidad primaria de razonamiento ni chat general, y no está previsto como sustituto de un modelo principal.

## Casos de uso

- Gestión de contexto en sesiones con herramientas: cuando un agente local ejecuta comandos que producen salidas extensas, Desert Ant Scout condensa esa salida antes de pasarla al modelo principal, permitiendo sesiones más largas dentro de 32K tokens con menor riesgo de truncado.
- Reparación de ediciones en pipelines de agentes de código: si una edición generada por el modelo principal falla al aplicarse (ancla desplazada o fichero modificado), Scout recalcula el ancla exacta con alta fiabilidad, evitando bucles de reintento.
- Auditoría automatizada de cambios en CI o en el espacio de trabajo: tras completar cambios, Scout revisa el resultado contra reglas y requisitos, útil en revisiones previas a commit o a pull request en entornos locales.
- Trabajo con documentos y hojas de cálculo multilingües: el soporte de 32 idiomas permite gestionar carpetas de documentación pública con varios idiomas sin cargar el modelo principal con texto no condensado.
- Continuidad de tareas entre sesiones: generación de notas de traspaso (handover) para retomar trabajos largos sin repetir contexto del modelo principal.
- Planificación de tareas de múltiples pasos en el espacio de trabajo: descomposición y seguimiento de tareas dentro del CLI, con el modelo principal ocupando el razonamiento de alto nivel.
- Servidor compartido multisession: con `da serve ant-scout --port 18438 --context 32768`, varios terminales comparten una misma instancia del modelo, útil en entornos de desarrollo con múltiples ventanas de trabajo simultáneas.

## Benchmarks y rendimiento

Evaluación interna del autor sobre 960 ejemplos retenidos (32 idiomas, 9 familias de escritura; 192 ejemplos por tarea):

| Modelo | Condensación (192) | Recuperación de edición (192) | Auditoría (192) | Handover (192) | Tasking (192) | Global (960) |
|---|---:|---:|---:|---:|---:|---:|
| Desert Ant Scout (1,10 GB, NL4 4 bits) | 99,5% | 99,5% | 100,0% | 100,0% | 100,0% | 99,8% |
| Qwen3.5-4B (base) | 31,2% | 49,5% | 51,6% | 0,0% | 9,9% | 28,4% |
| Qwen3.5-2B (base) | 28,1% | 21,9% | 53,1% | 0,0% | 0,0% | 20,6% |

Tasas de éxito de extremo a extremo con el CLI Desert Ant (Ant Stride) sobre Multilingual Public Docs (60 tareas, modelos primarios de 4 bits):

| Modelo y contexto | Solo modelo | Goose | Ant Stride + Desert Ant Scout |
|---|---:|---:|---:|
| Muse Glimmer 1.5 (128K) | 55/60 (91,7%) | 49/60 (81,7%) | 57/60 (95,0%) |
| Muse Glimmer 1.5 (32K) | 52/60 (86,7%) | 53/60 (88,3%) | 59/60 (98,3%) |
| Qwen4 35B-A3B (128K) | 41/60 (68,3%) | 47/60 (78,3%) | 55/60 (91,7%) |
| Inkling-2-Mini (128K) | 40/60 (66,7%) | 36/60 (60,0%) | 57/60 (95,0%) |

Rendimiento y memoria (Mac mini M6, 32 GB, `da serve` a 32K de contexto, decodificación NL4 4 bits):

| Métrica | Valor |
|---|---:|
| Tamaño del fichero de pesos | 1,10 GB |
| Velocidad de decodificación | 199,6 tok/s |
| Contexto de servicio por defecto | 32.768 tokens |
| Contexto nativo máximo | 262.144 tokens |

No se han publicado resultados en benchmarks estándar externos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada para inferencia: alrededor de 1,2–1,5 GB para los pesos NL4 de 1,10 GB más overhead de contexto (kV cache para 32K tokens incluido); el autor recomienda un margen de memoria libre por encima del modelo principal, por lo que conviene disponer al menos de 2–4 GB libres.
- GPU y plataformas recomendadas: Apple silicon (medido en Mac mini M6 de 32 GB), NVIDIA CUDA, Vulkan y CPU; el CLI corre en macOS, Linux y Windows.
- Idoneidad en GPU de consumo: no se listan modelos concretos de GPU de consumo en la información disponible; con 1,10 GB de pesos cabe con holgura en cualquier GPU de consumo moderada, pero la evaluación reportada se hizo en Apple silicon, no en GPU de escritorio.
- Opciones de despliegue: carga in-process dentro del CLI Desert Ant (`da chat`, `da run`), servidor compartido (`da serve ant-scout --port 18438 --context 32768`), y descarga previa con `da pull ant-scout`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 199,6 tok/s en Mac mini M6 (32 GB, 32K de contexto, NL4 4 bits). No se publica latencia ni throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en las tareas del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Desert Ant Scout | 2B (denso, NL4 4 bits) | 262,14K nativos / 32K por defecto | 99,8% global en 960 ejemplos | Apache-2.0 | Hugging Face + CLI Desert Ant |
| Qwen3.5-2B (base) | 2B (denso) | no disponible | 20,6% global en 960 ejemplos | Apache-2.0 | Hugging Face |
| Qwen3.5-4B (base) | 4B (denso) | no disponible | 28,4% global en 960 ejemplos | Apache-2.0 | Hugging Face |
| Muse Glimmer 1.5 / Qwen4 35B-A3B / Inkling-2-Mini | no disponible | 128K / 32K según modelo | Son modelos primarios: 66,7%–91,7% solos en Multilingual Public Docs | no disponible | no disponible |

La comparación directa con modelos especializados comparables (asistentes de contexto o critic models) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo estrecho de acompañamiento: no está pensado como chat general ni como modelo de razonamiento principal. El propio autor recomienda usarlo junto a un modelo local mayor.
- Solo se distribuye e integra a través del CLI Desert Ant (`desertant` / `da`); no existe SDK para Android, iOS ni JavaScript.
- Los benchmarks publicados son internos del autor y específicos de sus tareas (condensación, anclas de edición, auditoría, handover, tasking); no hay resultados en MMLU, HumanEval, GSM8K ni en benchmarks externos comparables.
- Riesgo de alucinación en un modelo de 2B: no se documenta una evaluación de alucinación específica, y el uso está acotado a tareas de compresión/reparación/verificación, no a la generación de hechos o razonamiento abierto.
- Cuantización única NL4 de 4 bits en formato propietario `.antk`: no se ofrecen pesos en safetensors, GGUF ni otros formatos estándar, lo que limita la interoperabilidad con vLLM, llama.cpp, Ollama o transformadores estándar.
- Estado beta: el modelo se marca así explícitamente y los pesos corresponden a la versión v0.1.0.
- El rendimiento se ha medido en un Mac mini M6 con 32 GB; no se detallan por separado resultados en CUDA, Vulkan ni CPU.
- Licencia Apache-2.0: permisiva para uso comercial, pero hereda las condiciones del modelo base Qwen/Qwen3.5-2B (también Apache-2.0). No se han documentado restricciones adicionales del autor.
- La descarga de pesos se verifica por SHA-256 en el CLI, pero los datos de entrenamiento y posibles sesgos no están documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/ant-scout
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Pesos v0.1.0: https://huggingface.co/desert-ant-labs/ant-scout/tree/v0.1.0
- Instalador CLI (macOS/Linux): https://desertant.com/install.sh
- Instalador CLI (Windows, PowerShell): https://desertant.com/install.ps1
