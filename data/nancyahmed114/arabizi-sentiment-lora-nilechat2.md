# nancyahmed114/arabizi-sentiment-lora-nilechat2

## Resumen

`arabizi-sentiment-lora-nilechat2` es un adaptador LoRA de clasificación de sentimiento en tres clases (negativo, neutro y positivo) para texto egipcio escrito en arabizi (árabe dialectal egipcio transcrito con caracteres latinos y numerales). Lo publica el usuario `nancyahmed114` sobre el modelo base `MBZUAI-Paris/Nile-Chat-4B`, un modelo de linguaje de 4.000 millones de parámetros desarrollado por MBZUAI-Paris.

El problema que aborda es el análisis de sentimiento sobre una variante de árabe poco cubierta por los modelos genéricos: el arabizi carece de normalización ortográfica y mezcla convenciones de transliteración, por lo que los clasificadores entrenados sobre árabe estándar o árabe escrito con alfabeto árabe rinden peor. El adaptador se ajusta con LoRA sobre el modelo causal base para producir una etiqueta de sentimiento, y declara una mejora de macro-F1 de 0,812 a 0,950 y de exactitud de 0,830 a 0,953 frente al modelo base.

Su relevancia práctica es acotada pero concreta: es un adaptador pequeño (repositorio de 0,3 GB) que puede cargarse sobre el modelo base en cuantización de 4 bits y desplegarse en GPU de consumo para monitorización de redes sociales o atención al cliente en dialecto egipcio. La información publicada es escasa: no hay licencia declarada, ni detalle del conjunto de entrenamiento, ni benchmarks externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer causal `MBZUAI-Paris/Nile-Chat-4B`; LoRA con r=8, alpha=16, target `q_proj` y `v_proj` |
| Parametros totales | No disponible para el adaptador; el modelo base Nile-Chat-4B tiene 4.000 millones de parametros (aproximadamente 4B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (corresponde a la del modelo base) |
| Tipos de cuantizacion | El ejemplo de uso emplea 4-bit NF4 con `BitsAndBytesConfig` (`bnb_4bit_compute_dtype=torch.bfloat16`); el adaptador se distribuye en safetensors |
| Idiomas soportados | Arabe (`ar`), con foco declarado en arabe egipcio en arabizi |
| Licencia | No disponible |
| Formato de pesos | Safetensors (formato de adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto no es un modelo completo sino un adaptador LoRA acoplado a `MBZUAI-Paris/Nile-Chat-4B`. El adaptador se aplica con rango 8 y alpha 16 sobre las proyecciones de consulta y valor (`q_proj`, `v_proj`) de la atención, y convierte la salida del modelo base en una clasificación de tres clases: `0 = negative`, `1 = neutral`, `2 = positive`.

El entrenamiento declarado comprende 3 épocas con parada temprana (paciencia 3) y muestreo ponderado por frecuencia inversa calculado automáticamente a partir de los recuentos de clases del conjunto de entrenamiento, para compensar el desbalance. La cuantización usada durante el ajuste es 4-bit NF4 con BitsAndBytes y dtype de cómputo bfloat16. No se publica el tamaño del conjunto de datos, su procedencia, la composición dialectal ni si se aplicaron técnicas de RLHF o DPO; en un adaptador de clasificación supervisada no se documenta ninguno de estos detalles.

## Capacidades

- Clasificación de sentimiento en tres clases (negativo, neutro, positivo) sobre texto en arabizi egipcio.
- Manejo de texto dialectal egipcio escrito con caracteres latinos y numerales, un dominio habitualmente mal cubierto por modelos entrenados en árabe estándar.
- Hereda del modelo base la generación de texto y el razonamiento conversacional en árabe, aunque el adaptador está orientado a la tarea de clasificación.
- La clase mayoritaria se compensa mediante muestreo ponderado por frecuencia inversa, lo que favorece el rendimiento en las clases minoritarias (macro-F1 de 0,950 frente a exactitud de 0,953).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Monitorización de redes sociales en Egipto: el adaptador clasifica publicaciones y comentarios escritos en arabizi en negativo, neutro o positivo, lo que permite construir paneles de sentimiento de marca sobre un dialecto que los clasificadores de árabe estándar suelen etiquetar erróneamente.
- Atención al cliente por chat: se usa para enrutar conversaciones con clientes egipcios según su tono emocional, derivando las conversaciones negativas a agentes humanos o a colas prioritarias.
- Análisis de encuestas abiertas: el modelo etiqueta respuestas de texto libre escritas en arabizi en estudios de mercado o encuestas de satisfacción, reduciendo el trabajo de codificación manual.
- Moderación de comunidades: se aplica para detectar mensajes con carga negativa en foros y grupos de mensajería, con el adaptador cargado sobre el modelo base en una GPU de consumo.
- Investigación sociolingüística: permite cuantificar el sentimiento en corpus de dialecto egipcio transcrito sin necesidad de normalizar previamente el arabizi al alfabeto árabe.
- Etiquetado débil para construir conjuntos de datos: se usa como preetiquetador de grandes volúmenes de texto en arabizi y se revisa manualmente una muestra, aprovechando la mejora declarada de exactitud de 0,953.

## Benchmarks y rendimiento

Los únicos datos publicados proceden de la model card del autor y comparan el modelo base con el adaptador ajustado. No se indica el conjunto de evaluación ni su tamaño.

| Metrica | Baseline | Fine-tuned |
|---|---|---|
| Macro F1 | 0.812 | 0.950 |
| Accuracy | 0.830 | 0.953 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el ejemplo de la model card carga el modelo base en 4-bit NF4, lo que sitúa el peso del modelo base en el entorno de 2-2,5 GB más el overhead de activaciones y del runtime; el adaptador en safetensors añade una fracción muy pequeña.
- GPU recomendadas: el modelo base de 4B en 4 bits es viable en GPU de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070 o superiores); en BF16 completo se recomienda una GPU de centro de datos (A100, H100) o una RTX 4090 para mayor margen de contexto.
- Cabe en GPU de consumo: sí, con la configuración de 4 bits documentada por el autor.
- Opciones de despliegue: el ejemplo oficial usa `transformers` (AutoModelForCausalLM, AutoTokenizer) junto con `peft` (PeftModel) y `bitsandbytes`; no se documentan instrucciones para llama.cpp, Ollama, vLLM ni TGI, y el formato LoRA PEFT requiere fusionar el adaptador o usar soporte de adaptadores LoRA en el servidor para estos backends.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han encontrado modelos comparables documentados en la información disponible. Los elementos de comparación posibles son el propio modelo base y el adaptador, que la model card compara en evaluación:

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nancyahmed114/arabizi-sentiment-lora-nilechat2` | Adaptador LoRA sobre base de 4B (r=8) | No disponible | Macro F1 0.950 / Accuracy 0.953 (evaluación propia) | No disponible | Hugging Face, 141 descargas, 1 like |
| `MBZUAI-Paris/Nile-Chat-4B` (base) | Aproximadamente 4B | No disponible | Macro F1 0.812 / Accuracy 0.830 (evaluación del autor) | No disponible | Hugging Face (modelo base) |
| Alternativas de clasificación de sentimiento en árabe | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no declarada: no consta el tipo de licencia del adaptador ni la del modelo base en la información proporcionada, por lo que no puede confirmarse la viabilidad de uso comercial sin consultar directamente ambos repositorios.
- Dominio muy restringido: el adaptador está ajustado específicamente para arabizi egipcio y clasificación de tres clases; su comportamiento fuera de ese registro o en otros dialectos no está documentado.
- Riesgo de alucinación: al tratarse de un modelo causal usado como clasificador, las salidas deben validarse contra el conjunto de etiquetas permitidas; no se describe en la model card cómo se extrae la etiqueta final de la generación ni qué prompt se emplea.
- Datos de entrenamiento no publicados: no se indica el tamaño, la procedencia ni la fecha del corpus de ajuste, lo que impide evaluar sesgos y desviaciones de distribución.
- Métricas poco auditables: los valores de macro-F1 y exactitud se presentan sin tamaño de conjunto de prueba, sin partición ni sin intervalos de confianza; además no hay métricas por clase, relevantes porque el conjunto se declara desbalanceado.
- Compatibilidad: el adaptador está vinculado a `MBZUAI-Paris/Nile-Chat-4B`; cargarlo sobre otro modelo base no está soportado oficialmente.
- Idiomas: solo se declara `ar`; no hay cobertura documentada de otras lenguas ni de árabe moderno estándar.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/nancyahmed114/arabizi-sentiment-lora-nilechat2
- Modelo base: https://huggingface.co/MBZUAI-Paris/Nile-Chat-4B
