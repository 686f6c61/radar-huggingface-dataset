# LorenzoMontin/minerva-1b-dante-lora

## Resumen

Minerva-1B Dante LoRA es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario LorenzoMontin sobre el modelo base sapienzanlp/Minerva-1B-base-v1.0, un transformer de 1.000 millones de parametros desarrollado por Sapienza NLP para italiano. El adaptador se ha entrenado especificamente sobre el texto limpio de la *Divina Comedia* de Dante Alighieri, con el objetivo de especializar al modelo base en la generacion de texto con estilo, vocabulario y metricas propias de la obra.

El proyecto se enmarca en la iniciativa Dante-LM y su relevancia practica es limitada pero ilustrativa: demuestra como un adaptador LoRA de bajo rango (r=16, alpha=32) puede mejorar de forma medible la modelizacion de un corpus literario concreto sin reentrenar el modelo completo. La evaluacion se realiza en bits por caracter (BPC) sobre un conjunto de test reservado, lo que permite comparar directamente entre modelos con tokenizadores distintos.

El adaptador se distribuye como pesos PEFT en formato safetensors, con licencia MIT, y requiere aceptar la licencia del modelo base (gated) antes de su descarga. El repositorio ocupa 0.0 GB, coherente con un adaptador de bajo rango.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (adaptador LoRA sobre Minerva-1B-base-v1.0) |
| Parametros totales | Aproximadamente 1.000 millones en el modelo base; el adaptador LoRA anade un subconjunto de parametros entrenables (r=16 en q_proj, k_proj, v_proj, o_proj) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | block_size = 128 tokens durante el entrenamiento; la ventana nativa del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Italiano (it) |
| Licencia | MIT (adaptador); el modelo base requiere aceptar su propia licencia en Hugging Face |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Minerva-1B-base-v1.0, un transformer decoder-only de 1.000 millones de parametros. La configuracion LoRA utilizada es r=16, alpha=32 y dropout=0.05, con modulos objetivo q_proj, k_proj, v_proj y o_proj (proyecciones de atencion). El entrenamiento se realizo durante 3 epocas con batch size 4, learning rate 2e-4, optimizador AdamW, precision fp16 y semilla 42, conservando el mejor checkpoint de validacion.

Los datos consisten en una particion determinista del texto limpio de la *Commedia* (data/train.txt), con block_size de 128 tokens. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales. La evaluacion se lleva a cabo sobre un conjunto de test reservado (data/test.txt) en ventanas no solapadas de 128 tokens, midiendo bits por caracter (BPC), una metrica independiente del tokenizador que permite comparar directamente con modelos de tokenizadores distintos.

## Capacidades

- Generacion de texto en italiano con estilo y vocabulario proximos a la *Divina Comedia* de Dante Alighieri.
- Modelizacion de lenguaje autorregresiva sobre secuencias de hasta 128 tokens en el regimen de entrenamiento.
- Especializacion literaria: continuacion de versos y pasajes en terza rima y registro dantesco.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta soporte multilingue: el adaptador esta entrenado y etiquetado unicamente para italiano.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Generacion de continuaciones poeticas en estilo dantesco: el adaptador permite completar versos o estrofas a partir de un prompt en italiano, con una modelizacion afinada sobre el corpus de la *Commedia* (BPC de 1.783 frente a 2.022 del modelo base zero-shot).
- Investigacion en modelizacion de lenguaje historico: util como banco de pruebas para medir como un LoRA de bajo rango modifica la distribucion de probabilidad sobre un corpus literario concreto, usando BPC como metrica comparable entre tokenizadores.
- Experimentos de evaluacion de adaptadores PEFT: el repositorio incluye codigo de entrenamiento (minerva_lora/training.py) y una particion determinista de datos, lo que facilita reproducir y comparar configuraciones LoRA alternativas.
- Prototipado de asistentes literarios especializados: integrable en pipelines de generacion de texto en italiano para tareas de estilo o imitacion de registro, siempre que se acepte la licencia del modelo base.
- Docencia y divulgacion sobre fine-tuning eficiente: ejemplo completo y reproducible de LoRA sobre un modelo de 1B con configuracion, hiperparametros y evaluacion publicados.
- Generacion de datos sinteticos en registro dantesco para aumentar corpus de entrenamiento o evaluacion de otros modelos italianos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test reservado, en ventanas no solapadas de 128 tokens. La metrica principal es bits por caracter (BPC, menor es mejor); la perdida por token se incluye solo como referencia.

| Modelo | Bits/caracter | Perdida por token (ref.) |
|---|---:|---:|
| Minerva-1B, zero-shot | 2.022 | 4.173 |
| GePpeTto + LoRA (r=8, all-linear) | 1.957 | 4.228 |
| Minerva-1B + LoRA (este adaptador) | 1.783 | 3.679 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de 1.000 millones de parametros en fp16, la inferencia requiere del orden de 2-3 GB de VRAM, mas el overhead del runtime; no obstante, este dato no esta confirmado en la documentacion del modelo.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible de forma explicita; por tamano del modelo base (1B) es plausible en GPUs de consumo con suficiente VRAM, pero no se confirma en la informacion.
- Opciones de despliegue: el adaptador es PEFT/LoRA y se carga con la libreria peft sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPC en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minerva-1B + LoRA (este adaptador) | ~1B (base) + LoRA r=16 | 128 tokens en entrenamiento | 1.783 | MIT (adaptador) | Hugging Face, base gated |
| Minerva-1B zero-shot | ~1B | No disponible | 2.022 | Segun modelo base | Hugging Face, gated |
| GePpeTto + LoRA (r=8, all-linear) | No disponible | No disponible | 1.957 | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador esta especializado en un unico corpus (la *Divina Comedia*) y un unico idioma (italiano); su uso fuera de ese dominio degradara la calidad de generacion.
- La ventana de entrenamiento es de 128 tokens, lo que limita la coherencia en generaciones largas mas alla de ese horizonte.
- Riesgo de alucinacion y de reproduccion literal de fragmentos del corpus de entrenamiento; no se documentan filtros de memorizacion.
- El modelo base sapienzanlp/Minerva-1B-base-v1.0 es gated: es necesario aceptar su licencia en Hugging Face antes de la descarga, lo que condiciona el uso comercial y la redistribucion.
- La licencia MIT del adaptador no exime de cumplir la licencia del modelo base.
- No se documentan sesgos conocidos, evaluaciones de seguridad ni resultados en benchmarks estandar (MMLU, HumanEval, GSM8K).
- El repositorio tiene 12 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y ausencia de validacion comunitaria.
- No se documentan cuantizaciones ni formatos alternativos (GGUF) para despliegue en entornos sin GPU.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/LorenzoMontin/minerva-1b-dante-lora
- Modelo base: https://huggingface.co/sapienzanlp/Minerva-1B-base-v1.0
