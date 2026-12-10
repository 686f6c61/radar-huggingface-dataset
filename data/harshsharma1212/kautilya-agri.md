# HarshSharma1212/Kautilya-AGRI

## Resumen

Kautilya AGRI es un modelo de lenguaje de tipo GPT-2 entrenado desde cero por RevealIQ, presentado como el miembro del dominio agrícola de la familia Kautilya AI. Se trata de un modelo extremadamente pequeno, con 1.088.256 parametros, disenado para responder preguntas y respuestas sobre agricultura a partir del conjunto de datos KisanVaani Agriculture QA publicado en AIKOSH (IndiaAI, Gobierno de India). Su relevancia no reside en el rendimiento bruto, sino en su caracter demostrativo: un ejercicio de entrenamiento completo (tokenizador incluido) en CPU, en menos de 14 minutos, sobre un corpus de apenas 162.714 tokens de entrenamiento.

Arquitectura decoder-only estilo GPT-2 con 4 capas, 4 cabezas de atencion, dimension oculta de 128 y una ventana de contexto de solo 256 tokens. Usa embeddings atados y un tokenizador BPE a nivel de byte con un vocabulario de 2.048 tokens entrenado especificamente sobre este dataset. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0 y esta pensado para inferencia con la libreria transformers.

El modelo es relevante como referencia educativa y como ejemplo de ajuste de dominio a minima escala, no como herramienta de produccion agronomica. La propia model card advierte que sus respuestas, aunque fluidas en estilo agricola, suelen contener errores factuales en cultivos, dosis y calendarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 decoder-only (transformer) |
| Parametros totales | 1.088.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp32) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Detalles adicionales de arquitectura: 4 capas, 4 cabezas de atencion, hidden size 128, embeddings atados, tokenizador BPE a nivel de byte con 2.048 tokens.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo GPT-2 con 4 capas y 4 cabezas de atencion, dimension oculta de 128 y embeddings atados entre entrada y salida. El tokenizador es un BPE a nivel de byte con vocabulario de 2.048 tokens, entrenado sobre el propio corpus. La ventana de contexto es de 256 tokens, coherente con el tamano del modelo y del dataset.

El entrenamiento se realizo desde cero en CPU (Apple Mac) durante 13,9 minutos, con AdamW (betas 0.9/0.95, weight decay 0.1 sobre matrices de pesos), LR pico de 0.001, 150 pasos de warmup, decaimiento coseno hasta 1e-4, batch de 16 x 256 tokens, 3.000 pasos, dropout 0.1, fp32 y clipping de gradiente a 1.0. Se incorporo un mecanismo de proteccion contra divergencia: las perdidas no finitas o con picos saltan la actualizacion, y tres seguidas provocan rollback al ultimo checkpoint y reduccion del LR a la mitad. El resultado reportado es 0 pasos omitidos y 0 rollbacks. La mejor perdida de validacion fue 2.9694 (perplejidad 19.48) en el paso 2.900, y ese checkpoint es el publicado, recargado desde disco y re-evaluado antes de la subida.

Los datos provienen del conjunto KisanVaani Agriculture QA (AIKOSH, IndiaAI, licencia Apache 2.0). El fichero original tiene 22.615 filas pero solo 2.331 pares pregunta-respuesta unicos (cada uno repetido unas 10 veces), por lo que se deduplico antes de entrenar. Se anadieron 32 pares de identidad (usados dos veces cada uno) para ensenar al modelo su nombre y su creador, todos presentes solo en el split de entrenamiento. El split final es de 2.279 documentos de entrenamiento (162.714 tokens) y 116 de validacion (9.445 tokens).

## Capacidades

- Generacion de texto en formato pregunta-respuesta sobre tematica agricola en ingles.
- Respuesta a preguntas sobre suelo, cultivos, plagas y riego, con fluidez estilistica pero precision factual limitada.
- Autoidentificacion: el modelo se nombra a si mismo como Kautilya AGRI y atribuye su creacion a RevealIQ en 17 de 24 formulaciones no vistas de la pregunta de identidad.
- Formato de prompt especifico: `Question: <pregunta>\nAnswer:`.
- Generacion con muestreo configurado por defecto (temperatura 0.8, top-k 40, top-p 0.95, repetition penalty 1.15).
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento explicito.
- Multilingue: no, solo ingles.

## Casos de uso

