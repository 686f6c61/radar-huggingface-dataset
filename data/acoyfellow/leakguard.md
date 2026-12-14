# acoyfellow/leakguard

## Resumen

LeakGuard (`acoyfellow/leakguard`) es un clasificador de texto basado en `answerdotai/ModernBERT-base` afinado por el usuario acoyfellow para detectar fugas de informacion sensible en artefactos de desarrollo: diffs, pull requests y documentacion. El modelo resuelve un problema concreto de seguridad en agentes y pipelines de IA: distinguir automaticamente entre contenido publico seguro y contenido que expone datos internos, telemetria operativa o secretos y datos de clientes.

La tarea se formula como clasificacion multiclase en cuatro etiquetas ordenadas por gravedad: `public_safe`, `soft_internal`, `op_telemetry_leak` y `secret_pii`. Con aproximadamente 149,6 millones de parametros almacenados en `fp16` `safetensors` (unos 289 MB), el modelo es lo bastante pequeno para ejecutarse en CPU o en GPU de consumo con latencias de milisegundos, lo que lo hace adecuado como filtro previo en flujos donde un agente o un desarrollador esta a punto de publicar contenido.

Su relevancia actual radica en que se publica con una "calibration receipt" explicita (temperatura, umbrales calibrados a 1 % y 0,1 % de FPR, y verificacion de solapamientos entre particiones), algo poco habitual en clasificadores pequenos. No obstante, el propio autor advierte de que es un checkpoint v0.1 entrenado sobre datos sinteticos y generados con Workers AI, pensado para validar la infraestructura de senal y calibracion, no para enforcement en produccion sin ampliar el conjunto de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base) |
| Parametros totales | 149.607.940 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso trunca a `max_length=256` |
| Tipos de cuantizacion | no disponible (pesos publicados en `fp16`) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`fp16`, ~289 MB) |
| Tarea | Clasificacion de texto (4 clases) |
| Modelo base | `answerdotai/ModernBERT-base` |
| Tamano del repo | 0,3 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `answerdotai/ModernBERT-base`, un encoder transformer de la familia ModernBERT con atencion de contexto largo y mejoras de eficiencia respecto a BERT clasico. Sobre esa base se anadio una cabeza de clasificacion de secuencias (`AutoModelForSequenceClassification`) con cuatro clases de salida.

El entrenamiento se realizo sobre 1.236 documentos contrafactuales emparejados (`train=893`, `val=170`, `test=173`), generados de forma sintetica y aumentados con Cloudflare Workers AI (`@cf/meta/llama-3.1-8b-instruct-fast`). La particion se hizo estrictamente por `group_id` contrafactual, con verificacion de `exact_overlaps=0`, `group_overlaps=0` y `near_dup_overlaps=0` entre train, validacion y test, lo que evita la fuga de informacion entre conjuntos que suele inflar metricas en este tipo de tareas. No se menciona RLHF ni DPO; es un entrenamiento supervisado de clasificacion.

La innovacion destacable no esta en la arquitectura sino en el protocolo de evaluacion y calibracion: se publica una temperatura de calibracion (`1.4383`) y umbrales calibrados para TPR a 1 % y 0,1 % de FPR, ademas de una prueba con seis presets escritos a mano no vistos durante el entrenamiento (`6/6` de coincidencia exacta).

## Capacidades

- Clasificacion de texto en cuatro clases: `public_safe`, `soft_internal`, `op_telemetry_leak` y `secret_pii`.
- Deteccion de secretos y datos de clientes: claves de API, tokens bearer, claves privadas, PII y logs de clientes.
- Deteccion de fugas operativas: IDs de cuenta internos, URLs internas, trace IDs y metricas privadas de produccion.
- Deteccion de contenido interno blando: nombres en clave, flags no publicados, handles de empleados y procesos de wiki interna.
- Salida de probabilidades por clase via `softmax` sobre los logits, apta para umbralizacion configurable.
- No dispone de generacion de texto, razonamiento generativo, tool calling, capacidades de agente, vision ni audio: es exclusivamente un clasificador.
- Capacidades multilingues: no disponibles (no se documentan idiomas soportados).

## Casos de uso

