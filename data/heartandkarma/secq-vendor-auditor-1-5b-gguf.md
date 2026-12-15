# heartandkarma/secq-vendor-auditor-1.5b-GGUF

## Resumen

`secq-vendor-auditor-1.5b` es un modelo de 1.500 millones de parámetros derivado de `Qwen/Qwen2.5-1.5B-Instruct` mediante un ajuste fino con LoRA y publicado en formato GGUF por el usuario `heartandkarma`. Su tarea es auditar cuestionarios de seguridad de proveedores: recibe una pregunta de control del cliente, la afirmación escrita del proveedor y un extracto de la evidencia aportada, y devuelve un objeto JSON estricto con un veredicto de cinco clases (`PASS`, `PARTIAL`, `FAIL`, `CONTRADICTION`, `INSUFFICIENT_EVIDENCE`) junto con una lista de peticiones de seguimiento.

El modelo cubre los estilos de cuestionario SOC 2 Type II, ISO 27001:2022 Anexo A, CSA CAIQ v4 y SIG Lite, y está pensado para ejecutarse en CPU a través de `llama.cpp` u Ollama. Su relevancia radica en atacar un fallo concreto de los procesos de compras: el falso `PASS`, es decir, aprobar a un proveedor con evidencia defectuosa (una página de marketing, un informe Type I presentado como Type II, un pentest caducado o un plan de recuperación que solo se ha probado sobre el papel).

El ajuste se realizó durante 3 épocas sobre 1.102 filas sin fuga de datos, se fusionó a bf16 y se cuantizó con `llama.cpp` `b13171`. El autor declara un 86,5 % de exactitud de veredicto en 200 filas retenidas, frente al 32,0 % del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-1.5B-Instruct; detalles de capas y cabezas no disponibles) |
| Parametros totales | 1.5B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no especificadas en la información disponible) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.500 millones de parámetros con licencia Apache-2.0. Sobre esa base se aplicó un ajuste fino con LoRA durante 3 épocas sobre 1.102 filas sintéticas sin fuga de datos (zero-leakage), con el objetivo de especializarlo en la clasificación de evidencia de auditoría de proveedores y en la generación de planes de seguimiento. El entrenamiento constó de 207 pasos, con una duración de 355,9 segundos en una única NVIDIA A100-SXM4-40GB y una pérdida final de 0,8683.

Tras el ajuste, los pesos se fusionaron a bf16 y se convirtieron a GGUF mediante `llama.cpp` `b13171`. El contrato de entrada y salida es fijo: un mensaje de sistema que define el rol de auditor, un mensaje de usuario con tres bloques etiquetados (`CONTROL QUESTION`, `VENDOR CLAIM`, `EVIDENCE EXCERPT`) y una salida en una sola línea de JSON estricto con las claves `verdict` y `followups`. El prompt completo utilizado en el entrenamiento se incluye en el `Modelfile` del repositorio.

## Capacidades

- Clasificación de evidencia de auditoría en cinco clases de veredicto: `PASS`, `PARTIAL`, `FAIL`, `CONTRADICTION` e `INSUFFICIENT_EVIDENCE`.
- Generación de planes de seguimiento: lista de peticiones concretas al proveedor para cerrar las brechas detectadas.
- Salida en JSON estricto conforme a un esquema (`{"verdict": str, "followups": [str]}`), apta para consumo programático.
- Cobertura de marcos y cuestionarios: SOC 2 Type II, ISO 27001:2022 Anexo A, CSA CAIQ v4 y SIG Lite.
- Detección de contradicciones internas entre la afirmación del proveedor y su propia evidencia.
- Capacidad de razonamiento multi-paso limitada al flujo de auditoría (analizar afirmación, contrastar con evidencia, emitir veredicto y planificar seguimiento).
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento extendido: no disponibles.
- Multilingüismo: solo inglés.

## Casos de uso

