# Aobangaming/luna-1.5-flash

## Resumen

Luna 1.5 Flash es un modelo de lenguaje autoregresivo de muy pequeno tamano (43,2 millones de parametros) desarrollado por Aobangaming (AobanZ), orientado a generacion de texto conversacional en ingles sobre hardware modesto, incluyendo telefonos y ordenadores de oficina. Se presenta como una alternativa ligera para experimentacion y prototipado, no como un modelo de proposito general.

Arquitectonicamente es un transformer causal de 6 capas con 256 dimensiones ocultas, 4 cabezas de atencion de 64 dimensiones cada una y una red feed-forward GELU con expansion 4x. Usa pre-normalizacion de capa, atencion escalada causal, codificacion posicional sinusoidal y embeddings de entrada y salida no compartidos. La model card menciona FlashAttention/SDPA durante el entrenamiento y el uso de AdamW.

Su relevancia es limitada pero concreta: es un ejemplo de modelo conversacional extremadamente pequeno, entrenado en una unica RTX 3050 de 6 GB en unas 3 horas, con licencia MIT y un repositorio de solo 0,2 GB. Resulta util como banco de pruebas para pipelines de transformers con codigo remoto, para fine-tuning de personajes o agentes simples y para estudiar el comportamiento de modelos por debajo de los 50 millones de parametros. No debe confundirse con los modelos "flash" de gran escala: su rendimiento real es muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, 6 capas, pre-LN, MHA, FFN GELU 4x |
| Parametros totales | 43.191.808 (~43,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 200 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente FP32/FP16; no se publican GGUF) |
| Idiomas soportados | Ingles unicamente |
| Licencia | MIT |
| Formato de pesos | safetensors con codigo remoto (`modeling_lightning.py`) y tokenizer propio (`luna_tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 6 capas con `d_model=256`, 4 cabezas de atencion de 64 dimensiones, feed-forward con expansion 4x y activacion GELU, normalizacion previa a cada subcapa, atencion escalada producto punto causal y codificacion posicional sinusoidal. Los embeddings de entrada y salida no estan atados (untied). El vocabulario es de aproximadamente 75.003 tokens con longitud de secuencia de 200. La implementacion no usa la clase estandar de transformers: requiere `trust_remote_code=True` y descarga un modulo `modeling_lightning.py` con una funcion `generate_text` propia, ademas de un tokenizer BPE en formato JSON.

El entrenamiento se realizo sobre un subconjunto del dataset OpenAssistant/oasst1 (la model card tambien declara fineweb en los metadatos, aunque el texto solo menciona OASST), en una RTX 3050 de 6 GB durante unas 3 horas, con precision FP32, optimizador AdamW, learning rate 5e-4 y batch size 32. Se reportan 5 epocas con perdida descendente de 6,136 a 3,277 y perplejidad de 462,42 a 26,49. No se documenta RLHF, DPO ni ninguna innovacion tecnica adicional; la model card indica que no se hizo fine-tuning por problemas de memoria. Los modelos base declarados son `Aobangaming/lightning-30m-ft` y `Aobangaming/lightning-60m`.

## Capacidades

- Generacion de texto autoregresiva y conversacion multi-turno basica en ingles, con historial gestionado manualmente por el usuario.
- Finalizacion de texto y respuestas cortas a partir de prompts (maximo recomendado de 100 tokens nuevos en el ejemplo oficial).
- Muestreo configurable con top-k, top-p, temperatura y penalizacion de repeticion.
- Capacidad de fine-tuning para personajes de IA, agentes simples y modelos de chat, segun la model card.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento (thinking mode).
- No tiene vision, audio ni capacidades multimodales.
- Multilingue: no; solo ingles.
- No dispone de etiquetas think ni de formato de chat estructurado nativo; el rol se inyecta manualmente en el historial.

## Casos de uso

- Prototipado de chatbots conversacionales en local: permite montar un bucle de chat funcional en un portatil sin GPU dedicada, usando el ejemplo oficial con historial de mensajes y `generate_text`, para validar la interfaz antes de migrar a un modelo mayor.
- Fine-tuning de personajes de IA: con 43 M de parametros y licencia MIT, se puede reentrenar en una GPU consumer de 6-8 GB para dar una voz concreta a un asistente de ficcion o a un NPC de videojuego.
- Educacion y experimentacion docente: sirve para ilustrar el ciclo completo de un transformer decoder-only (tokenizer, pre-LN, atencion causal, perplejidad) en un curso, ya que el entrenamiento completo cabe en unas pocas horas.
- Generacion de texto creativo corto: micro-relatos, descripciones y continuaciones de una o dos frases en ingles, donde el limite de 200 tokens de contexto es suficiente.
- Pruebas de integracion en pipelines de transformers: util para verificar el manejo de `trust_remote_code`, safetensors y tokenizers personalizados en entornos de CI antes de desplegar modelos mayores.
- Baseline de evaluacion: como referencia inferior en comparaciones de calidad, latencia y perplejidad frente a modelos de 100 M a 1 B de parametros en tareas conversacionales en ingles.
- Asistente offline en dispositivos embebidos: su huella de 0,2 GB permite incluirlo en demos sobre Raspberry Pi o telefonos, siempre que se acepte una calidad muy limitada.

## Benchmarks y rendimiento

La unica metrica publicada es un 15% en un benchmark personalizado generado por IA, sin detalle de tareas ni metodologia. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Valor | Contexto |
|---|---|---|
| Benchmark personalizado del autor | 15% | Benchmark generado por IA, sin especificar tareas |
| Perplejidad final (epoca 5) | 26,49 | Sobre el conjunto de entrenamiento declarado |
| Perdida final (epoca 5) | 3,27694 | FP32, AdamW, lr 5e-4 |
| MMLU / HumanEval / GSM8K | no disponible | No publicados |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (43 M de parametros, ~173 MB de pesos) y del orden de 100 MB en FP16; el repo completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer; el propio autor lo entreno en una RTX 3050 de 6 GB. Funciona en CPU sin problema.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3050, RTX 4090) e incluso en telefonos y placas como Raspberry Pi, segun la model card.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unica via documentada). No hay pesos GGUF, por lo que llama.cpp, Ollama y LM Studio no estan soportados de forma nativa. vLLM y TGI no estan verificados y probablemente requieran adaptar el codigo remoto.
- Latencia y throughput: no disponibles de forma oficial; por tamano, la generacion en CPU deberia ser de decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Luna 1.5 Flash | 43,2 M | 200 tokens | Ingles | MIT | Codigo remoto, sin benchmarks estandar |
| SmolLM-135M (HuggingFace) | 135 M | 2.048 tokens | Ingles principalmente | Apache 2.0 | Estandar en transformers, con benchmarks publicados |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Ingles | Apache 2.0 | Mucho mayor, requiere ~2-3 GB en FP16 |
| GPT-2 small | 124 M | 1.024 tokens | Ingles | MIT | Referencia historica, ecosistema amplio |

La comparativa se basa en caracteristicas publicas de cada modelo; no se dispone de resultados de benchmarks comparables de Luna 1.5 Flash para establecer diferencias de calidad cuantitativas.

## Limitaciones y advertencias

- Calidad muy baja esperable: 43 M de parametros y perplejidad de 26,49 implican salidas frecuentemente incoherentes, repetitivas o irrelevantes; el propio autor lo advierte.
- Ventana de contexto de solo 200 tokens, insuficiente para conversaciones largas o documentos.
- Solo ingles; no esta pensado ni entrenado para otros idiomas.
- Riesgo alto de alucinacion y desinformacion; no apto para consejo profesional, redaccion real ni tareas de produccion.
- El autor declara que no debe usarse para "trabajo pesado" ni para dominios como robotica, y que un uso intensivo puede degradar las salidas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar `modeling_lightning.py` antes de desplegarlo.
- No hay pesos GGUF ni soporte verificado en vLLM, TGI u Ollama; el despliegue esta limitado a transformers.
- El unico benchmark es un 15% en una prueba generada por IA sin metodologia publica; no debe usarse como evidencia de rendimiento.
- Licencia MIT permite uso comercial, pero la calidad y los sesgos del dataset OASST no estan auditados; se recomienda anadir guardarrailes.
- El repositorio tiene muy poca traccion (60 descargas, 1 like) y no hay garantia de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aobangaming/luna-1.5-flash
- Modelo base declarado: https://huggingface.co/Aobangaming/lightning-30m-ft
- Modelo base declarado: https://huggingface.co/Aobangaming/lightning-60m
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset declarado en metadatos: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Web del autor: https://aobanweb.com
- Paper citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto de carbono: https://mlco2.github.io/impact
