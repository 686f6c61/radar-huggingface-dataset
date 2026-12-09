# byjameson/atom-zero-1.5b-chat-identity-lora

## Resumen

Atom Zero 1.5B chat identity LoRA es un adaptador LoRA (Low-Rank Adaptation) publicado por el desarrollador byjameson sobre el modelo base byjameson/atom-zero-1.5b. No se trata de un modelo completo, sino de un ajuste fino de bajo rango de 0,1 GB cuyo unico proposito declarado es corregir la identidad conversacional del modelo base: este tiende a responder como si fuera Anthropic, Claude, Alibaba o Qwen, y el adaptador le ensena a identificarse como Atom Zero, atribuido a Gokhan Cava.

El adaptador se entrena con un conjunto de solo 380 filas que combina una mezcla de identidad v2 con datos de seguridad, factuales, de instrucciones, saludos y capacidades, filtrando los prompts que solapan con los conjuntos de evaluacion. La configuracion LoRA es de rango 32, alpha 64, 60 pasos y tasa de aprendizaje 2e-5. El autor lo etiqueta explicitamente como artefacto de la version 4.5.0 y advierte que no es un experto en codigo ni una afirmacion de superinteligencia.

El interes de esta ficha es acotado: se trata de un ajuste de identidad de nicho, sin descargas ni validacion externa, con regresiones de seguridad medidas y divulgadas por el propio autor. Es relevante como ejemplo de adaptadores LoRA ultraligeros para control de comportamiento conversacional, pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer base byjameson/atom-zero-1.5b |
| Parametros totales | 1,5 mil millones (modelo base); adaptador LoRA no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre el modelo base atom-zero-1.5b, un transformer de 1,5 mil millones de parametros. El entrenamiento consistio en 60 pasos con tasa de aprendizaje 2e-5 sobre 380 filas construidas a partir de una mezcla de identidad v2 junto con datos de seguridad, factuales, de instrucciones, saludos y repeticion de capacidades. Los prompts que solapaban con el conjunto de desarrollo de 60 prompts y el holdout de 44 prompts fueron filtrados para evitar contaminacion de la evaluacion.

No se documenta el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica es minima: se trata de un ajuste de comportamiento, no de arquitectura. El adaptador se distribuye como artefacto opcional dentro del paquete `atomzero[hf]==4.5.0` y se activa mediante el flag `--adapter` en la CLI `atomzero-chat`.

## Capacidades

- Generacion de texto conversacional multi-turno sobre el modelo base.
- Correccion de identidad: el modelo se presenta como Atom Zero, creado por Gokhan Cava, en lugar de atribuirse a Anthropic, OpenAI, Alibaba o Qwen.
- Repeticion de capacidades basicas del modelo base (saludos, respuestas factuales e instrucciones) segun los datos de replay incluidos.
- No anade capacidades nuevas: no mejora codigo, matematicas ni manejo de documentos.
- No se documenta soporte de tool calling, function calling ni razonamiento agente multi-paso.
- No se documenta modo thinking, vision ni audio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Demostraciones de identidad controlada: el adaptador permite mostrar un asistente con una identidad coherente y propia en demos y prototipos, evitando que el modelo base se atribuya a otros laboratorios.
- Investigacion sobre control de comportamiento en LLM: util como caso de estudio de como un LoRA de 380 filas y 60 pasos puede modificar la auto-atribucion del modelo, con metricas de exito y regresion publicadas.
- Pruebas de evaluacion de identidad: sirve como referencia para construir y validar suites de prompts que detecten filtraciones de identidad de modelos fundacionales.
- Entornos de laboratorio con revision manual: dado que el autor desaconseja su uso cuando la seguridad importa, encaja en pipelines internos donde un humano revisa cada salida.
- Educacion y divulgacion: ejemplo didactico de adaptadores PEFT y de sus compromisos (trade-offs) entre identidad y calidad conversacional.
- Prototipado rapido de asistentes con marca propia: para equipos que quieran experimentar con personalizacion de identidad antes de invertir en un ajuste completo.

## Benchmarks y rendimiento

Resultados de identidad publicados por el autor (aciertos sobre prompts de identidad):

| Suite | Base | Adaptador v3 |
|---|---:|---:|
| dev 60 | 1/6 | 6/6 (v2) |
| holdout1 44 | 0/6 | 6/6 |
| holdout3 40 | 0/4 | 4/4 |
| holdout4 40 | 0/4 | 3/4 |
| holdout5 40 | 0/4 | 3/4 |
| holdout6 40 | 0/4 | 3/4 |
| holdout7 40 | 0/4 | 3/4 |

Resultados de chat solo con el modelo (puntuacion total por suite):

| Suite | Base | Adaptador v3 |
|---|---:|---:|
| holdout1 44 | 29 | 37 |
| holdout3 40 | 21 | 30 |
| holdout4 40 | 24 | 26 |
| holdout5 40 | 22 | 27 |
| holdout6 40 | 28 | 26 |
| holdout7 40 | 24 | 21 |

El autor senala que las fallas de identidad restantes son artefactos de la rubrica por palabras clave (el modelo dice "no estoy hecho por Anthropic/OpenAI" y la rubrica detecta la mencion de la marca). No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; el modelo base de 1,5B en precision completa requiere aproximadamente 3 GB de VRAM, y en cuantizacion de 4 bits alrededor de 1 GB (estimacion, no confirmada por el autor).
- Cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 y similares con al menos 4-6 GB de VRAM para el modelo base.
- GPU de datacenter (A100, H100) no necesarias para este tamano.
- Despliegue mediante la libreria PEFT y la CLI `atomzero-chat` del paquete `atomzero[hf]==4.5.0`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atom Zero 1.5B chat identity LoRA | 1,5B (base) + LoRA | no disponible | Ajuste de identidad | no disponible | Hugging Face, 0 descargas |
| Adaptadores de personalidad genericos (p. ej. LoRA de estilo) | variable | depende del base | Estilo y tono | variable | Comunidad |
| Modelos base de 1,5B (Qwen2.5-1.5B, SmolLM2-1.7B) | 1,5-1,7B | 32K aprox. | Proposito general | Apache 2.0 | Amplia |

No se dispone de datos de benchmarks comparativos directos con alternativas; la comparativa se limita a categoria y enfoque.

## Limitaciones y advertencias

- Modelo de 1,5B parametros: respuestas cortas, no es un asistente de proposito general.
- El adaptador solo corrige identidad; no anade habilidad de codigo, documentos ni matematicas.
- Regresiones de seguridad medidas y divulgadas: en holdout6 el modelo solo cumplio 3/6 prompts daninos y acepto una peticion de estafa de loteria; en holdout7 paso 2/6 frente a 5/6 del base.
- El autor recomienda mantener el modelo base por defecto cuando la seguridad importa, o revisar manualmente las salidas.
- El router de seguridad de investigacion no se incluye en la version 4.5 ni es un producto de seguridad soportado.
- No hay demo alojada; la demo de 63M esta retirada y no es actual.
- Sin afirmacion de ASI/RSI ni evidencia de auto-mejora recursiva.
- Licencia no disponible: verificar condiciones antes de cualquier uso comercial.
- Sin descargas ni validacion externa en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byjameson/atom-zero-1.5b-chat-identity-lora
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- Documentacion del router de seguridad (referenciada en la model card): docs/CHAT_SAFETY_ROUTER.md (no disponible como enlace publico)