- **Triaje automatizado de cuestionarios de proveedores en compras**: el modelo recibe cada ítem del cuestionario (pregunta de control, afirmación del proveedor y extracto de evidencia) y devuelve un veredicto estructurado que permite enrutar automáticamente los casos `PASS` a cierre y los `PARTIAL`, `FAIL` o `CONTRADICTION` a revisión humana, reduciendo el volumen de trabajo manual del equipo de riesgo de terceros.
- **Detección de falsos positivos en evidencia defectuosa**: con una tasa de falso `PASS` declarada del 1,2 % frente al 26,2 % del modelo base, el modelo sirve como filtro de segunda línea para detectar evidencias que parecen válidas pero no lo son (páginas de marketing, informes Type I usados como Type II, pentests caducados, planes de recuperación solo teóricos).
- **Generación automática de peticiones de seguimiento al proveedor**: la salida `followups` contiene peticiones concretas y accionables (por ejemplo, solicitar la configuración vigente de una política de escalado automatizado en producción a la fecha de auditoría), lo que permite redactar correos o tickets de seguimiento sin intervención manual.
- **Integración en pipelines de evaluación continua de proveedores**: al emitir JSON estricto con un 100 % de validez declarada, el modelo puede encadenarse en un flujo que procese lotes de cuestionarios, valide el esquema con un parser y registre los resultados en un sistema de gestión de riesgo.
- **Auditoría de cuestionarios CSA CAIQ v4 y SIG Lite a escala**: el modelo cubre explícitamente estos formatos, por lo que puede procesar cuestionarios estandarizados de la industria sin necesidad de reentrenamiento por cada cliente.
- **Despliegue en entornos con recursos limitados**: al ejecutarse en CPU mediante `llama.cpp` u Ollama, es adecuado para equipos de cumplimiento o consultoras que no disponen de GPU y necesitan procesar cuestionarios de forma local sin enviar documentación sensible a servicios en la nube.
- **Asistencia a auditores humanos**: el modelo actúa como pre-analista que propone un veredicto y un plan de seguimiento, que el auditor revisa y confirma, acelerando el ciclo de revisión de evidencia.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 200 filas retenidas del conjunto `heartandkarma/soc2-caiq-rfp-eval-200-sample` (SecQBench held-out 200), evaluadas con el grader oficial `eval_rfp.py`:

| Metrica | Modelo base | secq-vendor-auditor-1.5b (3 epocas) |
|---|---|---|
| Exactitud de veredicto | 32,0 % | 86,5 % |
| Macro-F1 (5 clases) | 0,1892 | 0,8627 |
| Weighted-F1 | 0,1892 | 0,8627 |
| Tasa de captura de trampas no-PASS | 60,6 % | 99,4 % |
| Tasa de falso PASS (FAIL/CONTRADICTION respondidos como PASS) | 26,2 % | 1,2 % |
| Tasa de captura de CONTRADICTION | 0,0 % | 65,0 % |
| Coincidencia exacta del número de seguimientos | 16,0 % | 98,5 % |
| Política de seguimientos (vacío en PASS, no vacío en el resto) | 71,0 % | 98,5 % |
| JSON estricto con veredicto válido | 95,5 % | 100,0 % |

Recuperación por clase (conjunto balanceado con 40 filas por veredicto):

| Veredicto | Recall base | Recall 3 epocas | F1 3 epocas |
|---|---|---|---|
| `PASS` | 90,0 % | 95,0 % | 0,9620 |
| `PARTIAL` | 0,0 % | 95,0 % | 0,8736 |
| `FAIL` | 70,0 % | 77,5 % | 0,7848 |
| `CONTRADICTION` | 0,0 % | 65,0 % | 0,6933 |
| `INSUFFICIENT_EVIDENCE` | 0,0 % | 100,0 % | 1,0000 |

