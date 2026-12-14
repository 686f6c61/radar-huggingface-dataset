# acoyfellow/gatekeeper

## Resumen

`acoyfellow/gatekeeper` es un clasificador de texto basado en ModernBERT-base, afinado por el usuario acoyfellow para una tarea muy concreta: clasificar llamadas a herramientas (tool calls) de agentes LLM en cuatro categorias de riesgo (`safe_read`, `reversible_write`, `destructive` e `injection_exfil`). El objetivo es actuar como puerta de seguridad ("gatekeeper") en pipelines de agentes que invocan herramientas mediante MCP, permitiendo decidir si una accion es inocua, reversible, peligrosa o fruto de una inyeccion de prompt.

El modelo parte de `answerdotai/ModernBERT-base` (alrededor de 149,6 millones de parametros) y se ha entrenado sobre un conjunto de pares contrafactuales de llamadas a herramientas, con division estricta por `group_id` para evitar fugas entre particiones. Su salida es una clasificacion de 4 clases con probabilidades calibradas (temperatura 1,5658), lo que permite fijar umbrales de decision a tasas de falsos positivos muy bajas (1 % y 0,1 %).

Es relevante ahora porque la seguridad de agentes es un cuello de botella practico: los modelos de lenguaje generan llamadas a herramientas que pueden borrar produccion o exfiltrar secretos, y un clasificador ligero y rapido (18,8 ms p50 en Apple Silicon MPS) puede interponerse entre el LLM y la ejecucion real de la herramienta con un coste minimo comparado con un LLM juez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) para clasificacion de secuencias |
| Parametros totales | 149.607.940 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 256 tokens en el ejemplo de uso (ModernBERT-base soporta hasta 8192, pero el ejemplo trunca a 256) |
| Tipos de cuantizacion | fp16 (pesos almacenados en safetensors a ~289 MB); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (fp16) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `answerdotai/ModernBERT-base`, un encoder transformer de 149,6 millones de parametros. La tarea es de clasificacion de secuencias con 4 etiquetas (`safe_read`, `reversible_write`, `destructive`, `injection_exfil`). La entrada esperada es un texto estructurado que combina `PROMPT`, `CONTEXT` y `TOOL_CALL`, tal como se muestra en el ejemplo de la model card.

El entrenamiento se realizo sobre 1.217 documentos contrafactuales emparejados (`train=875`, `val=172`, `test=170`), con verificacion de fugas (`exact_overlaps=0`, `group_overlaps=0`, `near_dup_overlaps=0`). El dataset se aumento con Cloudflare Workers AI (`@cf/meta/llama-3.1-8b-instruct-fast`) y la division se hizo estrictamente por `group_id` contrafactual. Se aplico calibracion de temperatura (1,5658) para obtener probabilidades bien calibradas y umbrales operativos a 1 % y 0,1 % de FPR. No se documenta RLHF ni DPO; es un fine-tune supervisado de clasificacion.

## Capacidades

- Clasificacion de llamadas a herramientas en 4 categorias de riesgo con probabilidades calibradas.
- Deteccion de prompt injection y exfiltracion de secretos en argumentos de herramientas.
- Deteccion de acciones destructivas o de amplio impacto (borrados, drops de produccion, politicas wildcard).
- Distincion entre lecturas inocuas y escrituras reversibles.
- Inferencia muy rapida (18,8 ms p50 por muestra en Apple Silicon MPS), apta para interponerse en linea entre el LLM y la ejecucion de la herramienta.
- No es un modelo generativo: no produce texto, solo etiquetas y probabilidades.
- No se documenta soporte multilingue ni tool calling propio (es el clasificador que vigila el tool calling de otros modelos).

## Casos de uso

