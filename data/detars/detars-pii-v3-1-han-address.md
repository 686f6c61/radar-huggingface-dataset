# DeTars/DeTars-PII-v3.1-Han-Address

## Resumen

DeTars-PII-v3.1-Han-Address es un checkpoint especializado en la deteccion de direcciones postales en texto en chino (escritura han), desarrollado por DeTars. Se trata de un ajuste fino (fine-tune) del modelo fastino/gliner2-privacy-filter-PII-multi, un extractor de entidades basado en la arquitectura GLiNER2, orientado a tareas de token-classification para la desidentificacion de informacion personal identificable (PII). El modelo forma parte de una rama denominada "Han" dentro del proyecto DeTars PII 3.1, y constituye unicamente el componente afinado para direcciones, no la rama completa ni el checkpoint multilingue.

El modelo resuelve un problema concreto dentro de los pipelines de privacidad: la deteccion precisa de direcciones postales en chino, un tipo de entidad especialmente dificil por su estructura variable (provincia, ciudad, distrito, calle, numero, edificio, apartamento). Con 307 millones de parametros y un repositorio de 1,2 GB en formato safetensors, se distribuye bajo licencia Apache 2.0, lo que facilita su integracion en productos comerciales.

Es relevante ahora porque los requisitos de cumplimiento normativo en materia de proteccion de datos (RGPD, PIPL en China) exigen herramientas de anonimizacion especificas por idioma y tipo de entidad. Este checkpoint cubre un nicho que los modelos genericos de PII suelen tratar de forma superficial. Su uso en produccion, segun advierte el autor, requiere combinarlo con una pasada independiente del modelo base para el resto de entidades, ya que este checkpoint aislado no proporciona ese comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2 (extractor de entidades zero-shot basado en transformer encoder) |
| Parametros totales | 307.098.645 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | gliner2 (version probada: 2.1.0) |
| Modelo base | fastino/gliner2-privacy-filter-PII-multi |
| Pipeline | token-classification |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El modelo se basa en GLiNER2, una familia de extractores de entidades de tipo zero-shot que combinan un encoder transformer con un mecanismo de matching de etiquetas: el usuario proporciona una lista de etiquetas (por ejemplo, "address", "person", "email") y el modelo localiza los spans correspondientes en el texto sin necesidad de reentrenar la cabeza de clasificacion. Este checkpoint concreto es un fine-tune del modelo fastino/gliner2-privacy-filter-PII-multi, orientado especificamente a direcciones en chino y configurado con `word_splitter="char"`, lo que indica tokenizacion a nivel de caracter, adecuada para el chino.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que el repositorio incluye un archivo `release-checksums.json` que identifica los pesos fusionados y el adaptador de direcciones, y que existen archivos de licencia y atribucion acompanantes. El runtime completo de doble ruta en ONNX se distribuye por separado en el directorio `packages/` del repositorio multilingue.

## Capacidades

