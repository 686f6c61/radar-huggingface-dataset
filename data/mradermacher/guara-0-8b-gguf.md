# mradermacher/guara-0.8B-GGUF

## Resumen

Guara-0.8B es un modelo de lenguaje de pequeno tamano (small language model) especializado en portugues, desarrollado originalmente por ai-eldorado. Esta ficha corresponde a la version cuantizada en formato GGUF publicada por mradermacher, que facilita su despliegue en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo base cuenta con 752.393.024 parametros (aproximadamente 0,8B), lo que lo situa en la categoria de modelos ultraligeros.

El modelo ha sido afinado mediante SFT (supervised fine-tuning) sobre un conjunto de datasets en portugues que incluyen Aurora-PT de Itau-Unibanco, gigaverbo-v2-sft de Polygl0t, reasoning-v1-20m-portuguese de cnmoro y Bode-reasoning de recogna-nlp. Esta combinacion sugiere un enfasis en conversacion, instrucciones y razonamiento en portugues de Brasil.

La relevancia de esta publicacion radica en la disponibilidad de cuantizaciones estaticas en multiples niveles (desde Q2_K hasta f16), lo que permite ejecutar el modelo en CPU o GPUs modestas con un consumo de almacenamiento de entre 0,5 GB y 1,6 GB segun la cuantizacion. La licencia Apache 2.0 facilita su uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only), segun el modelo base ai-eldorado/guara-0.8B; detalles especificos no disponibles |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Portugues (pt), con etiqueta pt-br |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura del modelo base es de tipo transformer decoder-only, aunque la model card del repositorio cuantizado no detalla la configuracion interna (numero de capas, dimensiones de atencion, cabezas, etc.). El modelo fue entrenado mediante SFT sobre cuatro datasets en portugues: Itau-Unibanco/Aurora-PT, Polygl0t/gigaverbo-v2-sft, cnmoro/reasoning-v1-20m-portuguese y recogna-nlp/Bode-reasoning. Esta seleccion apunta a un entrenamiento orientado a instrucciones, conversacion y razonamiento en portugues.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del repositorio cuantizado no incluye estos detalles, y no se ha proporcionado informacion adicional del modelo base mas alla de su identificador y numero de parametros.

## Capacidades

- Generacion de texto conversacional en portugues (etiqueta conversational en los tags).
- Afinado para instrucciones (SFT), lo que permite su uso en tareas de seguimiento de instrucciones.
- Capacidad de razonamiento, inferida por la inclusion de datasets como reasoning-v1-20m-portuguese y Bode-reasoning en el entrenamiento.
- Soporte multilingue limitado al portugues (idioma declarado: pt).
- No se ha documentado soporte de tool calling, function calling ni capacidades de agente.
- No se ha documentado soporte de vision, audio ni modo thinking.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Asistentes conversacionales en portugues para atencion al cliente: el modelo puede gestionar dialogos multi-turno en portugues de Brasil gracias a su entrenamiento SFT sobre datasets conversacionales como Aurora-PT, con un coste computacional muy bajo.
- Clasificacion y etiquetado de texto en portugues: su tamano reducido permite procesar grandes volumenes de documentos en lotes sobre CPU, util para moderacion de contenido o enrutamiento de tickets.
- Generacion de respuestas automatizadas en aplicaciones moviles o embebidas: con cuantizaciones Q4_K_M de 0,6 GB, puede desplegarse en dispositivos con recursos limitados o en el borde de la red.
- Prototipado rapido de pipelines de NLP en portugues: sirve como baseline ligero antes de escalar a modelos mayores, con tiempos de carga y ejecucion muy reducidos.
- Educacion y tutoria automatizada en portugues: puede generar explicaciones y respuestas a preguntas de estudiantes en un entorno de bajo coste.
- Investigacion en modelos pequenos: util para experimentos de destilacion, evaluacion de cuantizaciones o estudios de eficiencia en inferencia, dado el amplio abanico de cuantizaciones disponibles.
- Generacion de texto en entornos con restricciones de privacidad: al poder ejecutarse localmente en CPU con llama.cpp, los datos no salen del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (Q2_K) y 1,6 GB (f16) solo para los pesos; anadir overhead de contexto y runtime (tipicamente 0,5-1 GB adicionales).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060 o superiores para f16 con contexto amplio. Tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama (previa importacion del GGUF), y servidores compatibles con GGUF. Para el modelo base en safetensors, transformers con aceleracion por hardware.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 0,8B, se espera una latencia muy baja en GPU y throughput alto en CPU con cuantizaciones Q4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| guara-0.8B (este) | 752M | no disponible | pt | Apache 2.0 | GGUF, safetensors |
| Qwen2.5-0.5B | 494M | 32K | multilingue | Apache 2.0 | safetensors, GGUF |
| Llama-3.2-1B | 1,24B | 128K | multilingue | Llama 3.2 Community | safetensors, GGUF |
| Gemma-2-2B | 2,6B | 8K | multilingue | Gemma Terms | safetensors, GGUF |

La comparativa se basa en caracteristicas publicas de modelos de tamano similar; no se dispone de datos de rendimiento comparativo para guara-0.8B. Frente a Qwen2.5-0.5B y Llama-3.2-1B, guara-0.8B se diferencia por su especializacion en portugues, mientras que los alternativos ofrecen cobertura multilingue mas amplia y contextos documentados.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en portugues; su rendimiento en castellano u otros idiomas sera previsiblemente pobre.
- Tamano muy reducido (752M parametros), lo que limita su capacidad de razonamiento complejo, matematicas avanzadas y codigo en comparacion con modelos de mayor escala.
- Riesgo elevado de alucinacion inherente a modelos pequenos; se recomienda validacion en produccion.
- No se dispone de informacion sobre sesgos especificos, pero los datasets de entrenamiento (financiero, web, razonamiento) pueden introducir sesgos propios de sus fuentes.
- Longitud de contexto no documentada; no se debe asumir una ventana amplia sin verificacion empirica.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso en produccion.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base y los datasets subyacentes pueden tener sus propias condiciones que conviene verificar.
- El repositorio cuantizado tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face (cuantizado): https://huggingface.co/mradermacher/guara-0.8B-GGUF
- Modelo base: https://huggingface.co/ai-eldorado/guara-0.8B
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#guara-0.8B-GGUF
- Referencia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Dataset Aurora-PT: https://huggingface.co/datasets/Itau-Unibanco/Aurora-PT
- Dataset gigaverbo-v2-sft: https://huggingface.co/datasets/Polygl0t/gigaverbo-v2-sft
- Dataset reasoning-v1-20m-portuguese: https://huggingface.co/datasets/cnmoro/reasoning-v1-20m-portuguese
- Dataset Bode-reasoning: https://huggingface.co/datasets/recogna-nlp/Bode-reasoning
