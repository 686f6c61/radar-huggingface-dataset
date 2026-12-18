# acoyfellow/spore-triage

## Resumen

`acoyfellow/spore-triage` es un modelo de clasificación de texto basado en `answerdotai/ModernBERT-base` (encoder transformer de ~149,6 millones de parámetros) afinado para enrutar la causa raíz de fallos en llamadas a herramientas MCP (Model Context Protocol). Clasifica un informe de error en una de cinco categorías: configuración de usuario, carencia de scope OAuth, deriva de la API o especificación upstream, bug del harness MCP o error del propio modelo.

Lo desarrolla el usuario de Hugging Face `acoyfellow` y se publica con licencia MIT. Su relevancia práctica radica en que aborda un problema específico de los pipelines de agentes: distinguir si un fallo de tool calling proviene del usuario, del proveedor, de la infraestructura o del modelo. Al ser un encoder pequeño y rápido (17 ms p50 en Apple Silicon MPS), está pensado para ejecutarse como clasificador ligero dentro de un bucle de agentes o de observabilidad, no como generador.

El checkpoint es una versión v0.1 entrenada sobre datos sintéticos y contrafactuales (~1.528 documentos), por lo que el autor lo presenta explícitamente como una base para validar el pipeline de señal y calibración, no como un modelo listo para producción estricta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 149.608.709 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso trunca a 256 tokens) |
| Tipos de cuantizacion | no disponible (pesos en fp16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16, ~289 MB) |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer de ~149,6 M de parámetros con atención de contexto largo, y se ha afinado como clasificador de secuencias con cinco clases (`user_config`, `oauth_scope`, `upstream_spec`, `mcp_harness`, `model_mistake`). El entrenamiento se realizó sobre 1.528 documentos contrafactuales emparejados, divididos en 1.102 de entrenamiento, 213 de validación y 213 de test, con separación estricta por `group_id` contrafactual y verificación de cero solapamientos exactos, de grupo y casi duplicados.

El dataset se aumentó con generaciones de Cloudflare Workers AI (`@cf/meta/llama-3.1-8b-instruct-fast`). El autor reporta una temperatura de calibración de 1,2605 y umbrales calibrados para TPR al 1 % y al 0,1 % de FPR. No se documenta el número de tokens de entrenamiento ni la composición detallada del dataset más allá de la descripción contrafactual.

## Capacidades

- Clasificación de texto en cinco clases de causa raíz para fallos de herramientas MCP.
- Enrutamiento de informes de error compuestos por llamada a herramienta, error y reporte.
- Detección de errores de configuración de usuario (planes, IDs mal escritos).
- Detección de carencias o caducidades de scope OAuth.
- Detección de deriva de API o especificación upstream (5xx, divergencias con OpenAPI).
- Detección de bugs del harness MCP (caídas de isolate, truncado de JSON, wrappers rotos).
- Detección de errores del modelo (argumentos inválidos pese a esquema claro).
- Salida de probabilidades por clase apta para umbrales de decisión calibrados.
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Observabilidad de agentes: clasificar automáticamente los fallos de tool calling registrados en producción para asignar la incidencia al equipo correcto (usuario, proveedor, infraestructura o modelo) y reducir el tiempo de triaje.
- Enrutamiento de tickets de soporte: dado un informe de error de un cliente que usa herramientas MCP, predecir si el problema es de configuración de cuenta o de scope OAuth antes de escalar a ingeniería.
- Guardarraíl en pipelines de CI/CD: ejecutar el clasificador sobre errores de integración de herramientas para distinguir fallos de esquema upstream de bugs del propio harness y bloquear despliegues defectuosos.
- Monitorización de deriva de proveedores: agrupar errores clasificados como `upstream_spec` para detectar cambios de API no anunciados en proveedores externos.
- Evaluación de modelos en bucle: etiquetar fallos de argumentos inválidos como `model_mistake` para medir la tasa de errores de un modelo generador en tareas de tool calling.
- Filtrado previo a escalado humano: usar el umbral calibrado al 0,1 % de FPR para descartar con alta confianza los fallos claramente atribuibles a configuración de usuario.
- Análisis post-mortem: clasificar lotes de logs de incidentes para construir histogramas de causas raíz por periodo y por proveedor.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 en test held-out | 1,0000 |
| Accuracy en test held-out | 1,0000 |
| TPR @ 1 % FPR | 1,0000 (umbral 0,0013688440364368895) |
| TPR @ 0,1 % FPR | 1,0000 (umbral 0,0013688440364368895) |
| Latencia p50 por muestra (Apple Silicon MPS) | 17,0 ms |
| Presets manuales no vistos | 6/6 coincidencia exacta |

Los resultados perfectos deben interpretarse con cautela: el propio autor advierte que el checkpoint se entrenó sobre datos sintéticos y contrafactuales, por lo que estas métricas reflejan el ajuste al conjunto de evaluación y no necesariamente el rendimiento sobre tráfico real.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,3 GB en fp16 (289 MB de pesos); menos de 0,2 GB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en CPU y en Apple Silicon (MPS).
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: `transformers` (PyTorch), exportación a ONNX, y potencialmente `llama.cpp`/`Ollama` si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: 17,0 ms p50 por muestra en Apple Silicon MPS según el autor; no se reportan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| acoyfellow/spore-triage | 149,6 M | no disponible | Clasificación de fallos MCP (5 clases) | MIT | Hugging Face |
| answerdotai/ModernBERT-base | ~149 M | 8.192 tokens (según documentación del base) | Encoder base, sin cabeza de clasificación | MIT | Hugging Face |
| Otros clasificadores de triaje de errores | no disponible | no disponible | Clasificación de errores | no disponible | no disponible |

No se dispone de modelos comparables directamente en la información proporcionada más allá del modelo base del que deriva.

## Limitaciones y advertencias

- Entrenado sobre datos sintéticos y contrafactuales (~1.528 documentos); el autor recomienda ampliar con tráfico real y recalibrar sobre al menos 2.000 ejemplos de validación limpios para producción a 0,1 % de FPR.
- Las métricas perfectas (Macro-F1 = 1,0000) probablemente no se generalizan a datos reales.
- No se documentan los idiomas soportados; el modelo base es principalmente inglés, por lo que el rendimiento en castellano es incierto.
- Riesgo de sobreajuste a los patrones sintéticos de los informes de error de ejemplo (formato TOOL_CALL / ERROR / REPORT).
- Licencia MIT permite uso comercial sin restricciones, pero el modelo no está destinado a generación ni a decisiones autónomas sin supervisión.
- No apto para clasificar errores fuera del dominio MCP; las cinco clases son específicas de fallos de tool calling.
- Longitud de contexto efectiva no documentada; el ejemplo trunca a 256 tokens, lo que puede perder información en informes largos.

## Enlaces

- Hugging Face: https://huggingface.co/acoyfellow/spore-triage
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Cloudflare Workers AI (proveedor de datos de aumento): no disponible en la información proporcionada.