- Extraccion de entidades nombradas (NER) zero-shot mediante listas de etiquetas definidas en tiempo de inferencia.
- Deteccion especializada de direcciones postales en chino con estructura administrativa (provincia, ciudad, distrito, calle, numero, edificio, habitacion).
- Soporte de las siguientes etiquetas en el ejemplo de la model card: person, email, phone_number, address, government_id, bank_account, card_number, card_expiry, card_cvv, ip_address, api_key, secret, date_of_birth, organization, tax_id.
- Devolucion de spans con `include_spans=True`, util para anonimizacion basada en posiciones.
- Umbral de confianza configurable (`threshold`), lo que permite ajustar precision y recall segun el caso de uso.
- Capacidad multilingue: no disponible (este checkpoint solo declara chino).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo thinking: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Desidentificacion de direcciones en registros de atencion al cliente: el modelo detecta direcciones postales en transcripciones y tickets en chino para sustituirlas por marcadores antes de almacenarlas o enviarlas a sistemas analiticos.
- Cumplimiento del RGPD y de la PIPL en pipelines de datos: integrado como paso de preprocesamiento, permite anonimizar direcciones en exportaciones de bases de datos antes de transferencias internacionales o auditorias.
- Redaccion de documentos legales y contratos: deteccion de domicilios de personas fisicas en escritos, demandas o expedientes para producir versiones publicas sin datos personales.
- Enmascaramiento en logs de aplicaciones: procesamiento por lotes de logs que contienen direcciones de envio o facturacion, con el fin de evitar fugas en sistemas de observabilidad.
- Preparacion de datasets para entrenamiento de modelos: eliminacion de direcciones reales de corpus en chino antes de publicarlos o compartirlos con terceros.
- Moderacion de contenido generado por usuarios: deteccion de direcciones en foros, reseñas o mensajes para prevenir doxxing y aplicar politicas de privacidad.
- Integracion en un runtime de doble ruta: combinado con la pasada del modelo base para el resto de entidades PII, tal como describe el autor en el repositorio multilingue, para construir un pipeline completo de anonimizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,2 GB solo para pesos, mas memoria de activaciones y del encoder; en la practica, entre 2 y 4 GB para lotes pequenos.
- VRAM estimada en fp16/bf16: alrededor de 0,6 GB para pesos, con un consumo total tipico de 1,5 a 2,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes y en la mayoria de casos sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660 en adelante) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: la libreria oficial es `gliner2` (version 2.1.0 probada). No es un checkpoint compatible con `AutoModelForTokenClassification` de Transformers. El autor distribuye un runtime ONNX en el repositorio multilingue, adecuado para despliegue en produccion con ONNX Runtime.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| DeTars-PII-v3.1-Han-Address | 307 M | no disponible | zh | Apache 2.0 | Direcciones en chino (GLiNER2) |
| fastino/gliner2-privacy-filter-PII-multi | no disponible | no disponible | multi | no disponible | PII multilingue generico (GLiNER2) |
| GLiNER base (urchade) | ~200 M (version large) | no disponible | multi | no disponible | NER zero-shot generico |

La comparacion con modelos de la misma categoria se limita al modelo base del que deriva y a la familia GLiNER original. No se dispone de datos de rendimiento comparativo publicados para este checkpoint.

## Limitaciones y advertencias

- El checkpoint cubre unicamente direcciones en chino; no debe usarse como extractor de PII completo. El autor advierte explicitamente que el resto de entidades requiere una pasada independiente del modelo base.
- No es un checkpoint compatible con `AutoModelForTokenClassification`; intentar cargarlo con Transformers fallara. Es necesario usar la libreria `gliner2` en la version probada (2.1.0).
- El modelo solo declara soporte de chino; su comportamiento en otros idiomas o en texto mixto no esta documentado.
- Riesgo de alucinacion y falsos positivos: como todo extractor NER, puede marcar como direccion fragmentos que no lo son, especialmente con umbrales bajos. Se recomienda calibrar el `threshold` con datos propios.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el rendimiento puede variar según la region, el formato de direccion y la presencia de abreviaturas locales.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion, siempre que se conserve el aviso de licencia y la atribucion. El autor menciona archivos de licencia y atribucion acompanantes que deben revisarse.
- Al ser un modelo con 0 descargas y 0 likes en el momento de la consulta, no existe validacion comunitaria independiente; conviene evaluarlo con un conjunto de validacion propio antes de usarlo en produccion.
- La fecha de creacion del repositorio (2026-12-07) y la ausencia de benchmarks publicados limitan la confianza en su rendimiento real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DeTars/DeTars-PII-v3.1-Han-Address
- Repositorio multilingue con el runtime ONNX: https://huggingface.co/DeTars/DeTars-PII-v3.1-Multilingual/tree/main/packages
- Modelo base: https://huggingface.co/fastino/gliner2-privacy-filter-PII-multi
- Libreria gliner2: no disponible en la informacion proporcionada.
