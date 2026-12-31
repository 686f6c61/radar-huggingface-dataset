# Ishan93/indicner-hi-hiner-naamapadam

## Resumen
`Ishan93/indicner-hi-hiner-naamapadam` es un modelo de reconocimiento de entidades nombradas (NER) en hindi, obtenido mediante ajuste fino completo del modelo base `ai4bharat/IndicNER` sobre el corpus HiNER y una muestra del corpus naamapadam. Detecta tres tipos de entidad: personas (PER), localizaciones (LOC) y organizaciones (ORG), que es el subconjunto de etiquetas que comparte con IndicNER.

El modelo nace como componente del proyecto `redactpii`, una herramienta local de eliminación de identificadores personales en texto medico y financiero en ingles e hindi, donde las reglas fijas fallan al reconocer nombres y lugares. Su interes practico radica en que ofrece una mejora sustancial de calidad frente al modelo base en el dominio de HiNER sin degradar el rendimiento en naamapadam: +0,117 de F1 exacto en HiNER validation y -0,005 de F1 exacto en naamapadam test.

Tecnicamente es un BERT de 166,77 millones de parametros, con ventana de entrada maxima de 128 tokens, licencia CC BY-SA 4.0 y pesos en safetensors. Por su tamano pequeno y su precision, puede entrenarse en una GPU de 4 GB y desplegarse en CPU o en GPU consumer con muy baja latencia.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), ajuste fino del base `ai4bharat/IndicNER` |
| Parametros totales | 166.771.207 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | hindi (`hi`) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (repo de 0,7 GB) |

## Arquitectura y entrenamiento
El modelo es un BERT encoder de 166,77 millones de parametros heredado de `ai4bharat/IndicNER`, con la misma tokenizacion (sin distincion de mayusculas y que elimina signos vocales) y la cabeza de clasificacion de tokens original. Se realiza un ajuste fino completo de todas las capas en precision mixta fp16 (pesos fp32 con escalado de perdida), optimizador AdamW con tasa de aprendizaje 3e-5, weight decay 0,01, planificacion lineal con 10 % de warm-up y recorte de gradiente de 1,0. El lote efectivo es de 16 frases (8 por lote x 2 pasos de acumulacion) y la longitud maxima es de 128 tokens.

Los datos de entrenamiento combinan 67.651 frases de los splits train y test de HiNER (limpiados) con 24.983 frases muestreadas aleatoriamente de naamapadam hindi, mas 3.000 frases de HiNER y 3.000 de naamapadam hindi validation como conjuntos de desarrollo. El total de entidades de entrenamiento es LOC 67.594, PER 50.909 y ORG 39.700. La limpieza incluye: mapeo de PERSON, LOCATION y ORGANIZATION a PER, LOC y ORG y conversion a `O` del resto de tipos de HiNER (8 tipos); limitacion de plantillas repetidas a un maximo de 3 apariciones y eliminacion de duplicados exactos; y eliminacion de solapamientos entre entrenamiento y conjuntos de desarrollo o test. HiNER queda dividido por frases limpias.

El entrenamiento se lanzo para 6 epocas con early stopping de paciencia 2 sobre el F1 exacto en desarrollo (ganancia minima 0,001), pero se detuvo tras 3 epocas y se selecciono el modelo de la epoca 1, que obtuvo el mejor F1 de desarrollo (0,810 frente a 0,809 y 0,809). Se ejecuto en una NVIDIA RTX 3050 Laptop GPU de 4 GB, con unos 25 minutos por epoca. No se aplicaron RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades
- Etiquetado de secuencias (token classification) en hindi con tres tipos de entidad: PER, LOC y ORG.
- Deteccion de menciones de personas, lugares y organizaciones en frases en hindi; util para redaccion de informacion personal identificativa (PII).
- No dispone de generacion de texto, razonamiento general, codigo, matematicas, vision ni audio.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Capacidad multilingue limitada al hindi (`hi`); no se documenta soporte para otras lenguas.
- La etiquetacion sigue el esquema BIO con etiquetas `B-PER`, `I-PER`, `B-LOC`, `I-LOC`, `B-ORG`, `I-ORG`, `O`.
- Recomendacion de uso: `pipeline("token-classification", aggregation_strategy="first")`, leer entidades con `start` y `end` (no con `word`, porque el tokenizador de IndicNER elimina signos vocales) y procesar frases individuales.

