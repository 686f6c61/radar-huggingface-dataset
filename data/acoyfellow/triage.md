# acoyfellow/triage

## Resumen

`acoyfellow/triage` es un modelo de clasificación de texto basado en `answerdotai/ModernBERT-base` (~149,6 millones de parámetros) afinado para enrutar la causa raíz de fallos en llamadas a herramientas MCP (Model Context Protocol). Clasifica cada fallo en una de cinco categorías: configuración de usuario o cuenta, falta de ámbito OAuth, deriva de la API o especificación upstream, bug del harness MCP y error del propio modelo.

El modelo resuelve un problema operativo concreto en sistemas de agentes: cuando una llamada a herramienta falla, determinar si el fallo es responsabilidad del usuario, del proveedor, de la infraestructura del agente o del modelo. Está entrenado sobre grupos contrafactuales emparejados, con separación estricta por `group_id` y sin solapamientos entre train, validación y test.

Es relevante ahora porque la seguridad de agentes y el enrutado de errores en pipelines MCP son áreas activas de ingeniería. El checkpoint v0.1 es un modelo pequeño (0,3 GB en el repositorio, pesos en fp16) con latencia de 17 ms por muestra en Apple Silicon MPS, pensado para señal rápida y calibración, no para producción estricta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 149.608.709 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el ejemplo de uso trunca a 256 tokens) |
| Tipos de cuantizacion | No disponible (pesos almacenados en fp16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16, ~289 MB) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer moderno con atención de contexto largo y eficiencia mejorada frente a BERT clásico. Sobre esa base se ha realizado un ajuste fino para clasificación de secuencias con cinco clases, usando `AutoModelForSequenceClassification`.

El conjunto de entrenamiento está formado por 1.528 documentos contrafactuales emparejados (train=1.102, val=213, test=213), generados de forma sintética y aumentados con Cloudflare Workers AI (`@cf/meta/llama-3.1-8b-instruct-fast`). La partición se hizo estrictamente por `group_id` contrafactual, con comprobación de solapamientos: `exact_overlaps=0`, `group_overlaps=0` y `near_dup_overlaps=0`. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre etiquetas de causa raíz.

## Capacidades

- Clasificación de texto en cinco clases de causa raíz de fallos MCP: `user_config`, `oauth_scope`, `upstream_spec`, `mcp_harness` y `model_mistake`.
- Procesamiento de informes estructurados con secciones de llamada a herramienta, error y reporte.
- Salida de probabilidades por clase mediante softmax, con temperatura de calibración de 1,2605.
- Calibración para umbrales estrictos de falsos positivos (TPR @ 1% FPR y @ 0,1% FPR).
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un clasificador.

## Casos de uso

- Enrutado de errores en orquestadores de agentes MCP: tras una llamada fallida a herramienta, el modelo clasifica el fallo y dirige la alerta al equipo responsable (usuario, proveedor de identidad, API upstream, infraestructura del harness o equipo de prompts), reduciendo el tiempo de triaje manual.
- Detección de brechas de ámbito OAuth en integraciones: clasificar como `oauth_scope` los fallos 403 por permisos faltantes permite activar automáticamente flujos de step-up de autorización en lugar de reintentar la llamada.
- Monitorización de deriva de especificaciones upstream: los fallos clasificados como `upstream_spec` pueden alimentar alertas cuando una API cambia respecto a su esquema OpenAPI publicado, antes de que afecten a producción.
- Diagnóstico de bugs del harness MCP: clasificar fallos como `mcp_harness` (crashes de isolate, truncado de JSON, wrappers rotos) permite separar problemas de infraestructura de los errores del modelo en paneles de observabilidad.
- Evaluación de calidad de modelos en pipelines de agentes: contar los fallos etiquetados como `model_mistake` sirve como métrica continua de fiabilidad del modelo en uso real, con argumentos inválidos pese a documentación clara.
- Filtrado previo en sistemas de soporte: en una cola de tickets de integración, clasificar automáticamente la causa raíz de cada fallo MCP acelera la asignación y evita escalados innecesarios al proveedor.
- Señal de seguridad de agentes: el etiquetado `agent-safety` indica que el modelo puede integrarse en mecanismos de contención que deciden si un fallo requiere intervención humana o reintento automático.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 en test retenido | 1,0000 |
| Exactitud en test retenido | 1,0000 |
| TPR @ 1% FPR (calibrado) | 1,0000 (umbral 0,0013688440364368895) |
| TPR @ 0,1% FPR (calibrado) | 1,0000 (umbral 0,0013688440364368895) |
| Temperatura de calibración | 1,2605 |
| Latencia p50 por muestra (Apple Silicon MPS) | 17,0 ms |
| Presets manuales no vistos | 6/6 coincidencia exacta |

Los resultados perfectos se obtienen sobre un test sintético contrafactual; el propio autor advierte de que no deben extrapolarse a tráfico real sin recalibración.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp16 para los pesos, más el overhead de activaciones y tokenizador; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en CPU y en Apple Silicon (MPS), donde se midió la latencia de 17 ms.
- Cabe en GPUs consumer como RTX 3060, RTX 4090 o incluso iGPU modernas.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`; exportación a ONNX o cuantización a int8 son viables aunque no están documentadas por el autor.
- Latencia y throughput: p50 de 17,0 ms por muestra en Apple Silicon MPS; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `acoyfellow/triage` | 149,6 M | No disponible | Clasificación de causa raíz MCP (5 clases) | MIT | Hugging Face |
| `answerdotai/ModernBERT-base` | ~149 M | No disponible en la información | Encoder base, sin cabeza de clasificación | MIT | Hugging Face |
| Clasificadores BERT-base afinados | ~110 M | 512 tokens típicos | Clasificación de texto genérica | Variable | Hugging Face |

No hay modelos directamente comparables publicados para la tarea específica de enrutado de causa raíz de fallos MCP en la información disponible; la comparación con ModernBERT-base es por ser el modelo base, y con BERT-base por categoría de encoder de clasificación.

## Limitaciones y advertencias

- El checkpoint v0.1 se entrenó sobre datos sintéticos y aumentados con Workers AI (~1,2k-1,5k documentos); el autor recomienda ampliar con tráfico real específico del dominio y recalibrar `calibration.json` sobre al menos 2.000 ejemplos de validación limpios para producción con 0,1% FPR.
- Los resultados perfectos (Macro-F1 de 1,0000) sobre test sintético no garantizan generalización a fallos reales; el riesgo de sobreajuste al dominio sintético es alto.
- Idiomas soportados no disponibles; el entrenamiento parece centrado en textos en inglés según los ejemplos.
- Longitud de contexto no documentada; el ejemplo trunca a 256 tokens, por lo que informes largos pueden perder información relevante.
- Licencia MIT permite uso comercial, pero al ser un modelo de clasificación no genera texto ni razona; no debe usarse como agente.
- Sesgos conocidos no documentados; al entrenarse con datos sintéticos de Cloudflare Workers AI puede estar sesgado hacia patrones de esa plataforma.
- No apto para decisiones de seguridad autónomas sin supervisión humana, dado el estado v0.1 y la falta de validación en tráfico real.

## Enlaces

- Hugging Face: https://huggingface.co/acoyfellow/triage
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Cloudflare Workers AI (modelo usado en aumento de datos): https://developers.cloudflare.com/workers-ai/
