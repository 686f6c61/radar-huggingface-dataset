# heartandkarma/sql-metric-auditor-1.5b-GGUF

## Resumen

`sql-metric-auditor-1.5b-GGUF` es un modelo de 1.5B parámetros derivado de `Qwen/Qwen2.5-1.5B-Instruct` mediante fine-tuning con LoRA, publicado por el usuario `heartandkarma`. Su tarea es auditar consultas SQL de métricas: recibe el DDL del almacén de datos, la definición de granularidad de la métrica, la pregunta de negocio y una consulta candidata, y devuelve un JSON estricto que identifica si la consulta es correcta o contiene un defecto.

El modelo se centra en dos fallos habituales en analítica: `join_fanout_double_count` (un join con una tabla hija por debajo del grano de la tabla de hechos que multiplica filas e infla agregados) y `missing_required_scope_or_window_bug` (ausencia de un predicado de ámbito de inquilino o de ventana temporal). Está pensado para ejecutarse en CPU con `llama.cpp` u Ollama, lo que lo hace desplegable en entornos sin GPU dedicada.

La relevancia práctica está en la validación previa de SQL generado por LLM o escrito a mano antes de llegar a un panel de BI. No obstante, la propia model card advierte de que todas las métricas publicadas se miden sobre datos sintéticos generados por el mismo generador que produjo el conjunto de entrenamiento, por lo que reflejan un techo del generador y no precisión en datos reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tuning LoRA sobre Qwen2.5-1.5B-Instruct) |
| Parámetros totales | No disponible (el recuento de parámetros del Hub está sin verificar; no se infiere del tamaño de pesos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF cuantizado (no se detallan los niveles concretos en la información disponible) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de la familia Qwen2.5. Sobre esa base se aplicó un fine-tuning con LoRA durante 3 épocas sobre 1.094 filas sin fuga de datos, con 207 pasos de entrenamiento y una pérdida final de 0,1574, en aproximadamente 4,1 minutos sobre una NVIDIA A100. Los adaptadores se fusionaron a bf16 y después se cuantizaron a GGUF para su distribución.

El objetivo de entrenamiento es una tarea de clasificación estructurada: emitir JSON con un veredicto pass/fail y un tipo de defecto de tres clases. La model card no detalla la composición del dataset de entrenamiento más allá de indicar que las filas son sintéticas y generadas con plantillas y "trampas" del mismo generador que el conjunto de evaluación. No hay información disponible sobre RLHF, DPO ni otras fases de alineamiento adicionales.

## Capacidades

- Generación de texto y clasificación estructurada con salida JSON estricta (100,0 % de JSON válido según el autor en el conjunto de evaluación).
- Auditoría de corrección de métricas SQL: veredicto pass/fail y clasificación del tipo de defecto en tres clases.
- Detección específica de `join_fanout_double_count` y `missing_required_scope_or_window_bug`.
- Razonamiento de un solo paso sobre esquema, granularidad de métrica y pregunta de negocio; no se documenta soporte de agentes ni razonamiento multi-paso.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: no se documenta modo de razonamiento, visión ni audio. La model card no menciona etiquetas think.

## Casos de uso

- **Validación previa de SQL generado por LLM**: insertar el modelo como paso de filtro entre un generador text-to-SQL y el almacén de datos. Dado el DDL y la definición de la métrica, el modelo emite un veredicto JSON; si marca defecto, la consulta se rechaza o se reenvía al generador con la señal de error.
- **Control de calidad en pipelines de BI**: auditar consultas nuevas antes de publicarlas en un panel. La detección de fanout por join y de ventanas temporales ausentes cubre dos causas frecuentes de cifras infladas o fuera de rango.
- **Revisión en integración continua de repositorios de analítica**: ejecutar el modelo sobre cada pull request que añada o modifique consultas de métricas, usando la salida JSON como condición de bloqueo o aviso.
- **Despliegue en entornos sin GPU**: al distribuirse en GGUF y ejecutarse con `llama.cpp` u Ollama en CPU, encaja en servidores de integración continua o estaciones de trabajo de analistas donde no hay acelerador dedicado.
- **Formación de analistas**: usar la clasificación del tipo de defecto como explicación automática de por qué una consulta está mal, con un coste de inferencia bajo.
- **Generación de conjuntos de casos de prueba**: emplear el veredicto y la etiqueta de defecto para etiquetar consultas candidatas en un banco de pruebas interno, siempre que se valide antes la tasa de acierto sobre datos propios.
- **Auditoría de consultas heredadas**: pasar por el modelo un inventario de consultas existentes para priorizar las que presentan patrones de fanout o de ámbito incompleto.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y en la model card, medidos sobre 200 filas retenidas de `heartandkarma/sql-metric-correctness-eval-200-sample` (SQLMetricBench held-out 200). Las métricas del `model-index` figuran como no verificadas.

| Métrica | Modelo | Base (Qwen2.5-1.5B-Instruct) |
|---|---|---|
| Exact verdict accuracy (pass/fail) | 99,0 % | 47,0 % |
| Verdict macro-F1 | 0,9889 | 0,3652 |
| Defect-type accuracy (3 clases) | 99,0 % | 0,0 % |
| Defect-type macro-F1 | 0,9899 | 0,0000 |
| Falsos "pass" en consultas defectuosas | 1,5 % | 29,5 % |
| JSON válido según esquema | 100,0 % | No disponible |

Advertencia del propio autor: estas cifras se miden sobre filas sintéticas producidas por el mismo generador que las filas de entrenamiento, con las mismas plantillas y trampas, sin ruido de OCR ni consultas reales de almacén. Reflejan aprendizaje de tarea, esquema y patrón de trampa, no precisión en producción. La model card indica además que no se publica una cifra de precisión para este checkpoint concreto fuera de ese conjunto sintético.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita. Al ser un modelo de 1.5B en GGUF, la inferencia puede ejecutarse en CPU; el tamaño del repositorio es de 2,6 GB, lo que incluye varios ficheros de cuantización.
- **GPU recomendadas**: no se especifican en la información disponible. El autor indica ejecución en CPU mediante `llama.cpp` u Ollama.
- **Cabe en GPU de consumo**: no confirmado en la información proporcionada; el entrenamiento se realizó en una NVIDIA A100, pero no se documentan requisitos de inferencia por GPU.
- **Opciones de despliegue**: `llama.cpp`, Ollama y, por la etiqueta `endpoints_compatible`, endpoints compatibles del Hub. No se mencionan vLLM ni TGI.
- **Latencia y throughput**: no disponibles. Solo se documenta el coste de entrenamiento: 207 pasos en 4,1 minutos sobre una A100.

## Comparativa con modelos similares

No se han publicado comparativas con otros auditores SQL en la información disponible. Como referencia de la misma categoría y tamaño, se puede contrastar con el modelo base del que deriva:

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sql-metric-auditor-1.5b-GGUF` | 1.5B (según nombre y base) | No disponible | Auditoría de corrección de métricas SQL con salida JSON | Apache-2.0 | GGUF en Hugging Face |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1.5B | No disponible en la información proporcionada | Instrucciones generales | Apache-2.0 | Pesos en Hugging Face |

El resto de alternativas específicas de auditoría SQL no está disponible en la información proporcionada.

## Limitaciones y advertencias

- **Techo del generador sintético**: todas las métricas publicadas proceden de datos sintéticos del mismo generador que el entrenamiento. El autor recomienda volver a evaluar sobre datos propios desidentificados antes de citar cualquier cifra a un cliente.
- **Idioma**: solo inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- **Alcance de defectos**: el modelo está entrenado para dos patrones concretos (`join_fanout_double_count` y `missing_required_scope_or_window_bug`) más la clase de consulta correcta. Otros errores de métrica no cubiertos pueden clasificarse de forma incorrecta.
- **Riesgo de falso "pass"**: aunque el autor reporta un 1,5 % en el conjunto sintético, no hay evidencia de esa tasa en consultas reales.
- **Contexto**: la longitud de contexto no está documentada, lo que impide planificar entradas con DDL extensos.
- **Licencia**: los pesos son Apache-2.0, pero la model card indica que el conjunto etiquetado de evaluación, el grader determinista y el desglose por tipo de error no se distribuyen con los pesos; se ofrecen aparte mediante pago en USDC. La licencia comercial de ese paquete de evaluación es independiente de la licencia Apache-2.0 de los pesos.
- **Dependencia de proveedor en la evaluación**: la verificación independiente de las cifras declaradas requiere adquirir el paquete de evaluación, lo que limita la reproducibilidad.
- **Formato de salida**: el uso en producción exige validar el JSON contra un esquema y gestionar los casos de salida no conforme, aunque el autor reporte un 100 % de validez en su conjunto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/sql-metric-auditor-1.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de evaluación: https://huggingface.co/datasets/heartandkarma/sql-metric-correctness-eval-200-sample
- Arena comparativa de 13 modelos GGUF: https://heartandkarma-amber-gguf-benchmark-arena.static.hf.space/
- Página de pago del paquete de evaluación: https://amberprotocol.org/pay/pack-sql-metric-eval
- Mega-bundle de evaluación: https://amberprotocol.org/pay/eval-mega-bundle-199
- Servidor MCP de evaluación: https://amberprotocol.org/mcp
- API x402: https://x402.amberprotocol.org
- Auditor DID Terminal 3: https://t3.amberprotocol.org
