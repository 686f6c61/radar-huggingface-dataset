# elizaos/pii-models-gguf

## Resumen

ElizaOS Local PII Redaction Models (GGUF) es un repositorio de conversiones a formato GGUF de modelos ligeros de deteccion y enrutamiento de informacion personal identificable (PII), publicadas por el equipo de elizaOS. No se trata de un modelo generativo, sino de un paquete de dos modelos de clasificacion de tokens y secuencias pensados para ejecutarse localmente en el runtime `elizaOS/llama.cpp` (ABI v22, `libelizainference`), de modo que el procesamiento de datos sensibles no salga del dispositivo.

El primero de los modelos, `nym-pii-multilingual-small`, es un ModernBERT configurado como `ForTokenClassification` con 81 etiquetas BIO, orientado a la deteccion de entidades PII en texto multilingue. El segundo, `bert-tiny-pii-router`, es un BERT diminuto de clasificacion de secuencias que emite cuatro puntuaciones sigmoideas multi-etiqueta (`REGEX`, `ADDRESS`, `NER`, `TEMPORAL`) para decidir que estrategia de redaccion aplicar a cada fragmento.

El conjunto es relevante por su enfoque de privacidad por diseno: modelos de 11,2 millones de parametros en total, cuantizados en Q8_0, que caben holgadamente en cualquier equipo consumer y permiten redactar PII antes de enviar texto a un LLM remoto. La licencia del repositorio agregado no esta declarada, aunque las licencias de origen son MIT y Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (`ForTokenClassification`) + BERT tiny (`ForSequenceClassification`) |
| Parametros totales | 11.171.588 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (embeddings + cuerpo/head en F16 en la variante `-emb-f16-body`) |
| Idiomas soportados | multilingue (segun nombre del modelo origen; lista exacta no disponible) |
| Licencia | repositorio no disponible; modelos origen MIT y Apache-2.0 |
| Formato de pesos | GGUF (safetensors en los modelos origen) |

## Arquitectura y entrenamiento

El componente principal es un ModernBERT adaptado a clasificacion de tokens con 81 etiquetas en formato BIO, es decir, un encoder transformer moderno con atencion de ventana deslizante y embeddings rotatorios, reentrenado para etiquetar secuencias de PII (nombres, direcciones, identificadores, datos temporales, etc.). El segundo componente es un BERT tiny con cabeza de clasificacion multi-etiqueta de cuatro salidas sigmoideas que actua como enrutador: indica si el texto debe pasar por reglas regex, deteccion de direcciones, NER o normalizacion temporal.

Las conversiones GGUF conservan las cabezas de clasificacion (`cls.weight` / `cls.bias` y `pooler.dense`) y los metadatos de etiquetas (`modernbert.classifier.output_labels` y `bert.classifier.output_labels`), requisito del ABI v22 de `elizaOS/llama.cpp` para las llamadas `eliza_inference_pii_*`. La variante recomendada usa embeddings en Q8_0 y cuerpo/head en F16 para preservar precision en Metal; existe una version Q8_0 completa mas compacta para CPU. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Deteccion de PII a nivel de token con 81 etiquetas BIO sobre texto multilingue.
- Enrutamiento multi-etiqueta en cuatro categorias: `REGEX`, `ADDRESS`, `NER`, `TEMPORAL`.
- Extraccion de caracteristicas (`feature-extraction`) mediante las cabezas de clasificacion incluidas.
- Ejecucion nativa local via `elizaOS/llama.cpp` (`libelizainference` ABI v22, `eliza-inference-host`).
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags del Hub).
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni vision: es un componente de clasificacion, no un LLM.

## Casos de uso

- Redaccion de PII antes de enviar prompts a un LLM en la nube: el modelo etiqueta nombres, direcciones e identificadores en el texto del usuario y permite sustituirlos por marcadores antes de la llamada externa, manteniendo la soberania del dato.
- Cumplimiento de RGPD en pipelines de datos: integrado como paso previo en un ETL, detecta y anonimiza campos personales en logs y registros antes de su almacenamiento o analisis.
- Enrutamiento de politicas de privacidad: el `bert-tiny-pii-router` decide si un fragmento requiere regex, lookup de direcciones, NER o normalizacion temporal, evitando ejecutar el detector pesado cuando no es necesario.
- Asistentes conversacionales locales en el borde: en despliegues de elizaOS en dispositivo, el modelo filtra datos sensibles de la conversacion antes de persistirla o reenviarla.
- Preprocesado de documentos para equipos de investigacion: anonimizacion de corpus clinicos o legales en local, sin depender de servicios externos.
- Moderacion y auditoria de contenido: deteccion de fugas de datos personales en respuestas generadas por otros modelos antes de publicarlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las variantes (el fichero mayor ocupa 154.836.832 bytes, unos 148 MB; el Q8_0 completo 125.915.520 bytes, unos 120 MB; el router 12.933.824 bytes, unos 12 MB).
- GPU recomendadas: cualquier GPU con soporte Metal (Apple Silicon) para la variante `-emb-f16-body`; para CPU pura, la variante Q8_0 completa.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU; tambien corre en CPU sin problemas.
- Opciones de despliegue: `elizaOS/llama.cpp` (runtime objetivo, ABI v22); al ser GGUF estandar, es compatible con llama.cpp generico para carga, aunque las llamadas `eliza_inference_pii_*` requieren el fork de elizaOS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elizaos/pii-models-gguf | 11,2 M | NER PII + enrutamiento | no disponible | repo no disponible (origen MIT/Apache-2.0) | GGUF en Hub |
| Wismut/nym-pii-multilingual-small | ~11 M (estimado) | NER PII | no disponible | MIT | safetensors |
| pinialt/bert-tiny-pii-router | ~4 M (estimado) | Enrutamiento multi-etiqueta | no disponible | Apache-2.0 | safetensors |
| Microsoft Presidio (spaCy/regex) | variable | Deteccion PII por reglas | no aplica | MIT | framework Python |

La comparativa con frameworks como Presidio es cualitativa: este paquete ofrece un modelo neuronal compacto y portable en GGUF, mientras que Presidio combina reglas y modelos spaCy con mayor cobertura pero mayor huella de dependencias.

## Limitaciones y advertencias

- La licencia del repositorio agregado no esta declarada; antes de uso comercial conviene verificar las licencias de los modelos origen (MIT y Apache-2.0) y la del propio empaquetado.
- Es un modelo de clasificacion, no generativo: no puede redactar ni reescribir texto por si mismo, solo etiquetar.
- La cobertura linguistica exacta no esta documentada; el nombre indica multilingue pero no se detalla la lista de idiomas.
- Riesgo de falsos negativos en PII no contemplada por las 81 etiquetas BIO; conviene combinarlo con reglas regex para identificadores estructurados.
- Dependencia del ABI v22 de `elizaOS/llama.cpp`: las llamadas especificas `eliza_inference_pii_*` no funcionan en llama.cpp upstream sin adaptacion.
- Sin datos publicados de benchmarks, no es posible cuantificar precision/recall frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elizaos/pii-models-gguf
- Modelo origen NER: https://huggingface.co/Wismut/nym-pii-multilingual-small
- Modelo origen router: https://huggingface.co/pinialt/bert-tiny-pii-router
- Runtime: https://github.com/elizaOS/llama.cpp
