# e-p-i-t-o-m-e/reader-5k-mix80-s55

## Resumen

`reader-5k-mix80-s55` es un adaptador LoRA entrenado por el usuario e-p-i-t-o-m-e sobre el modelo base Qwen3-4B-Instruct-2507 (en version cuantizada a 4 bits de Unsloth). El adaptador convierte al modelo en el componente "reader" de un pipeline RAG multi-salto: recibe una pregunta y cinco parrafos numerados (configuracion distractor de HotpotQA) y devuelve un JSON con la respuesta y las frases de evidencia que la sustentan.

El entrenamiento se realizo con 4.993 preguntas de entrenamiento de HotpotQA (semilla 55), con una mezcla de evidencia controlada (80% ambos parrafos oro, 15% uno, 5% ninguno) para que el modelo aprenda a responder incluso cuando la evidencia es incompleta. Es un adaptador pequeno (repo de 0,4 GB) y de uso muy especifico: solo funciona correctamente con el prompt exacto con el que fue entrenado.

Su relevancia radica en que demuestra un caso practico de especializacion de un modelo de 4B parametros en una tarea de QA multi-salto con formato de salida estructurado, mejorando de forma clara las metricas de recuperacion de evidencia respecto al modelo base zero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-4B-Instruct-2507 (transformer decoder-only) |
| Parametros totales | No disponible (adaptador LoRA r=16, alpha=16 sobre base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso configura max_seq_length=2048) |
| Tipos de cuantizacion | Base entrenado en 4 bits (Unsloth); cuantizaciones del adaptador no disponibles |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. El adaptador LoRA tiene rango 16 y alpha 16, y se entreno sobre el modelo base cuantizado a 4 bits mediante Unsloth.

El entrenamiento consistio en una epoca de SFT sobre 4.993 preguntas de entrenamiento de HotpotQA (semilla 55), con cinco parrafos por pregunta y una mezcla de evidencia de 80% ambos parrafos oro, 15% uno y 5% ninguno (el resto distractores). Se uso learning rate 2e-4 con decaimiento lineal, batch 2 con acumulacion de gradiente 8, packing y calculo de perdida solo sobre la respuesta. El entrenamiento duro 328 pasos (110 minutos en una unica Kaggle T4) y termino con una perdida de entrenamiento de 0,137.

## Capacidades

- Generacion de texto con formato de salida estructurado: devuelve JSON con los campos `answer` y `supporting_facts` (lista de pares [parrafo, frase]).
- QA multi-salto sobre HotpotQA en configuracion distractor (cinco parrafos numerados).
- Seleccion de evidencia: identifica las frases de soporte dentro de los parrafos proporcionados.
- Manejo de evidencia incompleta: entrenado con mezcla de evidencia para responder cuando falta uno o ambos parrafos oro.
- Capacidades del modelo base (Qwen3-4B-Instruct-2507): generacion conversacional, razonamiento y codigo, aunque el adaptador no las refuerza.
- No se documenta soporte de tool calling, agentes, vision ni audio en el adaptador.

## Casos de uso

- Pipeline RAG multi-salto: el adaptador actua como lector final que, dado un conjunto de parrafos recuperados, extrae la respuesta y las frases de evidencia, permitiendo auditar la trazabilidad de la respuesta.
- Sistemas de preguntas y respuestas sobre documentacion tecnica: integrado en un pipeline de recuperacion, responde preguntas que requieren combinar informacion de dos documentos distintos.
- Evaluacion de recuperadores: al devolver `supporting_facts`, permite medir la calidad del retriever comparando las frases citadas con las esperadas.
- Prototipado rapido en entornos con recursos limitados: el adaptador pesa 0,4 GB y se entreno en una T4, por lo que puede desplegarse en GPUs de consumo para experimentos de investigacion.
- Extraccion de evidencia para verificacion de hechos: el formato JSON con frases de soporte facilita construir interfaces que muestren al usuario de donde sale cada respuesta.
- Investigacion academica sobre QA multi-salto: sirve como linea base reproducible (semilla 55, hiperparametros documentados) para comparar tecnicas de SFT y mezclas de evidencia.

## Benchmarks y rendimiento

Metricas sobre 500 preguntas de entrenamiento de HotpotQA reservadas (held-out):

| Modelo | Evidencia | EM | F1 | SP EM | SP F1 |
|---|---|---|---|---|---|
| Base, zero-shot | ambos oro | 0,562 | 0,697 | 0,250 | 0,603 |
| Este adaptador | ambos oro | 0,648 | 0,780 | 0,556 | 0,847 |
| Base, zero-shot | uno oro | 0,332 | 0,403 | 0,002 | 0,275 |
| Este adaptador | uno oro | 0,454 | 0,561 | 0,002 | 0,480 |

Las mayores ganancias se observan en la identificacion de frases de soporte (SP F1 pasa de 0,603 a 0,847 con ambos parrafos oro). Con un solo parrafo oro, la metrica SP EM permanece en 0,002 para ambos modelos.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 0,4 GB; el modelo base Qwen3-4B en 4 bits requiere aproximadamente 3-4 GB de VRAM, por lo que el conjunto cabe en GPUs de consumo.
- GPU recomendadas: el entrenamiento se realizo en una Kaggle T4 (16 GB); para inferencia es suficiente una RTX 3060, RTX 4060 o superior.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 6-8 GB de VRAM usando el base en 4 bits.
- Opciones de despliegue: el ejemplo oficial usa `unsloth.FastLanguageModel.from_pretrained` con `load_in_4bit=True` y `max_seq_length=2048`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un adaptador PEFT, puede cargarse con la libreria `peft` sobre el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reader-5k-mix80-s55 (este) | LoRA sobre 4B | No disponible (ejemplo: 2048) | EM 0,648 / F1 0,780 (ambos oro) | No disponible | Hugging Face (40 descargas) |
| Qwen3-4B-Instruct-2507 (base zero-shot) | 4B | No disponible | EM 0,562 / F1 0,697 (ambos oro) | No disponible | Hugging Face (Unsloth) |
| Otros adaptadores LoRA para HotpotQA | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador solo funciona con el prompt exacto con el que fue entrenado; cualquier variacion en el formato de entrada degrada el rendimiento.
- Uso muy restringido a la tarea de QA multi-salto con cinco parrafos numerados; no es un modelo generalista.
- Las metricas se han evaluado sobre preguntas de entrenamiento de HotpotQA reservadas, no sobre el conjunto de validacion/test oficial, por lo que pueden no ser directamente comparables con resultados publicados.
- Con un solo parrafo oro, la identificacion de frases de soporte (SP EM) es practicamente nula (0,002).
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; habria que consultar la licencia del modelo base Qwen3-4B y del adaptador.
- Idiomas soportados no disponibles; el entrenamiento se realizo sobre HotpotQA, en ingles.
- Riesgo de alucinacion inherente al modelo base de 4B, especialmente cuando la evidencia proporcionada no contiene la respuesta.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/e-p-i-t-o-m-e/reader-5k-mix80-s55
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Dataset: https://huggingface.co/datasets/hotpotqa/hotpot_qa
