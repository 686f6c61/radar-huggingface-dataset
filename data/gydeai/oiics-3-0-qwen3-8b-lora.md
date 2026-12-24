# Gydeai/oiics-3.0-qwen3-8b-lora

## Resumen

El adapter LoRA `Gydeai/oiics-3.0-qwen3-8b-lora` convierte a Qwen3-8B en un clasificador especializado en codificación de lesiones laborales segun el sistema OIICS 3.0 (Occupational Injury and Illness Classification System), el estandar que utilizan BLS y OSHA en Estados Unidos. A partir de una narrativa breve de un accidente, devuelve los cuatro codigos primarios: naturaleza de la lesion, parte del cuerpo, evento y fuente, cada uno con una puntuacion de confianza.

Lo desarrolla Gydeai y se distribuye como adaptador PEFT (LoRA de rango 32) sobre Qwen3-8B, con 0,4 GB de pesos en safetensors. Su relevancia radica en el coste: segun la model card, alcanza 90,0% de exactitud en naturaleza, 89,5% en parte del cuerpo, 70,8% en evento y 65,9% en fuente sobre una muestra fija de 1.000 informes OSHA de 2025, superando a once modelos mayores (incluido Claude Opus 5.5) a un coste de 0,03 dolares por 1.000 informes.

Incluye un mecanismo de umbrales de confianza calibrados para 95% de precision por campo, que permite aceptar automaticamente los codigos seguros y derivar el resto a revision humana. El pipeline declarado es `text-classification` y el idioma soportado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3-8B) con adaptador LoRA de rango 32 (PEFT) |
| Parametros totales | 8B en el modelo base; el adaptador LoRA ocupa 0,4 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el modelo base Qwen3-8B soporta contexto largo (la model card indica ~116 tokens de entrada y ~37 de salida por informe) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors (precision completa del adapter); existe una version GGUF publicada aparte |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 montado sobre Qwen3-8B, un transformer causal de 8.000 millones de parametros. No se modifica el modelo base: el adaptador aprende la tarea de codificacion OIICS 3.0 en las cuatro dimensiones (naturaleza, parte del cuerpo, evento y fuente), emitiendo codigos completos y una confianza por campo. El modelo base no requiere fine-tuning completo, lo que reduce el almacenamiento a 0,4 GB y permite el despliegue sobre el Qwen3-8B original.

El entrenamiento se realizo con 8.131 informes de lesiones graves de OSHA de 2024, validando sobre un subconjunto de 2024 con el que se eligieron los hiperparametros y los umbrales de confianza. La evaluacion principal emplea 9.543 informes de 2025 no vistos. La model card indica que el conjunto de 2025 se uso posteriormente para analisis de errores y para la comprobacion de la version GGUF. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; dado que se trata de un adaptador supervisado de clasificacion, no se reporta alineamiento por refuerzo.

Como innovacion practica, el adaptador incorpora un esquema de aceptacion automatica basado en umbrales de confianza calibrados para alcanzar 95% de precision por campo, combinado con una tabla de consulta (lookup table) de codigos validos que se envia con el modelo.

## Capacidades

- Clasificacion de narrativas de lesiones laborales en los cuatro campos primarios de OIICS 3.0: naturaleza, parte del cuerpo, evento y fuente.
- Prediccion del codigo completo (no solo de la categoria de dos digitos) y de una puntuacion de confianza por campo.
- Aceptacion automatica de codigos de alta confianza y derivacion del resto a revision humana mediante umbrales precalibrados.
- Clasificacion de texto en ingles especializado en el dominio de seguridad laboral (OSHA/BLS).
- No se reportan capacidades de generacion libre, razonamiento general, tool calling, agentes, vision ni audio en la informacion disponible; el pipeline declarado es exclusivamente de clasificacion de texto.

## Casos de uso

