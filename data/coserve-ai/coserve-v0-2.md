# coserve-ai/CoServe-V0.2

## Resumen
CoServe-V0.2 es un ajuste fino (SFT) de Qwen4-35B-A3B orientado a ingeniería CAD/CAE 3D agéntica, desarrollado por coserve-ai. El modelo está especializado en orquestar el SDK de Python CadFlow para construir, modificar y verificar modelos paramétricos 3D mediante interacción multi-turno con herramientas, con capacidad de exportar entregables en STEP, GLB, STL, DXF y dibujos técnicos o informes. Se publica como checkpoint completo en BF16, fusionado a partir de trayectorias de ingeniería CAD de CoServe, y conserva las cabezas de decodificación especulativa MTP del modelo base. Con 56.800 millones de parámetros totales según metadatos del Hub, arquitectura Qwen4 MoE y una ventana de contexto de 262.144 tokens, resulta relevante porque cubre un nicho industrial poco atendido (CAD 3D paramétrico con verificación geométrica B-Rep) y porque incluye una evaluación pública sobre 552 tareas agénticas y un holdout de 200 tareas con métricas de solidez y solapamiento volumétrico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixto de Expertos (MoE) Qwen4, con capas de atención lineal/SSM y decodificación especulativa MTP (NEXTN) |
| Parámetros totales | 56.823.261.843 (~56,8 mil millones) |
| Parámetros activos | No disponible de forma explícita; el modelo base referenciado es Qwen4-35B-A3B, lo que sugiere ~3 mil millones activos |
| Longitud de contexto | 262.144 tokens (valor configurado en el ejemplo de despliegue) |
| Tipos de cuantización | BF16 (checkpoint completo fusionado); cuantizaciones GGUF/AWQ/FP8 no publicadas por el autor |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 113,7 GB), compatible con `transformers` |

## Arquitectura y entrenamiento
El modelo se construye sobre Qwen4-35B-A3B, una arquitectura MoE de la familia Qwen4 combinada con capas de atención lineal/mamba (SSM), atención con indexador QSA en FP8 y estado Mamba en BF16 durante la inferencia. Las cabezas especulativas `mtp.*` del checkpoint base se preservan intactas, lo que permite usar decodificación especulativa nativa con NEXTN (3 pasos, top-k 1, 4 tokens borrador) en SGLang y mejorar el rendimiento en generación multi-token.

El entrenamiento consiste en un ajuste fino supervisado (SFT) sobre trayectorias de ingeniería CAD de CoServe, con marcas de razonamiento tipo "think" y llamadas estructuradas a herramientas de CadFlow. No se detalla en la information disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF/DPO posteriores. Sí se documenta que la inferencia debe ejecutarse con las llamadas de parser `--tool-call-parser qwen4` y `--reasoning-parser qwen4`, lo que confirma el uso nativo de bloques de razonamiento y tool calling estructurado.

## Capacidades
- Generación de texto y razonamiento de tipo agente con bloques de razonamiento internos (etiquetas think).
- Modelado CAD paramétrico 3D de extremo a extremo mediante el SDK de Python CadFlow (`cadflow`).
- Inspección multi-turno de geometría B-Rep y ficheros STEP.
- Autoverificación geométrica: el agente comprueba sólidos, volúmenes, bounding boxes y recuperación de errores.
- Exportación de entregables: STEP, GLB, STL, DXF, planos técnicos e informes de ingeniería.
- Tool calling estructurado y multi-turno, con parser específico qwen4.
- Razonamiento multi-paso y planificación agéntica para tareas de ingeniería.
- Capacidad multilingüe limitada a inglés y chino.
- Entrada de imagen y texto según los tags del Hub (`image-text-to-text`), aunque no se detalla aplicación concreta en la model card.
- Decodificación especulativa nativa a través de las cabezas MTP preservadas.

## Casos de uso
- Generación automática de modelos CAD paramétricos a partir de especificaciones en texto o tablas de requisitos, usando CadFlow como backend y verificando la solidez del modelo resultante.
- Modificación iterativa de piezas existentes: el agente inspecciona un STEP, propone cambios paramétricos, los aplica con CadFlow y valida con IoU volumétrico frente al original.
- Tareas de ingeniería en entornos de producción de diseño: exportación directa de STEP/GLB/STL/DXF permitiendo integrar el modelo en pipelines que conviertan requisitos en entregables listos para fabricación.
- Copiloto CAD en entornos interactivos: conversaciones multi-turno con contexto de hasta 262.144 tokens para revisar ensamblajes complejos, recuperar documentación y trazar cambios.
- Verificación y control de calidad geométrico: auditoría automática de B-Rep, detección de errores y propuesta de correcciones con self-recovery explícito.
- Generación de planos técnicos y documentación de ingeniería a partir de los modelos generados, con informes generados por el propio agente.
- Automatización de flujos agénticos de CAD en pipelines de CI/CD: se puede lanzar una batería de tareas CAD y comprobar tasas de solidez y regeneración de entregables.
- Integración como servicio con parser de tool calling qwen4 y resultado estructurado para orquestadores existentes (arquitecturas RAG o sistemas multi-agente).

