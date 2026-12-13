# DrSecant/gliner-small-v2.5-int8

## Resumen

GLiNER small v2.5 int8 es una conversión a ONNX con cuantización de 8 bits del modelo gliner-community/gliner_small-v2.5, publicada por el usuario DrSecant. GLiNER (Generalist and Lightweight Model for Named Entity Recognition) es una familia de modelos de reconocimiento de entidades nombradas (NER) de tipo zero-shot: en lugar de tener un conjunto fijo de etiquetas, acepta las etiquetas como entrada en tiempo de inferencia y extrae las entidades correspondientes del texto. Este repositorio concreto no entrena nada nuevo, solo empaqueta el modelo original en formato ONNX cuantizado para reducir su huella y permitir su ejecución en dispositivos móviles.

El modelo base se apoya en microsoft/deberta-v3-small como codificador, lo que lo sitúa en la gama ligera de la familia GLiNER. La cuantización int8 reduce el peso del repositorio a unos 0,2 GB, un tamaño manejable para aplicaciones en el borde (edge) y para entornos donde no se dispone de GPU. La licencia Apache 2.0 del modelo original se mantiene, con la salvedad de que el backbone DeBERTa v3 small está bajo licencia MIT.

La relevancia de esta ficha es doble: por un lado, documenta una alternativa práctica para desplegar NER zero-shot sin infraestructura pesada; por otro, advierte de que se trata de una conversión de terceros con cero descargas y cero likes en el momento de la consulta, sin benchmarks propios publicados, por lo que su validación en producción corre a cargo del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa v3 small) con cabecera de clasificación de tokens para NER zero-shot; exportado a ONNX |
| Parametros totales | no disponible (el modelo base DeBERTa v3 small ronda los 44 M de parámetros, pero no se confirma en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (cuantización ONNX mediante export_to_onnx(quantize=True) de la librería GLiNER) |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | Apache 2.0 (backbone DeBERTa v3 small bajo MIT) |
| Formato de pesos | ONNX (gliner-small-v2.5-int8.onnx) + tokenizer JSON (gliner-small-v2.5-tokenizer.json) |

## Arquitectura y entrenamiento

El modelo base gliner_small-v2.5 emplea un codificador Transformer DeBERTa v3 small y una arquitectura de NER zero-shot en la que las etiquetas de entidad se codifican junto con el texto para predecir spans. Esta conversión concreta no introduce ningún entrenamiento adicional: la model card indica explícitamente que el modelo "no se entrenó más allá" y que únicamente se convirtió a ONNX y se cuantizó a 8 bits usando la función export_to_onnx(quantize=True) de la librería GLiNER.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste por RLHF o DPO en el modelo original dentro de la información proporcionada. La innovación técnica de este repositorio es exclusivamente de despliegue: el formato ONNX permite ejecución con ONNX Runtime en CPU y dispositivos móviles, y la cuantización int8 reduce el tamaño y acelera la inferencia a costa de una posible pérdida de precisión que no se cuantifica en la model card.

## Capacidades

- Reconocimiento de entidades nombradas zero-shot: permite definir las etiquetas de entidad en tiempo de inferencia sin reentrenar.
- Clasificación de tokens (pipeline token-classification) sobre texto.
- Extracción de spans de entidad arbitrarios especificados por el usuario.
- Ejecución en formato ONNX, apta para ONNX Runtime en CPU y entornos móviles.
- Modelo ligero (repositorio de 0,2 GB) orientado a despliegues con recursos limitados.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes; es un modelo exclusivamente de extracción de entidades.
- Capacidades multilingües: no disponibles según la información proporcionada.

## Casos de uso

- Extracción de entidades en aplicaciones móviles: al estar exportado a ONNX int8, puede integrarse en apps Android o iOS mediante ONNX Runtime para detectar nombres, lugares o fechas en texto local sin enviar datos a un servidor.
- Anonimización de datos personales en el borde: el modelo puede ejecutarse en el dispositivo del usuario para localizar entidades sensibles (nombres, organizaciones, identificadores) antes de transmitir el texto, reduciendo el riesgo de exposición.
- Preprocesado de pipelines de NLP en servidores sin GPU: la versión int8 permite clasificar tokens en CPU con un consumo de memoria reducido, útil para tareas de enriquecimiento por lotes.
- Prototipado rápido de NER con etiquetas personalizadas: al ser zero-shot, un equipo puede probar esquemas de entidades específicos de su dominio (por ejemplo, "producto", "síntoma", "cláusula") sin anotar datos ni entrenar.
- Extracción de información en documentos estructurados semiestructurados: identificar campos como fechas, importes o entidades legales en facturas o contratos en un paso previo a un parser determinista.
- Filtrado y enrutamiento de tickets de soporte: detectar entidades en el texto de incidencias para clasificarlas o derivarlas al equipo adecuado en entornos con recursos de cómputo limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la práctica para la versión int8 ONNX; el repositorio completo ocupa 0,2 GB, por lo que la memoria necesaria es del orden de cientos de MB, aunque no se detalla en la model card.
- GPU recomendadas: no se especifican; al ser ONNX int8 está pensado para CPU y dispositivos móviles. Cualquier GPU con soporte de ONNX Runtime (por ejemplo, series RTX o A100/H100) podría ejecutarlo, pero no hay datos de rendimiento publicados.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño del repositorio; no se confirman requisitos exactos.
- Opciones de despliegue: ONNX Runtime (principal), y potencialmente integraciones que acepten ONNX; la librería GLiNER es la referencia para cargar el modelo original.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DrSecant/gliner-small-v2.5-int8 | no disponible (base DeBERTa v3 small) | no disponible | ONNX int8 | Apache 2.0 | Conversión de terceros, sin benchmarks publicados |
| gliner-community/gliner_small-v2.5 | no disponible (base DeBERTa v3 small) | no disponible | safetensors / PyTorch | Apache 2.0 | Modelo original sin cuantizar; referencia de calidad |
| gliner-community/gliner_multi-v2.1 | no disponible | no disponible | safetensors / PyTorch | Apache 2.0 | Variante multilingüe de la familia GLiNER |
| spaCy NER (modelos pequeños) | variable | variable | spaCy | MIT | NER supervisado con etiquetas fijas, no zero-shot |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer diferencias cuantitativas entre estas alternativas.

## Limitaciones y advertencias

- Conversión de terceros: el repositorio lo publica el usuario DrSecant, no el equipo de GLiNER; no hay validación oficial de la cuantización.
- Sin benchmarks: no se han publicado métricas de precisión tras la cuantización int8, por lo que se desconoce la degradación respecto al modelo original.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, lo que reduce la evidencia de uso en producción.
- Idiomas no declarados: la model card no especifica qué idiomas soporta; conviene verificar el comportamiento en castellano antes de usarlo.
- Alcance limitado: es un modelo de clasificación de tokens para NER; no genera texto, no razona y no soporta tool calling ni agentes.
- Riesgo de alucinación de entidades: como todo modelo NER zero-shot, puede producir spans incorrectos o asignar etiquetas a texto que no corresponde, especialmente con etiquetas ambiguas.
- Sesgos: no se documentan sesgos conocidos en la información disponible; el backbone DeBERTa v3 small puede arrastrar sesgos de sus datos de entrenamiento originales.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia MIT del backbone DeBERTa v3 small (LICENSE-DeBERTa).
- Integridad de los ficheros: la model card incluye hashes SHA-256 de los ficheros ONNX y del tokenizer, útiles para verificar la descarga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DrSecant/gliner-small-v2.5-int8
- Modelo base: https://huggingface.co/gliner-community/gliner_small-v2.5
- Backbone DeBERTa v3 small: https://huggingface.co/microsoft/deberta-v3-small
- Librería GLiNER: https://github.com/urchade/GLiNER