## Casos de uso
- Redaccion de PII en textos medicos y financieros en hindi: el modelo identifica nombres de pacientes, localizaciones y organizaciones (que las reglas fijas no capturan) para sustituirlos antes de compartir el texto. Es el caso de uso original del proyecto `redactpii`.
- Anonimizacion previa a la exportacion de historiales clinicos o expedientes: se segmenta el documento en frases de 128 tokens o menos y se aplica el modelo para localizar y eliminar nombres y lugares antes de almacenar o enviar el documento a un tercero.
- Construccion de un grafo de entidades sobre noticias en hindi: extraer PER, LOC y ORG por frase y agregarlos para poblar un indice de relaciones persona-lugar-organizacion en un motor de busqueda o monitorizacion.
- Analisis de formularios y correos para deteccion de fraude: el modelo puede localizar organizaciones y personas citadas en comunicaciones financieras en hindi y alimentar reglas de revision humana.
- Preanotacion de corpus para entrenamiento de NER: usar las predicciones como etiquetas iniciales para reducir el coste de anotacion manual en proyectos de PLN en hindi.
- Censura o moderacion de contenido en comunidades en lineaa: detectar menciones a personas y organizaciones en texto enviado por usuarios en hindi para enrutar a revision o enmascarar antes de mostrar.
- Busqueda y enriquecimiento documental: indexar entidades extraidas por frase para permitir consultas del tipo "documentos que mencionan a X organizacion en la localizacion Y".

## Benchmarks y rendimiento
Datos publicados por el autor, con evaluacion a nivel de entidad (cada palabra recibe la etiqueta predicha para su primer sub-token, las etiquetas `I-` que no continuan una entidad del mismo tipo inician una nueva entidad y las palabras mas alla del token 128 cuentan como `O`). "Exact" exige coincidencia de inicio, fin y tipo; "overlap" cuenta como acierto si comparte al menos una palabra con una entidad etiquetada del mismo tipo.

**HiNER validation** (8.195 frases, 13.496 entidades; conjunto no visto por el modelo base):

| Tipo | Base IndicNER P / R / F1 | Este modelo P / R / F1 |
|---|---|---|
| PER | 0,725 / 0,825 / 0,772 | 0,833 / 0,869 / 0,851 |
| LOC | 0,809 / 0,734 / 0,769 | 0,895 / 0,873 / 0,884 |
| ORG | 0,631 / 0,579 / 0,604 | 0,778 / 0,802 / 0,789 |
| Todo, exact | 0,749 / 0,729 / 0,739 | 0,854 / 0,858 / 0,856 |
| Todo, overlap | 0,838 / 0,819 / 0,828 | 0,909 / 0,921 / 0,915 |

**naamapadam hindi test** (867 frases, 1.929 entidades; conjunto de test original del modelo base):

| Tipo | Base IndicNER P / R / F1 | Este modelo P / R / F1 |
|---|---|---|
| PER | 0,876 / 0,920 / 0,898 | 0,883 / 0,906 / 0,894 |
| LOC | 0,818 / 0,818 / 0,818 | 0,834 / 0,842 / 0,838 |
| ORG | 0,703 / 0,783 / 0,741 | 0,668 / 0,756 / 0,710 |
| Todo, exact | 0,808 / 0,850 / 0,829 | 0,805 / 0,845 / 0,824 |
| Todo, overlap | 0,878 / 0,920 / 0,898 | 0,880 / 0,919 / 0,899 |