- Triaje automatico de informes OSHA: el modelo procesa cada narrativa y devuelve los cuatro codigos OIICS 3.0 con confianza; los informes con confianza por encima del umbral se cierran sin intervencion y el resto se encola para un codificador humano, reduciendo el volumen de revision manual.
- Cumplimiento normativo y reporting regulatorio: empresas obligadas a notificar lesiones graves pueden codificar sus registros internos con el mismo esquema que usa BLS, agilizando el envio de formularios y auditorias.
- Analisis de siniestralidad en aseguradoras: clasificacion masiva de partes de accidente para construir series historicas por naturaleza, evento y fuente, con coste de 0,03 dolares por 1.000 informes frente a 5,30 dolares de Claude Opus 5.5 segun la model card.
- Deteccion de patrones de riesgo por puesto y sector: al codificar automaticamente miles de narrativas de 2024-2025, los equipos de prevencion pueden agrupar accidentes por evento y fuente para priorizar medidas correctoras.
- Integracion en plataformas EHS (Environment, Health and Safety): el adaptador se sirve sobre Qwen3-8B en infraestructura propia o via API alojada, y se incrusta en el flujo de alta de incidentes para asignar codigos en el momento de la declaracion.
- Validacion de codificaciones existentes: comparar los codigos asignados manualmente por un equipo con la prediccion del modelo para detectar discrepancias sistematicas y mejorar la consistencia interna.
- Investigacion en salud laboral: clasificar corpus de informes publicos para estudios epidemiologicos sobre lesiones, con la ventaja de que los umbrales de confianza permiten acotar la precision de los datos automaticos.

## Benchmarks y rendimiento

Resultados sobre informes OSHA de 2025 (n = 9.543; entrenamiento con 8.131 informes de 2024). Exactitud de codigo completo:

| Campo | Codigo mas comun | TF-IDF + regresion logistica | ModernBERT-base | Qwen3-1.7B LoRA | Este adaptador |
|---|---:|---:|---:|---:|---:|
| Naturaleza | 35,9% | 77,1% | 87,3% | 88,9% | 89,5% |
| Parte del cuerpo | 11,6% | 70,8% | 86,6% | 88,0% | 89,6% |
| Evento | 11,7% | 55,0% | 64,2% | 66,2% | 68,5% |
| Fuente | 11,6% | 49,0% | 59,5% | 61,7% | 65,7% |

A nivel de dos digitos: naturaleza 95,0%, parte del cuerpo 93,6%, evento 87,3%, fuente 80,0%.

Comparativa contra otros modelos sobre la misma muestra de 1.000 informes:

| Modelo | Naturaleza | Parte del cuerpo | Evento | Fuente | Coste por 1.000 informes |
|---|---:|---:|---:|---:|---:|
| Este adaptador | 90,0% | 89,5% | 70,8% | 65,9% | 0,03 $ |
| Claude Opus 5.5 | 79,9% | 78,1% | 66,5% | 60,6% | 5,30 $ |
| Claude Haiku 5.5 | 70,4% | 52,7% | 33,9% | 31,4% | 0,25 $ |
| DeepSeek V4.1 Flash (1214) | 77,8% | 68,8% | 52,0% | 53,8% | 0,098 $ |
| GLM 5.3 Flash | 74,9% | 73,2% | 53,9% | 46,7% | 0,53 $ |
| Qwen 3.8 27B | 76,9% | 69,6% | 51,3% | 45,1% | 1,36 $ |
| Gemma 4 31B | 75,4% | 68,3% | 45,0% | 47,3% | 2,04 $ |

