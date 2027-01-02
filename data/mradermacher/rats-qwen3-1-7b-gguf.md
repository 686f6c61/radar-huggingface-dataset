# mradermacher/rats-qwen3-1.7b-GGUF

## Resumen

rats-qwen3-1.7b-GGUF es la coleccion de cuantizaciones en formato GGUF de mradermacher sobre el modelo base ubaidii123/rats-qwen3-1.7b, un modelo afinado mediante QLoRA a partir de la familia Qwen3 de 1.700 millones de parametros y especializado en deteccion de anomalias en series temporales. El modelo se ha entrenado sobre el dataset Time-RA/RATs40K (40.000 muestras de series temporales etiquetadas para razonamiento sobre anomalias) y esta orientado a tareas de analisis de series temporales mediante razonamiento en lenguaje natural.

La relevancia de esta publicacion radica en que pone a disposicion del ecosistema local (llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF) un modelo pequeno de 1.7B especializado, con cuantizaciones que van desde 0,9 GB en Q2_K hasta 3,5 GB en f16, lo que permite ejecutarlo en CPU o en GPU de consumo. La licencia Apache 2.0 y el caracter conversacional del modelo facilitan su integracion en pipelines de monitorizacion y diagnostico.

Se trata de cuantizaciones estaticas generadas con la herramienta de mradermacher a partir del modelo base en formato Hugging Face Transformers; no se han publicado cuantizaciones ponderadas ni imatrix en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3), ajuste QLoRA sobre el modelo base ubaidii123/rats-qwen3-1.7b |
| Parametros totales | 1.7 mil millones (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de la familia Qwen3, y ha sido afinado mediante QLoRA segun las etiquetas de la model card. El ajuste se ha realizado sobre el dataset Time-RA/RATs40K, compuesto por 40.000 muestras orientadas a razonamiento sobre anomalias en series temporales. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion detallada del dataset ni sobre si se aplicaron etapas de RLHF o DPO.

La innovacion principal frente al modelo base es la especializacion en un dominio poco cubierto por los LLM genericos: la deteccion y explicacion de anomalias en series temporales mediante razonamiento textual. El modelo conserva la interfaz conversacional de Qwen3 y las etiquetas de chat heredadas del modelo base. No se han documentado mecanismos adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Razonamiento sobre series temporales y deteccion de anomalias asistida por lenguaje natural.
- Generacion de texto y respuestas conversacionales en ingles.
- Analisis multi-paso orientado a explicar por que un punto o segmento de una serie temporal se considera anomalo.
- Capacidad de seguir instrucciones en formato conversacional heredada del modelo base Qwen3.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes: no documentado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la metadata del modelo.
- Modo de razonamiento explicito (etiquetas think) propio de Qwen3: no confirmado en la informacion disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Monitorizacion de infraestructura TI: el modelo recibe resumenes textuales de metricas (CPU, latencia, errores) y genera explicaciones de anomalias para alertas, aprovechando su capacidad conversacional y su entrenamiento en el dataset RATs40K.
- Analisis de telemetria industrial: integrado en un pipeline que convierte lecturas de sensores en descripciones y pide al modelo que identifique desviaciones, con la ventaja de ejecutarse en local gracias a las cuantizaciones GGUF de 1-2 GB.
- Deteccion de fraude en transacciones: uso del modelo para razonar sobre secuencias de importes y patrones temporales anomales y producir justificaciones legibles para equipos de riesgo.
- Mantenimiento predictivo: analisis de series de vibracion o temperatura descritas en texto para anticipar fallos y generar informes tecnicos.
- Analisis financiero de series de precios y volumenes: el modelo puede recibir ventanas de datos serializadas y responder preguntas sobre picos, caidas o rupturas de tendencia.
- Sistemas de alerta temprana en sanidad: revision de series de constantes vitales serializadas para detectar patrones anomalos y explicar la alerta al personal clinico.
- Educacion e investigacion: uso como modelo pequeno de referencia para experimentos de razonamiento sobre series temporales en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en Q2_K/Q3, 1,2-1,4 GB en Q4/Q5, 1,9 GB en Q8_0 y 3,5 GB en f16 (tamanos de archivo del repo; el contexto adicional consume memoria extra).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4-Q8; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son validas, aunque el modelo no aprovecha la capacidad de GPUs de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM (con soporte GGUF o safetensors del modelo base), TGI (usando el modelo base).
- Latencia y throughput: no disponibles; con 1.7B parametricos en Q4 y GPU de consumo se esperan decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rats-qwen3-1.7b (este modelo) | 1.7B | No disponible | Anomalias en series temporales, ingles | Apache 2.0 | GGUF y safetensors |
| Qwen3-1.7B (base) | 1.7B | No disponible | Proposito general, multilingue | Apache 2.0 | Safetensors y GGUF |
| Time-R1 / Chronos (referencia de series temporales) | No disponible | No disponible | Series temporales | No disponible | No disponible |

El modelo se diferencia de Qwen3-1.7B base por su ajuste QLoRA especifico en RATs40K, a costa de perder capacidades multilingues y de proposito general. La comparativa con otros modelos de deteccion de anomalias en series temporales no se ha podido completar con datos verificados.

## Limitaciones y advertencias

- Entrenado solo en ingles: el rendimiento en castellano no esta garantizado.
- Sesgos conocidos: no documentados; al derivar de Qwen3, puede heredar sesgos del corpus de preentrenamiento del modelo base.
- Riesgo de alucinacion: elevado en explicaciones de anomalias si los datos de entrada son incompletos o estan fuera de distribucion respecto a RATs40K.
- El modelo es una cuantizacion estatica; las versiones Q2 y Q3 pueden degradar notablemente la calidad frente a Q4 o superiores.
- No se han publicado evaluaciones de rendimiento ni comparativas con otros modelos, por lo que su calidad real en produccion es desconocida.
- El modelo base tiene 1.7B parametros y contexto no documentado: no es adecuado para tareas que requieran ventanas de contexto muy largas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion del modelo base Qwen3 y del dataset RATs40K.
- El repo ocupa 16 GB por acumulacion de todas las cuantizaciones; el uso en produccion debe descargar solo el archivo necesario.

## Enlaces

- Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/rats-qwen3-1.7b-GGUF
- Modelo base: https://huggingface.co/ubaidii123/rats-qwen3-1.7b
- Dataset: Time-RA/RATs40K (referenciado en la model card; sin URL directa en la informacion disponible)
- Pagina de resumen de cuantizaciones de mradermacher: https://hf.tst.eu/model#rats-qwen3-1.7b-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
