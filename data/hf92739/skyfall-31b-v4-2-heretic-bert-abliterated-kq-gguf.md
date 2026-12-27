# hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated-KQ-GGUF

## Resumen

Skyfall-31B-v4.2-Heretic-BERT-Abliterated-KQ-GGUF es una redistribución cuantizada en formato GGUF del modelo Skyfall-31B-v4.2-Heretic-BERT-Abliterated, publicada por el usuario hf92739. El modelo base es una variante de Mistral con modificaciones de tipo «heretic» y «abliterated» (orientadas a reducir los mecanismos de rechazo del modelo), y esta versión aplica una asignación de tipos de cuantización por tensor mediante la herramienta knapquant, un enfoque de presupuesto de bytes que minimiza el daño de cuantización sin recurrir a las técnicas RCO o GSQ de ISTA-DASLab.

El paquete contiene una única cuantización de 13,5 GB etiquetada como KQ-IQ3_S, pensada para encajar en GPUs de 16 GB de VRAM, además de un fichero imatrix de 27,1 MB que permite reproducir cuantizaciones propias. La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo de 31.352.980.480 parámetros en hardware de consumo o semiconsumo mediante llama.cpp; por otro lado, documenta un método reproducible de asignación por tensor con datos de calibración e importancia declarados.