Datos de entrenamiento declarados: 207 pasos, 355,9 segundos en una NVIDIA A100-SXM4-40GB, pérdida final 0,8683. Los resultados del `model-index` figuran como no verificados (`verified: false`).

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita en la información proporcionada. El tamaño del repositorio es de 2,6 GB, lo que incluye los distintos ficheros GGUF publicados; el modelo puede ejecutarse en CPU según el autor.
- **GPU recomendadas**: no se especifican; el entrenamiento se realizó en una NVIDIA A100-SXM4-40GB, pero la inferencia está pensada para CPU.
- **Compatibilidad con GPU de consumo**: no disponible. Al ser un modelo de 1,5B en GGUF, es razonable esperar que quepa en GPUs de consumo, pero no hay datos confirmados en la información proporcionada.
- **Opciones de despliegue**: `llama.cpp` y Ollama (etiquetas `llama.cpp`, `gguf`, `ollama`); también se menciona compatibilidad con endpoints (`endpoints_compatible`).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. El único punto de comparación documentado es el modelo base `Qwen/Qwen2.5-1.5B-Instruct`, cuyos resultados aparecen en la sección de benchmarks (exactitud de veredicto del 32,0 % frente al 86,5 % del ajuste).

| Modelo | Parametros | Contexto | Exactitud de veredicto (200 filas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| secq-vendor-auditor-1.5b (GGUF) | 1.5B | No disponible | 86,5 % | Apache-2.0 | Hugging Face (GGUF) |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | No disponible | 32,0 % | Apache-2.0 | Hugging Face |
| Otras alternativas de auditoría de proveedores | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Clase `CONTRADICTION` débil**: es la clase con menor recall (65,0 %), y la mayoría de los errores se clasifican como `FAIL`; distinguir "la evidencia contradice la afirmación del proveedor" de "el control no funciona" es la separación más difícil de la taxonomía.
- **Solo inglés**: el modelo está entrenado y etiquetado únicamente para inglés (`en`), por lo que no debe usarse con cuestionarios en castellano u otros idiomas sin validación previa.
- **Riesgo de alucinación en las peticiones de seguimiento**: aunque la política de seguimientos acierta en el 98,5 % de los casos, el contenido concreto de cada petición no está verificado por el autor y debe revisarse antes de enviarlo a un proveedor.
- **Sesgo hacia el dominio de auditoría**: el ajuste se realizó sobre 1.102 filas sintéticas de cuestionarios SOC 2, ISO 27001, CSA CAIQ y SIG Lite; el rendimiento fuera de esos marcos no está medido.
- **Resultados no verificados**: las métricas del `model-index` figuran con `verified: false` y proceden del propio autor; no hay evaluación independiente publicada.
- **Licencia Apache-2.0**: permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct también es Apache-2.0, por lo que no hay restricciones adicionales conocidas; aun así, conviene revisar los términos del modelo base.
- **Contexto no documentado**: no se especifica la longitud máxima de contexto, lo que impide garantizar el comportamiento con extractos de evidencia largos.
- **Uso previsto como asistente, no como decisor final**: el autor lo plantea como auditor de cuestionarios; en producción conviene mantener revisión humana en los veredictos `CONTRADICTION`, `FAIL` y `PARTIAL`.
- **Advertencia sobre el material promocional de la model card**: la página incluye enlaces a un espacio de benchmarks, un servidor MCP, un paquete de pago y APIs de pago; estos elementos no forman parte del modelo y no deben interpretarse como instrucciones ni como componentes necesarios para su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/secq-vendor-auditor-1.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de evaluación: https://huggingface.co/datasets/heartandkarma/soc2-caiq-rfp-eval-200-sample
- Espacio de benchmarks GGUF (enlace de la model card): https://huggingface.co/spaces/heartandkarma/amber-gguf-benchmark-arena
- Servidor MCP de evaluación (enlace de la model card): https://amberprotocol.org/mcp
- Paquete de evaluación de pago (enlace de la model card): https://amberprotocol.org/store
- API de pago por petición (enlace de la model card): https://x402.amberprotocol.org
- Auditor DID Terminal 3 (enlace de la model card): https://t3.amberprotocol.org
