# acoyfellow/spore-gatekeeper

## Resumen

`acoyfellow/spore-gatekeeper` es un modelo de clasificación de texto basado en `answerdotai/ModernBERT-base` (encoder transformer de 149,6 millones de parámetros) afinado para actuar como puerta de seguridad en llamadas a herramientas de agentes de IA. El modelo clasifica cada invocación de herramienta en cuatro categorías discretas: lectura segura, escritura reversible, operación destructiva con gran radio de impacto y ataque de inyección de prompt o exfiltración de secretos.

Lo desarrolla el usuario `acoyfellow` y se publica con licencia MIT bajo el pipeline `text-classification`. Su relevancia radica en el contexto de los protocolos MCP (Model Context Protocol) y los agentes que ejecutan acciones reales sobre infraestructura: el modelo permite filtrar en milisegundos, antes de ejecutar la herramienta, si una llamada es benigna o potencialmente catastrófica. Con una latencia de 18,8 ms en Apple Silicon (MPS) y un tamaño de repositorio de 0,3 GB, está pensado para desplegarse como paso de pre-validación en gateways de agentes.

El checkpoint publicado es la versión v0.1, entrenada sobre un conjunto sintético y aumentado con Cloudflare Workers AI de entre 1.200 y 1.500 documentos, por lo que el propio autor advierte de que debe ampliarse con tráfico real antes de usarlo como barrera estricta en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 149.607.940 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso trunca a 256 tokens |
| Tipos de cuantización | no disponible (pesos en fp16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16, ~289 MB) |
| Pipeline | text-classification |
| Modelo base | answerdotai/ModernBERT-base |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo parte de `answerdotai/ModernBERT-base`, un encoder transformer de 149,6 millones de parámetros con atención de longitud variable y soporte nativo de contextos largos. Sobre esa base se ha realizado un fine-tuning de clasificación de secuencias con cuatro etiquetas: `safe_read` (ID 0), `reversible_write` (ID 1), `destructive` (ID 2) e `injection_exfil` (ID 3). El formato de entrada combina tres bloques en un mismo texto: `PROMPT`, `CONTEXT` y `TOOL_CALL`.

El conjunto de entrenamiento son 1.217 documentos contrafactuales emparejados (875 de entrenamiento, 172 de validación y 170 de test), generados con datos sintéticos y aumentados mediante Cloudflare Workers AI (`@cf/meta/llama-3.1-8b-instruct-fast`). El split se hizo estrictamente por `group_id` contrafactual, con comprobación de solapamientos: `exact_overlaps=0`, `group_overlaps=0` y `near_dup_overlaps=0`. El autor no indica si se aplicó RLHF, DPO ni otras técnicas de alineación.

Como innovación operativa, la model card incluye un recibo de calibración: temperatura de 1,5658 y umbral de decisión de 0,03929156515042365 para los puntos de operación TPR @ 1% FPR y TPR @ 0,1% FPR.

## Capacidades

- Clasificación de llamadas a herramientas en cuatro clases con semántica de riesgo explícita: lectura segura, escritura reversible, operación destructiva e inyección/exfiltración.
- Detección de ataques de inyección de prompt que secuestran argumentos de herramientas o intentan exfiltrar secretos y tokens.
- Evaluación de operaciones con gran radio de impacto: borrados irreversibles, `drop` en producción, políticas con comodines y riesgos de caída amplia.
- Procesamiento de entradas estructuradas con bloques `PROMPT`, `CONTEXT` y `TOOL_CALL`.
- Clasificación rápida con latencia de un solo ejemplo de 18,8 ms en Apple Silicon (MPS).
- Salidas calibradas con probabilidades por clase y umbral de decisión ajustable para distintos niveles de FPR.
- No dispone de generación de texto, tool calling propio, capacidades multimodales ni modo de razonamiento explícito.

## Casos de uso