Resumen del autor: +0,117 de F1 en HiNER y rendimiento practicamente igual en naamapadam (-0,005 de F1 exacto y +0,001 de F1 overlap). ORG es el unico tipo que baja en naamapadam. Los resultados de HiNER validation no son directamente comparables con los del articulo de HiNER, ya que el conjunto de validacion se limpio igual que los datos de entrenamiento.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 0,67 GB solo de pesos, mas activaciones; con un lote de frases cortas, cabe comodamente en menos de 2 GB.
- VRAM estimada en fp16: aproximadamente 0,34 GB de pesos; viable en GPU consumer muy modestas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo fue entrenado con una NVIDIA RTX 3050 Laptop de 4 GB, por lo que GPUs tipo RTX 3050, RTX 4060, T4, L4, A10G o superiores son adecuadas. En A100 o H100 el modelo estara infrautilizado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas; tambien es viable en CPU para cargas por lotes.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), exportacion a ONNX Runtime, y despliegue como microservicio detras de FastAPI o Triton. No hay pesos GGUF publicados; la conversion a llama.cpp resulta no aplicable al ser un encoder BERT.
- Latencia y throughput: no disponible. El entrenamiento consumio aproximadamente 25 minutos por epoca en una RTX 3050 Laptop con un lote efectivo de 16 frases, lo que da una referencia de velocidad, pero no se publican medidas de inferencia.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento documentado | Disponibilidad |
|---|---|---|---|---|---|---|
| `Ishan93/indicner-hi-hiner-naamapadam` | 166,77 M | 128 tokens | hindi | CC BY-SA 4.0 | HiNER val exact F1 0,856; naamapadam test exact F1 0,824 | Hugging Face |
| `ai4bharat/IndicNER` (modelo base) | no disponible en la informacion proporcionada | no disponible | Indic (11 lenguas segun su model card; no confirmado en la informacion disponible) | no disponible | HiNER val exact F1 0,739; naamapadam test exact F1 0,829 | Hugging Face |
| Otros modelos NER en hindi | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Solo detecta tres tipos de entidad (PER, LOC, ORG); los ocho tipos restantes de HiNER (fechas, numeros, juegos, festivales, lenguas, literatura, religiones y miscelanea) fueron convertidos a `O` durante el entrenamiento y no se reconocen.
- La ventana de contexto es de 128 tokens: las palabras que superan ese limite se marcan como `O` y cuentan como fallos. Es necesario dividir el texto en frases antes de la inferencia.
- El tokenizador de IndicNER elimina signos vocales y no distingue mayusculas; si se lee el campo `word` del pipeline se obtienen formas corruptas. Hay que usar `start` y `end` para extraer el texto original.
- Obligatorio usar `aggregation_strategy="first"`, ya que el modelo solo fue entrenado con etiquetas en el primer sub-token de cada palabra.
- En naamapadam test el rendimiento en ORG cae respecto al base (F1 exacto 0,710 frente a 0,741); en ese tipo de entidad la ganancia del ajuste no se mantiene.
- El conjunto HiNER validation se limpio con las mismas reglas que el entrenamiento, por lo que sus cifras no son comparables con las del articulo original de HiNER.
- Riesgo de alucinacion de entidades: no se publican tasas de falsos positivos en dominios distintos de HiNER y naamapadam; en texto medico o financiero se recomienda validacion humana o reglas adicionales.
- La licencia CC BY-SA 4.0 impone atribucion y comparticion bajo la misma licencia (share-alike) de las obras derivadas; si el modelo se integra en un producto propietario, debe revisarse la interpretacion de esa clausula antes de su uso comercial.
- Sesgos conocidos: no disponible (no se documentan analisis de sesgo). La calidad dependera del dominio y del estilo de los corpus HiNER y naamapadam.
- Modelo sin descargas ni likes en el Hub en el momento de la consulta: no hay evidencia externa de validacion por terceros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Ishan93/indicner-hi-hiner-naamapadam
- Modelo base: https://huggingface.co/ai4bharat/IndicNER
- Proyecto `redactpii`: https://github.com/IshanTripathi0/redactpii
- Codigo de ajuste fino: https://github.com/IshanTripathi0/redactpii/tree/main/eval/finetune_hi
- Dataset HiNER: https://huggingface.co/datasets/cfilt/HiNER-original
- Dataset naamapadam: https://huggingface.co/datasets/ai4bharat/naamapadam
- Articulo de IndicNER (arXiv:2212.10168): https://arxiv.org/abs/2212.10168
- Articulo de naamapadam (arXiv:2204.13743): https://arxiv.org/abs/2204.13743
