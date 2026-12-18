# Navneeth017/mbart50-malayalam-paraphrase-v2

## Resumen

`mbart50-malayalam-paraphrase-v2` es un modelo seq2seq derivado de `facebook/mbart-large-50` mediante ajuste fino para generacion de parafrasis en malayalam. Lo publica el usuario Navneeth017 en Hugging Face como artefacto asociado al articulo *Malayalam Summarisation and Paraphrasing through Domain-Adaptive Pretraining* (SPELLL 2026), y se describe como la variante "control" (sin preentrenamiento adaptado al dominio) de la familia de experimentos.

El modelo resuelve una tarea concreta de procesamiento de lenguaje natural en un idioma de bajos recursos: reescribir una frase en malayalam conservando su significado con una forma superficial distinta. Con 611.129.542 parametros, arquitectura transformer encoder-decoder (mBART-50) y una ventana de trabajo de 512 tokens en el ejemplo de uso, resulta relevante porque documenta de forma transparente que las tecnicas de DAPT evaluadas en el articulo no aportan ganancias estadisticamente distinguibles frente a esta linea base en la misma familia.

La contribucion principal no es tanto el rendimiento bruto como la evidencia metodologica: el articulo compara tratamientos de preentrenamiento adaptado al dominio con este control y concluye, mediante bootstrap emparejado con intervalos de confianza del 95 %, que ninguno de los tratamientos documentados supera de forma distinguible al control.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50, seq2seq) |
| Parametros totales | 611.129.542 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso trunca a 512 tokens (`max_length=512`) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan versiones GGUF ni cuantizaciones) |
| Idiomas soportados | Malayalam (`ml`, codigo de token `ml_IN`) |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | safetensors (tamano del repositorio: 1.2 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de mBART-50: un transformer encoder-decoder multilingue con atencion completa, adaptado a generacion condicionada por idioma mediante tokens especiales (`src_lang="ml_IN"`, `tgt_lang="ml_IN"`). El modelo base es `facebook/mbart-large-50`, y este repositorio corresponde a un ajuste fino sobre el dataset `Navneeth017/Malayalam_paraphrasing` para la tarea de parafrasis en malayalam.

Segun la model card, el modelo es la variante de control del articulo *Malayalam Summarisation and Paraphrasing through Domain-Adaptive Pretraining*. El hallazgo central del articulo es que ninguno de los tratamientos DAPT documentados produce una ganancia estadisticamente distinguible sobre el control sin DAPT dentro de la misma familia, evaluado con bootstrap emparejado e intervalos de confianza del 95 %. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un modelo seq2seq de parafrasis, no se documenta ningun esquema de alineacion por preferencias.

## Capacidades

- Generacion de texto en malayalam orientada a parafrasis: reescritura de una frase de entrada produciendo una salida con el mismo significado y forma superficial distinta.
- Generacion condicionada por idioma mediante tokens `ml_IN` de origen y destino.
- Decodificacion con busqueda por haces (`num_beams=4` en el ejemplo de la model card), con control de longitud (`max_length=512`).
- Truncacion de entradas largas a 512 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada en la practica al malayalam, pese a proceder de un modelo base multilingue.

## Casos de uso

- Aumento de datos para entrenamiento de modelos en malayalam: generar variantes parafraseadas de frases de un corpus para ampliar el conjunto de entrenamiento y reducir el sobreajuste a formulaciones literales, usando el modelo en modo batch con decodificacion por haces.
- Normalizacion de consultas en motores de busqueda: reescribir la consulta del usuario en malayalam para recuperar documentos que usan formulaciones distintas, aprovechando la ventana de 512 tokens para consultas largas.
- Deteccion de duplicados y deduplicacion de corpus: generar una parafrasis de cada documento y comparar con el original mediante similitud semantica; el articulo reporta un self-BLEU de 50,07 entre salida y fuente, indicador de copia que ayuda a calibrar el umbral.
- Generacion de variantes de respuestas en asistentes conversacionales en malayalam: producir reformulaciones de una respuesta canonica para evitar repeticiones literales en conversaciones multi-turno.
- Evaluacion de sistemas de resumen y traduccion: usar las parafrasis como referencias alternativas para metricas como BLEU o chrF, ampliando el conjunto de referencias validas.
- Investigacion en idiomas de bajos recursos: servir como linea base reproducible (variante control) para comparar tecnicas de preentrenamiento adaptado al dominio, tal como se hace en el articulo asociado.
- Preprocesamiento para clasificacion de texto en malayalam: aplicar parafrasis como tecnica de aumento de datos en tareas downstream con pocos ejemplos etiquetados.

## Benchmarks y rendimiento

Resultados reportados en la model card, procedentes del articulo, sobre un conjunto de test de 7.767 pares reservados:

| Metrica | Valor |
|---|---|
| BLEU | 25,58 |
| chrF | 64,32 |
| BERTScore | 95,65 |
| self-BLEU (salida frente a fuente) | 50,07 |

El self-BLEU mide la copia entre salida y fuente; valores mas bajos indican menos copia literal. No se han publicado en la informacion disponible resultados comparativos frente a otros modelos de parafrasis en malayalam.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 2,4 GB solo para pesos (611 millones de parametros), mas memoria de activaciones y cache de atencion; en la practica, del orden de 4-6 GB para secuencias de hasta 512 tokens.
- En fp16/bf16: aproximadamente 1,2 GB de pesos, con un total estimado de 2-3 GB incluyendo activaciones.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp32, como una RTX 3060, RTX 4060 o RTX 4090; para despliegue en servidor, A100 o H100 no son necesarias dado el tamano del modelo.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM en fp16/bf16.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` (ejemplo oficial de la model card); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mbart50-malayalam-paraphrase-v2 | 611 M | 512 tokens en el ejemplo de uso | Parafrasis en malayalam | MIT | Hugging Face |
| facebook/mbart-large-50 (modelo base) | 611 M | 1024 tokens (mBART-50) | Traduccion multilingue y generacion | MIT | Hugging Face |
| Otros modelos de parafrasis en malayalam | No disponible | No disponible | Parafrasis | No disponible | No disponible |

El unico comparable directo identificable en la informacion disponible es el modelo base `facebook/mbart-large-50`, del que este repositorio es un ajuste fino. No se dispone de datos de benchmarks de alternativas especificas de parafrasis en malayalam para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El propio articulo concluye que las tecnicas DAPT evaluadas no superan de forma estadisticamente distinguible a esta variante control; conviene no esperar ganancias de calidad atribuibles al preentrenamiento adaptado al dominio.
- El self-BLEU de 50,07 entre salida y fuente indica un grado apreciable de copia literal; en aplicaciones que requieran parafrasis muy alejada del original, la diversidad puede ser insuficiente.
- Riesgo de alucinacion y de deriva semantica: como todo modelo generativo seq2seq, puede producir reescrituras que alteren el significado, especialmente en frases largas o con terminologia especializada.
- La ventana de contexto documentada en el ejemplo de uso es de 512 tokens, con truncacion; entradas mas largas pierden informacion.
- El modelo esta entrenado y orientado al malayalam; su uso en otros idiomas no esta documentado y no deberia asumirse.
- La licencia MIT permite uso comercial, pero el articulo solicita citar la publicacion asociada si se utiliza el modelo.
- No se documentan cuantizaciones ni formatos ligeros (GGUF), lo que limita el despliegue en entornos sin GPU o con herramientas de inferencia de bajo nivel.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion externa independiente.
- El repositorio se etiqueta con `pipeline_tag: text-generation` aunque la arquitectura es seq2seq; las herramientas que infieran la tarea a partir de esa etiqueta pueden comportarse de forma incorrecta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Navneeth017/mbart50-malayalam-paraphrase-v2
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de entrenamiento: https://huggingface.co/datasets/Navneeth017/Malayalam_paraphrasing
- Articulo asociado (SPELLL 2026, Springer): https://doi.org/10.1007/978-3-032-47180-2_15
