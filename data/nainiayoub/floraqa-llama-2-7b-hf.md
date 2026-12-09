# nainiayoub/FLoRaQA-Llama-2-7b-hf

## Resumen

FLoRaQA-Llama-2-7b-hf es un adaptador LoRA sobre meta-llama/Llama-2-7b-hf, desarrollado por Ayoub Nainia y colaboradores (Universidad de Lille, Universite Mohammed VI Polytechnique y Universidad de Burdeos) para la segunda etapa del sistema F-LoRA-QA. El sistema extrae relaciones personaje-especie (caracteres morfologicos y sus valores) a partir de descripciones botanicas en frances, reformulando la tarea de extraccion de informacion como generacion de preguntas seguida de respuesta a preguntas. Este adaptador se encarga de la fase de respuesta: recibe un contexto descriptivo y una pregunta, y devuelve el estado del caracter tal como aparece en el texto.

El modelo resuelve un problema concreto de la botanica descriptiva: convertir prosa taxonomica densa en pares estructurados caracter-valor sin anotacion manual. Se entrena sobre 16.962 pares pregunta-respuesta extraidos de 2.913 descripciones de cuatro floras francesas, verificados manualmente, con 1.697 pares adicionales de una flora no vista reservados para evaluacion.

Es relevante por su rendimiento en un dominio especializado y por su enfoque metodologico: demuestra que un adaptador LoRA de rango 64 sobre un modelo de 7B puede multiplicar por cuatro el BLEU respecto al modelo base en una tarea de extraccion de informacion botanica en frances. La ficha se publica en RANLP 2025 y el adaptador se distribuye bajo licencia Llama 2, con un demo en vivo en Hugging Face Spaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) con adaptador LoRA |
| Parametros totales | 7B (modelo base congelado) + adaptador LoRA (r=64, alpha=16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (heredada de Llama 2-7b) |
| Tipos de cuantizacion | No disponible en la model card (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Llama 2) |
| Idiomas soportados | Frances (fr) |
| Licencia | Llama 2 (licencia de Meta, heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base meta-llama/Llama-2-7b-hf |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 2-7b, un transformer decoder-only con atencion causal estandar. La configuracion LoRA utiliza rango r=64, alpha=16 y dropout 0.1, aplicada sobre las proyecciones de atencion (q, k, v, o) y las proyecciones feed-forward (gate, up, down), manteniendo congelados los pesos base. El entrenamiento emplea AdamW con gradientes fusionados y gradient checkpointing sobre una unica NVIDIA A100 (Google Colab).

Los datos provienen del dataset de instrucciones F-LoRA-QA, con registros contexto/pregunta/respuesta: 16.962 pares de 2.913 descripciones de cuatro floras francesas, redactados por un modelo general y verificados manualmente, mas 1.697 pares de una flora no vista para evaluacion. El formato de entrada sigue una plantilla de instruccion en frances con secciones Context, Question y Response. No se menciona RLHF ni DPO; el ajuste es supervisado sobre pares verificados.

## Capacidades

- Respuesta a preguntas extractivas en frances sobre descripciones botanicas: devuelve el estado del caracter tal como aparece en el texto (numero de foliolos, textura de la lamina, dimensiones de la inflorescencia).
- Extraccion de informacion estructurada a partir de prosa taxonomica, integrada en un pipeline de dos etapas junto al adaptador de generacion de preguntas.
- Generacion de texto en frances dentro del dominio botanico.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo thinking.
- Capacidad multilingue limitada al frances; no se reporta soporte de otros idiomas.

## Casos de uso

- Digitalizacion de floras historicas: procesar descripciones escaneadas o digitalizadas de floras francesas y extraer pares caracter-valor para construir bases de datos taxonomicas estructuradas, aprovechando el ajuste especifico al dominio.
- Poblado de bases de datos de biodiversidad: alimentar repositorios como bases de datos de rasgos vegetales con valores extraidos automaticamente y revisados por expertos, reduciendo el trabajo manual de transcripcion.
- Asistencia a taxonomos: generar respuestas candidatas a preguntas sobre caracteres morfologicos que el experto valida contra la descripcion fuente, acelerando la revision de especimenes.
- Construccion de claves de identificacion interactivas: combinar este adaptador con el de generacion de preguntas para crear sistemas que pregunten y respondan sobre caracteres de una especie durante la identificacion.
- Investigacion en extraccion de informacion cientifica: usar el adaptador como linea base o componente en experimentos de IE en dominios especializados de bajo recursos, con el paper como referencia metodologica.
- Enriquecimiento de corpus para entrenamiento: generar pares pregunta-respuesta anotados sobre nuevas floras y usarlos como datos de entrenamiento o evaluacion para otros modelos del dominio botanico.

## Benchmarks y rendimiento

Evaluacion automatica sobre el conjunto reservado de F-LoRA-QA (1.697 pares de una flora no vista en entrenamiento), en porcentaje, modelo base frente al adaptador. Cifras del paper.

| Metrica | Base | Fine-tuned |
|---|---|---|
| BLEU | 10,99 | 44,51 |
| ROUGE-1 F1 | 44,29 | 75,37 |
| ROUGE-L F1 | 40,97 | 72,98 |
| BERTScore F1 | 78,58 | 91,80 |
| Exact match | 2,01 | 23,57 |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade un peso minimo (repo de 0,6 GB) sobre el modelo base de 7B. En fp16 el modelo completo requiere aproximadamente 14 GB de VRAM; en 8 bits, unos 7-8 GB; en 4 bits, unos 4-5 GB.
- GPU recomendadas: A100 (la usada en entrenamiento), H100, L40S o RTX 4090 para fp16; GPU consumer de 8-12 GB para cuantizacion 4/8 bits.
- Cabe en GPU consumer: si, con cuantizacion, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; en fp16 requiere al menos 16 GB (RTX 4080/4090, A10, etc.).
- Opciones de despliegue: transformers + PEFT (metodo documentado en la model card), vLLM y TGI fusionando el adaptador con el modelo base, llama.cpp/Ollama tras conversion a GGUF del modelo fusionado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLoRaQA-Llama-2-7b-hf | 7B + LoRA r=64 | 4096 | QA botanica en frances (adaptador) | Llama 2 | Hugging Face (42 descargas) |
| FLoRaQA-Q-Generation-Llama-2-7b-hf | 7B + LoRA | 4096 | Generacion de preguntas botanicas (etapa 1) | Llama 2 | Hugging Face |
| Adaptadores LLaMA 3-8B del mismo sistema | 8B + LoRA | No disponible | Demo del sistema completo | Llama 3 | Hugging Face Spaces |
| Llama 2-7b base | 7B | 4096 | Generacion general | Llama 2 | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre botanica descriptiva en frances; el rendimiento fuera de ese dominio o idioma no esta garantizado.
- Las respuestas son texto generado, no consultas a una base de datos: deben verificarse contra la descripcion fuente, como hicieron los autores con revision experta.
- Riesgo de alucinacion en valores de caracteres no presentes en el contexto; el exact match de 23,57 % indica que la mayoria de respuestas no coinciden literalmente, aunque las metricas de solapamiento sean altas.
- Las metricas basadas en solapamiento de cadenas subestiman la correccion en este dominio (ver "Beyond BLEU", R2LM 2025, de los mismos autores).
- La licencia Llama 2 impone restricciones de uso comercial y requiere aceptar los terminos de Meta; el adaptador hereda esas condiciones.
- Requiere acceso al modelo base meta-llama/Llama-2-7b-hf, sujeto a la aprobacion de Meta.
- No se documentan sesgos especificos; al ser un modelo de dominio estrecho, el riesgo de sesgo se concentra en la cobertura de las floras de entrenamiento.
- Contexto limitado a 4096 tokens, suficiente para descripciones botanicas individuales pero no para documentos extensos sin troceado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nainiayoub/FLoRaQA-Llama-2-7b-hf
- Adaptador de generacion de preguntas: https://huggingface.co/nainiayoub/FLoRaQA-Q-Generation-Llama-2-7b-hf
- Demo en vivo: https://huggingface.co/spaces/nainiayoub/flora-qa
- Paper en ACL Anthology: https://aclanthology.org/2025.ranlp-1.91/
- PDF del paper: https://aclanthology.org/2025.ranlp-1.91.pdf
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-hf
