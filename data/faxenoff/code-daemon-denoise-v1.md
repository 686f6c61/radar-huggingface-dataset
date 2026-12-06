# faxenoff/code-daemon-denoise-v1

## Resumen

code-daemon-denoise-v1 es un clasificador binario de palabras desarrollado por el usuario faxenoff, diseñado para filtrar vocabularios de busqueda en contextos de ingenieria de software. Dado un unico termino, el modelo decide si se trata de un termino tecnico que merece ser indexado o de lastre descartable (palabras funcionales flexionadas, fragmentos de identificadores, texto boilerplate). Resuelve un problema concreto: los cortes por frecuencia eliminan terminos tecnicos raros, que son precisamente los que interesa recuperar en busquedas sobre codigo, comentarios, documentacion y mensajes de commit.

El modelo no es un transformer entrenado desde cero, sino un encoder congelado `intfloat/multilingual-e5-small` (117,5 millones de parametros) sobre el que se superpone una regresion logistica de 384 pesos mas un sesgo. Toda la capacidad de decision aprendida reside en esos 385 numeros, aplicados como un producto escalar sobre el embedding medio con normalizacion L2. El encoder mantiene sus pesos intactos; solo se le fusionan el pooling y la L2 en la exportacion y se cuantiza el grafo a INT8.

La relevancia actual del modelo es su caracter bilingue (ingles y ruso) y su despliegue ligero: alcanza unas 800 palabras por segundo en un nucleo de CPU y 17 790 palabras por segundo en una GPU de portatil con TensorRT FP16, con un peso de aproximadamente 76 MB tras la poda de vocabulario. Es una pieza de preprocesamiento para pipelines de indexacion, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con cabeza de clasificacion logistica lineal |
| Parametros totales | 117 491 712 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40 tokens de presupuesto de secuencia |
| Tipos de cuantizacion | INT8 (OpenVINO, TensorRT), INT4 (OpenVINO NPU), FP32 (ONNX Runtime), FP16 (TensorRT) |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX, TensorRT, CoreML, OpenVINO |
| Modelo base | intfloat/multilingual-e5-small |
| Dimension del embedding | 384 |
| Tamano del repo | 8,4 GB |
| Vocabulario | 142 000 piezas tras poda (desde 250 000) |
| Umbral de descarte por defecto | 0,95 (en `denoise_head.json`) |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT de tipo `BertModel` procedente de `intfloat/multilingual-e5-small`, con pesos congelados y sin modificacion. Sobre la salida del encoder se aplica mean pooling y normalizacion L2, ambas fusionadas en el grafo exportado. La decision final es una regresion logistica sobre el embedding de 384 dimensiones, plegada con su escalador en un unico par `(w, b)` y escalada por temperatura para que el umbral de descarte mantenga su comportamiento en todo su rango. El entrenamiento de la cabeza se realizo sobre listas semilla de palabras, no sobre un corpus anotado a gran escala.

Una innovacion destacable es la poda de vocabulario por script: el vocabulario SentencePiece se reduce de 250 000 a 142 000 piezas conservando solo Latin, Cirilico y puntuacion. Segun el autor, esto es sin perdida para los dos idiomas soportados y reduce los pesos INT8 de unos 121 MB a unos 76 MB. El ONNX incorpora el desplazamiento de ids y el remapeo del vocabulario podado, de modo que se alimenta directamente con ids SentencePiece en bruto. No se menciona uso de RLHF ni DPO; el ajuste es puramente supervisado sobre la cabeza lineal.

## Capacidades

- Clasificacion binaria de palabras sueltas: decide si un termino tecnico merece indexarse o descartarse.
- Filtrado de vocabularios de busqueda en dominios de software (identificadores, comentarios, documentacion, commits).
- Soporte bilingue ingles y ruso, limitado a los scripts Latin y Cirilico.
- Extraccion de caracteristicas: el encoder emite embeddings de 384 dimensiones con pooling y L2 fusionados.
- Inferencia de muy baja latencia en CPU, GPU, iGPU y NPU gracias a los formatos ONNX, OpenVINO, TensorRT y CoreML.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto; es exclusivamente un clasificador.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Indexacion de repositorios de codigo: antes de construir un indice de busqueda sobre identificadores, comentarios y mensajes de commit, el modelo filtra el vocabulario cosechado y descarta palabras funcionales y fragmentos, reduciendo el tamano del indice sin perder terminos tecnicos raros.
- Busqueda interna de documentacion tecnica: en un motor de busqueda corporativo sobre documentacion en ingles y ruso, el modelo limpia la lista de terminos candidatos para que el ranking no se vea dominado por palabras vacias.
- Preprocesamiento en pipelines de CI/CD: integrado como paso previo a la generacion de un glosario o indice de simbolos, se ejecuta en CPU a unas 800 palabras por segundo y procesa el vocabulario completo de un repositorio en segundos.
- Analisis de commits y tickets: permite extraer terminos tecnicos relevantes de mensajes de commit y descripciones de incidencias para alimentar sistemas de etiquetado o busqueda semantica.
- Construccion de glosarios bilingues en-ry: al operar sobre ambos idiomas con el mismo encoder, sirve para filtrar vocabulario en proyectos con documentacion mixta.
- Despliegue en entornos sin GPU: la lane por defecto de OpenVINO INT8 en CPU permite ejecutar el filtrado en servidores modestos o en el propio portatil del desarrollador.
- Filtrado en el borde (edge): la variante CoreML y la de NPU INT4 permiten ejecutar el clasificador en dispositivos locales con bajo consumo.

