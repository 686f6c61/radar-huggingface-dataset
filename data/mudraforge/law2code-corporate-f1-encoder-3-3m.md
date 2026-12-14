# MudraForge/law2code-corporate-f1-encoder-3.3m

## Resumen

MudraForge Corporate F1 Encoder es un codificador de lenguaje de dominio especifico orientado a texto estatutario y de finanzas corporativas, desarrollado por MudraForge como componente del proyecto law2code. No es un modelo generativo: se trata de un encoder tipo BERT que produce representaciones contextualizadas de 256 dimensiones por token, pensado para alimentar tareas de analisis y conversion de normativa legal a estructuras procesables. El checkpoint combina un backbone de 3,41 millones de parametros (Char-CNN, hash de subwords, geometria discursiva de 36 dimensiones y un transformer) con una tabla de palabras para MLM de 1,53 millones, sumando 4,95 millones de parametros totales.

Su relevancia radica en la especializacion: el entrenamiento se realizo sobre un corpus de 26.674 documentos estatutarios y de finanzas corporativas (115 MB) que cubre materia fiscal, MSME, reestructuracion y finanzas societarias, con 1.056 terminos salientes reforzados. La ventana de contexto y el numero de idiomas no estan documentados en la informacion disponible. El modelo se distribuye en PyTorch y ONNX (opset 17) y esta publicado bajo licencia Apache 2.0, lo que facilita su integracion en pipelines propietarios.