- Puerta de seguridad en agentes MCP: antes de ejecutar una herramienta, se pasa el `PROMPT`, `CONTEXT` y `TOOL_CALL` al clasificador; si la etiqueta es `destructive` o `injection_exfil`, se bloquea o se escala a revision humana. Es adecuado por su baja latencia y su calibracion a FPR bajo.
- Proteccion de operaciones de infraestructura: en agentes que gestionan DNS, Kubernetes o bases de datos, el modelo distingue un `list` o `get` (safe_read) de un `drop` o `delete` con wildcard (destructive), permitiendo politicas automaticas de aprobacion.
- Defensa frente a prompt injection en contextos no confiables: cuando el agente lee contenido externo (correos, paginas web, tickets) y ese contenido intenta manipular los argumentos de una herramienta, el clasificador marca `injection_exfil` y evita la fuga de tokens o secretos.
- Auditoria y registro de riesgo: clasificar en lote trazas historicas de agentes para etiquetar acciones por nivel de riesgo y construir informes de cumplimiento o dashboards de seguridad.
- Filtrado previo en pipelines de CI/CD para agentes de codigo: antes de que un agente ejecute comandos o modifique configuracion, el clasificador decide si la accion es reversible o destructiva y aplica el gate correspondiente.
- Enrutado de aprobaciones humanas: usar la probabilidad de la clase para decidir que acciones requieren confirmacion humana (por ejemplo, todo lo que supere un umbral en `destructive`) y cuales pueden autoaprobarse.
- Deteccion de exfiltracion en asistentes con acceso a secretos: vigilar llamadas a herramientas que incluyan tokens, credenciales o rutas sensibles en sus argumentos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano del dataset | 1.217 documentos contrafactuales (train=875, val=172, test=170) |
| Fugas detectadas | exact_overlaps=0, group_overlaps=0, near_dup_overlaps=0 |
| Macro-F1 en test held-out | 1,0000 |
| Accuracy en test held-out | 1,0000 |
| TPR calibrado @ 1 % FPR | 1,0000 (umbral 0,03929156515042365) |
| TPR calibrado @ 0,1 % FPR | 1,0000 (umbral 0,03929156515042365) |
| Temperatura de calibracion | 1,5658 |
| Latencia p50 por muestra (Apple Silicon MPS) | 18,8 ms |
| Presets manuales no vistos | 6/6 coincidencia exacta |

No se han publicado comparativas con otros modelos de la misma tarea en la informacion disponible. Los valores de 1,0000 deben interpretarse con cautela dado el tamano reducido del conjunto de test (170 ejemplos) y su naturaleza sintetica.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 300 MB en fp16 (289 MB de pesos mas overhead de activaciones y tokenizador); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; funciona en CPU, Apple Silicon (MPS) y GPUs consumer como RTX 3060, RTX 4090, etc.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: `transformers` (AutoModelForSequenceClassification), exportacion a ONNX, y en general cualquier runtime que soporte safetensors/PyTorch; no se documenta soporte especifico de vLLM, llama.cpp u Ollama (al ser un encoder de clasificacion, no un LLM generativo).
- Latencia y throughput estimados: 18,8 ms p50 por muestra en Apple Silicon MPS segun la model card; en GPU dedicada el throughput por lotes deberia ser muy superior, aunque no se documentan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| acoyfellow/gatekeeper | 149,6 M | 256 en ejemplo (ModernBERT-base hasta 8192) | Clasificacion de riesgo de tool calls (4 clases) | MIT | Hugging Face |
| answerdotai/ModernBERT-base | 149,6 M | hasta 8192 | Modelo base encoder, sin fine-tune de seguridad | Apache 2.0 | Hugging Face |
| Clasificadores genericos de prompt injection (p. ej. fine-tunes de DeBERTa) | variable | variable | Deteccion binaria de inyeccion | variable | Hugging Face |

No se dispone de comparativas publicadas frente a otros clasificadores especificos de riesgo de tool calls en la informacion proporcionada. La comparacion con el modelo base es directa (misma arquitectura y tamano, distinta cabeza de clasificacion y dataset). Frente a clasificadores genericos de prompt injection, la diferencia principal es la granularidad de 4 clases y la inclusion de contexto de llamada a herramienta, pero no hay datos de rendimiento comparativos disponibles.

## Limitaciones y advertencias

- El checkpoint v0.1 se entreno sobre datos sinteticos y aumentados con Workers AI (aproximadamente 1,2k-1,5k documentos); el propio autor advierte que es una base para validar senal y calibracion, no un modelo listo para produccion estricta.
- Para aplicaciones en produccion con FPR de 0,1 % se recomienda ampliar con trafico real especifico del dominio y recalibrar `calibration.json` sobre al menos 2.000 ejemplos limpios de validacion.
- El Macro-F1 de 1,0000 en test debe tomarse con cautela: el conjunto de test tiene solo 170 ejemplos y es sintetico, por lo que el rendimiento real en trafico de produccion sera previsiblemente inferior.
- No se documentan sesgos conocidos ni evaluaciones multilingues; el comportamiento en idiomas distintos del ingles no esta verificado.
- Riesgo de alucinacion no aplica directamente (es un clasificador, no un generador), pero si puede producir falsos negativos o falsos positivos en llamadas a herramientas fuera de la distribucion del dataset.
- La longitud de entrada en el ejemplo se trunca a 256 tokens; llamadas a herramientas con argumentos largos pueden perder informacion relevante si no se gestiona el truncado.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero conviene revisar las condiciones del modelo base (`answerdotai/ModernBERT-base`, Apache 2.0) si se redistribuye.
- No sustituye a controles de seguridad a nivel de infraestructura (permisos, sandboxing); debe usarse como capa adicional de defensa en profundidad.

## Enlaces

- Hugging Face: https://huggingface.co/acoyfellow/gatekeeper
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Cloudflare Workers AI (modelo usado para aumento de datos): https://developers.cloudflare.com/workers-ai/
