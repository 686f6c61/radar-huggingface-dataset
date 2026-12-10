# ltg/norbert4-small

## Resumen

NorBERT4-small es la cuarta generacion de la familia NorBERT, desarrollada por el Language Technology Group (LTG) de la Universidad de Oslo. Se trata de un modelo de lenguaje para noruego (bokmål, nynorsk y sami septentrional) entrenado desde cero sobre 600.000 millones de tokens, con una arquitectura hibrida GPT-BERT que le permite funcionar tanto como codificador bidireccional (estilo BERT) como decodificador unidireccional (estilo GPT).

La principal novedad de esta generacion es la eficiencia: los modelos se entrenaron sobre secuencias de 16.384 tokens con atencion de ventana deslizante y FlashAttention2 con unpadding, lo que permite procesar textos largos con un coste de memoria reducido. Ademas, el modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial sin restricciones.

Con 57,1 millones de parametros reales (la model card lo etiqueta como "small" con 40M), es un modelo compacto pensado para tareas de procesamiento del lenguaje natural en lenguas nordicas, no para generacion generalista de alto rendimiento. Su relevancia radica en cubrir un nicho poco atendido (noruego y sami) con un modelo abierto, eficiente y versatil en su modo de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido GPT-BERT (codificador bidireccional y decodificador unidireccional) |
| Parametros totales | 57.144.140 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens de entrenamiento; la atencion de ventana deslizante permite generalizar a secuencias mas largas |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Noruego bokmål (nb), noruego nynorsk (nn), sami septentrional (se); etiqueta generica "no" |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch (custom_code, requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

NorBERT4-small emplea una arquitectura transformer que unifica los paradigmas de codificador y decodificador en un mismo conjunto de pesos, siguiendo el planteamiento del trabajo "GPT or BERT: why not both?" (Charpentier y Samuel, 2024). Esto significa que el mismo checkpoint puede cargarse como `AutoModelForMaskedLM` para tareas bidireccionales (relleno de mascaras, clasificacion, NER, QA extractiva) o como `AutoModelForCausalLM` para generacion autoregresiva. La atencion utiliza ventana deslizante, lo que combinado con FlashAttention2 y unpadding reduce el coste computacional en secuencias largas.

El entrenamiento se realizo desde cero sobre 600.000 millones de tokens procedentes de los corpus HPLT 2.0, FineWeb2 y Mimir Core, cubriendo bokmål, nynorsk y sami septentrional. La model card indica que se mejoraron la calidad de los corpus y los hiperparametros de entrenamiento respecto a NorBERT 3, lo que se traduce en mejor rendimiento. No se detalla en la informacion disponible si hubo fases de RLHF, DPO u otro ajuste por preferencias, ni el desglose exacto de tokens por idioma.

## Capacidades

- Relleno de mascaras (masked language modeling) en noruego y sami, con la etiqueta de mascara del tokenizador.
- Generacion de texto autoregresiva en modo decodificador, incluyendo traduccion zero-shot mediante plantillas de prompt (el ejemplo de la model card traduce de ingles a bokmål).
- Codificacion bidireccional para tareas de comprension: clasificacion de secuencias, clasificacion de tokens (NER, POS), question answering extractiva y multiple choice.
- Soporte de las clases de Hugging Face `AutoModel`, `AutoModelForMaskedLM`, `AutoModelForCausalLM`, `AutoModelForSequenceClassification`, `AutoModelForTokenClassification`, `AutoModelForQuestionAnswering` y `AutoModelForMultipleChoice`.
- Procesamiento de textos largos gracias a la ventana de 16.384 tokens y a la atencion de ventana deslizante.
- Capacidades multilingues limitadas a las lenguas nordicas cubiertas (nb, nn, se); no se documenta soporte de tool calling, function calling ni modos de razonamiento extendido.

## Casos de uso

- Clasificacion de documentos en noruego: cargar el modelo como `AutoModelForSequenceClassification` para etiquetar noticias, correos o tickets de soporte por tematica, aprovechando la ventana de 16.384 tokens para documentos largos sin truncar.
- Reconocimiento de entidades nombradas (NER): usar `AutoModelForTokenClassification` para extraer personas, organizaciones y lugares en textos administrativos o periodisticos en bokmål y nynorsk.
- Question answering extractiva sobre corpus nordicos: desplegar como `AutoModelForQuestionAnswering` para construir buscadores de respuestas sobre documentacion publica en noruego, donde los modelos multilingues grandes resultan caros de servir.
- Relleno de mascaras para correccion o asistencia de escritura: emplear `AutoModelForMaskedLM` para sugerir palabras en herramientas de edicion en nynorsk o sami, idiomas con pocos recursos.
- Traduccion zero-shot y generacion de texto corto: usar el modo decodificador con plantillas de prompt para traducciones informales o generacion de resumenes breves en bokmål, tal como muestra la model card.
- Procesamiento de sami septentrional: cubrir tareas de NLP para una lengua de bajos recursos donde practicamente no existen modelos abiertos de este tamano, con la ventaja de su licencia Apache 2.0.
- Prototipado e investigacion en eficiencia: servir como modelo de referencia para experimentar con arquitecturas GPT-BERT y atencion de ventana deslizante en entornos con pocos recursos de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una imagen de rendimiento (`model_performance.png`) y cita el benchmark NorBench, pero no se proporcionan cifras numericas en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 57,1 millones de parametros, en FP32 ocupa aproximadamente 229 MB; en FP16 unos 114 MB; en cuantizacion de 8 bits unos 57 MB. El repo completo pesa 1,2 GB por los checkpoints adicionales.
- GPU recomendadas: cualquier GPU moderna es suficiente. Una RTX 4090, A100 o H100 lo ejecutan con enorme holgura; tambien una GTX 1650 o incluso CPU.
- Cabe en cualquier GPU de consumo, incluidas integradas y moviles, y en CPU con latencia aceptable para tareas por lotes.
- Opciones de despliegue: al requerir `trust_remote_code=True` y un wrapper custom (`modeling_gptbert.py`), la integracion con vLLM, TGI o llama.cpp no esta garantizada en la informacion disponible; el camino documentado es Hugging Face Transformers con PyTorch. Se recomienda FlashAttention2 y `torch.compile` para maxima eficiencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| NorBERT4-small | 57,1 M | 16.384 | nb, nn, se | Apache 2.0 | Hibrido GPT-BERT, generacion 4 |
| NorBERT4-xsmall | 17 M | 16.384 | nb, nn, se | Apache 2.0 | Version mas ligera de la misma familia |
| NorBERT4-base | 149 M | 16.384 | nb, nn, se | Apache 2.0 | Version intermedia de la misma familia |
| NorBERT3-base | no disponible | no disponible | nb, nn, se | no disponible | Generacion anterior, menor rendimiento segun la model card |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico con alternativas multilingues como XLM-R o mBERT en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de nicho linguistico: solo cubre noruego (bokmål y nynorsk) y sami septentrional; su rendimiento en castellano u otras lenguas no esta documentado y previsiblemente sera pobre.
- Tamano reducido: con 57 millones de parametros, su capacidad de razonamiento y generacion es limitada frente a modelos de miles de millones; el modo decodificador produce textos cortos y sencillos, no conversaciones complejas.
- Riesgo de alucinacion en generacion: al ser un modelo pequeno entrenado sin fases documentadas de RLHF o DPO, la generacion autoregresiva puede producir contenido incoherente o factualmente incorrecto.
- Requiere `trust_remote_code=True`: la carga ejecuta codigo custom del repositorio (`modeling_gptbert.py`), lo que implica un riesgo de seguridad que conviene auditar antes de desplegar en produccion.
- Sesgos: no se documentan evaluaciones de sesgo; los corpus web (HPLT 2.0, FineWeb2) pueden arrastrar sesgos de genero, etnicos o culturales.
- Sin datos de benchmarks publicados en la informacion disponible, lo que dificulta evaluar su calidad frente a alternativas.
- La model card declara `inference: false` en los metadatos, aunque los ejemplos de uso muestran inferencia funcional; conviene verificar el estado real del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ltg/norbert4-small
- Familia NorBERT4-xsmall: https://huggingface.co/ltg/norbert4-xsmall
- Familia NorBERT4-base: https://huggingface.co/ltg/norbert4-base
- Familia NorBERT4-large: https://huggingface.co/ltg/norbert4-large
- Familia NorBERT4-xlarge: https://huggingface.co/ltg/norbert4-xlarge
- NorBERT3-base (generacion anterior): https://huggingface.co/ltg/norbert3-base
- Paper "GPT or BERT: why not both?": https://aclanthology.org/2024.conll-babylm.24/
- Paper NorBench: https://aclanthology.org/2023.nodalida-1.61/
- Contacto: davisamu@uio.no
