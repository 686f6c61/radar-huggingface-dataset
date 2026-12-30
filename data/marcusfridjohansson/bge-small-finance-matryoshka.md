# marcusfridjohansson/bge-small-finance-matryoshka

## Resumen
`bge-small-finance-matryoshka` es un modelo de embeddings de frases en ingles especializado en recuperacion de informacion financiera, desarrollado por el usuario de Hugging Face marcusfridjohansson. Se trata de un fine-tune del encoder BERT `BAAI/bge-small-en-v1.5` (33,36 millones de parametros) entrenado para ordenar tablas y parrafos de informes financieros frente a una pregunta. Los embeddings tienen 384 dimensiones y admiten truncamiento Matryoshka a 256, 128 y 64 dimensiones sin reentrenar.

El modelo resuelve el problema del retrieval sobre documentos financieros estructurados, donde las tablas deben representarse como texto y alinearse con preguntas en lenguaje natural. Es relevante porque demuestra que un fine-tune ligero (dos epocas sobre pares de TAT-QA) eleva el Recall@5 de 33,2% a 51,1% a 384 dimensiones sobre un conjunto de prueba de 1.663 preguntas y 15.910 pasajes, con una ganancia pareada de 17,9 puntos porcentuales.

El repositorio es pequeno (0,1 GB), se distribuye con licencia MIT y esta pensado para ejecutarse en CPU con `sentence-transformers`, lo que lo hace adecuado para pipelines de busqueda RAG sobre informes financieros sin infraestructura GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, fine-tune de BAAI/bge-small-en-v1.5) |
| Parametros totales | 33.360.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entrada; se trunca lo que exceda) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, SHA-256 `0a49be6fb0ff228472678d54fc3a7de3538ec3a8c314db5943d38b5fc618dba0`) |

## Arquitectura y entrenamiento
El modelo parte del encoder `BAAI/bge-small-en-v1.5`, un transformer tipo BERT de 33,36 millones de parametros que produce embeddings densos de 384 dimensiones. El fine-tune se realizo con `sentence-transformers` (version >=6.3, <7) usando 17.643 pares pregunta-positivo extraidos del split de entrenamiento de TAT-QA, con un negativo minado por par, para totalizar tres elementos por ejemplo de entrenamiento. La funcion de perdida combina multiple-negatives ranking loss y Matryoshka loss, de modo que las dimensiones 256, 128 y 64 quedan entrenadas como prefijos truncables del vector de 384 dimensiones.

El entrenamiento duro dos epocas en una GPU Modal L4 con BF16, batch size 64, learning rate 5e-5 y 10% de warmup. La configuracion se selecciono entre cuatro alternativas por Recall@5 medio en desarrollo promediado sobre tres semillas; publicaron la semilla 0. En la evaluacion, las tablas se renderizaron como filas de celdas separadas por barras verticales y cada parrafo se mantuvo como pasaje independiente, lo que explica la especializacion del modelo en ese formato.

## Capacidades
- Generacion de embeddings de frases para similitud semantica y recuperacion (feature-extraction / sentence-similarity).
- Retrieval de evidencia financiera: alinea preguntas en lenguaje natural con tablas y parrafos de informes.
- Embeddings Matryoshka truncables a 256, 128 y 64 dimensiones con calidad entrenada en cada ancho.
- Representacion de tablas financieras renderizadas como filas de celdas separadas por barras verticales.
- Normalizacion de embeddings para busqueda por similitud coseno tras el truncamiento.
- Ejecucion en CPU con `sentence-transformers` (tambien compatible con text-embeddings-inference y endpoints).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es un encoder puro de extraccion de caracteristicas.
- Solo ingles.

## Casos de uso
- RAG sobre informes financieros: indexar tablas y parrafos de 10-K, 20-F o memorias anuales como pasajes y recuperar los fragmentos relevantes para una pregunta de analista; el fine-tune mejora el Recall@5 de 33,2% a 51,1% respecto al modelo base.
- Busqueda de cifras concretas en tablas: renderizar las tablas como filas con celdas separadas por barras verticales y usar el modelo para localizar la fila que responde a preguntas del tipo "What was card revenue in 2024?".
- Indexacion economica en memoria: con truncamiento a 64 o 128 dimensiones se reducen entre 3x y 6x los bytes por vector frente a 384 dimensiones, manteniendo Recall@5 de 45,4% y 49,0% respectivamente.
- Pipeline de QA con citas: usar el encoder como etapa de recuperacion y delegar la respuesta citada y el calculo aritmetico a la aplicacion complementaria (financial-report-qa), separando retrieval de generacion.
- Prototipado en CPU sin GPU: el modelo pesa 0,1 GB y se ejecuta en CPU con `sentence-transformers`, adecuado para pruebas locales y entornos de desarrollo sin acelerador.
- Filtrado y deduplicacion de pasajes financieros: calcular similitud coseno entre fragmentos para agrupar notas al pie o parrafos repetidos antes de construir un indice.
- Evaluacion comparativa de encoders: servir como baseline especializado frente a `bge-small-en-v1.5` en tareas de retrieval sobre dominios financieros.

