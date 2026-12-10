# karthikeyan37/adeguard-biobert-ner

## Resumen

ADEGuard BioBERT NER es un modelo de reconocimiento de entidades nombradas (NER) especializado en farmacovigilancia, desarrollado por el usuario karthikeyan37 y publicado en Hugging Face. Se trata de un fine-tune de dmis-lab/biobert-base-cased-v1.1 (107,7 millones de parametros) que extrae eventos adversos (`ADE`) y farmacos o vacunas (`DRUG`) de informes de reacciones adversas en texto libre, usando etiquetado BIO. Incluye una tercera etiqueta, `SEVERITY`, de caracter experimental.

El modelo aborda un problema concreto: revisar manualmente cientos de miles de informes de farmacovigilancia es inviable, y los sistemas de codificacion tradicionales pierden informacion contextual presente en el texto libre. ADEGuard se entrena en dos fases: primero con etiquetas debiles generadas automaticamente sobre unas 672.000 notificaciones del sistema VAERS estadounidense, y despues con un ajuste fino sobre 63 informes etiquetados manualmente.

Es relevante porque demuestra que una supervision debil a gran escala seguida de un ajuste fino pequeno pero cuidadoso supera ampliamente tanto a una linea base de diccionario como a un modelo entrenado solo con etiquetas debiles. Publica ademas una version ONNX cuantizada a 8 bits (108 MB) que corre en el navegador, lo que facilita su evaluacion sin infraestructura dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, BioBERT cased v1.1) |
| Parametros totales | 107.725.063 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BioBERT base, tipicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | ONNX 8-bit (`onnx/model_quantized.onnx`); pesos PyTorch en safetensors; ONNX sin cuantizar |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (exacto y cuantizado 8-bit) |

## Arquitectura y entrenamiento

El modelo es un BERT base cased adaptado al dominio biomedico (BioBERT v1.1), con 12 capas y 768 dimensiones ocultas, utilizado como extractor de caracteristicas para token classification con esquema BIO. La cabeza de clasificacion distingue las etiquetas `B-ADE`, `I-ADE`, `B-DRUG`, `I-DRUG`, `B-SEVERITY`, `I-SEVERITY` y `O`.

El entrenamiento se realizo en dos etapas. La primera consistio en una epoca sobre aproximadamente 672.000 informes VAERS con etiquetas debiles generadas por coincidencia de terminos codificados (`SYMPTOM1`–`SYMPTOM5`) y campos de tipo de vacuna contra el texto libre, con batch size 32, learning rate 2e-5 y precision bf16. La segunda etapa ajusto el modelo resultante sobre 63 informes etiquetados manualmente (learning rate 3e-5, batch size 8), seleccionando el numero de epocas (5, 10 o 20) sobre 12 informes de validacion; se eligio 20 y se reentreno sobre los 51 de entrenamiento mas los 12 de validacion. Antes del entrenamiento se aplico una regla mecanica de limpieza a las etiquetas manuales (recorte de espacios y puntuacion, descarte de spans con menos de dos caracteres alfanumericos, deduplicacion y conservacion del span mas largo en solapamientos), que redujo 446 spans a 337. El entrenamiento completo se ejecuto en una NVIDIA GB10 en unos 75 minutos.

La justificacion de las dos etapas es que las convenciones de etiquetado difieren: las etiquetas debiles de `DRUG` son tipos genericos de vacuna (`zoster`, `influenza`), mientras que los anotadores marcaron nombres comerciales y frases (`Shingrix`, `1st dose of shingrix`); de forma analoga, las etiquetas debiles de `ADE` son terminos codificados simples (`headache`) frente a frases mas largas en las etiquetas manuales (`fever of 100.5`).

## Capacidades

- Extraccion de entidades de tipo evento adverso (`ADE`) en texto libre de farmacovigilancia.
- Extraccion de entidades de tipo farmaco o vacuna (`DRUG`).
- Etiquetado `SEVERITY` incluido pero marcado como experimental por el autor.
- Token classification con esquema BIO, compatible con el pipeline `token-classification` de Transformers y con `aggregation_strategy="simple"` para agrupar subpalabras en entidades completas.
- Exportacion ONNX exacta y ONNX cuantizada a 8 bits para inferencia en navegador mediante `@huggingface/transformers`.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento; es un modelo puramente discriminativo de etiquetado por token.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Triaje de notificaciones de farmacovigilancia: procesar lotes de informes VAERS en texto libre y extraer automaticamente pares farmaco-evento adverso para priorizar la revision humana de los casos mas graves o frecuentes.
- Construccion de senales de seguridad: agregar las entidades `DRUG` y `ADE` extraidas sobre grandes volumenes de informes para detectar combinaciones farmaco-reaccion con frecuencia anomala antes de la revision manual.
- Preanotacion asistida para anotadores humanos: usar el modelo como primer paso de etiquetado en un flujo de anotacion activa, reduciendo el tiempo de marcado manual de spans de reacciones adversas.
- Enriquecimiento de bases de datos de eventos adversos: poblar campos estructurados (farmaco, reaccion) a partir de campos de texto libre de sistemas de notificacion, facilitando consultas y analisis posteriores.
- Demo interactiva y prototipado en navegador: desplegar la version ONNX cuantizada (108 MB) en una pagina web para que revisores prueben la extraccion sobre fragmentos de informes sin enviar datos a un servidor.
- Filtrado y deduplicacion de informes: identificar informes que mencionan un farmaco o reaccion concretos para su inclusion en revisiones de literatura o auditorias internas de seguridad.
- Investigacion en NLP biomedico: servir como linea base reproducible para experimentos de NER con supervision debil en dominios con pocas etiquetas manuales.

