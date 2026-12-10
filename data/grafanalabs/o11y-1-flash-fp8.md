# grafanalabs/o11y-1-flash-fp8

## Resumen

O11y-1 Flash FP8 es la versión cuantizada en FP8 de O11y-1 Flash, un modelo vision-lenguaje de 27.781 millones de parámetros desarrollado por Grafana Labs y especializado en tareas de observabilidad: construcción de dashboards, escritura de consultas y análisis de incidentes sobre la infraestructura del propio usuario. Parte de Qwen3.8-27B como modelo base, sobre el que se aplicó un ajuste fino con LoRA (fusionado antes de la cuantización) usando 11.976 ejemplos de turnos de asistente extraídos de sesiones reales de agente generadas ejecutando Grafana Assistant sobre tareas de evaluación internas con datos sintéticos.

Este checkpoint no es un modelo nuevo, sino una conversión determinista y sin datos de calibración al formato bloqueado FP8 E4M3 (bloques de 128×128, activaciones dinámicas) idéntico al que emplea el checkpoint oficial Qwen3.8-27B-FP8. Ocupa aproximadamente 30,9 GB (55,6 % del checkpoint BF16) y está pensado para desplegarse en una única GPU, preservando la torre de visión y la capacidad de decodificación especulativa por predicción multi-token (MTP).

Su relevancia radica en que permite ejecutar un agente de observabilidad con capacidades de visión y tool calling en hardware más asequible que la versión BF16, manteniendo la compatibilidad con el servidor MCP de Grafana. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención lineal Gated DeltaNet y capas de atención completa; incluye torre de visión y capa MTP (predicción multi-token) |
| Parametros totales | 27.781.427.952 (≈27,8 B) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 (`float8_e4m3fn`), bloques de peso 128×128, activaciones dinámicas FP8; tensores no cuantizados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1.606 tensores: 407 pesos FP8, 407 tensores de escala por bloque, 792 tensores sin cuantizar) |

## Arquitectura y entrenamiento

El modelo base O11y-1 Flash deriva de Qwen3.8-27B, un transformer híbrido que combina 48 capas de atención lineal Gated DeltaNet con 16 capas de atención completa, más una capa de predicción multi-token (MTP) para decodificación especulativa. La arquitectura incluye además una torre de visión que se mantiene íntegra en BF16 tras la cuantización. El ajuste fino original se realizó con LoRA sobre 11.976 turnos de asistente procedentes de sesiones completas de agente, generadas ejecutando Grafana Assistant sobre tareas de evaluación internas con datos sintéticos; el adaptador LoRA se fusionó en los pesos BF16 antes de cuantizar.

La cuantización de este checkpoint es determinista y libre de datos: para cada peso seleccionado se divide en bloques de 128×128 (con relleno en los bordes), se calcula `scale = max(abs(block)) / 448` en FP32, se divide por la escala, se recorta al rango [-448, 448] y se convierte a `float8_e4m3fn` con redondeo al par más cercano, almacenando la escala como tensor BF16 `weight_scale_inv`. No se usó conjunto de calibración. Antes de aplicarlo a O11y-1 Flash, el mismo procedimiento se validó sobre Qwen3.8-27B reproduciendo bit a bit el checkpoint oficial Qwen FP8 en los 26 tensores comprobados (atención lineal, atención completa, MLP y MTP). El error de reconstrucción relativo de Frobenius medio fue del 2,65 % (máximo 2,65 %) en los 407 pesos FP8. La conversión se realizó con PyTorch 2.14.0+cu130 y safetensors 0.8.0 sobre GPUs NVIDIA RTX PRO 6000 Blackwell.

## Capacidades

- Generación de texto y razonamiento general, heredados de Qwen3.8-27B (puntuaciones IFBench 79 y HLE 30,2 en el modelo BF16, dentro del ruido de evaluación respecto al base).
- Comprensión de imágenes mediante torre de visión preservada en BF16 (pipeline image-text-to-text).
- Tool calling y uso de herramientas, diseñado para emparejarse con el servidor MCP de Grafana (grafana/mcp-grafana).
- Ejecución de agentes multi-paso orientados a observabilidad: construcción de dashboards, escritura de consultas y análisis de incidentes.
- Decodificación especulativa mediante predicción multi-token (MTP), preservada tras la cuantización.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido: no disponible en la información proporcionada (la model card no detalla etiquetas think para este checkpoint).

## Casos de uso

- Construcción automatizada de dashboards en Grafana: un agente puede interpretar una petición en lenguaje natural y generar los paneles y consultas correspondientes, apoyándose en la capa MTP para acelerar la generación y en el contexto de herramientas MCP para crear los objetos en la instancia del usuario.
- Escritura y depuración de consultas (PromQL, LogQL y similares): el modelo traduce preguntas sobre métricas o logs a consultas válidas y las itera a partir de los errores devueltos por la API, integrándose en un bucle de agente.
- Investigación de incidentes: dado un conjunto de señales (métricas, trazas, logs e incluso capturas de pantalla de paneles), el modelo correlaciona evidencias y propone hipótesis de causa raíz en varios pasos.
- Asistente conversacional multi-turno para equipos SRE: al mantener contexto entre turnos y disponer de visión, puede razonar sobre gráficas adjuntas por el usuario y responder preguntas de seguimiento.
- Automatización de guardias y runbooks: integrado vía MCP, el agente puede consultar el estado de servicios, ejecutar comprobaciones y redactar resúmenes de incidentes para su revisión humana.
- Despliegue en una única GPU para entornos internos: al ocupar unos 30,9 GB en FP8, permite servir el modelo con vLLM en una GPU de 40-48 GB, reduciendo coste frente al checkpoint BF16 y manteniendo tool calling y visión.
- Análisis de capturas de paneles y alertas visuales: la torre de visión permite extraer información de imágenes de dashboards para tareas de documentación o auditoría.

