# hcy-ai/prism-v3-exp

## Resumen

Prism-v3-exp es un modelo de lenguaje pequeno (33,35 millones de parametros) entrenado desde cero por el desarrollador independiente hcy-ai para una tarea concreta: la clasificacion de textos en chino en 31 categorias sectoriales. No es un modelo generativo de proposito general, sino un modelo dual que combina un objetivo de modelado de lenguaje (prediccion del siguiente caracter) con una cabeza de clasificacion de dominio que devuelve una distribucion de probabilidad sobre 31 industrias. La idea central, segun el autor, es entregar un "espectro" de probabilidades en lugar de una etiqueta unica.

Arquitectonicamente es un transformer decoder-only de 8 capas, dimension oculta 512, 8 cabezas de atencion, FFN de 2048 y embeddings posicionales rotatorios (RoPE), con un vocabulario a nivel de caracter de 15.341 entradas. Se entreno desde inicializacion aleatoria sobre 356 millones de caracteres del corpus BAAI/IndustryCorpus2 durante 129.600 pasos en una unica GPU consumer (RTX 2080 SUPER), en aproximadamente 6 horas.

Su relevancia es acotada y experimental: el propio autor lo etiqueta como "experimental preview" y advierte que no es una herramienta de etiquetado lista para produccion. Resulta interesante como caso de estudio de entrenamiento from-scratch reproducible en hardware modesto y como ejemplo de despliegue ligero via ONNX int8 (40 MB), pero sus limitaciones de precision en textos cortos y su incapacidad para expresar incertidumbre lo desaconsejan para uso productivo sin calibracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (8 capas, d=512, 8 cabezas, FFN 2048, RoPE) con cabeza de clasificacion de dominio |
| Parametros totales | 33.353.760 (33,35 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 caracteres (longitud fija de entrenamiento) |
| Tipos de cuantizacion | fp16 (pesos PyTorch), fp32 ONNX, int8 dinamico ONNX |
| Idiomas soportados | Chino (zh) unicamente |
| Licencia | Apache-2.0 (pesos); codigo MIT; datos BAAI/IndustryCorpus2 Apache-2.0 |
| Formato de pesos | PyTorch (.pt, fp16), ONNX (fp32 e int8) |
| Vocabulario | Caracter-level, 15.341 entradas |
| Clases de salida | 31 categorias sectoriales |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas con dimension de modelo 512, 8 cabezas de atencion, capa feed-forward de 2048 y embeddings posicionales rotatorios (RoPE). Emplea un tokenizador a nivel de caracter con un vocabulario de 15.341 entradas; el corpus de entrenamiento solo contiene un signo de puntuacion chino (`·`), ya que el resto de puntuacion aparece en forma半角 (medio ancho). La implementacion esta escrita a mano en PyTorch, sin depender de las librerias `transformers` ni `datasets`.

El entrenamiento parte de inicializacion aleatoria sobre 356 millones de caracteres de BAAI/IndustryCorpus2, durante 129.600 pasos en una sola RTX 2080 SUPER (aproximadamente 6 horas). El modelo tiene dos salidas: `lm_logits` (prediccion del siguiente caracter) y `domain_logits` (clasificacion en 31 clases). La perdida de clasificacion usa label smoothing con objetivo "clase real 0.95 + resto repartido uniformemente", lo que produce una distribucion de salida cuya forma esta determinada por el suavizado y no refleja proporciones reales de coexistencia de dominios. No se documenta uso de RLHF ni DPO.

## Capacidades

- Clasificacion de texto chino en 31 categorias sectoriales (industria, tecnologia, finanzas, energia, manufactura, hosteleria, etc.).
- Salida como distribucion de probabilidad de 31 dimensiones (top-k consultable), no como etiqueta unica.
- Modelado de lenguaje de siguiente caracter como objetivo auxiliar (salida `lm_logits`).
- Inferencia sin PyTorch mediante ONNX Runtime con el modelo int8 (40 MB), viable en entornos de 2 nucleos y 2 GB de RAM.
- Procesamiento de entradas de hasta 512 caracteres.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.
- No soporta multilinguismo: solo chino.

## Casos de uso

- Clasificacion de documentos largos en chino: para textos cercanos a 512 caracteres (informes, articulos, descripciones de empresa), el modelo alcanza un 82-88% de acierto, lo que permite un primer triaje automatico de contenidos por sector.
- Enrutamiento de consultas en un pipeline de atencion al cliente: dado un mensaje largo en chino, obtener la distribucion sobre 31 sectores para dirigirlo al equipo o cola adecuada, usando el top-k como senal de ambiguedad.
- Etiquetado asistido de corpus: generar una propuesta de categoria sectorial que un revisor humano valide, aprovechando el int8 ONNX para procesar lotes en CPU sin GPU.
- Experimentacion educativa y de investigacion: servir como base reproducible para estudiar entrenamiento from-scratch de modelos pequenos en hardware consumer y el efecto del label smoothing en la calibracion.
- Despliegue en entornos con recursos muy limitados: el modelo int8 ONNX (40 MB) puede ejecutarse en dispositivos de borde o contenedores ligeros para clasificacion sectorial aproximada.
- Filtrado previo en pipelines de datos: descartar o etiquetar documentos por dominio antes de un procesamiento mas costoso, aceptando la perdida de precision en textos cortos.
- Analisis de carteras documentales: agregar las distribuciones de probabilidad de muchos documentos para estimar la composicion sectorial de una coleccion (previa calibracion de temperatura).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Metrica | Valor |
|---|---|
| Recuperacion equilibrada por clase (20 docs/clase, 600 docs) | 85,2% |
| Distribucion natural (2000 docs) | 88,45% |
| Entrada de 512 caracteres | 82-88% |
| Entrada de 300 caracteres | 72,2% |
| Entrada de 150 caracteres | 56,7% |
| Entrada de 80 caracteres | 51,1% |
| Entrada de 30 caracteres | 44,4% |
| Texto de 30 caracteres con relleno repetido a 512 | 62,5% |
| Coincidencia int8 vs fp32 (300 docs) | 99,7% |
| Textos de otro modelo (150 docs externos) | 64% |

Precision por clase destacada: aeroespacial y programacion informatica 100%; computacion/comunicaciones 50%; otra manufactura, ciencia/investigacion y petroleo/quimica 60%; energia electrica 65%. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: minima; el modelo fp16 pesa 79 MB y el int8 ONNX 40 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el autor entreno en una RTX 2080 SUPER. Para inferencia basta CPU.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050 en adelante, RTX 20/30/40, etc.).
- Despliegue: ONNX Runtime (recomendado para produccion ligera), PyTorch nativo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (al no ser un modelo generativo de chat, estas herramientas no aplican directamente).
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor indica que el int8 ONNX funciona en 2 nucleos y 2 GB de RAM, lo que sugiere latencias de milisegundos en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos de clasificacion sectorial en chino en la informacion proporcionada. Como referencia de categoria (modelos pequenos de clasificacion de texto en chino), podrian considerarse alternativas genericas como clasificadores basados en BERT chino o fastText, pero no se aportan datos de rendimiento comparables en la documentacion disponible.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Prism-v3-exp | 33,35 M | 512 caracteres | Clasificacion 31 sectores + LM | Apache-2.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Textos cortos no utilizables: 44,4% de acierto con 30 caracteres; el relleno repetido hasta 512 solo eleva a 62,5%.
- No expresa incertidumbre: la clase "otros" (slot 31) no tiene muestras de entrenamiento, por lo que textos ambiguos se asignan a una clase real con alta confianza (ejemplo del autor: una prosa sobre "un dia en la ciudad" clasificada como hosteleria/restauracion con 95,4%).
- Solapamiento de categorias como techo estructural: las clases con fronteras difusas (computacion/comunicaciones, energia, manufactura) rinden entre 50% y 65%.
- La salida no es una etiqueta blanda real: la forma de la distribucion viene impuesta por el label smoothing (0,95 + reparto uniforme), no refleja coexistencia real de dominios; requiere calibracion de temperatura antes de usarse como peso.
- Degradacion fuera de dominio: 85% en corpus similar frente a 64% en 150 textos generados por otro modelo (caida de ~20 puntos).
- Solo entrenado en chino; sin cobertura para otros idiomas.
- Requiere preprocesado obligatorio: conversion de puntuacion de ancho completo a medio ancho (si no, cada `，` se convierte en `<unk>` y la confianza baja 0,03-0,06) y relleno repetido a 512 caracteres para entradas cortas.
- Etiquetado por el propio autor como "experimental preview", no como herramienta de etiquetado lista para produccion.
- Licencia Apache-2.0 en pesos y datos, MIT en codigo; el autor declara no tener afiliacion con el publicador de IndustryCorpus2.

## Enlaces

- Hugging Face: https://huggingface.co/hcy-ai/prism-v3-exp
- GitHub (codigo, scripts de entrenamiento, web y documentacion): https://github.com/hcymc/Prism
- Demo online: https://model.hcy.ink
- ModelScope: https://www.modelscope.cn/models/hcymcweb/Prism-v3-exp
- Dataset: BAAI/IndustryCorpus2 (referenciado en la model card; no se aporta URL directa)
- Logo: https://raw.githubusercontent.com/hcymc/Prism/main/assets/logo/prism-logo.svg