## Benchmarks y rendimiento

Benchmark CoServe 552 tareas CAD (rollout agéntico de extremo a extremo):

| Modelo | Tareas | Tasa de sólido válido | IoU volumétrico medio 3D | IoU ≥ 0,90 | IoU ≥ 0,99 |
|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (base BF16) | 552 | 95,1 % | 45,5 % | 137 | 88 |
| CoServe-V0.2 | 552 | 96,9 % | 47,2 % | 152 | 90 |

Holdout CoServe Delivery-v3 (200 tareas, n=189 comunes evaluadas):

| Modelo | Completado (rc=0) | Tasa de sólido válido | Sólido válido multiparte (n=45) | IoU volumétrico medio 3D | IoU bbox medio |
|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (base BF16) | 198/200 | 93,1 % | 91,1 % | 53,4 % | 62,7 % |
| CoServe-V0.2 | 200/200 | 96,8 % | 97,8 % | 60,8 % | 71,3 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada en BF16: aproximadamente 113,7 GB de pesos más overhead, por lo que requiere 2× GPU de 80 GB (por ejemplo A100 80 GB o H100 80 GB) en configuración tensor-parallel 2, tal como aparece en el ejemplo oficial (`--tp-size 2`).
- GPU recomendadas: H100 80 GB o A100 80 GB en número par (2 o más); configuraciones de 4×GPU para mayor margen de contexto y throughput.
- No cabe en GPU consumer en BF16; para RTX 4090 (24 GB) se requerirían cuantizaciones de 2–4 bits no publicadas por el autor.
- Opciones de despliegue: SGLang recomendado por el autor (`python -m sglang.launch_server`), compatible con `transformers`; no se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Se indica el uso de decodificación especulativa NEXTN (3 pasos, top-k 1, 4 tokens borrador), backend FlashInfer para atención lineal y Triton para verificación.

## Comparativa con modelos similares
No existen en la información disponible datos de otros modelos especializados en CAD agéntico aparte del modelo base Qwen4-35B-A3B, con el que se compara a continuación.

| Modelo | Parámetros totales | Contexto | Licencia | Fortaleza principal |
|---|---|---|---|---|
| CoServe-V0.2 | ~56,8 B (MoE, ~3 B activos) | 262.144 | Apache 2.0 | CAD/CAE agéntico con CadFlow, verificación B-Rep, tool calling qwen4 |
| Qwen4-35B-A3B (base) | ~56,8 B (MoE) | No disponible | Apache 2.0 (presumible) | Modelo generalista de propósito múltiple |
| Otros modelos CAD/agentes | No disponible | No disponible | No disponible | No disponible |

La ventaja de CoServe-V0.2 sobre el base en las evaluaciones publicadas es concreta: +1,8 pp en tasa de sólido válido y +1,7 pp en IoU volumétrico en el benchmark de 552 tareas, y +7,4 pp en IoU volumétrico medio en el holdout Delivery-v3, con 100 % de completado (200/200) frente a 198/200.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan análisis de sesgo; el entrenamiento se centra en trayectorias de CAD/ingeniería, lo que puede degradar la calidad en dominios generales frente al base.
- Riesgo de alucinación: el modelo puede invocar herramientas con parámetros inválidos o producir planes CAD que no converjan; el propio flujo requiere autoverificación geométrica y recuperación de errores, no exenta de fallos (los IoU medios inferiores a 0,5 en el benchmark lo evidencian).
- Limitaciones de idioma: solo inglés y chino; no se garantiza calidad en castellano ni otros idiomas.
- Limitaciones de contexto: aunque la ventana es de 262.144 tokens, el uso con ventanas muy largas implica uso de memoria elevado y backend FlashInfer/Triton específico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de atribución y redistribución; revisar igualmente las licencias del SDK CadFlow y de las dependencias del backend.
- Caveats de producción: el modelo está pensado para entornos aislados por proyecto; la model card recomienda usar "CadFlow skills" y workspaces separados. El despliegue exige dos o más GPUs de 80 GB en BF16, usar parser `qwen4` para tool calling y razonamiento, y preservar `mtp.*` para no perder decodificación especulativa. El pull request de descargas del Hub (119) y likes (1) es bajo, por lo que la comunidad de uso es pequeña.
- La evaluación se ha hecho con el próprio benchmark del autor (CoServe 552 y Delivery-v3), sin validación independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/coserve-ai/CoServe-V0.2
- Checkpoint de referencia mencionado en el ejemplo de despliegue: https://huggingface.co/hongzhuyi/Qwen4-35B-A3B-CoServe-SFT-V2
- Repositorio o documentación de CadFlow: no disponible (referenciado como SDK de Python `cadflow`)
- Paper o informe técnico: no disponible
- Blog o demo: no disponibles