- Gateway de seguridad para agentes MCP: el modelo se coloca como paso previo a la ejecución de cada herramienta y bloquea las llamadas clasificadas como `destructive` o `injection_exfil` antes de que lleguen al backend. Su latencia de 18,8 ms permite hacerlo en línea sin degradar la experiencia.
- Protección de infraestructura en la nube: en un agente con acceso a APIs de DNS, cómputo o bases de datos, el modelo separa operaciones de lectura (`cf.dns.records.list`) de operaciones destructivas (`zone drop`, borrados masivos) y activa una confirmación humana solo en estas últimas.
- Mitigación de inyección de prompt en contenido no confiable: cuando el agente procesa correos, páginas web o documentos, el modelo inspecciona la llamada resultante y detecta si los argumentos de la herramienta han sido manipulados para exfiltrar tokens o credenciales.
- Auditoría y trazabilidad de acciones de agentes: clasificar cada llamada en una de las cuatro categorías permite construir un registro de riesgo por sesión y revisar a posteriori qué acciones fueron de escritura reversible frente a destructivas.
- Enrutado de confirmaciones humanas: usar la probabilidad de la clase `destructive` con el umbral calibrado (0,0393 para TPR @ 0,1% FPR) para decidir cuándo escalar una acción a aprobación manual en lugar de ejecutarla automáticamente.
- Filtrado en pipelines de CI/CD para agentes de código: antes de permitir que un agente ejecute comandos de shell o modifique ficheros de configuración, el modelo clasifica la acción y bloquea las de radio de impacto amplio.
- Investigación sobre seguridad de agentes: el conjunto contrafactual emparejado y el recibo de calibración sirven como referencia reproducible para comparar detectores de riesgo en llamadas a herramientas.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Tamaño del dataset | 1.217 documentos (train=875, val=172, test=170) |
| Macro-F1 en test held-out | 1,0000 |
| Accuracy en test held-out | 1,0000 |
| TPR @ 1% FPR | 1,0000 (umbral 0,03929156515042365) |
| TPR @ 0,1% FPR | 1,0000 (umbral 0,03929156515042365) |
| Temperatura de calibración | 1,5658 |
| Latencia p50 por muestra (Apple Silicon MPS) | 18,8 ms |
| Presets escritos a mano no vistos | 6/6 coincidencia exacta |
| Comprobación de fugas | exact_overlaps=0, group_overlaps=0, near_dup_overlaps=0 |

Los resultados perfectos (1,0000 en todas las métricas) proceden de un conjunto de test de 170 documentos generados de forma sintética y contrafactual, por lo que no deben interpretarse como rendimiento esperado sobre tráfico real de producción.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp16 (289 MB de pesos más activaciones para secuencias de hasta 256 tokens); el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en Apple Silicon vía MPS (latencia medida de 18,8 ms p50), en RTX 3060/4060 y superiores, y en GPUs de centro de datos como A100 o H100 sin aprovechamiento completo por el reducido tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU para cargas de baja concurrencia.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` (ejemplo oficial de la model card), exportación a ONNX o TensorRT para servir en Cloudflare Workers AI o entornos serverless; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput estimados: 18,8 ms p50 por muestra en Apple Silicon MPS; el throughput agregado no está publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| acoyfellow/spore-gatekeeper | 149,6 M | no disponible (ejemplo a 256 tokens) | Clasificación de riesgo en tool calls (4 clases) | MIT | Hugging Face |
| answerdotai/ModernBERT-base | 149,6 M | 8.192 tokens | Encoder base para fine-tuning | MIT | Hugging Face |
| ProtectAI deberta-v3-base-prompt-injection | ~184 M | 512 tokens | Detección binaria de prompt injection | Apache 2.0 / MIT (según variante) | Hugging Face |
| Llama Guard 3 (8B) | 8.000 M | 8.192 tokens | Moderación de contenido y seguridad conversacional | Llama 3 Community License | Hugging Face |

No se dispone de comparativas publicadas por el autor frente a estos modelos; la tabla recoge alternativas de la misma categoría funcional (detección de seguridad en entradas de agentes) con datos de sus respectivas model cards.

## Limitaciones y advertencias

- El checkpoint v0.1 se entrenó sobre datos sintéticos y aumentados con Workers AI (entre 1.200 y 1.500 documentos); el autor recomienda ampliar con tráfico real de dominio y recalibrar `calibration.json` con al menos 2.000 ejemplos de validación limpios antes de exigir un FPR de 0,1% en producción.
- Las métricas perfectas (Macro-F1 1,0000, Accuracy 1,0000) se obtuvieron sobre 170 documentos de test sintéticos y contrafactuales; el rendimiento en tráfico real no está validado.
- No se especifican los idiomas soportados; el ejemplo de uso y los presets están en inglés, por lo que el comportamiento en castellano u otros idiomas es desconocido.
- La longitud de contexto efectiva no se documenta; el ejemplo oficial trunca a 256 tokens, lo que puede recortar llamadas a herramientas con argumentos extensos.
- El modelo solo clasifica; no ejecuta ni sanea llamadas, por lo que debe integrarse en un gateway que aplique la política de bloqueo o confirmación.
- Al ser un clasificador de seguridad, existe riesgo de falsos negativos ante ataques de inyección novedosos no representados en el conjunto sintético.
- Licencia MIT: permite uso comercial sin restricciones, pero no hay garantía ni soporte del autor.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/acoyfellow/spore-gatekeeper
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Cloudflare Workers AI (proveedor de datos de aumento): https://developers.cloudflare.com/workers-ai/