Segun la model card, a los modelos de chat se les dio un prompt con los 1.117 codigos vistos en entrenamiento y validacion mas 20 ejemplos, con una unica configuracion sin ajustar por modelo; los resultados podrian variar con otros prompts. El modelo tambien dispone de umbrales de confianza por campo calibrados para 95% de precision en validacion de 2024 y aplicados sin cambios a 2025; la model card no detalla el porcentaje exacto de elementos autocodificados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador debe cargarse junto a Qwen3-8B. En FP16, Qwen3-8B requiere aproximadamente 16 GB de VRAM mas el overhead del adaptador (0,4 GB) y la cache KV. En cuantizacion 4 bits (GGUF), en el entorno de 5-6 GB.
- GPU recomendadas: A100 40 GB u H100 para despliegue con vLLM y lotes grandes; RTX 4090 (24 GB) para FP16 con lotes moderados; RTX 3090 o L4 (24 GB) similares.
- Cabe en GPU de consumo: si. En FP16 en RTX 3090/4090 (24 GB); en cuantizacion 4-8 bits en tarjetas de 8-12 GB.
- Opciones de despliegue: PEFT con Transformers, vLLM con adaptadores LoRA, TGI con soporte de adaptadores, y llama.cpp/Ollama usando la version GGUF publicada.
- Latencia y throughput: no se publican mediciones de latencia o throughput en la informacion disponible. Como referencia, la model card indica aproximadamente 116 tokens de entrada y 37 de salida por informe, lo que situa la carga de calculo muy por debajo de modelos de chat con prompts de miles de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Naturaleza (2025) | Evento (2025) | Licencia | Coste por 1.000 informes |
|---|---|---:|---:|---:|---|---:|
| Este adaptador | 8B (LoRA r32) | Clasificacion OIICS | 90,0% | 70,8% | Apache-2.0 | 0,03 $ |
| ModernBERT-base (fine-tuned) | ~0,15B | Clasificacion OIICS | 87,3% | 64,2% | Apache-2.0 | No disponible |
| Qwen3-1.7B LoRA | 1,7B | Clasificacion OIICS | 88,9% | 66,2% | Apache-2.0 | No disponible |
| Claude Opus 5.5 | No disponible (API) | Codificacion via prompt | 79,9% | 66,5% | Propietaria | 5,30 $ |

El adaptador supera a ModernBERT-base y a Qwen3-1.7B LoRA en los cuatro campos con un coste de entrenamiento y despliegue propio, y a Claude Opus 5.5 con un coste por informe dos ordenes de magnitud menor, segun los datos de la model card. No se dispone de benchmarks de otros adaptadores especificos de OIICS 3.0 fuera de los reportados por el autor.

## Limitaciones y advertencias

- El modelo solo cubre el dominio de lesiones laborales y solo en ingles; no esta entrenado ni evaluado para otros idiomas o dominios.
- Las exactitudes en los campos evento (68,5%) y fuente (65,7%) son sustancialmente menores que en naturaleza y parte del cuerpo; se recomienda revision humana en esos campos o uso estricto de los umbrales de confianza.
- La comparativa con modelos de chat se realizo con una unica configuracion de prompt por modelo, sin busqueda de prompts; segun la propia model card, otros prompts o mayor esfuerzo de razonamiento podrian mejorar sus resultados.
- El conjunto de 2025 se reutilizo posteriormente para analisis de errores y comprobacion de la version GGUF, lo que introduce un riesgo de sobreajuste en la evaluacion final.
- Coste reportado en dolares a precios de lista de diciembre de 2026; las tarifas de API pueden variar.
- Los umbrales de confianza estan calibrados para 95% de precision por campo sobre informes OSHA; su uso en otros corpora puede requerir recalibracion.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero el modelo base Qwen3-8B tiene sus propios terminos que deben consultarse.
- Riesgo de alucinacion de codigos: el modelo puede emitir codigos fuera de la tabla valida; la model card indica que solo se aceptan automaticamente codigos que existen en la lookup table que se envia con el modelo.
- No se reportan sesgos conocidos en la informacion disponible, aunque el entrenamiento proviene exclusivamente de informes de OSHA de 2024, con la composicion demografica y sectorial de esos registros.

## Enlaces

- Hugging Face (adapter): https://huggingface.co/Gydeai/oiics-3.0-qwen3-8b-lora
- Version GGUF: https://huggingface.co/Gydeai/workplace-injury-coder-us-osha-GGUF
- Space de demostracion: https://huggingface.co/spaces/Gydeai/workplace-injury-coder
- Dataset de benchmarks: https://huggingface.co/datasets/Gydeai/oiics-3.0-injury-coding-bench
- API alojada (Portweights): https://portweights.com/try?ref=hf-oiics
- Documentacion API Sarvam (usada en la comparativa): https://docs.sarvam.ai/api/token-factory
- Documentacion Jev: https://docs.typesafe.ai/introduction
