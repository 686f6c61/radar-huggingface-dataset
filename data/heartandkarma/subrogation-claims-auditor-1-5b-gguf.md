# heartandkarma/subrogation-claims-auditor-1.5b-GGUF

## Resumen

`subrogation-claims-auditor-1.5b-GGUF` es un modelo especializado de 1.5B parámetros desarrollado por el usuario de Hugging Face `heartandkarma`, obtenido mediante fine-tuning con LoRA de `Qwen/Qwen2.5-1.5B-Instruct` (licencia Apache-2.0). Su tarea es auditar expedientes de subrogación en seguros de daños comerciales (P&C): recibe un paquete de auditoría compuesto por el FNOL e informe de incidente, el calendario de póliza con endosos y exclusiones, y la hoja de reservas/pagos del ajustador, y devuelve un veredicto en JSON estricto sobre cobertura, objetivo de subrogación, denegación por exclusión o caducidad, o error de cálculo en deducible, sublímite o coaseguro.

El modelo extrae además los ocho campos de auditoría que necesita un expediente de recuperación. Se entrenó durante 3 épocas sobre 1.080 filas sintéticas sin fuga de datos, se fusionó a bf16 y se cuantizó con `llama.cpp` (build b13171) en formatos Q4_K_M y Q8_0 para ejecutarse en CPU mediante `llama.cpp` u Ollama. Es relevante porque demuestra un patrón de despliegue muy concreto: modelos pequeños, cuantizados y con salida estructurada para tareas de auditoría documental en dominios regulados, donde la latencia y el coste de inferencia importan más que la capacidad generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con fine-tuning LoRA |
| Parametros totales | 1.5B (según el nombre del modelo y el modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso emplea `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (986 MB), Q8_0 (1647 MB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para `llama.cpp` / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.5B parámetros con licencia Apache-2.0. Sobre esa base se aplicó un fine-tuning con LoRA durante 3 épocas sobre 1.080 filas sintéticas generadas sin fuga de datos (zero-leakage), con 201 pasos de entrenamiento, 506 segundos en una NVIDIA A100-40GB y una pérdida final de 0.0171. Posteriormente se fusionó a bf16 y se cuantizó con `llama.cpp` build b13171 en Q4_K_M y Q8_0.

Los datos de entrenamiento son paquetes de auditoría generados por plantilla, donde cada familia de defecto aparece en una ubicación auditable concreta: un deducible incorrecto en la sección 3, una exclusión citada literalmente en la sección 2, un tercero identificado como responsable en la sección 1. El autor advierte explícitamente de que la puntuación perfecta refleja un techo del generador sintético y no una estimación de precisión sobre expedientes reales con ruido de OCR, endosos escaneados, notas de diario o estatutos estatales de subrogación. No se documentan técnicas como decodificación especulativa, atención lineal ni RLHF/DPO más allá del ajuste instructivo heredado del modelo base.

## Capacidades

- Generación de texto con salida estructurada en JSON estricto conforme a un esquema (`schema.json` de SubroClaimBench v1.0).
- Clasificación de veredicto en 4 clases: cubierto sin objetivo de recuperación, cubierto con objetivo de subrogación activo, denegado por exclusión o caducidad, y pagado con error de cálculo de deducible, sublímite o coaseguro.
- Extracción de 8 campos de auditoría a partir del paquete de expediente.
- Detección de "fugas de dinero": reclamaciones recuperables archivadas como limpias y hojas de cálculo defectuosas aprobadas como correctas.
- Soporte de conversación multi-turno (etiqueta `conversational` en los metadatos).
- Compatible con endpoints de inferencia (`endpoints_compatible`) y con `llama.cpp` / Ollama.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso más allá de la tarea de auditoría descrita.

## Casos de uso

- Auditoría automática de expedientes FNOL en seguros comerciales de automoción: el modelo recibe el paquete completo y devuelve un veredicto JSON con los ocho campos necesarios para abrir un expediente de recuperación, lo que permite clasificar expedientes antes de la revisión humana.
- Detección de reclamaciones recuperables mal archivadas: al identificar terceros responsables en la sección 1 del informe y contrastarlos con la póliza, el modelo señala expedientes que deberían tener objetivo de subrogación activo y que de otro modo se perderían.
- Control de calidad de hojas de cálculo de ajustadores: el modelo compara deducibles, sublímites y coaseguros declarados en la hoja de reservas contra el calendario de póliza y marca discrepancias antes de aprobar el pago.
- Validación de denegaciones por exclusión o caducidad: verifica que la exclusión citada aparezca literalmente en el endoso correspondiente y que la fecha de caducidad sea coherente con la fecha del siniestro.
- Integración en pipelines de procesamiento documental: al ser un GGUF de menos de 1 GB en Q4_K_M, puede ejecutarse en CPU dentro de un servicio batch que procese lotes de expedientes con salida JSON validable contra esquema.
- Prototipado y evaluación de reglas de negocio en aseguradoras: el modelo sirve como oráculo sintético para generar y etiquetar casos de prueba antes de entrenar un modelo mayor o de definir reglas deterministas.
- Despliegue en entornos con restricciones de hardware: al caber en CPU y en GPUs de consumo, permite ejecutar auditoría local sin enviar datos de siniestros a servicios externos.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por Hugging Face), sobre el conjunto `heartandkarma/claims-fnol-subrogation-eval-200-sample` (SubroClaimBench v1.0, 200 filas reservadas):

| Metrica | Modelo ajustado | Modelo base |
|---|---|---|
| Exact verdict accuracy (200 held-out) | 100.0% | 23.0% |
| Macro-F1 (4 clases) | 1.0000 | 0.1027 |
| JSON object with a verdict | 100.0% | 100.0% |
| Eight-field extraction accuracy | 100.0% | 0.0% |
| Strict pass (veredicto + 8 campos) | 100.0% | 0.0% |
| Missed subrogation on a recoverable claim | 0.0% | 8.0% |
| Payout approved on a miscalculated worksheet | 0.0% | 100.0% |
| Denial approved on a legitimately excluded/lapsed claim | 0.0% | 100.0% |

El autor aclara que la línea base se midió aceptando el alias de clave `audit_verdict` / `audit_fields` del modelo base en 196 de 200 filas, de modo que la comparación evalúa decisiones y no nombres de clave; la extracción de campos del base queda en 0.0% porque devuelve nombres de campo en lugar de valores. También advierte de que el 100.0% es un techo del generador sintético y no una estimación de precisión sobre expedientes reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por tamaño de fichero, Q4_K_M ocupa 986 MB y Q8_0 ocupa 1647 MB, más el espacio de contexto KV.
- GPU recomendadas: no se especifican en la información proporcionada; el entrenamiento se realizó en una NVIDIA A100-40GB, pero la inferencia está pensada para CPU.
- Cabe en GPU de consumo: sí, por tamaño de pesos (menos de 2 GB en ambas cuantizaciones), aunque no se enumeran modelos concretos.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, con ejemplo `-c 4096 -n 220 --temp 0`), Ollama y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Existe un fichero `eval/quant_fidelity.json` que compara la inferencia CPU en Q4_K_M y Q8_0 frente al modelo fusionado, pero sus valores no se detallan en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| subrogation-claims-auditor-1.5b-GGUF | 1.5B | No disponible | 100.0% exact verdict accuracy, 1.0000 Macro-F1 (declarado por el autor, sintético) | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1.5B | No disponible en la información | 23.0% exact verdict accuracy, 0.1027 Macro-F1, 0.0% extracción de campos | Apache-2.0 | Hugging Face |
| Otros auditores GGUF de 1.5B de la misma familia | 1.5B | No disponible | El autor menciona una arena de 10 modelos GGUF de 1.5B evaluados fila a fila; no se detallan resultados individuales | No disponible | Hugging Face Spaces del autor |

No se dispone de comparativas con modelos de mayor tamaño ni con soluciones comerciales de auditoría de siniestros en la información proporcionada.

## Limitaciones y advertencias

- El 100.0% declarado es un techo del generador sintético: todos los paquetes se generan por plantilla y cada familia de defecto aparece en una ubicación fija y auditable. No es una estimación de precisión sobre expedientes reales.
- El benchmark no modela ruido de OCR, endosos escaneados, notas de diario ni estatutos estatales de subrogación; el rendimiento en producción puede degradarse de forma significativa.
- Solo soporta inglés (`en`); no se declara soporte multilingüe.
- Riesgo de alucinación en expedientes fuera de la distribución de las plantillas de entrenamiento, especialmente si el modelo debe extraer campos ausentes o mal formados.
- La licencia Apache-2.0 permite uso comercial, pero el autor recomienda re-ejecutar la evaluación sobre paquetes propios anonimizados antes de citar cualquier cifra a un cliente.
- El recuento de parámetros no está verificado por la plataforma; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.
- No se documentan sesgos conocidos ni restricciones adicionales de uso comercial más allá de la licencia Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/subrogation-claims-auditor-1.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de evaluación: https://huggingface.co/datasets/heartandkarma/claims-fnol-subrogation-eval-200-sample
- Arena de benchmarks GGUF: https://huggingface.co/spaces/heartandkarma/amber-gguf-benchmark-arena
- Servidor MCP de evaluación: https://amberprotocol.org/mcp
- Paquete de evaluación: https://amberprotocol.org/store
