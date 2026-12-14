# MudraForge/law2code-corporate-f1-encoder

## Resumen

MudraForge Corporate F1 Encoder es un codificador de lenguaje de dominio especifico orientado a texto estatutario y de finanzas corporativas, desarrollado por MudraForge como componente del proyecto law2code. Con solo 3,41 millones de parametros en el backbone y 4,95 millones en total, se situa en la categoria de modelos ultracompactos disenados para tareas de representacion y enmascaramiento sobre vocabulario juridico-fiscal, no para generacion abierta.

El modelo combina un backbone Char-CNN con hashing de subpalabras, geometria de discurso de 36 dimensiones y un transformer ligero, complementado con una tabla de palabras MLM de 1,53 millones de parametros. Se entreno sobre un corpus de 26.674 documentos estatutarios y de finanzas corporativas con 1.056 terminos salientes potenciados, mediante un objetivo de Salient Masked Language Modeling durante 10.000 pasos.

Su relevancia actual es acotada pero concreta: ofrece una alternativa de muy bajo coste computacional para tareas de parsing estatutario, extraccion de terminos y preprocesamiento juridico dentro de pipelines de codigo legal. La publicacion incluye pesos en PyTorch y ONNX (opset 17), lo que facilita su integracion en entornos de produccion con CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Char-CNN + Subword Hash + geometria de discurso 36D + transformer ligero |
| Parametros totales | 4.947.888 (4,95M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en FP32 PyTorch y ONNX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) y ONNX (opset 17) |

## Arquitectura y entrenamiento

El backbone del modelo integra cuatro componentes en serie: una CNN sobre bytes UTF-8 (30 IDs de byte por token), un hashing de 4-gramas de subpalabras con 8.192 cubos, un vector de geometria de discurso y puntuacion de 36 dimensiones, y un transformer que produce representaciones contextualizadas de 256 dimensiones. A esto se anade una tabla de palabras MLM independiente de 1.533.824 parametros, que eleva el total del checkpoint a 4.947.888 parametros. La entrada incluye tambien un indice de clausula por token (`c_idx`), lo que sugiere un sesgo estructural hacia el parsing a nivel de clausula.

El entrenamiento se realizo sobre `corpus_mlm_v3_unified.jsonl`, con 26.674 documentos (115,0 MB) y 1.056 terminos salientes de finanzas corporativas potenciados. El objetivo fue Salient Masked Language Modeling durante 10.000 pasos, con una perdida MLM final de 0,7991, perplejidad de 2,22 y precision top-1 del 79,90% y top-5 del 93,44%. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Representacion contextual de texto estatutario y de finanzas corporativas en vectores de 256 dimensiones.
- Enmascaramiento y prediccion de terminos salientes (Salient MLM) sobre vocabulario juridico-fiscal.
- Parsing a nivel de clausula mediante el indice de clausula por token.
- Procesamiento robusto a nivel de caracter y subpalabra, util para terminos legales poco frecuentes o compuestos.
- Extraccion de caracteristicas para pipelines downstream (clasificacion, recuperacion, etiquetado).
- Exportacion a ONNX para inferencia en CPU.
- No se documentan capacidades de generacion de texto, razonamiento abierto, codigo, matematicas, vision, tool calling, agentes ni modo thinking.

## Casos de uso

- Parsing estatutario en pipelines de law2code: el modelo puede segmentar y representar clausulas de textos fiscales y societarios para convertirlas en estructuras de codigo, aprovechando el indice de clausula y la geometria de discurso.
- Extraccion de terminos salientes en contratos y normativa: entrenado con 1.056 terminos potenciados, es adecuado para identificar conceptos clave de finanzas corporativas en documentos largos.
- Preprocesamiento para recuperacion documental juridica: sus embeddings de 256 dimensiones sirven como base para indexar y comparar fragmentos normativos en sistemas de busqueda interna.
- Etiquetado de entidades y clausulas en due diligence: el modelo puede alimentar clasificadores downstream que detecten obligaciones, plazos y condiciones en textos de reestructuracion.
- Clasificacion de documentos regulatorios en entornos con recursos limitados: su tamano de 4,95M parametros y su exportacion ONNX permiten desplegarlo en CPU sin GPU dedicada.
- Filtrado y priorizacion de corpus legales: puede puntuar la relevancia de fragmentos estatutarios antes de pasarlos a modelos mayores, reduciendo coste en pipelines de dos etapas.
- Analisis de taxonomias fiscales y MSME: su entrenamiento sobre estatutos de impuestos y MSME lo hace util para tareas de normalizacion de terminologia en informes financieros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son las metricas internas de entrenamiento:

| Metrica | Valor |
|---|---|
| Pasos de entrenamiento | 10.000 |
| Perdida MLM final | 0,7991 |
| Perplejidad (PPL) | 2,22 |
| Precision top-1 de token | 79,90% |
| Precision top-5 de token | 93,44% |
| Diferencia maxima ORT CPU (ONNX) | 2,15e-06 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32; el checkpoint PyTorch ocupa 20,3 MB y el ONNX 13,73 MB.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) es sobrada; el modelo esta pensado para CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (CPU o GPU), integracion en pipelines personalizados; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles, aunque por su tamano se espera latencia de milisegundos en CPU para secuencias cortas.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (codificadores juridicos ultracompactos con backbone Char-CNN y hashing de subpalabras). Como referencia cualitativa, los codificadores legales habituales (Legal-BERT, CaseLaw-BERT) manejan ordenes de magnitud superiores de parametros (decenas o cientos de millones) y no son directamente comparables en coste ni en objetivo.

## Limitaciones y advertencias

- Modelo de muy baja capacidad (4,95M parametros): no apto para generacion de texto ni razonamiento complejo; su uso esta limitado a representacion y enmascaramiento.
- No se documentan sesgos conocidos, pero el corpus se centra en estatutos de impuestos, MSME, reestructuracion y finanzas corporativas, lo que puede introducir sesgo de dominio.
- Riesgo de alucinacion en tareas generativas: al no ser un modelo generativo, el riesgo se traslada a predicciones de tokens enmascarados que pueden ser incorrectas fuera del dominio.
- Longitud de contexto no documentada; no se recomienda su uso en documentos muy largos sin validacion previa.
- Idiomas soportados no documentados; el entrenamiento parece centrado en texto legal en ingles, aunque no se confirma.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantia ni soporte; verificar la procedencia del corpus antes de uso en produccion.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: madurez y validacion externa inexistentes.
- No se documentan limitaciones de cuantizacion porque no se ofrecen variantes cuantizadas.

## Enlaces

- Hugging Face: https://huggingface.co/MudraForge/law2code-corporate-f1-encoder
- Dataset: https://huggingface.co/datasets/MudraForge/law2code-corporate-f1-corpus
- Demo (Live Space): https://huggingface.co/spaces/yamero999/law2code