- Filtro previo a publicacion de pull requests: antes de abrir o fusionar un PR en un repositorio publico, se pasa el diff por LeakGuard y se bloquea si la clase predicha es `op_telemetry_leak` o `secret_pii`; la latencia de ~15,8 ms por muestra permite ejecutarlo en cada push dentro de un hook de CI.
- Guardrail de agentes de codigo: un agente que prepara commits o issues puede consultar el clasificador antes de emitir texto hacia un canal externo, evitando que filtre URLs internas o trace IDs capturados del entorno.
- Revision de documentacion antes de publicar: se clasifican paginas de wiki o READMEs para detectar menciones a nombres en clave o procesos internos (`soft_internal`) que no deberian salir del repositorio privado.
- Auditoria de logs y telemetria exportada: antes de compartir un volcado de logs con un proveedor o en un ticket de soporte, el modelo senala fragmentos con IDs de cuenta o metricas de produccion.
- Deteccion de secretos en historicos de repositorio: barrido por lotes de commits y archivos para priorizar que incidentes requieren rotacion de credenciales, usando la probabilidad de la clase `secret_pii` como ranking.
- Enrutado de contenido en plataformas de soporte: clasificar tickets o mensajes antes de asignarlos a un canal publico o interno, separando contenido seguro de contenido con PII de clientes.
- Senal de calibracion en pipelines de seguridad: al publicar umbrales y temperatura, el modelo puede integrarse como componente de un sistema de scoring con FPR objetivo configurable (1 % o 0,1 %).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 en test retenido | 1.0000 |
| Accuracy en test retenido | 1.0000 |
| TPR @ 1 % FPR (calibrado) | 1.0000 (umbral 0.771384995509372) |
| TPR @ 0.1 % FPR (calibrado) | 1.0000 (umbral 0.771384995509372) |
| Temperatura de calibracion | 1.4383 |
| Latencia p50 por muestra (Apple Silicon MPS) | 15,8 ms |
| Presets manuales no vistos | 6/6 coincidencia exacta |
| Tamano del conjunto de test | 173 documentos |

Las metricas perfectas deben interpretarse con cautela: el conjunto de test tiene 173 documentos generados de forma sintetica y contrafactual, por lo que no reflejan el rendimiento esperable sobre trafico real de produccion. No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,3 GB en `fp16` para los pesos, mas el overhead de activaciones; cabe holgadamente en cualquier GPU con 1 GB o mas.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, Apple Silicon (MPS) y en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) o de datacenter (A100, H100) sin problemas de memoria.
- Cabe en GPU consumer: si, en practicamente todas, incluidas GPU integradas con suficiente RAM del sistema.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` (ejemplo oficial de la model card), exportacion a ONNX, y en general cualquier runtime que soporte ModernBERT (vLLM, TGI o llama.cpp no estan documentados para este checkpoint concreto).
- Latencia y throughput estimados: 15,8 ms p50 por muestra en Apple Silicon MPS segun el autor; el throughput en lote no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `acoyfellow/leakguard` | 149,6 M | no disponible (ejemplo a 256 tokens) | Clasificacion de fugas en 4 clases | MIT | Hugging Face, 0 descargas |
| `answerdotai/ModernBERT-base` | ~149 M | contexto largo (documentado en el modelo base) | Encoder generalista, sin cabeza de clasificacion | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| Clasificadores de secretos tipo `gitleaks`/regex | no aplica (reglas) | no aplica | Deteccion de secretos por patrones | MIT/GPL segun herramienta | Herramientas de linea de comandos |

La comparativa con otros clasificadores neuronales de la misma tarea no esta disponible en la informacion proporcionada. Frente a reglas regex como las de `gitleaks`, LeakGuard aporta clasificacion semantica de contenido interno y telemetria, no solo coincidencia de patrones de secretos.

## Limitaciones y advertencias

- Checkpoint v0.1: el autor indica explicitamente que se entreno sobre ~1,2k-1,5k documentos sinteticos y generados con Workers AI para validar la infraestructura, no para enforcement en produccion.
- Metricas perfectas sobre un test de 173 documentos sinteticos: riesgo alto de sobreajuste al dominio contrafactual; el rendimiento sobre trafico real no esta medido.
- Para uso en produccion con FPR estricto de 0,1 %, el autor recomienda ampliar con trafico real especifico del dominio y recalibrar `calibration.json` con al menos 2.000 ejemplos de validacion limpios.
- Sesgos conocidos: no documentados; al entrenarse con datos sinteticos generados por un LLM concreto, puede heredar los sesgos de ese generador.
- Riesgo de alucinacion: no aplica como generador, pero si como falsos positivos o falsos negativos en la clasificacion, especialmente en contenido ambiguo o fuera de dominio.
- Idiomas soportados: no disponibles; no se garantiza el rendimiento en castellano ni en otros idiomas distintos del ingles.
- Contexto: la model card no documenta la longitud maxima efectiva; el ejemplo trunca a 256 tokens, por lo que fragmentos mas largos pueden perder informacion relevante.
- Licencia MIT: permite uso comercial sin restricciones, pero no hay garantia de idoneidad para entornos regulados sin una evaluacion propia.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en comunidad ni soporte activo.

## Enlaces

- Hugging Face: https://huggingface.co/acoyfellow/leakguard
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
