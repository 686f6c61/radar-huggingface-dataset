# absltnull/preBIJ-mini-ONNX

## Resumen

preBIJ-mini-ONNX es la version cuantizada a INT8 y exportada a ONNX Runtime del clasificador de idioma preBIJ-mini, desarrollado por absltnull. Su tarea es la identificacion de idioma (LID) entre bosnio (bs), croata (hr) y serbio (sr), incluyendo texto en alfabeto latino y cirilico. Parte de un backbone Llama de 4 capas con 213,5M de parametros, destilado del modelo docente preBIJ (779M).

El modelo resuelve un problema concreto: distinguir tres lenguas mutualmente inteligibles y muy cercanas morfologicamente, algo que los clasificadores genericos suelen confundir. Al cuantizarse a INT8 y exportarse a ONNX Runtime, el modelo reduce su tamano a 214,1 MB (frente a 427,0 MB en BF16 safetensors) y logra 30,93 textos/s en CPU con el harness de evaluacion del autor, siendo aproximadamente 2,36 veces mas rapido que el mismo grafo en FP32 y superando incluso la inferencia en GPU del modelo mini en BF16 (21,35 textos/s).

Es relevante ahora porque demuestra un caso de despliegue en produccion sin GPU: la version INT8 en CPU supera a la version BF16 en GPU, lo que reduce costes de infraestructura para tareas de clasificacion de texto a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ONNX Runtime INT8 (exportado desde MiniPreBIJForSequenceClassification, backbone Llama de 4 capas) |
| Parametros totales | 213,5M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 posiciones maximas; truncacion por defecto del tokenizer a 196 tokens |
| Tipos de cuantizacion | INT8 dinamico (tabla de embeddings UINT8 con escala compartida, pesos MatMul INT8 por canal, activaciones con cuantizacion dinamica) |
| Idiomas soportados | bosnio (bs), croata (hr), serbio (sr); alfabetos latino y cirilico para bosnio y serbio, latino para croata |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencia con backbone Llama de 4 capas y una cabeza de clasificacion pequena que agrupa el ultimo token real. Se destilo desde preBIJ (779M) hasta preBIJ-mini (213,5M), manteniendo el mismo vocabulario BCS de 65.000 tokens del tokenizer BorTokenizer-v2, heredado de predBor-v1, preBIJ y preBIJ-mini. El modelo base es `absltnull/preBIJ` y el dataset de entrenamiento/evaluacion es `absltnull/bcs-lang-id`.

El proceso de conversion consistio en exportar el modelo a ONNX en opset 17 con ejes dinamicos de batch y secuencia, envolverlo con un gather del ultimo token seguro para formas dinamicas, y aplicar `quantize_dynamic` de ONNX Runtime con `weight_type=QInt8`, pesos por canal y sin reduccion de rango. El grafo final contiene solo operadores ONNX estandar y se ejecuta en el execution provider de CPU sin plugins adicionales. No se mencionan en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset ni tecnicas de RLHF/DPO.

## Capacidades

- Clasificacion de idioma (text-classification) entre bs, hr y sr.
- Manejo de texto en alfabeto latino para las tres lenguas y cirilico para bosnio y serbio.
- Clasificacion de secuencias de hasta 4096 posiciones (truncacion por defecto a 196 tokens).
- Inferencia en CPU sin GPU, sin codigo PyTorch y sin plugins de cuantizacion.
- Exportacion ONNX en opset 17 con batch y secuencia dinamicos.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de contenido en plataformas multilingues de los Balcanes: clasificar automaticamente textos de usuarios en bosnio, croata o serbio para asignarlos a correctores, moderadores o traductores adecuados. La ventana de 4096 posiciones permite clasificar articulos completos.
- Deteccion de idioma en pipelines de busqueda y recuperacion: etiquetar documentos antes de indexarlos para aplicar filtros de idioma. La inferencia en CPU a 30,93 textos/s permite procesar lotes sin GPU dedicada.
- Moderacion de comentarios y spam en foros regionales: distinguir la lengua variante (bs/hr/sr) para aplicar reglas de moderacion especificas por idioma o dialecto.
- Analisis de resenas y encuestas: clasificar opiniones de usuarios por variedad linguistica para segmentar analisis de sentimiento por pais o comunidad.
- Preparacion de corpus para entrenamiento: etiquetar grandes volumenes de texto web para construir datasets paralelos o filtrados por variedad linguistica.
- Clasificacion en dispositivos o entornos con recursos limitados: con 214,1 MB y ejecucion en ONNX Runtime CPU, puede desplegarse en servidores modestos (por ejemplo, Intel i5-12450H segun las mediciones del autor) sin GPU.

