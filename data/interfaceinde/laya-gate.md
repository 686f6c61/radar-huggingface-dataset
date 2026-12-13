# interfaceinde/laya-gate

## Resumen

laya-gate es un modelo de clasificación de texto en coreano desarrollado por el equipo INTERFACE (responsable: Lee Su-yeon, identificado como A-JUDGE) para actuar como puerta de decisión sobre correos electrónicos entrantes. No genera texto: recibe un mensaje y devuelve etiquetas sobre categoría, ruta de procesamiento, sensibilidad, urgencia, spam, phishing y calidad, además de puntuaciones de confianza calibradas. Está construido sobre Laya 0.4.31 multilingual (mmBERT-base, Apache-2.0) mediante fine-tuning, y se distribuye como una colección de versiones versionadas (`v13` a `v28`) con un archivo `BEST` que indica la carpeta activa.

El repositorio ocupa 7,1 GB y contiene múltiples checkpoints históricos en formato safetensors, cada uno con `thresholds.json`, `questions.json`, `encoder/` y `tokenizer/`. La versión marcada como BEST en la model card es `v24c` (aprobada el 2026-12-10), que parte de `v24` y añade un ajuste de temperatura de confianza (de 4,1 a 7,7) para enrutamiento con Ollama. Su relevancia radica en que ejemplifica un patrón de despliegue poco habitual: un clasificador pequeño y especializado, con versionado explícito y calibración de confianza, pensado para decidir qué correos requieren intervención humana o modelos mayores.

La licencia figura como "other", sin que la model card detalle los términos exactos de uso comercial. El modelo está etiquetado para coreano y su pipeline es `text-classification`, aunque la información disponible no especifica la longitud de contexto ni el número de parámetros del encoder base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de Laya 0.4.31 multilingual, base mmBERT-base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en safetensors sin cuantizar) |
| Idiomas soportados | coreano (etiqueta `korean`; no se detallan otros idiomas) |
| Licencia | other (sin detalle de términos en la model card) |
| Formato de pesos | safetensors (`model.safetensors` por carpeta de versión) |

## Arquitectura y entrenamiento

laya-gate es un fine-tuning del modelo Laya 0.4.31 multilingual, que a su vez se apoya en mmBERT-base (Apache-2.0, de convaiinnovations). Se trata de un encoder transformer orientado a clasificación multietiqueta: cada versión incluye un `encoder/`, un `tokenizer/`, un `model.safetensors` y ficheros de umbrales (`thresholds.json`) y preguntas (`questions.json`) que definen las decisiones de la puerta. El modelo no genera texto; la model card lo indica explícitamente para descartar riesgo de reproducción de originales.

Los datos de entrenamiento combinan fuentes públicas y sintéticas: `lablup/tariff_trade_domain.synthetic_trade_email_sum_tag_kr` (CC-BY-4.0, descompuesto de hilos a mensajes individuales), `joohans/korean-phishing-email` (Apache-2.0, 67 ejemplos, usado solo en entrenamiento local), plantillas del equipo y correos sintéticos generados con Claude. No se emplearon correos reales de usuarios. La mayoría de etiquetas provienen de un LLM grande sin revisión humana completa, y las métricas se calculan sobre datos sintéticos. Entre las técnicas aplicadas destacan label smoothing 0.1 en `v28`, aumento de datos sintéticos para spam, phishing, urgencia y correos de reunión, y calibración de temperatura de la confianza sobre un conjunto de evaluación separado (`v24c`).

## Capacidades

- Clasificación de correos electrónicos en coreano en varias dimensiones: categoría, ruta de procesamiento, sensibilidad, urgencia (con criterio de 7 días), spam, phishing y calidad.
- Detección de phishing y smishing, incluyendo suplantación de identidad, con métricas reportadas de reproducción sobre conjuntos públicos.
- Evaluación de sensibilidad para decidir si un mensaje puede enviarse a la nube o debe tratarse localmente (la model card reporta 0 casos de sensibilidad enviados a la nube en versiones recientes).
- Estimación de urgencia, incluyendo casos sin palabras clave explícitas (v23 reporta 73/82 frente a 0/82 de v19).
- Puntuaciones de confianza calibradas para enrutamiento entre modelos (diseñado para el enrutador Ollama de "Ssokpis").
- Preguntas auxiliares de relevancia de contexto (CONTEXT_Q) y evaluación de respuestas (RESPONSE_Q) introducidas en v17.
- No soporta generación de texto, tool calling, agentes ni visión.

## Casos de uso