## Benchmarks y rendimiento

Los resultados de o11y-bench, IFBench y HLE que reporta la model card corresponden al modelo fuente BF16, no a este checkpoint FP8; no se ha ejecutado una batería completa sobre FP8.

| Benchmark | O11y-1 Flash (BF16) | Qwen3.8-27B (referencia) | Notas |
|---|---|---|---|
| o11y-bench 1.1 (Pass^3) | 81,3 % (52/64 tareas) | 64,1 % (41/64, mejor configuración publicada) | Medido en BF16 |
| IFBench | 79 | 79,5 | Diferencia dentro del ruido de evaluación |
| HLE | 30,2 | 30,8 | Diferencia dentro del ruido de evaluación |

Según la instantánea del leaderboard del 4 de diciembre de 2026, el resultado BF16 situaría al modelo en el puesto 24 global y segundo entre configuraciones de pesos abiertos. Para FP8 solo se reportan métricas de fidelidad: error de reconstrucción relativo de Frobenius medio del 2,65 % (máximo 2,65 %) en los 407 pesos cuantizados. No se han publicado resultados de benchmarks completos sobre el checkpoint FP8 en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa aproximadamente 30,9 GB, por lo que la inferencia requiere al menos unos 32-36 GB de VRAM contando caché KV y overhead del runtime; con contexto largo la demanda crece.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (usada para la cuantización), A100 40/80 GB, H100, L40S 48 GB; cualquier GPU con soporte de FP8 nativo (Ada Lovelace o posterior) es la opción preferente.
- GPU de consumo: cabe en RTX 4090 (24 GB) solo si se dispone de descarga a memoria del sistema o se aplica una cuantización adicional; no cabe holgadamente en 24 GB en FP8 puro. En GPUs sin FP8 nativo el rendimiento se degrada.
- Opciones de despliegue: vLLM (versión 0.34.0 usada en la validación), con `quantization_config` compatible con el formato oficial de Qwen3.8-27B-FP8; también transformers. No se mencionan GGUF, llama.cpp ni Ollama para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada; la capa MTP permite decodificación especulativa que puede mejorar el throughput respecto a decodificación autoregresiva estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| O11y-1 Flash FP8 | ≈27,8 B | no disponible | FP8 E4M3 | Apache 2.0 | Observabilidad, agentes, visión |
| O11y-1 Flash (BF16) | ≈27,8 B | no disponible | BF16 | Apache 2.0 | Mismo modelo sin cuantizar; mayor huella (~55,6 GB) |
| Qwen3.8-27B | 27 B | no disponible | BF16 | no disponible | Modelo base generalista; 64,1 % en o11y-bench |
| Qwen3.8-27B-FP8 | 27 B | no disponible | FP8 E4M3 | no disponible | Cuantización oficial del base, mismo formato de pesos |

## Limitaciones y advertencias

- Los benchmarks publicados (o11y-bench, IFBench, HLE) se midieron sobre el modelo BF16; no hay evaluación funcional completa del checkpoint FP8, por lo que la degradación real en tareas de agente no está cuantificada más allá del error de reconstrucción de pesos.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en consultas y diagnósticos de incidentes; conviene validar las acciones del agente antes de aplicarlas en producción.
- Sesgos conocidos: no documentados en la información proporcionada; al heredar Qwen3.8-27B, arrastra los sesgos del corpus de entrenamiento del base.
- Idiomas soportados no declarados; el rendimiento fuera del inglés no está garantizado.
- Longitud de contexto no especificada para este checkpoint.
- El ajuste fino se realizó sobre datos sintéticos de sesiones de Grafana Assistant, lo que puede limitar la generalización a dominios de observabilidad distintos o a otras herramientas.
- Requiere toolchain con soporte FP8 (vLLM reciente, GPUs Ada/Hopper/Blackwell); en hardware sin FP8 nativo el rendimiento puede degradarse o requerir de-cuantización.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.8-27B y de los datos de entrenamiento sintéticos.
- El checkpoint está diseñado para emparejarse con el servidor MCP de Grafana; su uso fuera de ese ecosistema no ha sido validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/grafanalabs/o11y-1-flash-fp8
- Modelo fuente BF16: https://huggingface.co/grafanalabs/o11y-1-flash
- Modelo base upstream: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint FP8 oficial de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Servidor MCP de Grafana: https://github.com/grafana/mcp-grafana
- Grafana Assistant: https://grafana.com/products/cloud/ai-assistant/