## Benchmarks y rendimiento

Evaluacion sobre 224 palabras retenidas (95 a conservar, 129 a descartar). La alternativa comparable es el mismo encoder con una cabeza logistica ingenua ajustada sobre listas semilla. Ambas variantes recortan el mismo numero de palabras descartadas (93).

| Variante | AUC | F1 de conservacion | Precision de descarte | Terminos tecnicos descartados por error | Palabras/s |
|---|---:|---:|---:|---:|---:|
| Este modelo (cabeza entrenada) | 0,878 | 0,752 | 0,892 | 10 / 95 | 5 396 |
| multilingual-e5-small + cabeza semilla | 0,767 | 0,681 | 0,806 | 18 / 95 | 4 380 |
| multilingual-e5-base + cabeza semilla | 0,875 | no disponible | 0,935 | 6 / 95 | 1 340 |

Rendimiento por lane (batch 64 x seq 40, Intel Core Ultra 9 275HX + RTX 5060):

| Lane | Palabras/s |
|---|---:|
| TensorRT FP16, RTX 5060 | 17 790 |
| OpenVINO INT8, iGPU Intel | 1 140 |
| OpenVINO INT8, CPU (lane por defecto) | 770 - 850 |
| OpenVINO INT4, NPU (batch 16) | 277 |
| ONNX Runtime FP32, CPU | 341 |

En el umbral por defecto de 0,95, el motor INT8 descarta con precision 0,89 y recall 0,77, descartando erroneamente 12 de las 95 palabras tecnicas.

## Requisitos de hardware

- VRAM estimada: unos 76 MB en INT8 con vocabulario podado; aproximadamente 121 MB sin poda; el repo completo ocupa 8,4 GB por incluir todos los formatos.
- GPU recomendadas: cualquier GPU moderna sirve; el autor reporta 17 790 palabras/s en una RTX 5060 de portatil con TensorRT FP16.
- Cabe holgadamente en GPU de consumo: RTX 5060, RTX 4090 y similares; tambien en iGPU Intel mediante OpenVINO INT8.
- Despliegue: ONNX Runtime (CPU y CUDA), OpenVINO (CPU, iGPU, NPU), TensorRT (FP16), CoreML; el modelo se distribuye en estos formatos.
- Latencia y throughput: 770-850 palabras/s en CPU con OpenVINO INT8, 341 palabras/s en CPU con ONNX Runtime FP32, 1 140 palabras/s en iGPU Intel, 277 palabras/s en NPU INT4 y 17 790 palabras/s en GPU con TensorRT FP16.
- Combinando CPU, iGPU y NPU se alcanzan aproximadamente 2 000 palabras/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| code-daemon-denoise-v1 | 117,5 M | 40 tokens | 0,878 | apache-2.0 | Hugging Face |
| multilingual-e5-small + cabeza semilla | 117,5 M | 40 tokens | 0,767 | apache-2.0 (modelo base) | Hugging Face |
| multilingual-e5-base + cabeza semilla | ~278 M | 40 tokens | 0,875 | apache-2.0 (modelo base) | Hugging Face |

La comparacion con `multilingual-e5-base` muestra que un encoder el doble de ancho iguala el AUC y pierde menos terminos tecnicos (6 frente a 10), pero a costa de un cuarto del throughput y 470 MB frente a 76 MB. Si el tamano y la velocidad no son restrictivos, es una alternativa razonable segun el autor.

## Limitaciones y advertencias

- Solo admite formas de palabra sueltas, no frases ni oraciones.
- Solo cubre los scripts Latin y Cirilico; cualquier otro sistema de escritura queda fuera del vocabulario podado.
- No es adecuado para distinguir termino de stopword fuera del dominio del software.
- El umbral por defecto de 0,95 es alto de forma deliberada: descarta pocos terminos reales pero conserva algo de lastre; bajarlo aumenta el descarte y el riesgo de perder terminos tecnicos.
- En el umbral por defecto se descartan erroneamente 12 de las 95 palabras tecnicas de la evaluacion.
- Requiere prefijar cada palabra con `"vocab: "`; sin ese prefijo la frontera de decision no se alinea.
- El archivo `denoise_head.json` es obligatorio: el ONNX por si solo emite embeddings, no una decision.
- El modelo base es bilingue en y ru, por lo que no hay garantia de comportamiento en castellano.
- Riesgo de sesgo derivado de las listas semilla usadas para entrenar la cabeza; no se documenta una evaluacion de sesgos.
- Licencia apache-2.0, que permite uso comercial con las obligaciones habituales de atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/faxenoff/code-daemon-denoise-v1
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
