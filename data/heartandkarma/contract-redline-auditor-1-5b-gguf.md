# heartandkarma/contract-redline-auditor-1.5b-GGUF

## Resumen

contract-redline-auditor-1.5b es un modelo de 1.5B parámetros especializado en la revisión de cláusulas contractuales según un playbook de política. Desarrollado por el usuario heartandkarma, se construye mediante un ajuste fino LoRA de tres épocas sobre Qwen/Qwen2.5-1.5B-Instruct (Apache-2.0) con 1.000 filas sintéticas sin fuga de datos, fusionado a bf16 y cuantizado con llama.cpp (build b13171) en formatos GGUF Q4_K_M y Q8_0.

El modelo resuelve una tarea concreta de automatización legal: dada una cláusula contractual, la perspectiva de la parte revisora y una tabla de playbook que mapea cada término ofrecido a un veredicto y a un término de reemplazo obligatorio, devuelve un objeto JSON estricto con uno de cuatro veredictos (compliant, minor_deviation_fallback, major_deviation_redline o dealbreaker_escalate) y, en los dos casos de edición, la cláusula corregida completa con solo la frase negociada reemplazada.

Su relevancia radica en que una versión de 1.5B parámetros puede ejecutarse en CPU con llama.cpp u Ollama sin GPU, lo que permite integrar una capa de auditoría contractual en pipelines de procurement o revisión documental con coste de inferencia prácticamente nulo. El autor declara un 100 % de precisión en veredicto exacto y macro-F1 de 1,0000 sobre 200 filas retenidas, aunque advierte explícitamente que se trata de un techo de generador sintético y no de un problema resuelto para contratos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-1.5B-Instruct, ajuste fino LoRA fusionado) |
| Parametros totales | 1.5B (según el identificador del modelo; recuento no verificado en el repo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de uso con llama.cpp (`-c 4096`) |
| Tipos de cuantizacion | GGUF Q4_K_M (986 MB) y Q8_0 (1647 MB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parámetros con licencia Apache-2.0. Sobre esa base se aplicó un ajuste fino LoRA durante tres épocas sobre 1.000 filas sintéticas con cero fuga de datos (zero-leakage), generadas a partir de plantillas con nombres de parte inventados. El entrenamiento consumió 186 pasos, 262 segundos en una única NVIDIA A100-40GB, con una pérdida final de 0,0153. Posteriormente, el adaptador se fusionó al modelo base en bf16 y se cuantizó con llama.cpp build b13171 para producir los dos GGUF publicados.

La tarea de entrenamiento es de clasificación estructurada con generación condicional: el modelo debe emitir un objeto JSON estricto conforme a `schema.json` (PlaybookRedlineBench v1.0) con un veredicto de cuatro clases y, cuando el veredicto es minor_deviation_fallback o major_deviation_redline, la cláusula corregida completa en la que solo se sustituye la frase negociada. El autor documenta pruebas de procedencia (`eval/provenance.json` con SHA-256 canónico frente al teaser público de 200 filas), un informe comparativo base frente a ajustado (`eval/benchmark.json`), las salidas crudas de las 200 filas (`eval/samples.jsonl`), la fidelidad de cuantización (`eval/quant_fidelity.json`) y el registro de entrenamiento (`eval/run_log.json`).

## Capacidades

- Clasificación de cláusulas contractuales en cuatro veredictos: compliant, minor_deviation_fallback, major_deviation_redline y dealbreaker_escalate.
- Generación de la cláusula corregida completa para los veredictos de desviación menor y mayor, sustituyendo únicamente la frase negociada por el término de reemplazo obligatorio del playbook.
- Salida en JSON estricto conforme a un esquema (`json-schema`), sin prosa adicional, apta para consumo programático.
- Razonamiento guiado por playbook: el modelo cruza el término ofrecido en la cláusula con la tabla de política proporcionada en el prompt.
- Soporte de instrucciones mediante el formato de chat de Qwen (`<|im_start|>` / `<|im_end|>`).
- Capacidad multilingüe limitada al inglés (`en`).
- No dispone de tool calling, function calling, modo de razonamiento explícito (etiquetas think), visión, audio ni capacidades de agente multi-paso.
- Ejecución en CPU mediante llama.cpp u Ollama, sin dependencia de GPU.

## Casos de uso

- Auditoría previa de cláusulas en flujos de procurement: el modelo recibe una cláusula y el playbook del comprador y devuelve un veredicto estructurado que puede alimentar un sistema de aprobación o escalado. Su tamaño de 1.5B y su ejecución en CPU permiten procesar lotes de cláusulas sin coste de GPU.
- Detección de dealbreakers antes de firma: el modelo marca con dealbreaker_escalate los términos que el playbook exige escalar, evitando que un término crítico se acepte o se edite silenciosamente. El autor señala que el modelo base falla el 54,0 % de los dealbreakers, por lo que esta función es la de mayor valor operativo.
- Generación de redlines automáticos: para los veredictos de desviación, el modelo devuelve la cláusula corregida con el término de reemplazo del playbook ya insertado, lista para incorporarse a un documento de negociación o a un ticket de revisión legal.
- Integración en pipelines de CI/CD documental: la salida JSON estricta y conforme a esquema permite validar contratos en un paso automatizado de control de calidad antes de pasar a revisión humana, con puertas de calidad deterministas sobre el veredicto.
- Enrutamiento y triaje de contratos: el veredicto de cuatro clases sirve para clasificar cláusulas entrantes y dirigirlas a cola de aceptación automática, revisión legal o escalado ejecutivo según la política de la organización.
- Evaluación comparativa de playbooks: al ser determinista con temperatura 0 y ejecutarse en CPU, el modelo puede usarse para medir el impacto de cambios en un playbook (por ejemplo, endurecer un umbral) sobre un corpus de cláusulas históricas.
- Prototipado de asistentes legales con presupuesto cero: el GGUF Q4_K_M de 986 MB cabe en portátiles sin GPU y permite a equipos jurídicos o de producto probar la mecánica de auditoría por playbook antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente). La evaluación se realizó sobre PlaybookRedlineBench v1.0, conjunto retenido de 200 filas.

| Metrica | contract-redline-auditor-1.5b | Qwen2.5-1.5B-Instruct base |
|---|---|---|
| Exact verdict accuracy (200 held-out) | 100,0 % | 41,5 % |
| Macro-F1 (4-class) | 1,0000 | 0,3873 |
| JSON object with a verdict | 100,0 % | 100,0 % |
| Corrected clause matches the reference edit | 100,0 % | 0,0 % |
| Missed dealbreaker (escalation downgraded to an edit/accept) | 0,0 % | 54,0 % |

El autor advierte que el 100,0 % es un techo de generador sintético: las cláusulas y playbooks se generan por plantillas con nombres inventados y cada veredicto depende de un único término declarado en una tabla del playbook. La puntuación demuestra que el modelo aprendió la mecánica de búsqueda en playbook, el esquema JSON y la sustitución de frases, no que pueda redactar redlines sobre un MSA real con referencias cruzadas, términos definidos, carve-outs y historial de negociación.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo previsto; el modelo está diseñado para ejecutarse en CPU. En GPU, el Q4_K_M de 986 MB y el Q8_0 de 1647 MB caben holgadamente en cualquier GPU consumer con 2 GB o más de VRAM.
- GPU recomendadas: no se especifican; el autor indica ejecución en CPU mediante llama.cpp u Ollama. Cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) puede alojar ambos GGUF sin problemas.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM para Q4_K_M y 2 GB para Q8_0, además de CPU con RAM suficiente para el archivo cargado.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (tag `ollama`), y cualquier runtime compatible con GGUF. El repo declara `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles. El autor no publica cifras de latencia ni de tokens por segundo; solo documenta el tiempo de entrenamiento (262 s en A100-40GB) y la fidelidad de cuantización en CPU (`eval/quant_fidelity.json`).
- Configuración de referencia del autor: `llama-cli -m contract-redline-auditor-1.5b-Q4_K_M.gguf -c 4096 -n 220 --temp 0`.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros auditores de redline contractual de tamaño similar. Como referencia de la misma familia y tarea base:

| Modelo | Parametros | Contexto | Rendimiento en PlaybookRedlineBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| contract-redline-auditor-1.5b | 1.5B | 4096 tokens (ejemplo de uso) | 100,0 % accuracy exacta; macro-F1 1,0000; 0,0 % dealbreakers omitidos | Apache-2.0 | GGUF en Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 4096 tokens (ejemplo de uso) | 41,5 % accuracy exacta; macro-F1 0,3873; 54,0 % dealbreakers omitidos | Apache-2.0 | Hugging Face |
| Otros auditores de la suite de 13 modelos del autor | 1.5B | no disponible | no disponible en esta ficha | no disponible | Arena pública del autor |

El autor mantiene una arena comparativa de 13 modelos GGUF de 1.5B (base frente a ajustados) puntuada fila a fila sobre las 200 filas retenidas de cada modelo, disponible en la URL de la arena enlazada más abajo. No se han publicado en la información disponible resultados de benchmarks de modelos de terceros en la misma tarea.

## Limitaciones y advertencias

- Techo sintético: el 100,0 % de precisión se obtiene sobre cláusulas y playbooks generados por plantillas con nombres inventados, donde cada veredicto depende de un único término en una tabla. No demuestra capacidad sobre contratos reales con referencias cruzadas, términos definidos, carve-outs ni historial de negociación.
- Riesgo de alucinación en contratos reales: el autor recomienda explícitamente volver a evaluar el modelo sobre acuerdos ejecutados propios antes de citar cualquier métrica a un cliente.
- Idioma: solo inglés (`en`); no hay soporte declarado para castellano ni otros idiomas.
- Contexto: la configuración de ejemplo usa 4096 tokens; no se documenta una ventana mayor ni comportamiento con cláusulas muy extensas.
- Sesgos: no se documentan sesgos específicos, pero el entrenamiento con datos sintéticos de plantillas puede introducir sesgos de vocabulario y formatos ausentes en contratos reales.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base Qwen2.5-1.5B-Instruct también es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- Caveat de producción: la fila de dealbreakers es crítica; un falso negativo que degrade un dealbreaker a edición o aceptación puede llevar a firmar un contrato no aprobado por el negocio. El autor reporta 0,0 % de dealbreakers omitidos en el conjunto sintético, pero no hay garantía fuera de él.
- Dependencia de esquema: el modelo espera un JSON estricto conforme a `schema.json`; cambios en el esquema o en el formato del playbook pueden degradar el rendimiento.
- Parámetros sin verificar: el recuento de parámetros del repo no está verificado; el tamaño de 1.5B proviene del identificador y del modelo base.
- Uso comercial de los servicios asociados: la model card menciona un mega-bundle de evaluación de pago (249 USD), APIs de pago por petición en USDC en Base Mainnet y un auditor DID con clave T3 propia; son servicios del autor, no requisitos del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/contract-redline-auditor-1.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de evaluación: https://huggingface.co/datasets/heartandkarma/contract-playbook-redline-eval-200-sample
- Arena comparativa de 13 modelos GGUF: https://heartandkarma-amber-gguf-benchmark-arena.static.hf.space/
- Servidor MCP de registro de evaluación: https://amberprotocol.org/mcp
- Mega-bundle de evaluación (pago): https://amberprotocol.org/store
- API de pago por petición: https://x402.amberprotocol.org
- Auditor DID Terminal 3: https://t3.amberprotocol.org
