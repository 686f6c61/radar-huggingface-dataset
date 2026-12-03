# mradermacher/coumba-castel-8b-GGUF

## Resumen

coumba-castel-8b-GGUF es una publicacion de cuantizaciones estaticas del modelo coumba-castel-8b, desarrollado originalmente por el usuario cifope en Hugging Face. El repositorio lo mantiene mradermacher, conocido por generar versiones GGUF de modelos abiertos para su uso con llama.cpp y herramientas compatibles. El modelo base cuenta con 8.190.735.360 parametros (aproximadamente 8,19 mil millones), lo que lo situa en la categoria de modelos de 8B.

La ficha se centra en el paquete de cuantizaciones: el autor ofrece un conjunto amplio de variantes que van desde x-f16 (sin perdida apreciable) hasta Q2_K (fuertemente comprimida), pasando por Q3_K_S/M/L, Q4_K_S/M, Q5_K_S/M, Q6_K, Q8_0 e IQ4_XS. Esta variedad permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta servidores con aceleradores de mayor capacidad.

La informacion disponible es limitada: no se especifican licencia, idiomas, arquitectura interna ni datos de entrenamiento en la model card del repositorio de cuantizaciones. La model card solo indica que se trata de cuantizaciones estaticas del modelo original alojado en cifope/coumba-castel-8b, por lo que los detalles tecnicos del modelo base deben consultarse en ese repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 8B; arquitectura no especificada en la informacion) |
| Parametros totales | 8.190.735.360 (aproximadamente 8,19B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base presumiblemente en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. El recuento de parametros (8,19B) y el pipeline etiquetado como "conversational" sugieren un transformer decoder-only orientado a dialogo, pero esto no se confirma en la model card. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo que si documenta el repositorio es el proceso de cuantizacion: se generaron cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1) a partir del modelo en formato Hugging Face (convert_type: hf). El autor no incluye un archivo mmproj, lo que indica que no se ha preservado ningun componente multimodal en estas cuantizaciones.

## Capacidades

- Generacion de texto conversacional: la etiqueta "conversational" del repositorio apunta a un uso orientado a dialogo multi-turno.
- Generacion de texto general: al ser un modelo de 8B, se espera capacidad para redaccion, resumen y respuesta a preguntas, aunque no se documenta explicitamente.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales (vision, audio, thinking mode): no disponible; la ausencia de mmproj descarta vision en estas cuantizaciones.

## Casos de uso

- Despliegue en hardware de consumo: las variantes Q4_K_M y Q4_K_S permiten ejecutar un modelo de 8B en GPUs con 6-8 GB de VRAM mediante llama.cpp u Ollama, lo que facilita prototipado local sin infraestructura dedicada.
- Asistentes conversacionales autoalojados: al estar etiquetado como conversacional, puede integrarse en interfaces de chat locales para atencion al usuario o asistencia interna, siempre que se valide su calidad con pruebas propias.
- Experimentacion con cuantizacion: la disponibilidad de 12 variantes permite comparar el impacto de la compresion en calidad y velocidad sobre el mismo modelo base, util para estudiar trade-offs en pipelines de evaluacion.
- Generacion de texto en entornos con CPU: las variantes Q2_K y Q3_K_S reducen el peso del modelo lo suficiente para inferencia en CPU con llama.cpp, adecuado para entornos sin GPU.
- Servicio de inferencia en servidores modestos: Q5_K_M o Q6_K ofrecen un equilibrio razonable entre fidelidad y huella de memoria para despliegues con una sola GPU de gama media.
- Base para fine-tuning o investigacion: el modelo original en safetensors (cifope/coumba-castel-8b) puede servir como punto de partida para ajuste fino, mientras que las cuantizaciones GGUF sirven para evaluar el modelo ya entrenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos, sin overhead de contexto): x-f16 aproximadamente 16,4 GB; Q8_0 aproximadamente 8,7 GB; Q6_K aproximadamente 6,7 GB; Q5_K_M aproximadamente 5,7 GB; Q4_K_M aproximadamente 4,9 GB; Q4_K_S aproximadamente 4,7 GB; IQ4_XS aproximadamente 4,4 GB; Q3_K_M aproximadamente 3,9 GB; Q2_K aproximadamente 2,7 GB. Estas cifras son estimaciones a partir del recuento de parametros y deben verificarse con la herramienta de despliegue.
- GPU recomendadas: A100 o H100 para x-f16 y Q8_0 con contexto largo; RTX 4090 (24 GB) para Q6_K y Q8_0; RTX 3090/4080 (16-24 GB) para Q5_K_M y Q6_K; RTX 4060 Ti 16 GB o RTX 3060 12 GB para Q4_K_M y Q5_K_S.
- Cabe en GPU de consumo: si, las variantes Q4 y Q3 caben en GPUs de 6-8 GB; Q2_K puede ejecutarse en CPU o GPUs muy modestas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. vLLM y TGI requieren conversion a otros formatos o soporte especifico de GGUF, que no se confirma aqui.
- Latencia y throughput: no disponible; dependen del hardware, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| coumba-castel-8b-GGUF | 8,19B | no disponible | no disponible | GGUF | Cuantizaciones estaticas de un modelo base de cifope |
| Llama 3.1 8B Instruct | 8,03B | 128K | Llama 3.1 Community License | safetensors, GGUF | Referencia habitual en la categoria 8B; contexto y licencia documentados |
| Mistral 7B Instruct | 7,24B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa abierta con licencia permisiva y amplio ecosistema de cuantizaciones |
| Qwen2.5 7B Instruct | 7,62B | 128K | Apache 2.0 (mayoria de variantes) | safetensors, GGUF | Buena cobertura multilingue y de codigo |

La comparacion es orientativa: para coumba-castel-8b no se dispone de datos de contexto, licencia ni benchmarks, por lo que no puede establecerse una equivalencia de rendimiento con los modelos citados.

## Limitaciones y advertencias

- Falta de documentacion: la model card del repositorio de cuantizaciones no detalla arquitectura, datos de entrenamiento, licencia ni idiomas, lo que dificulta evaluar su idoneidad para produccion.
- Licencia desconocida: al no declararse licencia, no puede confirmarse el uso comercial; es imprescindible consultar el repositorio del modelo base (cifope/coumba-castel-8b) antes de desplegarlo.
- Riesgo de alucinacion: no hay evaluaciones publicadas que cuantifiquen la fiabilidad factual del modelo; debe validarse en el dominio de uso.
- Sesgos: no disponible; sin informacion sobre la composicion del dataset de entrenamiento no pueden evaluarse sesgos conocidos.
- Perdida por cuantizacion: las variantes Q2_K y Q3_K_S degradan la calidad de forma notable en modelos de 8B; para produccion se recomienda Q4_K_M o superior.
- Contexto desconocido: no se puede planificar el uso en conversaciones largas o documentos extensos sin confirmar la ventana de contexto del modelo base.
- Idiomas sin declarar: no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos del que se haya usado en el entrenamiento.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion comunitaria disponible.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/coumba-castel-8b-GGUF
- Modelo base: https://huggingface.co/cifope/coumba-castel-8b