El contexto, los idiomas soportados y la evaluación de calidad no están documentados por el autor en la información disponible, por lo que las secciones correspondientes se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas del repo: mistral; compatible con llama.cpp) |
| Parámetros totales | 31.352.980.480 (~31,35B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | KQ-IQ3_S (13,5 GB); el pipeline declara trabajo con tipos desde IQ2_XXS hasta Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF; fichero imatrix.gguf adicional (27,1 MB) |
| Tamaño del repositorio | 13,5 GB |
| Descargas / likes | 1.682 descargas / 0 likes |
| Fecha de creación / actualización | 2026-12-22 / 2026-12-25 |
| Pipeline | no disponible |
| Compatibilidad de endpoints | etiqueta endpoints_compatible |

## Arquitectura y entrenamiento

La documentación no detalla la arquitectura concreta más allá de la etiqueta «mistral» y del linaje del modelo base, hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated. Se trata, por tanto, de una arquitectura no descrita oficialmente en la ficha: no hay información sobre capas, atención, ventana de contexto, uso de GQA ni de decodificación especulativa.

Lo que sí está documentado es el proceso de cuantización, totalmente reproducible: cada tensor se cuantiza en todos los tipos disponibles (de IQ2_XXS a Q8_0) con una matriz de importancia y llama-quantize estándar, guardando tipos y estadísticas de error. El modelo en precisión completa se evalúa sobre un conjunto de evaluación y se guardan los logits; después se mide la tasa de divergencia KL de cada tensor cuantizado frente al modelo original, se generan mapas de asignación para distintos presupuestos de bytes mediante un solver de mochila (mkcp) y se ensamblan los tensores según el mapa calibrado por coste. El autor indica explícitamente que **no se aplica RCO ni GSQ**.

Los datasets de calibración declarados son OpenIntelligenceNet/Uncensored-Imatrix-Calibration-Mixed-Data, SaladTechnologies/fiction-1b y Salesforce/wikitext. No se informa de número de tokens de entrenamiento del modelo base ni de etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional: la etiqueta de tarea permite inferir un uso de chat, aunque no se detallan plantillas ni tokens especiales.
- Reducción de rechazos: las variantes «heretic» y «abliterated» del modelo base buscan disminuir las negativas ante solicitudes sensibles; no hay cuantificación de esto en la ficha.
- Ejecución en llama.cpp: el fichero GGUF está ensamblado para funcionar en llama.cpp estándar.
- Compatibilidad con endpoints: el repo se etiqueta como compatible con endpoints.
- Generación de código, matemáticas, razonamiento multi-paso, tool calling, uso de agentes y capacidades multimodales: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en tarjetas de 16 GB: cargar el fichero KQ-IQ3_S en GPUs como RTX 4080, RTX 5080 o RTX 4060 Ti de 16 GB con llama.cpp para asistentes personales offline, aprovechando que el tamaño de 13,5 GB deja 2,5 GB de margen para la caché KV y buffering.
- Prototipado de asistentes conversacionales sin censura: gracias a las modificaciones «heretic» y «abliterated» del modelo base, resulta adecuado para experimentar con narrativa y roles sin filtros, siempre en entornos controlados y revisables.
- Generación de guiones y ficción: el hecho de que la calibración incluya fiction-1b sugiere mejor conservación de la distribución de texto narrativo frente a cuantizaciones agresivas.
- Reproducción de cuantizaciones propias: el fichero imatrix.gguf de 27,1 MB permite ejecutar knapquant o llama-quantize con el mismo presupuesto de bytes y verificar la reproducibilidad de los resultados frente al mapa asignado.
- Investigación sobre cuantización: el método por tensor con KL calibrada y presupuesto de bytes sirve como baseline comparativo frente a Q4_K_M uniforme en estudios de degradación de modelos de ~31B.
- Despliegue en entornos sin conectividad: modelos GGUF servidos con llama.cpp o vLLM en local para evaluación de políticas de contenido en corpus cerrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no reporta cifras de MMLU, HumanEval, GSM8K ni perplejidad para la cuantización KQ-IQ3_S ni para el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: ~13,5 GB de pesos en KQ-IQ3_S, más caché KV dependiente del contexto (no disponible el tamaño exacto de contexto para calcularla).
- GPU recomendadas: modelos de 16 GB de VRAM (RTX 4060 Ti 16 GB, RTX 4080, RTX 5080, RTX A4000 16 GB) o superiores; A100/H100 solo como sobredimensionamiento.
- ¿Cabe en GPU de consumo? Sí, en tarjetas de 16 GB de VRAM; no cabría en 8 GB ni en 12 GB sin offload a CPU o cornell memory.
- Opciones de despliegue: llama.cpp (nativo y motor de referencia), llama-cpp-python, Ollama (importando el GGUF), y cualquier runtime compatible con GGUF (LM Studio, KoboldCpp). El autor no menciona vLLM ni TGI para GGUF.
- Latencia y throughput: no disponible. La etiqueta «endpoints_compatible» sugiere despliegue en infraestructura de HF Inference Endpoints, sin cifras publicadas.

## Comparativa con modelos similares

No disponible. No se identifican en la información alternativas de la misma categoría (modelo Mistral abliterated de ~31B en GGUF) con parámetros, contexto y licencia verificables.

## Limitaciones y advertencias

- No hay información sobre longitud de contexto soportada ni sobre idiomas evaluados; el uso en producción exige pruebas específicas.
- Las modificaciones «heretic» y «abliterated» implican una reducción deliberada de los mecanismos de rechazo del modelo base, lo que supone riesgos de contenidos sensibles, sesgos exacerbados y menor fiabilidad en tareas con requisitos de seguridad. No hay evaluación publicada de la magnitud de esta degradación.
- Riesgo de alucinación: no cuantificado por el autor; la cuantización agresiva a IQ3_S puede incrementar la deriva respecto al modelo en precisión completa.
- El mapa de asignación por tensor no incluye técnicas RCO ni GSQ, por lo que la calidad esperada es inferior a la de releases con corrección de errores de ajuste; no se han publicado métricas que lo midan.
- Licencia apache-2.0 declarada en el repo; no obstante, el modelo base no documenta su licencia en la información disponible, por lo que conviene verificarla antes de uso comercial.
- La ficha del modelo no documenta plantilla de chat, tokens especiales ni formato de mensajes; integrar en conversaciones robóticas exige localizar dicha plantilla en el modelo base.
- La granularidad por tensor (31B con 16 GB de VRAM) deja un margen reducido para contexto largo; el coste de caché KV limitará las ventanas prácticas.
- Comunidad reducida: 1.682 descargas, 0 likes y creado a finales de 2026; no hay garantías de mantenimiento ni de soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated-KQ-GGUF
- Modelo base: https://huggingface.co/hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated
- Fichero imatrix: https://huggingface.co/hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated-KQ-GGUF/resolve/main/imatrix.gguf
- Cuantización KQ-IQ3_S: https://huggingface.co/hf92739/Skyfall-31B-v4.2-Heretic-BERT-Abliterated-KQ-GGUF/resolve/main/skyfall4.2-31b-heretic-kq-iq3_s.gguf
- Herramienta knapquant: https://github.com/MissingPackage/knapquant
- Dataset de calibración: https://huggingface.co/datasets/OpenIntelligenceNet/Uncensored-Imatrix-Calibration-Mixed-Data
- Dataset de calibración: https://huggingface.co/datasets/SaladTechnologies/fiction-1b
- Dataset de calibración: https://huggingface.co/datasets/Salesforce/wikitext
