# cun-research/CunCAPU

## Resumen

CunCAPU es un modelo ONNX especializado en la restauración de mayúsculas y puntuación en vietnamita. Lo desarrolla cun-research y se distribuye como un artefacto portable de 2,38 MB en cuantización int8-dynamic, junto con un `vocab.json`. El modelo resuelve un problema muy concreto del procesamiento de lenguaje natural en vietnamita: la normalización de texto sin mayúsculas ni signos de puntuación, algo habitual en transcripciones de ASR, mensajes de chat, subtítulos automáticos y datos scrapeados.

A diferencia de los grandes modelos generativos, CunCAPU es un modelo de token-classification que etiqueta cada token para decidir su capitalización y el signo de puntuación que le sigue. Se ha entrenado con etiquetas derivadas de viBERT-CAPU (profesor CC-BY-SA-4.0, no incluido en el paquete) y con texto oro de Wikipedia en vietnamita (CC BY-SA). Su interés actual reside en que ofrece una solución ligera, sin operadores personalizados y ejecutable con ONNX Runtime en entornos con recursos limitados, aunque su ecosistema es muy reducido: cero descargas y cero likes en el momento de la consulta.

El repositorio tiene un tamaño de 0,0 GB según Hugging Face (el artefacto declarado es de 2,38 MB) y no es compatible con `AutoModel` de Transformers: solo funciona con ONNX. La model card menciona una decisión pendiente sobre la licencia de los pesos, lo que conviene tener en cuenta antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de token-classification exportado a ONNX; no se detalla la arquitectura subyacente) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8-dynamic (artefacto `cun-capu.onnx`, 2,38 MB) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | cc-by-sa-4.0 (con decisión pendiente sobre la licencia de los pesos según la model card) |
| Formato de pesos | ONNX (`cun-capu.onnx`) + `vocab.json` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Se sabe que es un modelo de token-classification exportado a ONNX, sin operadores personalizados, y que el contrato de featurizacion esta documentado en el repositorio de GitHub asociado. El artefacto distribuido esta cuantizado a int8-dynamic y ocupa 2,38 MB, lo que sugiere un modelo de dimensiones muy reducidas orientado a inferencia en CPU.

El entrenamiento se realizo con etiquetas generadas por viBERT-CAPU (profesor con licencia CC-BY-SA-4.0, no incluido en el paquete) y con texto oro de Wikipedia en vietnamita (CC BY-SA). El fichero NOTICE.md del release recoge la atribucion y la decision pendiente sobre la licencia de los pesos. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Restauracion de mayusculas en texto vietnamita: decide que tokens deben ir capitalizados.
- Restauracion de puntuacion: inserta signos de puntuacion tras los tokens correspondientes.
- Etiquetado a nivel de token (token-classification) con salida adecuada para postprocesar texto plano.
- Ejecucion via ONNX Runtime, sin dependencia de Transformers.
- Inferencia ligera en CPU gracias al artefacto int8-dynamic de 2,38 MB.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes.
- No se documenta modo thinking ni capacidades multilingues mas alla del vietnamita.

## Casos de uso

- Postprocesado de transcripciones ASR en vietnamita: el modelo recibe texto sin mayusculas ni puntuacion y devuelve una version legible, adecuada para subtitulos y actas automaticas.
- Normalizacion de mensajes de chat y foros: convierte texto informal en texto con puntuacion y mayusculas correctas antes de indexarlo o mostrarlo.
- Preparacion de corpus para entrenamiento: limpia texto scrapeado de redes sociales o webs para que sea consistente en mayusculas y puntuacion antes de usarlo en otros pipelines.
- Subtitulado automatico: integrado como paso posterior al ASR, mejora la legibilidad de los subtitulos generados en vietnamita.
- Preprocesado para busqueda y recuperacion: la puntuacion restaurada facilita la segmentacion en frases y mejora la calidad de indices y embeddings.
- Edicion asistida de textos: correccion de mayusculas y puntuacion en borradores o documentos heredados sin formato.
- Despliegue en entornos con recursos limitados: al ser un ONNX de 2,38 MB, puede ejecutarse en CPU en servicios serverless o dispositivos edge sin GPU.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Hand-gold sentence-exact (25 frases) | 0,800 |
| Held-out teacher-labeled punct+case accuracy | 0,9702 |
| Held-out Wikipedia-gold punct+case accuracy | 0,9011 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores son las unicas reportadas por el autor y corresponden a tareas especificas de puntuacion y capitalizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el artefacto es un ONNX de 2,38 MB y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para ONNX Runtime, por lo que puede correr en CPU y, opcionalmente, en GPU compatible con ONNX Runtime.
- Cabe en cualquier GPU consumer y en practicamente cualquier CPU moderna; el limite practico es la memoria del sistema, no la VRAM.
- Opciones de despliegue: ONNX Runtime directamente o mediante el wrapper opcional de Python del repositorio de GitHub. No es compatible con `AutoModel` de Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CunCAPU | No disponible (ONNX 2,38 MB) | No disponible | Capitalizacion y puntuacion en vietnamita | cc-by-sa-4.0 (pesos pendientes) | Hugging Face, 0 descargas |
| viBERT-CAPU | No disponible | No disponible | Capitalizacion y puntuacion en vietnamita (profesor) | CC-BY-SA-4.0 | No incluido en el paquete de CunCAPU |
| Alternativas genericas de puntuacion | No disponible | No disponible | Restauracion de puntuacion multilingue | Variable | No disponible en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria. La unica referencia directa es viBERT-CAPU, usado como profesor durante el entrenamiento y no distribuido con el modelo.

## Limitaciones y advertencias

- Idioma unico: solo vietnamita; no se documenta soporte para otros idiomas.
- Ambito limitado: solo capitalizacion y puntuacion; no genera texto ni razona.
- Compatibilidad restringida: no funciona con `AutoModel` de Transformers, solo con ONNX Runtime.
- Licencia de pesos pendiente: la model card indica una decision de licencia de pesos aun no resuelta; conviene revisar NOTICE.md antes de un uso comercial.
- Licencia cc-by-sa-4.0: impone atribucion y compartir igual, lo que puede condicionar su integracion en productos propietarios.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero puede introducir puntuacion o mayusculas incorrectas en textos con dominio o estilo alejados del entrenamiento.
- Evaluacion reducida: el conjunto hand-gold tiene solo 25 frases, por lo que la metrica de 0,800 tiene un intervalo de confianza amplio.
- Sin datos de contexto maximo: se desconoce la longitud maxima de entrada soportada.
- Ecosistema minimo: cero descargas y cero likes, sin evidencia de uso en produccion por terceros.
- Sesgos: no documentados; al entrenarse con Wikipedia y etiquetas de un profesor, puede heredar el estilo enciclopedico y penalizar registros informales o dialectales.

## Enlaces

- Hugging Face: https://huggingface.co/cun-research/CunCAPU
- Repositorio de GitHub con el contrato de featurizacion y el wrapper de Python: mencionado en la model card, URL no disponible en la informacion proporcionada.
- NOTICE.md del release (atribucion y licencia de pesos): mencionado en la model card, URL no disponible en la informacion proporcionada.
- viBERT-CAPU (profesor, CC-BY-SA-4.0): mencionado en la model card, URL no disponible en la informacion proporcionada.