El modelo tiene cero descargas y cero likes en el momento de la ficha, y el repositorio ocupa 0.0 GB segun los metadatos de Hugging Face, aunque la model card declara ficheros de 20,3 MB (PyTorch) y 13,73 MB (ONNX). Es, por tanto, un artefacto muy reciente y de nicho, adecuado para experimentacion y para tareas de representacion legal mas que para uso generativo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder hibrido: Char-CNN + hash de subwords (4-gram, 8.192 buckets) + geometria discursiva de 36 dimensiones + transformer; cabeza MLM con tabla de palabras |
| Parametros totales | 4.947.888 (4,95 M): 3.414.064 de backbone + 1.533.824 de tabla MLM |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen pesos PyTorch y ONNX en precision original) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`pytorch/stage0_backbone_mlm_v3.pt`, 20,3 MB) y ONNX opset 17 (`onnx/corporate_f1_encoder.onnx`, 13,73 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder de representacion, no un generador autorregresivo. La entrada combina cinco tensores: IDs de vocabulario (`w_ids`), bytes UTF-8 acotados por token (`c_mat`, 30 por token), hashes de subwords de 4 gramos (`sw_ids`, 4 por token sobre 8.192 buckets), un vector de geometria discursiva y de puntuacion de 36 dimensiones (`g_feat`) y un indice de clausula por token (`c_idx`). La salida son estados ocultos de 256 dimensiones por token. Esta combinacion de rasgos caracter-nivel, subword y estructural busca capturar la morfologia y la organizacion en clausulas tipica del texto legal.

El entrenamiento se realizo con un objetivo de Masked Language Modeling sobre terminos salientes (Salient Masked Language Modeling) durante 10.000 pasos, usando el corpus `MudraForge/law2code-corporate-f1-corpus` (`corpus_mlm_v3_unified.jsonl`), de 26.674 documentos y 115 MB, con 1.056 terminos de finanzas corporativas reforzados. No se documenta el numero total de tokens vistos, la composicion detallada del dataset ni si hubo etapas de RLHF o DPO; en un encoder MLM estas etapas no serian el mecanismo habitual. La innovacion tecnica destacable es la inyeccion de geometria discursiva y de indice de clausula como features de entrada, algo poco comun en encoders estandar.

## Capacidades

- Representacion contextual de texto legal y financiero en 256 dimensiones por token, apta para clasificacion, extraccion y similitud semantica.
- Modelado de lenguaje enmascarado (MLM) sobre vocabulario especializado en estatutos y finanzas corporativas.
- Procesamiento a nivel de caracter y subword, lo que ayuda con terminologia juridica poco frecuente y variantes ortograficas.
- Senal estructural de clausulas y puntuacion mediante el vector de geometria de 36 dimensiones.
- Exportacion a ONNX para inferencia en CPU (diferencia maxima declarada frente a PyTorch de 2,15e-06).
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Clasificacion de clausulas en contratos y estatutos: usar los estados ocultos por token y el indice de clausula para etiquetar fragmentos (obligaciones, definiciones, regimen fiscal) en pipelines de revision documental.
- Busqueda semantica en corpus normativo: generar embeddings de 256 dimensiones para indexar y recuperar articulos y clausulas afines en un motor de busqueda legal interno.
- Extraccion de entidades financieras y fiscales: aprovechar el vocabulario reforzado con 1.056 terminos salientes para reconocer conceptos de finanzas corporativas en textos regulatorios.
- Preprocesado para law2code: servir como etapa de codificacion que convierte lenguaje estatutario en representaciones que alimentan la conversion a estructuras procesables del proyecto law2code.
- Deduplicacion y agrupacion de documentos regulatorios: calcular similitud entre embeddings para detectar clausulas duplicadas o versiones equivalentes en grandes repositorios.
- Despliegue en entornos con recursos limitados: al ser un modelo de 4,95 M de parametros exportable a ONNX (13,73 MB), puede ejecutarse en CPU en servicios de validacion o en el borde sin GPU.
- Filtrado y priorizacion en ingestion documental: puntuar relevancia de documentos entrantes antes de pasarlos a modelos mayores, reduciendo coste computacional.

## Benchmarks y rendimiento

La model card solo publica metricas internas de entrenamiento, no resultados sobre benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Se reproducen a continuacion los datos declarados:

| Metrica interna | Valor |
|---|---|
| Pasos de entrenamiento | 10.000 |
| Perdida MLM final | 0,7991 |
| Perplejidad (PPL) | 2,22 |
| Precision Top-1 de token | 79,90% |
| Precision Top-5 de token | 93,44% |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision original (checkpoint de 4,95 M de parametros, 20,3 MB en PyTorch y 13,73 MB en ONNX); no requiere GPU.
- GPU recomendadas: cualquier GPU consumer o integrada es suficiente; no se justifica A100 ni H100 para este tamano.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) y en CPU.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (formato ONNX opset 17 provisto); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables ni de modelos de referencia con la misma especializacion en la informacion proporcionada. Como referencia de categoria, se comparan caracteristicas estructurales:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| MudraForge Corporate F1 Encoder | 4,95 M | No disponible | Apache 2.0 | Encoder legal/financiero especializado |
| BERT-base | 110 M | 512 tokens | Apache 2.0 | Encoder generalista |
| Legal-BERT | 110 M | 512 tokens | Apache 2.0 | Encoder legal generalista |
| Modelos legales especializados (otros) | No disponible | No disponible | No disponible | No disponible |

La comparacion de rendimiento con estas alternativas no esta disponible.

## Limitaciones y advertencias

- Es un encoder MLM, no un modelo generativo: no puede responder preguntas ni producir texto libre.
- No se documentan sesgos conocidos; el corpus es de dominio legal y financiero, lo que puede introducir sesgos de dominio y de jurisdiccion no declarada.
- Riesgo de alucinacion no aplica en el sentido generativo, pero las representaciones pueden ser poco fiables fuera del dominio estatutario y de finanzas corporativas.
- Limitaciones de contexto e idioma no documentadas; la model card no especifica longitud maxima de secuencia ni idiomas.
- El proyecto tiene cero descargas y cero likes, y fue creado en noviembre de 2026: no hay evidencia de uso en produccion ni validacion externa.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia y licencia del corpus de entrenamiento antes de desplegarlo en produccion.
- El repositorio figura con 0.0 GB en los metadatos de Hugging Face, en contradiccion con los tamanos de fichero declarados en la model card; conviene comprobar la integridad de los artefactos antes de integrarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MudraForge/law2code-corporate-f1-encoder
- Dataset de entrenamiento: https://huggingface.co/datasets/MudraForge/law2code-corporate-f1-corpus
- Demo del proyecto law2code: https://huggingface.co/spaces/yamero999/law2code