## Benchmarks y rendimiento
Evaluacion publicada por el autor: Recall@5 por similitud coseno exacta sobre 1.663 preguntas de test y 15.910 pasajes agrupados de todos los splits de TAT-QA.

| Dimensiones | Recall@5 base (bge-small-en-v1.5) | Recall@5 fine-tuned |
|---:|---:|---:|
| 384 | 33,2% | 51,1% |
| 256 | 31,6% | 50,3% |
| 128 | 30,0% | 49,0% |
| 64 | 22,8% | 45,4% |

A ancho completo, la ganancia pareada fue de 17,9 puntos porcentuales con intervalo bootstrap del 95% de +15,8 a +19,9. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en FP32 (33,36 millones de parametros, unos 133 MB de pesos); en BF16/FP16, unos 67 MB. El repo completo ocupa 0,1 GB.
- GPU recomendadas: no requiere GPU; el autor documenta ejecucion en CPU. Cualquier GPU consumer (RTX 3060, RTX 4090) o de centro de datos (A100, H100, L4) es sobrada para este tamano.
- Cabe en cualquier GPU consumer, incluida una iGPU con memoria compartida, y funciona en CPU.
- Opciones de despliegue: `sentence-transformers` (>=6.3, <7), text-embeddings-inference y endpoints compatibles segun los tags del Hub; no se documenta GGUF ni soporte en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles. El entrenamiento se realizo en una GPU Modal L4 con BF16 y batch size 64, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Dimensiones | Contexto | Recall@5 en el test del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| marcusfridjohansson/bge-small-finance-matryoshka | 33,36 M | 384 (truncables a 256/128/64) | 512 tokens | 51,1% (384d) | MIT | Hugging Face, 45 descargas |
| BAAI/bge-small-en-v1.5 (modelo base) | 33,36 M | 384 | 512 tokens | 33,2% (384d) | MIT | Hugging Face |
| Otros encoders financieros | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos publicados es frente a su modelo base, del que hereda arquitectura, tamano y contexto; la diferencia medible es la ganancia de 17,9 puntos porcentuales en Recall@5 a 384 dimensiones y el soporte nativo de truncamiento Matryoshka.

## Limitaciones y advertencias
- La mayoria de las preguntas del benchmark omiten el emisor: una fila similar puede provenir del informe equivocado. Es necesario comprobar empresa, fechas, escala y unidades antes de usar la evidencia recuperada.
- Las entradas de mas de 512 tokens se truncan, por lo que tablas o parrafos largos pierden informacion.
- El rendimiento en otros tipos de filings, en otros idiomas (solo ingles) y en trafico de produccion no esta establecido.
- Es un encoder: no puede verificar una afirmacion ni ofrecer asesoramiento financiero; genera vectores, no respuestas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica directamente a un encoder, pero el sistema que lo envuelva puede alucinar si la recuperacion falla.
- Licencia MIT tanto del base como del fine-tune, con la licencia upstream de FlagEmbedding incluida; no se indican restricciones para uso comercial.
- Los datos de entrenamiento y evaluacion (TAT-QA, CC BY 4.0) no se incluyen en el repositorio; cualquier reutilizacion debe respetar la atribucion.
- El modelo es la semilla 0 de un fine-tune; no se han publicado resultados de las otras semillas ni de la configuracion final sobre trafico real.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/marcusfridjohansson/bge-small-finance-matryoshka
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5/tree/5c38ec7c405ec4b44b94cc5a9bb96e735b38267a
- Aplicacion complementaria (financial-report-qa): https://github.com/marcusjihansson/financial-report-qa
- Estudio del modelo (resultados): https://github.com/marcusjihansson/financial-report-qa/blob/v0.2.0/results/phase12b/README.md
- Codigo de fine-tune: https://github.com/marcusjihansson/financial-report-qa/blob/v0.2.0/src/learned_retrieval_policy/finance/finetune.py
- Dataset TAT-QA (Zhu et al., ACL 2021): https://github.com/NExTplusplus/TAT-QA/tree/870accc41953dcde885aabeb963d94aabdc0fbc3
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
- Licencia upstream FlagEmbedding: https://github.com/FlagOpen/FlagEmbedding/blob/master/LICENSE
