# mradermacher/gemma-4-E4B-it-conversational-i1-GGUF

## Resumen

`mradermacher/gemma-4-E4B-it-conversational-i1-GGUF` es un repositorio de cuantizaciones GGUF (formato de pesos pensado para llama.cpp y derivados) del modelo `Trelis/gemma-4-E4B-it-conversational`, un ajuste conversacional de la familia Gemma 4 en su variante E4B instruida. Lo publica mradermacher, un autor habitual en el ecosistema de cuantizacion, y su proposito es ofrecer versiones comprimidas del modelo base para ejecucion local en hardware modesto.

El modelo base pertenece a la familia Gemma 4 de Google y la variante E4B apunta a un tamano efectivo de aproximadamente 4.000 millones de parametros; el repositorio cuantizado declara 7.463.013.674 parametros en los metadatos del Hub, cifra que corresponde a los pesos completos antes de cuantizar. El ajuste conversacional lo realiza Trelis, especialista en fine-tuning orientado a dialogo. El repositorio ocupa 111,0 GB porque agrupa mas de veinte variantes de cuantizacion simultaneamente, no porque el modelo individual pese eso.

Su relevancia practica es directa: permite desplegar un modelo conversacional de la familia Gemma 4 en GPU de consumo o incluso en CPU, con cuantizaciones que van desde 3,4 GB (IQ1_S) hasta 6,3 GB (Q6_K), y con licencia Apache 2.0, lo que facilita el uso comercial sin las restricciones adicionales de la licencia Gemma original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B); detalles internos no disponibles |
| Parametros totales | 7.463.013.674 (pesos completos en metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ3_XXS, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en formato transformers/safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de la familia Gemma 4 en variante E4B, ajustado para uso conversacional por Trelis. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones de atencion, mecanismo de atencion (completa o hibrida), ventana de contexto ni composicion del dataset de entrenamiento. Tampoco se documenta si el ajuste conversacional empleo RLHF, DPO u otra tecnica de alineacion.

Las cuantizaciones de este repositorio emplean el esquema `i1` de mradermacher, que usa ficheros imatrix (matrices de importancia) para guiar la cuantizacion y reducir la perdida de calidad en bits bajos. El repositorio incluye el fichero `gemma-4-E4B-it-conversational.imatrix.gguf` (0,1 GB) para que el usuario pueda generar sus propias cuantizaciones. Se indica ademas que el modelo es multimodal (vision): los ficheros `mmproj` correspondientes, si existen, se alojan en el repositorio estatico de cuantizaciones, no en este.

## Capacidades

- Generacion de texto conversacional en ingles, con ajuste especifico para dialogos multi-turno.
- Capacidad multimodal (vision) segun la model card, que advierte de que es un modelo de vision y remite a los ficheros mmproj del repositorio estatico.
- Razonamiento y generacion de codigo: no documentado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: la model card declara unicamente ingles.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede gestionar dialogos multi-turno ajustados especificamente para conversacion, ejecutandose en una GPU de consumo con cuantizaciones Q4_K_M (5,4 GB) o Q5_K_M (5,8 GB).
- Prototipado rapido en portatiles sin GPU dedicada: las variantes IQ2 e IQ3 (3,6-4,8 GB) permiten cargar el modelo en CPU con llama.cpp y evaluar la calidad conversacional antes de invertir en hardware.
- Despliegue en entornos con memoria limitada: la variante i1-Q4_K_S (5,3 GB) esta marcada por el autor como optima en relacion tamano/velocidad/calidad, adecuada para servidores pequenos con una unica GPU de 8 GB.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye veinticinco variantes del mismo modelo, lo que permite medir empiricamente el impacto de la cuantizacion en la calidad de las respuestas conversacionales.
- Integracion en aplicaciones de vision-lenguaje: al ser un modelo de vision, puede usarse con los ficheros mmproj del repositorio estatico para tareas de descripcion de imagenes o dialogo sobre imagenes, siempre que se verifique la disponibilidad de dichos ficheros.
- Generacion de cuantizaciones propias: el fichero imatrix incluido permite a desarrolladores crear sus propias cuantizaciones GGUF adaptadas a requisitos especificos de tamano o calidad.
- Uso comercial en productos derivados: la licencia Apache 2.0 del repositorio cuantizado facilita la redistribucion y el uso comercial, sujeto a las condiciones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,4 GB (i1-IQ1_S) y 6,3 GB (i1-Q6_K) solo para los pesos; anadir aproximadamente 1-2 GB para el contexto KV y overhead de llama.cpp.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; tambien cabe en GPUs de 8 GB con cuantizaciones Q4 o inferiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 6-8 GB de VRAM usando Q4_K_S/Q4_K_M; las variantes IQ2 e IQ3 caben incluso en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y cualquier runtime compatible con GGUF; el modelo base en transformers puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-E4B-it-conversational-i1-GGUF (este) | 7,46 B (pesos completos) | no disponible | Apache 2.0 | GGUF (25 cuantizaciones) | Ajuste conversacional de Trelis, solo ingles |
| gemma-4-E4B-it-conversational-GGUF (mradermacher, estatico) | 7,46 B | no disponible | Apache 2.0 | GGUF estatico | Mismo modelo base, cuantizaciones sin imatrix; incluye mmproj |
| Trelis/gemma-4-E4B-it-conversational | 7,46 B | no disponible | Apache 2.0 | transformers/safetensors | Modelo base sin cuantizar |
| Otros modelos de ~7 B en GGUF | ~7 B | variable | variable | GGUF | No disponible comparativa concreta en la informacion proporcionada |

## Limitaciones y advertencias

- Idioma: la model card declara unicamente ingles; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible, pero al tratarse de un ajuste conversacional sobre Gemma 4 hereda los sesgos del modelo base.
- Alucinacion: riesgo no cuantificado; las cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad y pueden aumentar la incoherencia.
- Contexto: no se especifica la longitud de contexto soportada; debe verificarse en la model card del modelo base antes de usarlo en tareas de contexto largo.
- Licencia: el repositorio cuantizado declara Apache 2.0, pero el modelo base es Gemma 4 de Google; conviene verificar las condiciones de la licencia Gemma original para uso comercial, ya que pueden aplicar restricciones adicionales.
- Cuantizaciones extremas: el propio autor etiqueta IQ1_S como "for the desperate" e IQ1_M como "mostly desperate"; no son aptas para produccion.
- Vision: los ficheros mmproj no estan en este repositorio, sino en el estatico; sin ellos no hay soporte multimodal funcional.
- Repositorio de 111 GB: descargar el repositorio completo es inviable en la mayoria de entornos; debe descargarse unicamente la cuantizacion deseada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma-4-E4B-it-conversational-i1-GGUF
- Modelo base: https://huggingface.co/Trelis/gemma-4-E4B-it-conversational
- Repositorio de cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/gemma-4-E4B-it-conversational-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#gemma-4-E4B-it-conversational-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