- Demostracion educativa de entrenamiento desde cero: sirve para ilustrar en un curso o taller el ciclo completo (tokenizador, dataset, entrenamiento, evaluacion y publicacion) con un coste computacional minimo.
- Prueba de concepto de ajuste de dominio: permite experimentar con tecnicas de deduplicacion de datos, pares de identidad y control de divergencia en un entorno reproducible en CPU.
- Prototipado de interfaces de chatbot agricola: util para validar el formato `Question/Answer` y el flujo de inferencia antes de invertir en un modelo mayor.
- Generacion de texto sintetico de estilo agricola para pruebas de pipelines: puede producir respuestas con registro tematico para tests de integracion de sistemas de enrutamiento o formateo.
- Benchmark interno de infraestructura de inferencia: su tamano minimo permite medir latencia y throughput de frameworks (transformers, TGI) sin consumir GPU.
- Ejemplo de publicacion de modelo en Hugging Face: referencia para empaquetar safetensors, generation_config y model card con licencia Apache 2.0.
- No es adecuado como asistente agronomico real ni para atencion al cliente en produccion, dado su nivel de error factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion y la perplejidad del checkpoint publicado.

| Metrica | Valor |
|---|---|
| Perdida de validacion (mejor) | 2.9694 (paso 2.900) |
| Perplejidad de validacion | 19.48 |
| Pasos omitidos por divergencia | 0 |
| Rollbacks | 0 |
| Tiempo de entrenamiento | 13,9 min en CPU (Apple Mac) |
| Acierto de identidad (24 preguntas no vistas) | 17/24 |
| Falsos positivos de identidad (60 preguntas agricolas) | 2/60 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (modelo de ~1,1 M de parametros); cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU moderna (RTX 4090, A100, H100) lo ejecuta con margen enorme y el cuello de botella sera el lanzamiento de kernels, no el computo.
- Cabe en GPU consumer: si, en cualquier modelo, incluida una GTX 1050 o una iGPU.
- Opciones de despliegue: transformers (referencia), text-generation-inference (tag `text-generation-inference` en el repo), endpoints compatibles; llama.cpp u Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano, la generacion de 100 tokens deberia completarse en decimas de segundo en GPU y en pocos segundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kautilya AGRI | 1,09 M | 256 | en | Apache 2.0 | Entrenado desde cero en CPU sobre QA agricola deduplicado |
| GPT-2 small | 124 M | 1.024 | en | MIT | Modelo de referencia de la misma familia arquitectonica, ~114x mas grande, entrenado en corpus general |
| DistilGPT-2 | 82 M | 1.024 | en | Apache 2.0 | Version destilada de GPT-2, ~75x mas grande, mas fluida y con mejor conocimiento general |
| TinyStories-style tiny LMs | 1-10 M | 256-512 | en | variable | Modelos educativos de escala comparable, orientados a sintaxis y coherencia narrativa, no a dominio |

No se dispone de datos de benchmarks comparativos publicados para Kautilya AGRI frente a estas alternativas. La comparacion debe entenderse por escala y proposito, no por rendimiento medido.

## Limitaciones y advertencias

- Precision factual muy limitada: la model card reconoce que a menudo falla en cultivos, dosis y calendarios, y desaconseja explicitamente usar sus salidas como consejo agronomico.
- Corpus de entrenamiento minimo (~162.714 tokens) y altamente duplicado en origen (2.331 pares unicos tras deduplicacion), lo que reduce la diversidad y favorece la memorizacion de plantillas.
- Ventana de contexto de solo 256 tokens: no admite conversaciones multi-turno largas ni documentos extensos.
- Solo ingles; no soporta hindi ni otras lenguas indias, pese al origen del dataset.
- Riesgo de alucinacion elevado: las respuestas son fluidas pero pueden mezclar temas (por ejemplo, responder sobre banano a una pregunta sobre pulgon del trigo).
- Sesgo de identidad: el modelo puede desviar preguntas agricolas hacia su respuesta de identidad en una proporcion pequena pero no nula (2/60 en la evaluacion del autor).
- Sesgos derivados del dataset KisanVaani: practicas y vocabulario agricola de India, sin cobertura de otras regiones.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y la baja calidad factual hacen desaconsejable su uso en produccion sin supervision humana.
- No hay pesos GGUF ni cuantizaciones publicadas; el despliegue en llama.cpp u Ollama requeriria conversion propia.
- Modelo con 0 descargas y 1 like en el momento de la consulta: no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HarshSharma1212/Kautilya-AGRI
- Dataset KisanVaani Agriculture QA en AIKOSH: https://aikosh.indiaai.gov.in/home/datasets/details/kisanvaani_agriculture_qa.html
- Portal AIKOSH (IndiaAI): https://aikosh.indiaai.gov.in/
- Kisan Call Centre (referencia citada en la model card): telefono 1800-180-1551
