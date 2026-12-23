# Alpha306/qwen2.5-1.5b-sroie-receipts-qlora

## Resumen

`Alpha306/qwen2.5-1.5b-sroie-receipts-qlora` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct` que extrae los campos `company`, `date`, `address` y `total` de texto OCR de recibos y los devuelve como un objeto JSON. Lo desarrolla el usuario Alpha306 como proyecto de portfolio, y el codigo, el pipeline de datos y la evaluacion completa estan publicados en un repositorio de GitHub.

El adaptador resuelve una tarea acotada de extraccion de informacion estructurada sobre el dataset SROIE (recibos de comercios de Malasia), donde un enfoque de regex alcanza un micro-F1 de 0.856 y este adaptador llega a 0.963 en la particion de test re-dividida. Es relevante como ejemplo reproducible de ajuste fino eficiente en parametros (rank 16, base en 4-bit NF4) ejecutable en una unica GPU Tesla T4, con comparaciones estadisticas frente a una linea base de regex y frente a un modelo grande en modo few-shot.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct, con 1.5 mil millones de parametros y una ventana de contexto de entrenamiento de 1024 tokens (los recibos mas largos se truncan eliminando el centro del texto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA acoplado |
| Parametros totales | 1.5B en el modelo base; el adaptador LoRA (rank 16) se distribuye como repo de 0.1 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud maxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | Base entrenada en 4-bit NF4 con computo fp16 (bitsandbytes); el adaptador se puede fusionar y ejecutar en bf16/fp32 |
| Idiomas soportados | Ingles (segun la model card); los recibos de SROIE son ingles/malayo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.5B parametros con atencion causal estandar. El ajuste se realizo con QLoRA: el modelo base se cargo en 4-bit NF4 con computo en fp16 mediante bitsandbytes, y se insertaron adaptadores LoRA de rank 16, alpha 32 y dropout 0.05 en todas las proyecciones de atencion y MLP. La perdida se calculo unicamente sobre la respuesta del asistente.

Los datos provienen del dataset SROIE: las etiquetas de `jsdnrs/ICDAR2019-SROIE` y las lineas OCR completas de `buthaya/sroie`. Como la particion oficial filtra recibos re-escaneados, el autor agrupo, deduplico y re-dividio por documento en proporcion 70/10/20 (semilla 42), obteniendo 668 documentos de entrenamiento, 96 de validacion y 191 de test. El entrenamiento se llevo a cabo con `trl` SFTTrainer: learning rate 0.0002, schedule coseno, 3 epocas (252 pasos), batch efectivo 8, longitud maxima 1024 y una unica Tesla T4. Los pesos publicados corresponden al checkpoint del paso 100 (val loss 0.0381); la menor val loss observada (0.0347) se dio en un paso sin checkpoint, por lo que no son los pesos de menor val loss.

## Capacidades

- Extraccion de informacion estructurada: devuelve un JSON con exactamente las claves `company`, `date`, `address` y `total` a partir de texto OCR de recibos.
- Copia literal de valores: reproduce los valores tal como aparecen impresos en el recibo (por ejemplo `12 MAR 2018`, `RM 15.40`); si un campo falta, devuelve cadena vacia.
- Generacion de texto conversacional: hereda la capacidad del modelo base Qwen2.5-1.5B-Instruct.
- Soporte de plantilla de chat: requiere el prompt exacto usado en entrenamiento (turno de usuario con la instruccion fija y el texto del recibo).
- Decodificacion greedy recomendada por el autor.
- No dispone de vision: necesita texto OCR como entrada, no imagenes.
- No se documenta soporte de tool calling, agentes ni modo thinking en la model card.

## Casos de uso

- Automatizacion de contabilidad y gastos: procesar lotes de tickets escaneados y extraer comercio, fecha, direccion e importe total como JSON para su ingesta en un ERP o en una hoja de calculo, con un micro-F1 de 0.963 en el conjunto de test.
- Digitalizacion de archivos historicos de recibos: convertir texto OCR de recibos de comercios malasios (SROIE, 2017-2018) en registros estructurados, aprovechando que el modelo esta ajustado a ese formato y a ese dominio.
- Linea base de extraccion en pipelines de documentos: sustituir heuristicas de regex (micro-F1 0.856) por un modelo afinado que mejora +0.107 puntos de micro-F1 con intervalos de confianza del 95% [+0.084, +0.130].
- Validacion de OCR: al copiar literalmente los valores impresos, permite detectar discrepancias entre el texto OCR y los campos esperados, aunque tambien propaga errores de OCR (5 de los 28 campos erroneos en test fueron errores de OCR).
- Prototipado en hardware modesto: con 1.67 s por recibo a batch 8 en una Tesla T4 y unos 6.8 GB de RAM en CPU (i5-1235U, float32, adaptador fusionado), es viable para pruebas de concepto y entornos sin GPU dedicada.
- Comparacion de enfoques de extraccion: util como referencia reproducible frente a modelos grandes en few-shot (supera a gpt-oss-120b 2-shot en micro-F1: 0.965 frente a 0.895 en los primeros 50 documentos).
- Procesamiento de recibos en ingles/malayo: unica combinacion de idiomas e idioma de recibos validada.

## Benchmarks y rendimiento

Resultados en la particion de test re-dividida de SROIE (191 documentos). La evaluacion normaliza los valores (texto: solo letras y digitos; fechas a ISO; importes a 2 decimales) y calcula micro-F1 sobre los 4 campos con intervalo de confianza bootstrap del 95%.

| Metodo | Documentos | Micro-F1 (IC 95%) | Doc exact | Doc strict |
|---|---|---|---|---|
| Este adaptador | 191 | 0.963 [0.949, 0.976] | 0.869 | 0.707 |
| Linea base regex | 191 | 0.856 [0.830, 0.881] | 0.539 | 0.419 |
| Este adaptador | primeros 50 | 0.965 [0.940, 0.985] | 0.860 | 0.720 |
| Linea base regex | primeros 50 | 0.825 [0.770, 0.880] | 0.500 | 0.440 |
| gpt-oss-120b, 2-shot (Groq) | primeros 50 | 0.895 [0.855, 0.935] | 0.620 | 0.300 |

F1 por campo de este adaptador sobre los 191 documentos: `company` 0.969, `date` 0.995, `address` 0.911, `total` 0.979.

Diferencias con bootstrap pareado (1000 remuestreos de documentos completos, semilla 42, IC percentil):

| Comparacion | Documentos | Diferencia de micro-F1 | IC 95% |
|---|---|---|---|
| Ajustado menos regex | 191 | +0.107 | [+0.084, +0.130] |
| Ajustado menos regex | 50 | +0.140 | [+0.085, +0.190] |
| Ajustado menos gpt-oss-120b | 50 | +0.070 | [+0.035, +0.110] |

Rendimiento: 1.67 s por recibo a batch 8 en Tesla T4 con base en 4-bit; en CPU (12th Gen Intel Core i5-1235U, float32, adaptador fusionado) mediana de 45.5 s por recibo sobre 5 recibos de test, con pico de RAM de aproximadamente 6.8 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento se realizo en una Tesla T4 con el base en 4-bit NF4, y el adaptador fusionado en bf16 ocupa aproximadamente 3 GB de pesos.
- GPU recomendadas: Tesla T4 (entrenamiento y evaluacion documentados); cualquier GPU con al menos 8 GB de VRAM deberia ser suficiente para inferencia en 4-bit o bf16.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores (por ejemplo RTX 3060 Ti, RTX 4060, RTX 4090) ejecutando el base en 4-bit o bf16; no se documentan pruebas en estas tarjetas.
- Opciones de despliegue: `transformers` + `peft` (cargando el adaptador y fusionandolo con `merge_and_unload`), bitsandbytes para 4-bit; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput documentados: 1.67 s por recibo a batch 8 en Tesla T4 (4-bit); 45.5 s por recibo en CPU i5-1235U con float32 y adaptador fusionado, pico de RAM de unos 6.8 GB.
- Nota: ejecutar el adaptador sobre base bf16/fp32 (por ejemplo en CPU) aplica los pesos sobre pesos ligeramente distintos a los evaluados en 4-bit, por lo que las salidas pueden diferir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-1.5B + LoRA) | 1.5B | 1024 tokens | Fine-tune QLoRA sobre SROIE | Apache 2.0 | Hugging Face y GitHub |
| Linea base regex del proyecto | no aplica | no aplica | Reglas sobre texto OCR | no disponible | Repositorio del proyecto |
| gpt-oss-120b (2-shot, Groq) | 120B (no confirmado en la informacion) | no disponible | Prompt few-shot generico | no disponible | API Groq |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | no disponible | Modelo base sin ajuste | Apache 2.0 | Hugging Face |

Comparacion de rendimiento (micro-F1 en SROIE, primeros 50 documentos): este adaptador 0.965 frente a regex 0.825 y gpt-oss-120b 2-shot 0.895. En los 191 documentos, este adaptador 0.963 frente a regex 0.856.

## Limitaciones y advertencias

- Dominio muy restringido: solo recibos de comercios de Malasia del dataset SROIE (principalmente 2017-2018, ingles/malayo); otros disenos, idiomas o facturas no estan probados.
- Solo texto: requiere texto OCR como entrada; los errores de lectura del OCR se copian a la salida (5 de los 28 campos erroneos en test fueron errores de OCR).
- Conjunto de evaluacion pequeno: 191 recibos de test; consultar los intervalos de confianza.
- Ruido en las etiquetas: una revision manual de los 28 campos erroneos en test identifico 11 como problemas de etiqueta (erratas en el gold o convenciones de etiquetado distintas).
- Ambiguedad en fechas: la salida reproduce el formato impreso; al normalizar se asume dia primero.
- Diferencia de cuantizacion: entrenado sobre base en 4-bit; ejecutarlo en bf16/fp32 puede producir salidas distintas a las evaluadas.
- Los pesos publicados no son los de menor val loss (checkpoint del paso 100, val loss 0.0381, frente a 0.0347 minimo observado).
- No apto para decisiones financieras o legales sin revision humana.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tambien es Apache 2.0; no se documentan restricciones adicionales.
- Uso de prompt exacto: requiere la instruccion fija de entrenamiento y decodificacion greedy; no se documenta comportamiento con otras plantillas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alpha306/qwen2.5-1.5b-sroie-receipts-qlora
- Repositorio del proyecto (codigo, pipeline de datos y evaluacion): https://github.com/Aggarwal45/doc_extract_qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset SROIE (etiquetas): https://huggingface.co/datasets/jsdnrs/ICDAR2019-SROIE
- Dataset SROIE (texto OCR): https://huggingface.co/datasets/buthaya/sroie