- Filtro de entrada de correo corporativo: el modelo clasifica cada mensaje entrante y decide si se enruta a un modelo grande en la nube, a procesamiento local o a revisión humana, usando la confianza calibrada de `v24c` para evitar derivaciones erróneas.
- Detección de phishing y smishing en bandejas de entrada: la versión `v24` reporta una reproducción de 207/300 sobre un conjunto público de smishing, lo que permite bloquear o marcar mensajes sospechosos antes de que lleguen al usuario.
- Gestión de correos sensibles: la etiqueta de sensibilidad permite mantener en local los mensajes con adjuntos, solicitudes de documentos o datos personales, cumpliendo políticas de no enviar contenido sensible a servicios cloud.
- Priorización de urgencias: la clasificación de urgencia con criterio de 7 días sirve para ordenar la cola de atención y escalar correos que requieren respuesta inmediata, incluso cuando no contienen palabras clave evidentes.
- Enrutamiento a departamentos: la etiqueta de "담당 분야" (área responsable) permite dirigir automáticamente correos de RR. HH., técnica, facturación o reuniones al equipo correspondiente.
- Control de calidad de respuestas generadas: las preguntas RESPONSE_Q y CONTEXT_Q de v17 permiten evaluar si una respuesta automática es relevante y está bien fundamentada antes de enviarla.
- Clasificación de correos masivos y notificaciones: la etiqueta de spam y bulk permite separar boletines y notificaciones legítimas de correo no deseado, con métricas reportadas de 31/31 en `test_bulk` para v19.
- Despliegue en entornos sin conectividad: la inferencia es completamente offline (sin llamadas a la nube) y el backend descarga la versión indicada por `BEST` al arrancar, lo que facilita su uso en instalaciones aisladas.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y se refieren a conjuntos de evaluación internos y sintéticos, no a benchmarks estándar publicados (MMLU, HumanEval, GSM8K no aparecen).

| Version | Metrica | Resultado |
|---|---|---|
| v24 | F1 de decisión sobre 424 correos de test INTERFACE | 0,963 |
| v24 | Correos de trabajo no detectados | 3/158 |
| v24 | Falsos positivos de suplantación | 5 |
| v24 | Reproducción de smishing público | 207/300 |
| v24 | Dominio de correo sintético externo | 0,572 |
| v24 | AUROC de detección de errores | 0,650 |
| v24c | Confianza media en 2.501 correos sintéticos | 0,94 → 0,70 (temperatura 4,1 → 7,7) |
| v24c | Porcentaje con confianza < 0,7 | 2,8% → 16,1% (62% de ellos errores de Laya) |
| v28 | Precisión/confianza en dominio asignado | 0,896 / 0,893 |
| v28 | Precisión/confianza en método de procesamiento | 0,989 / 0,902 |
| v28 | Precisión/confianza en spam | 0,957 / 0,945 |
| v28 | Precisión/confianza en phishing | 0,960 / 0,943 |
| v28 | Precisión/confianza en urgencia | 0,699 / 0,900 (sobreconfianza) |
| v23 | Urgencia en 548 mensajes de test | 90,9% (v19: 79,4%) |
| v23 | Urgencia sin palabras clave | 73/82 (v19: 0/82) |
| v23 | Clasificación en test | 97,4% |
| v19 | Ruta correcta en 548 mensajes | 527 (v17: 477) |
| v17 | Ruta correcta en 239 mensajes | 222/239 |
| v17 | Relevancia, respuesta correcta en primer lugar | 92% |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio completo ocupa 7,1 GB, pero incluye todas las versiones; una sola carpeta de versión (encoder mmBERT-base más tokenizer y ficheros auxiliares) es sustancialmente menor.
- GPU recomendadas: no especificadas en la información disponible. Al tratarse de un encoder base, es probable que quepa en GPUs de consumo, pero no se confirma.
- Cabe en GPU de consumo: no confirmado; la información no detalla requisitos mínimos.
- Opciones de despliegue: el paquete oficial `laya==0.4.31` con backend propio (`LAYA_CKPT=hf:interfaceinde/laya-gate`), descarga vía `hf download`, y enrutamiento con Ollama según la model card. No se mencionan vLLM, llama.cpp ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card solo referencia el modelo base Laya 0.4.31 multilingual (mmBERT-base) como punto de partida, sin ofrecer comparativas con otros clasificadores de correo.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| laya-gate | no disponible | no disponible | other | Hugging Face (público) |
| Laya 0.4.31 multilingual (base) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: las etiquetas de entrenamiento provienen mayoritariamente de un LLM grande sin revisión humana completa, lo que puede introducir sesgos sistemáticos en categorías como urgencia o sensibilidad.
- Alucinación: al ser un clasificador, no genera texto y no puede inventar contenido; sin embargo, puede producir etiquetas erróneas con alta confianza, especialmente en urgencia (v28 muestra confianza 0,900 frente a precisión 0,699).
- Dominio limitado: el rendimiento cae en correos sintéticos externos (0,572 en v24), y la propia model card reconoce que v24 no detecta spam ni phishing en ese dominio.
- Confianza mal calibrada en algunos rangos: en `v24c` la confianza se concentra entre 0,70 y 0,72, por lo que subir el umbral a 0,8 haría pasar todos los casos; el umbral debe elegirse con cuidado.
- Idioma: el modelo está etiquetado para coreano y no se documenta soporte para otros idiomas.
- Licencia: figura como "other" sin detallar condiciones de uso comercial; es necesario contactar con el autor antes de un despliegue comercial.
- Datos sintéticos: las métricas se calculan sobre datos sintéticos y conjuntos internos, no sobre benchmarks estándar, lo que limita la comparabilidad.
- Versionado: el repositorio acumula versiones históricas sin borrar; el backend debe respetar el archivo `BEST` o fijar versión con `@vN` para evitar cambios inesperados al reiniciar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/interfaceinde/laya-gate
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Dataset de phishing coreano: https://huggingface.co/joohans/korean-phishing-email
- Dataset sintético de correos comerciales (lablup): https://huggingface.co/datasets/lablup/tariff_trade_domain.synthetic_trade_email_sum_tag_kr
- Paquete de inferencia: `pip install laya==0.4.31` (no se proporciona URL de repositorio)