## Benchmarks y rendimiento

Evaluacion sobre 26 informes etiquetados manualmente nunca vistos en entrenamiento ni seleccion de modelo (89 entidades ADE y DRUG):

| Sistema | F1 estricto | F1 laxo |
|---|---|---|
| Linea base de diccionario (coincidencia exacta con entidades de entrenamiento) | 0.259 | 0.443 |
| BioBERT solo con etiquetas debiles | 0.070 | 0.552 |
| BioBERT en dos etapas (este modelo) | 0.364 | 0.758 |

Desglose por tipo de entidad para este modelo:

| Tipo | P / R / F1 estricto | P / R / F1 laxo | Entidades de test |
|---|---|---|---|
| ADE | 0.292 / 0.339 / 0.313 | 0.764 / 0.742 / 0.753 | 62 |
| DRUG | 0.429 / 0.556 / 0.484 | 0.743 / 0.852 / 0.794 | 27 |

Comparativa de versiones de despliegue:

| Version | Tamano | F1 estricto | F1 laxo |
|---|---|---|---|
| PyTorch / `onnx/model.onnx` | 431 MB | 0.364 | 0.758 |
| `onnx/model_quantized.onnx` (8-bit) | 108 MB | 0.342 | 0.755 |

El autor advierte que la muestra de test es de solo 26 informes y que las cifras conllevan una incertidumbre amplia; deben tratarse como preliminares. La discrepancia entre F1 estricto y laxo refleja que el modelo suele acertar la region de la entidad pero dibujar los limites del span de forma distinta a los anotadores.

## Requisitos de hardware

- Inferencia en CPU viable: el modelo base tiene 107,7 millones de parametros; la version ONNX cuantizada a 8 bits ocupa 108 MB y la version PyTorch/ONNX exacta 431 MB.
- VRAM estimada: inferior a 2 GB en fp32 para el modelo completo, y del orden de 0,2-0,5 GB para la version ONNX 8-bit; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en GPUs consumer modestas (por ejemplo, GTX 1650, RTX 3060 o superiores). Para procesamiento por lotes a gran escala se recomienda cualquier GPU con al menos 4 GB de VRAM.
- Despliegue: pipeline `token-classification` de Transformers, ONNX Runtime, `@huggingface/transformers` en navegador (dtype `q8`), y servidores de inferencia compatibles con modelos Transformer encoder (por ejemplo, Hugging Face Inference Endpoints, dado el tag `endpoints_compatible`). No se documentan integraciones con vLLM, TGI o llama.cpp.
- Latencia y throughput: no disponibles en la model card. El entrenamiento se completo en unos 75 minutos en una NVIDIA GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ADEGuard BioBERT NER (este modelo) | 107,7 M | no disponible | NER de ADE y farmacos en ingles | MIT | Hugging Face, ONNX, demo en navegador |
| dmis-lab/biobert-base-cased-v1.1 (modelo base) | ~108 M | no disponible | Representaciones y NER biomedico generico | no disponible en la informacion | Hugging Face |
| BioBERT solo con etiquetas debiles (ablacion del autor) | 107,7 M | no disponible | NER de ADE y farmacos | MIT | No publicado como modelo independiente |
| Linea base de diccionario (ablacion del autor) | no aplica | no aplica | Coincidencia exacta de entidades | no aplica | Implementada en el repositorio de evaluacion |

No se dispone de comparaciones con otros modelos NER de farmacovigilancia en la informacion proporcionada.

## Limitaciones y advertencias

- Conjunto de etiquetas manuales muy pequeno: 89 informes en total y solo 26 para test, por lo que las metricas tienen una incertidumbre amplia y pueden variar de forma notable en otros dominios o poblaciones.
- El F1 estricto es bajo (0.364): el modelo encuentra aproximadamente tres de cada cuatro reacciones y farmacos en evaluacion laxa, pero a menudo delimita los spans de forma distinta a los anotadores. No es adecuado para extraccion que exija limites exactos sin postprocesado.
- La etiqueta `SEVERITY` es experimental y no se evalua en la model card.
- Entrenado exclusivamente con datos VAERS en ingles; el rendimiento en otros idiomas, en literatura cientifica o en informes de otros sistemas de notificacion no esta caracterizado.
- Riesgo de alucinacion de spans: al ser un modelo discriminativo puede etiquetar como entidad fragmentos que no corresponden a un evento adverso o farmaco real, especialmente en textos con jerga, abreviaturas o negaciones.
- Sesgos potenciales derivados de la distribucion de VAERS (predominio de vacunas, terminologia y convenciones de notificacion estadounidenses) y de las etiquetas debiles generadas por coincidencia de terminos codificados.
- Uso previsto limitado a investigacion y apoyo a la farmacovigilancia; el autor prohibe explicitamente su uso para diagnostico, decisiones clinicas o para establecer que un producto causo una reaccion.
- Licencia MIT: permite uso comercial, pero la responsabilidad sobre el uso clinico o regulatorio recae en el implementador.
- El autor revela que el diseno en dos etapas se adopto tras observar el mal resultado de un modelo solo con etiquetas debiles en el conjunto de test, y que una prueba de humo imprimio puntuaciones de test durante el desarrollo; la configuracion final se evaluo una sola vez sobre test.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karthikeyan37/adeguard-biobert-ner
- Codigo y pipeline completo: https://github.com/Karthikeyan37/ADEGuard_APP
- Demo en vivo en el navegador: https://huggingface.co/spaces/karthikeyan37/ADEGuard
- Modelo base: https://huggingface.co/dmis-lab/biobert-base-cased-v1.1
