# mradermacher/Qwen-1.8B-8bit_DepressionDetection-GGUF

## Resumen
`mradermacher/Qwen-1.8B-8bit_DepressionDetection-GGUF` es la version cuantizada en formato GGUF de un ajuste fino del modelo Qwen de 1.800 millones de parametros, orientado a la deteccion de depresion en texto en ingles. El modelo base, `Moriacrafter/Qwen-1.8B-8bit_DepressionDetection`, fue entrenado con Llama-Factory a partir de una base Qwen de 1.8B, y esta publicacion la genera mradermacher, un autor conocido por producir cuantizaciones GGUF de modelos de la comunidad para su uso con llama.cpp y herramientas compatibles.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo especializado en salud mental en hardware de consumo gracias a las cuantizaciones de 0.9 GB (Q2_K) a 3.8 GB (f16); por otro, es un ejemplo de modelo de nicho con documentacion tecnica muy escasa, sin datos de entrenamiento, benchmarks ni licencia explicitos, lo que obliga a extremar la cautela antes de usarlo en produccion o en entornos clinicos.

Al tratarse de una cuantizacion estatica (sin imatrix), la calidad de las variantes de baja precision puede degradarse mas que en cuantizaciones ponderadas, y el autor no proporciona datos de evaluacion propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen), segun el modelo base; detalles no disponibles |
| Parametros totales | 1.836.828.672 (aprox. 1.8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en formato Hugging Face/transformers |

## Arquitectura y entrenamiento
El modelo subyacente es un transformer decoder-only de la familia Qwen con 1.836.828.672 parametros, ajustado mediante Llama-Factory segun las etiquetas de la model card. El ajuste fino esta orientado a una tarea concreta: la deteccion de depresion en texto en ingles, probablemente como clasificacion o generacion de etiquetas diagnosticas a partir de conversaciones o textos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas. La cuantizacion la realiza mradermacher con cuantizaciones estaticas (sin imatrix), lo que implica que no hay datos publicados de perplejidad comparativa entre variantes.

## Capacidades
- Generacion de texto conversacional en ingles (etiqueta `conversational`).
- Deteccion/clasificacion de indicios de depresion en texto, segun el nombre y el ajuste del modelo base.
- Capacidad de razonamiento general heredada de Qwen 1.8B, aunque no documentada para esta variante.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso
- Triaje preliminar de salud mental en foros o lineas de ayuda: el modelo puede procesar mensajes de usuarios en ingles y senalar posibles indicios de depresion para revision humana, gracias a su tamano reducido que permite ejecucion local.
- Investigacion academica en NLP clinico: util como linea base cuantizada para comparar tecnicas de deteccion de depresion en conjuntos de datos en ingles sin requerir GPU de datacenter.
- Prototipado de chatbots de apoyo emocional: integrable en pipelines con llama.cpp u Ollama para generar respuestas conversacionales en ingles con un coste de VRAM inferior a 2 GB en Q4.
- Analisis de resenas o publicaciones en redes sociales: clasificacion por lotes de textos en ingles para estudios de salud publica, ejecutable en CPU.
- Educacion y formacion: ejemplo practico de ajuste fino con Llama-Factory y cuantizacion GGUF para cursos de IA aplicada.
- Despliegue en dispositivos edge: al caber en 0.9-1.5 GB en cuantizaciones Q2-Q5, puede ejecutarse en Raspberry Pi o portatiles sin GPU dedicada para demos offline.
- Filtrado previo en sistemas de moderacion: primera pasada para marcar contenido potencialmente sensible antes de enviarlo a un modelo mayor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1 GB en Q2_K, 1.3-1.5 GB en Q4_K_M, 2.1 GB en Q8_0 y 3.8 GB en f16, mas overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060); en A100/H100 el modelo esta infrautilizado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna; tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; los endpoints compatibles estan marcados en los tags.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Qwen-1.8B-8bit_DepressionDetection-GGUF | 1.8B | No disponible | Deteccion de depresion (en) | No disponible | GGUF en HF |
| Moriacrafter/Qwen-1.8B-8bit_DepressionDetection | 1.8B | No disponible | Deteccion de depresion (en) | No disponible | HF transformers |
| Qwen1.8B base (familia Qwen) | 1.8B | No disponible | Modelo generalista | Segun variante Qwen | HF |
| Modelos clinicos tipo MentalBERT | ~110M | 512 tokens | Clasificacion de salud mental | MIT/Apache (segun variante) | HF |

La comparativa con modelos clinicos especializados como MentalBERT no es directa porque este modelo es generativo y conversacional, no un clasificador puro, y no hay datos de rendimiento publicados para establecer diferencias cuantitativas.

## Limitaciones y advertencias
- Ausencia total de benchmarks: no hay evidencia publicada de precision, recall ni F1 en deteccion de depresion.
- Riesgo alto de alucinacion y falsos positivos/negativos en un dominio sensible como la salud mental; no debe usarse como herramienta diagnostica sin validacion clinica.
- Sesgos desconocidos: no se documenta la composicion del dataset de ajuste ni posibles sesgos demograficos o culturales.
- Limitado al ingles; no hay soporte multilingue documentado.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- El modelo base fue entrenado con Llama-Factory sin documentar hiperparametros ni datos, lo que dificulta la reproducibilidad.
- Las cuantizaciones son estaticas (sin imatrix), por lo que las variantes Q2/Q3 pueden degradar notablemente la calidad.
- El nombre del modelo menciona "8bit" en el base, pero las cuantizaciones GGUF ofrecidas cubren de Q2_K a f16; conviene verificar que variante se despliega.
- No apto para uso clinico, legal ni como sustituto de profesionales de la salud mental.

## Enlaces
- Modelo GGUF: https://huggingface.co/mradermacher/Qwen-1.8B-8bit_DepressionDetection-GGUF
- Modelo base: https://huggingface.co/Moriacrafter/Qwen-1.8B-8bit_DepressionDetection
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen-1.8B-8bit_DepressionDetection-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
