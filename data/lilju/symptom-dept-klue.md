# Lilju/symptom-dept-klue

## Resumen

El modelo `Lilju/symptom-dept-klue` es un clasificador de texto en coreano que mapea sintomas descritos en lenguaje natural a uno de 19 grupos de enfermedades, con el objetivo de orientar al usuario hacia la especialidad medica (진료과) adecuada. Lo desarrolla el usuario Lilju sobre la base de `klue/bert-base`, un transformer BERT de 110 millones de parametros preentrenado especificamente para coreano dentro del proyecto KLUE.

El modelo se distribuye en formato ONNX con cuantizacion int8 (esquema u8u8), lo que reduce el peso del repositorio a unos 0,1 GB y lo hace apto para inferencia ligera en CPU. Esta entrenado sobre el dataset de salud y cuestionarios del programa AI Hub de Corea del Sur, aunque los pesos originales del dataset no se redistribuyen por restricciones de la licencia de AI Hub.

Su relevancia es acotada: se trata de un proyecto de practica no comercial, no de un sistema clinico. Sirve como ejemplo de pipeline de clasificacion medica en coreano y de despliegue ONNX int8, pero no debe emplearse para diagnostico ni en produccion sanitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (base), exportado a ONNX |
| Parametros totales | 110 millones (bert-base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (tipico de bert-base: 512 tokens) |
| Tipos de cuantizacion | int8 (esquema u8u8) en ONNX |
| Idiomas soportados | coreano (ko) |
| Licencia | other (no comercial; ver limitaciones) |
| Formato de pesos | ONNX (int8) |
| Numero de clases | 19 grupos de enfermedades |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es `klue/bert-base`, un transformer encoder de tipo BERT con 12 capas, 768 dimensiones ocultas y 110 millones de parametros, preentrenado por el consorcio KLUE sobre corpus coreano. Sobre esa base se ha realizado un ajuste fino para clasificacion de secuencias con 19 etiquetas de salida, correspondientes a grupos de enfermedades.

El entrenamiento se realizo con el dataset de salud y cuestionarios del programa AI Hub de Corea del Sur. El autor no especifica el numero de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de aumento de datos o regularizacion. Tras el ajuste fino, el modelo se exporto a ONNX y se cuantizo a int8 con el esquema u8u8 (activaciones y pesos en uint8), lo que reduce el tamano y acelera la inferencia en CPU a costa de una posible perdida de precision no documentada.

## Capacidades

- Clasificacion de texto en coreano: asigna una frase de sintomas a uno de 19 grupos de enfermedades.
- Orientacion a especialidad medica: la etiqueta de salida se interpreta como el departamento clinico recomendado.
- Inferencia ligera en CPU gracias al formato ONNX int8.
- Entrada de texto de longitud corta a media (frases de sintomas), no conversaciones largas.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento multi-paso ni de agentes.
- No tiene capacidades de vision, audio ni generacion de texto libre.
- Multilingue: no; solo coreano.

## Casos de uso

- Triaje inicial en aplicaciones de salud coreanas: el modelo recibe una frase de sintomas y devuelve el grupo de enfermedad para sugerir la especialidad adecuada, como paso previo a la consulta real.
- Prototipos de chatbots de orientacion sanitaria: integrado como clasificador previo a un sistema de respuestas, permite enrutar al usuario al departamento correcto sin generar contenido clinico.
- Investigacion en NLP medico coreano: sirve como baseline de clasificacion de sintomas sobre el corpus de AI Hub para comparar con modelos mayores.
- Despliegue en dispositivos con recursos limitados: el ONNX int8 permite ejecutar el clasificador en CPU o en entornos edge sin GPU.
- Filtrado y etiquetado de datos: util para preetiquetar grandes volumenes de frases de sintomas antes de una revision humana.
- Educacion y practica: proyecto de referencia para aprender el flujo completo de ajuste fino de BERT coreano, exportacion a ONNX y cuantizacion int8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo int8 ocupa del orden de 100 MB en memoria.
- GPU recomendadas: ninguna imprescindible; cualquier GPU moderna (RTX 3060 o superior) acelera la inferencia si se usa el runtime ONNX con CUDA.
- Cabe en cualquier GPU consumer, e incluso en CPU y dispositivos edge.
- Opciones de despliegue: ONNX Runtime, Transformers con backend ONNX, o conversion a otros formatos.
- Latencia y throughput: no disponibles; por el tamano y la cuantizacion int8 se espera latencia de milisegundos por frase en CPU, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| Lilju/symptom-dept-klue | 110 M (bert-base) | no disponible | coreano | other (no comercial) | ONNX int8 |
| klue/bert-base | 110 M | 512 | coreano | no disponible | safetensors |
| kykim/bert-base-korean | 110 M | 512 | coreano | no disponible | safetensors |
| monologg/kobert | 92 M | 512 | coreano | no disponible | safetensors |

La comparativa se limita a la familia BERT coreana; no se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un sistema de diagnostico medico: el propio autor lo define como orientacion a especialidad en un proyecto de practica no comercial.
- Licencia "other" con restriccion de uso no comercial; no se permite su explotacion comercial sin autorizacion.
- El dataset de entrenamiento de AI Hub no se redistribuye y su uso queda sujeto a los terminos de AI Hub.
- Solo soporta coreano; no hay capacidades multilingues.
- Riesgo de alucinacion y de clasificacion erronea en frases ambiguas, coloquiales o con jerga medica no vista en entrenamiento.
- La cuantizacion int8 puede degradar la precision respecto al modelo original en fp32; no se documenta la magnitud de esa perdida.
- No hay informacion sobre sesgos demograficos, equilibrio de clases ni evaluacion de robustez.
- No debe usarse como unico criterio para derivar a un paciente a una especialidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lilju/symptom-dept-klue
- Modelo base KLUE BERT: https://huggingface.co/klue/bert-base
- Dataset de referencia AI Hub (salud y cuestionarios): https://aihub.or.kr
