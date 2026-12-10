# Dissoluton/Karpathy-100K

## Resumen

Karpathy-100K es un modelo de lenguaje extremadamente pequeno (99.914 parametros) desarrollado por el usuario Dissoluton y publicado en Hugging Face bajo licencia MIT. Se trata de un experimento de investigacion cuyo objetivo es explorar el limite inferior de tamano de un modelo de lenguaje capaz de generar texto coherente, tomando como referencia el modelo stories260K de Andrej Karpathy. El modelo se entrena exclusivamente sobre el dataset TinyStories, un corpus de cuentos infantiles sinteticos en ingles, y esta disenado para generar narraciones cortas y simples.

La relevancia del modelo es fundamentalmente didactica y experimental: demuestra que con menos de 100.000 parametros se puede alcanzar una perdida de validacion comparable a la de modelos mas grandes como stories260K, e incluso superarla en algunos conjuntos de evaluacion. El modelo completo ocupa 404 KB en FP32, lo que lo convierte en un caso de estudio util para entender los componentes minimos de un transformer funcional (atencion con query agrupada, mezclador recurrente, MLP de salida polinomica) y para experimentar con tecnicas de compresion extrema.

No es un modelo destinado a produccion ni a tareas generales: su vocabulario, contexto y capacidad de razonamiento estan estrictamente limitados por el corpus TinyStories y su minusculo tamano. Es, en cambio, un artefacto de investigacion reproducible y ligero, ideal para entornos educativos, pruebas de concepto de inferencia en CPU y experimentos sobre arquitecturas eficientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos compartidos en 10 pasos, atencion con query agrupada (GQA), mezclador recurrente de secuencia y MLP de salida polinomica cubica |
| Parametros totales | 99.914 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (derivada del tokenizador SentencePiece de 512 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32; no se documentan otras cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (karpathy-100k.safetensors) |

## Arquitectura y entrenamiento

El modelo emplea un transformer compacto con pesos compartidos a lo largo de 10 pasos, lo que reduce drasticamente el numero de parametros al reutilizar la misma matriz en cada capa. La dimension residual es de 72, e incorpora atencion con query agrupada (grouped-query attention) para disminuir el coste de las cabezas de atencion. Ademas, incluye un pequeno mezclador recurrente de secuencia y un MLP de salida polinomico cubico, elementos que el autor describe como parte de su diseno para maximizar la calidad con un presupuesto de parametros minimo. Utiliza el tokenizador SentencePiece de 512 tokens de Karpathy, lo que fija el vocabulario y, en la practica, la longitud de contexto util.

El entrenamiento se realiza exclusivamente sobre el dataset TinyStories (roneneldan/TinyStories), un corpus de cuentos infantiles sinteticos en ingles. No se documentan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El autor reporta metricas de bits per byte (BPB) sobre conjuntos de validacion retenidos, lo que sugiere una evaluacion centrada en la perplejidad y no en benchmarks de tareas. No se mencionan innovaciones como decodificacion especulativa o atencion lineal; las innovaciones destacadas son el compartido de pesos, el mezclador recurrente y el MLP polinomico de salida.

## Capacidades

- Generacion de texto narrativo simple en ingles, orientado a cuentos infantiles y frases cortas.
- Generacion incondicional de texto (unconditional generation) con control de temperatura y top-p.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles; no se reportan otros idiomas.
- No dispone de modo thinking, vision ni audio.
- Razonamiento, codigo y matematicas: no disponibles o no evaluados; el corpus de entrenamiento no los cubre.

## Casos de uso

- Educacion y divulgacion: el modelo sirve para explicar en clase como funciona un transformer minimo, ya que su implementacion en PyTorch (model_100k.py) y sus 404 KB en FP32 permiten ejecutarlo y modificarlo en cualquier portatil.
- Pruebas de concepto de inferencia en CPU: al ser tan pequeno, se puede desplegar en entornos sin GPU para validar pipelines de generacion, tokenizacion y decodificacion con top-p.
- Investigacion sobre compresion extrema de modelos: permite experimentar con el compartido de pesos, la dimension residual y el MLP de salida para estudiar el limite inferior de parametros con calidad aceptable.
- Generacion de cuentos sinteticos para data augmentation: puede producir narraciones cortas en ingles para aumentar corpus de cuentos infantiles, siempre con revision humana por la baja coherencia.
- Benchmark de referencia para modelos TinyStories: sirve como linea base en comparativas de BPB frente a stories260K, MicroT-100K y MicroMixer-4-100K en conjuntos de validacion retenidos.
- Demostraciones de decodificacion muestral: util para ilustrar el efecto de temperatura y top-p en la diversidad y coherencia del texto generado en un modelo de juguete.

## Benchmarks y rendimiento

El autor reporta bits per byte (BPB) sobre conjuntos de validacion retenidos de TinyStories (menor es mejor):

| Modelo | Parametros | Dev | Dev2 |
|---|---:|---:|---:|
| Karpathy-100K | 99.914 | 0.9110 | 0.9890 |
| stories260K | 260.032 | 0.9077 | 1.1864 |
| MicroT-100K | 97.872 | 1.1039 | 1.3633 |
| MicroMixer-4-100K | 95.084 | 1.1223 | 1.2649 |

Conjuntos de evaluacion adicionales bloqueados:

| Modelo | Confirm | Confirm2 |
|---|---:|---:|
| Karpathy-100K | 0.9131 | 0.9987 |
| stories260K | 0.8982 | 1.0888 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en FP32 (el modelo pesa 404 KB); practicamente despreciable.
- GPU recomendadas: cualquier GPU, incluida una GTX 1050 o integrada; no requiere GPU dedicada.
- Cabe en cualquier GPU de consumo y en CPU sin problemas.
- Opciones de despliegue: implementacion propia en PyTorch con safetensors y SentencePiece; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; por el tamano, la generacion es inmediata en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPB (Dev) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Karpathy-100K | 99.914 | 512 tokens | 0.9110 | MIT | Hugging Face |
| stories260K | 260.032 | No disponible | 0.9077 | No disponible en la informacion | Hugging Face (karpathy/tinyllamas) |
| MicroT-100K | 97.872 | No disponible | 1.1039 | No disponible en la informacion | No disponible |
| MicroMixer-4-100K | 95.084 | No disponible | 1.1223 | No disponible en la informacion | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse solo con TinyStories, el modelo reproduce el estilo y las limitaciones de ese corpus; no se documentan sesgos especificos, pero el vocabulario y las tematicas son muy restringidos.
- Riesgo de alucinacion: alto en cualquier tarea fuera de la generacion de cuentos infantiles; el texto generado puede ser incoherente, como muestra el ejemplo del autor.
- Limitaciones de contexto o idioma: contexto fijado por el tokenizador de 512 tokens y soporte unicamente de ingles.
- Restricciones de licencia para uso comercial: licencia MIT, permite uso comercial con atribucion; no obstante, la calidad del modelo lo hace inadecuado para produccion.
- Caveats para produccion: no hay soporte documentado de tool calling, agentes ni cuantizaciones; el modelo es un experimento de investigacion y no debe usarse en aplicaciones reales sin revision humana.

## Enlaces

- Hugging Face: https://huggingface.co/Dissoluton/Karpathy-100K
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- llama2.c (Karpathy): https://github.com/karpathy/llama2.c
- stories260K (Karpathy): https://huggingface.co/karpathy/tinyllamas/tree/main/stories260K
