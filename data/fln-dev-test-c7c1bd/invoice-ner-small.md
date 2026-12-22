# fln-dev-test-c7c1bd/invoice-ner-small

## Resumen

`invoice-ner-small` es un modelo de clasificación de tokens (token classification) publicado en Hugging Face por el usuario `fln-dev-test-c7c1bd`. Su propósito declarado en la model card es etiquetar entidades nombradas en facturas: proveedor (vendor), fecha (date) e importe total (total). Se trata, segun la propia descripcion del autor, de un "test model", es decir, un artefacto de prueba y no un modelo de produccion consolidado.

El modelo se basa en una arquitectura BERT, se distribuye a traves de la libreria `transformers` con el pipeline `token-classification` y esta etiquetado para el idioma ingles (`en`). La licencia es MIT, lo que permite uso comercial y modificacion sin restricciones significativas, siempre que se conserve el aviso de copyright.

Su relevancia es limitada pero concreta: sirve como ejemplo reproducible de un extractor de entidades para documentos financieros y como punto de partida para pipelines de automatizacion de cuentas por pagar. El repositorio registra 18 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion practicamente nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de `transformers`, presumiblemente safetensors o pytorch bin) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura BERT orientada a clasificacion de tokens, la formulacion habitual para reconocimiento de entidades nombradas (NER): cada token de la secuencia de entrada recibe una etiqueta BIO o similar que identifica el inicio y la continuacion de entidades como proveedor, fecha y total.

No se dispone de informacion sobre el numero de parametros, la longitud maxima de secuencia, el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplico ajuste fino supervisado, destilacion o tecnicas de regularizacion. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card se limita a una frase descriptiva y a los metadatos de licencia y pipeline.

## Capacidades

- Reconocimiento de entidades nombradas sobre texto de facturas en ingles.
- Extraccion de tres tipos de entidad declarados: proveedor, fecha y total.
- Clasificacion a nivel de token mediante el pipeline `token-classification` de `transformers`.
- Compatibilidad con `endpoints_compatible`, segun los tags del repositorio.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta capacidad multilingue: unicamente ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Extraccion de campos en facturas para cuentas por pagar: el modelo etiqueta proveedor, fecha y total sobre el texto extraido por OCR de una factura, permitiendo volcar esos campos a un ERP sin introduccion manual.
- Preprocesado en pipelines de contabilidad automatizada: como primer eslabon de un flujo que despues valida los importes contra pedidos de compra, el modelo reduce el trabajo de transcripcion de documentos.
- Clasificacion y enrutado documental: al detectar la presencia de un total y una fecha, puede usarse como senal para distinguir facturas de otros documentos financieros antes de aplicar reglas de negocio.
- Prototipado rapido de un sistema de extraccion documental: al ser un modelo pequeno basado en BERT y con licencia MIT, es adecuado para validar la viabilidad de un pipeline NER antes de invertir en un modelo mayor o en anotacion propia.
- Generacion de datos etiquetados de arranque: sus predicciones pueden servir como preanotacion para revisores humanos en la construccion de un dataset propio de facturas.
- Integracion en servicios de inferencia ligeros: al ser un modelo BERT pequeno, puede desplegarse en contenedores con CPU y baja huella de memoria para tareas de extraccion por lotes.
- Evaluacion comparativa de herramientas de NER: util como baseline reproducible en pruebas internas de plataformas de token classification.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de F1, precision o recall sobre conjuntos de validacion, ni comparaciones con otros modelos de NER.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con exactitud, ya que no se indica el numero de parametros. Un modelo BERT de tamano pequeno suele requerir entre 0,5 y 1,5 GB en precision FP32 y menos en FP16.
- GPU recomendadas: no se especifican. Por la categoria del modelo, seria ejecutable en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, y tambien en CPU.
- Cabe en GPU consumer: previsiblemente si, dado que se describe como "small", aunque el dato no esta confirmado en la informacion proporcionada.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), y previsiblemente servidores compatibles con modelos de Hugging Face como TGI o vLLM; no se documentan conversiones a GGUF ni a Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| invoice-ner-small | no disponible | no disponible | NER de facturas (en) | MIT | Hugging Face |
| Modelos BERT-base NER genericos | no disponible en la informacion | no disponible | NER general (en) | variable | Hugging Face |
| Modelos NER financieros especializados | no disponible en la informacion | no disponible | NER financiero | variable | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas. La comparativa anterior es meramente categorica y no incluye cifras de rendimiento.

## Limitaciones y advertencias

- El autor describe explicitamente el modelo como "test model": no debe asumirse calidad de produccion ni validacion exhaustiva.
- Solo soporta ingles; las facturas en castellano u otros idiomas quedan fuera de su ambito declarado.
- No se publican metricas de evaluacion, por lo que el rendimiento real en extraccion de entidades es desconocido.
- Riesgo de alucinacion de entidades: como todo modelo NER, puede etiquetar como proveedor, fecha o total fragmentos que no lo son, especialmente en textos con ruido de OCR.
- Sin informacion sobre el dataset de entrenamiento, no es posible evaluar sesgos ni dominio de aplicacion real (tipos de factura, formatos, paises).
- La longitud de contexto no esta documentada, lo que impide garantizar el tratamiento de facturas largas sin truncado.
- La licencia MIT permite uso comercial, pero conviene conservar el aviso de copyright y no hay garantia implicita de idoneidad.
- El repositorio presenta un numero muy bajo de descargas (18) y ningun like, lo que sugiere ausencia de comunidad y de soporte.
- No se documentan medidas de seguridad, filtros de contenido ni procedimientos de actualizacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fln-dev-test-c7c1bd/invoice-ner-small