## Benchmarks y rendimiento

Las metricas publicadas en la model card se midieron sobre el split valid completo de `absltnull/bcs-lang-id` (8.997 ejemplos: 2.950 bosnio, 3.060 croata, 2.987 serbio), con batch size 16, max length 196 y tokenizacion incluida en el tiempo.

| Modelo | Accuracy | Macro F1 |
|---|---:|---:|
| preBIJ (779M) | 0,9205 | 0,9205 |
| preBIJ-mini (213,5M) | 0,9010 | 0,9008 |
| preBIJ-mini INT8 (ONNX) | 0,8976 | 0,8976 |

| Metrica | INT8 ONNX (CPU) | FP32 ONNX (CPU) |
|---|---:|---:|
| Throughput | 30,93 textos/s | 13,09 textos/s |
| Latencia | 14,32 ms/texto | 31,91 ms/texto |
| Tamano en disco | 214,1 MB | 427,0 MB |

Comparativa CPU vs GPU con 500 ejemplos aleatorios del split valid (seed 42, batch 16, max length 196):

| Modelo | CPU textos/s | GPU textos/s | Ganador |
|---|---:|---:|---|
| preBIJ (779M) | 1,50 | 4,24 | GPU, 2,83x mas rapido |
| preBIJ-mini (213,5M) | 8,94 | 21,35 | GPU, 2,39x mas rapido |
| preBIJ-mini INT8 (214 MB ONNX) | 29,90 | 12,45 | CPU, 2,40x mas rapido |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: no disponible; el modelo esta pensado para CPU. En GPU, ONNX Runtime CUDA rinde peor (12,45 textos/s) que en CPU (29,90 textos/s).
- GPU recomendadas: no aplica como opcion principal. El autor menciona una RTX 2050 para comparativas de los modelos PyTorch de referencia (preBIJ y preBIJ-mini).
- Cabida en GPU de consumo: si, aunque la ejecucion optima es en CPU por la naturaleza dinamica INT8 del grafo.
- Opciones de despliegue: ONNX Runtime (CPU execution provider), sin necesidad de PyTorch ni plugins de cuantizacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador).
- Latencia y throughput estimados: 30,93 textos/s y 14,32 ms/texto en CPU con el harness del autor; 29,90 textos/s en una prueba adicional con 500 ejemplos. El hardware de referencia citado es un Intel i5-12450H. El modelo INT8 es 3,3 veces mas rapido que preBIJ-mini en CPU y unas 20 veces mas rapido que preBIJ completo en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (BCS LID) | Licencia | Formato |
|---|---:|---:|---:|---|---|
| preBIJ-mini-ONNX (este) | 213,5M | 4096 posiciones (trunc. 196) | 0,8976 | MIT | ONNX INT8 |
| preBIJ-mini | 213,5M | 4096 posiciones (trunc. 196) | 0,9010 | no disponible en la informacion | BF16 safetensors |
| preBIJ | 779M | 4096 posiciones (trunc. 196) | 0,9205 | no disponible en la informacion | BF16 safetensors |

No se dispone de informacion sobre otros clasificadores LID comparables (por ejemplo, fastText o modelos comerciales) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre tres lenguas (bosnio, croata y serbio); no es un clasificador de idioma general.
- La calidad de separacion entre lenguas mutualmente inteligibles puede degradarse en textos cortos o con variantes dialectales.
- El truncado por defecto del tokenizer es de 196 tokens, muy inferior a la ventana maxima de 4096 posiciones; secuencias largas requieren configuracion manual.
- La cuantizacion INT8 dinamica cuesta 0,33 puntos de accuracy frente al baseline FP32 ONNX (0,9010 a 0,8976).
- En la model card no consta informacion sobre sesgos; al tratarse de un clasificador de tres lenguas cercanas, es esperable confusion entre variedades (bs/hr/sr) en textos neutros.
- Riesgo de alucinacion no aplica como tal (no genera texto), pero si puede haber clasificaciones erroneas en entradas fuera de dominio.
- Licencia MIT: permite uso comercial, pero el modelo base y el docente pueden tener condiciones propias que el autor no detalla en la informacion disponible.
- El formato ONNX INT8 esta optimizado para CPU; en GPU puede perder rendimiento por fallback de operadores cuantizados.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; comunidad y soporte minimos.

## Enlaces

- Hugging Face: https://huggingface.co/absltnull/preBIJ-mini-ONNX
- Modelo base: https://huggingface.co/absltnull/preBIJ
- Dataset: `absltnull/bcs-lang-id` (no se proporciona URL directa en la informacion)
- Otros enlaces (papers, blogs, repos, demos): no disponible en la informacion proporcionada.
