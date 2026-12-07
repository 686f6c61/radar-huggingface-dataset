# mikan-research/banking77-qwen3-0.6b-lora

## Resumen

banking77-qwen3-0.6b-lora es un adaptador LoRA para el modelo base Qwen/Qwen3-0.6B, desarrollado por mikan-research dentro del proyecto Mikan. Su funcion es clasificar mensajes de clientes de banca online en una de las 77 categorias de intencion del dataset Banking77 (por ejemplo, tarjeta no recibida, tipo de cambio incorrecto o retirada de efectivo pendiente). El modelo no genera texto libre: recibe un mensaje corto y devuelve la etiqueta de intencion correspondiente.

El adaptador se entrena mediante destilacion de un modelo profesor mucho mayor, Qwen3-30B-A3B-Instruct-2507-FP8 en configuracion de 10 ejemplos (10-shot), que etiqueta 8.222 mensajes de entrenamiento. El alumno aprende a replicar esas respuestas. El resultado es un adaptador de unos 40 MB que se ejecuta sobre un modelo base de 0,6 mil millones de parametros, aproximadamente 50 veces mas pequeno que el profesor, y que alcanza una precision del 85,6 % en el conjunto de test de Banking77, identica a la del profesor segun el autor.

La relevancia practica esta en el coste y la privacidad: el modelo cabe en hardware modesto, puede ejecutarse en local sin enviar texto de usuarios a servidores de terceros y ofrece una alternativa economica para enrutar tickets de soporte. El proyecto aplica una prueba de no inferioridad con margen pre-registrado (2 puntos porcentuales con un 95 % de confianza) antes de entrenar, lo que refuerza la validez de la comparacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer decoder-only Qwen3-0.6B |
| Parametros totales | 0,6 mil millones (modelo base); adaptador LoRA de ~40 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | adaptador en safetensors (fp); variantes del autor en 4 bits (GGUF y w4a16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base Qwen3-0.6B es un transformer decoder-only de 0,6 mil millones de parametros. Sobre el se aplica un adaptador LoRA, es decir, un conjunto de matrices de bajo rango que se suman a determinadas capas del modelo base y que son las unicas que se entrenan. Esto reduce drasticamente el coste de entrenamiento y el tamano del artefacto resultante (unos 40 MB). La inferencia se realiza cargando primero Qwen/Qwen3-0.6B y despues el adaptador con la libreria PEFT.

El entrenamiento sigue un esquema de destilacion: el profesor Qwen3-30B-A3B-Instruct-2507-FP8, con 10 ejemplos en contexto, etiqueta los 8.222 mensajes de entrenamiento del dataset Banking77, y el alumno se ajusta para reproducir esas etiquetas. El prompt de inferencia es un mensaje de sistema corto sin lista de etiquetas, y el modo de razonamiento (thinking) del modelo base se desactiva. La evaluacion se define de antemano con una regla de no inferioridad: el alumno aprueba si, con un 95 % de confianza, no es mas de 2 puntos porcentuales peor que el profesor. Ambos se evaluan una sola vez sobre 3.080 mensajes de test con anotaciones humanas.

## Capacidades

- Clasificacion de intenciones en 77 categorias fijas del dominio de banca online (Banking77).
- Generacion de texto restringida a la etiqueta de intencion; no esta pensada para respuestas conversacionales abiertas.
- Integracion con `transformers` y `peft` para carga del adaptador en Python.
- Desactivacion del modo thinking del modelo base para inferencia directa y determinista (decodificacion greedy).
- Compatibilidad con despliegue en vLLM (variante w4a16) y llama.cpp (variante GGUF) mediante las versiones publicadas por el autor.
- Entrenamiento adicional posible: al ser un adaptador LoRA, puede reajustarse o fusionarse con el modelo base.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Enrutamiento de tickets de soporte: clasificar cada mensaje entrante en una de las 77 intenciones para dirigirlo al equipo o al articulo de ayuda adecuado, con un coste de inferencia minimo al ejecutarse sobre un modelo de 0,6B.
- Triaje en tiempo real en chat de banca online: el modelo devuelve una etiqueta en pocos tokens (max_new_tokens=24), lo que permite responder con baja latencia en flujos conversacionales.
- Despliegue on-premise con requisitos de privacidad: al ejecutarse en hardware propio, el texto de los clientes no sale de la infraestructura del banco, lo que facilita el cumplimiento normativo.
- Clasificacion por lotes de historicos de mensajes: procesar grandes volumenes de conversaciones archivadas para analitica o para etiquetar datos de entrenamiento de otros sistemas.
- Prototipado rapido en Python: cargar el adaptador con `transformers` y `peft` para validar una taxonomia de intenciones antes de invertir en un modelo mayor.
- Ejecucion en portatiles o equipos sin GPU: la variante GGUF de 397 MB permite probar el clasificador en local con llama.cpp.
- Base para ajuste fino adicional: el adaptador puede servir como punto de partida para adaptar la taxonomia a un catalogo de intenciones propio del negocio.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Clasificacion de intenciones | Banking77 (test) | Accuracy | 85,6 % |

Comparativa interna publicada por el autor sobre el mismo test de 3.080 elementos:

| Version | Formato | Precision |
|---|---|---|
| banking77-qwen3-0.6b-lora (este modelo) | Adaptador LoRA | 85,6 % |
| banking77-qwen3-0.6b-w4a16 | Modelo 4 bits para vLLM | 85,0 % |
| banking77-qwen3-0.6b-gguf | GGUF 4 bits para llama.cpp | 84,9 % |
| Qwen3-30B-A3B (profesor) | Modelo completo | 85,6 % |

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa unos 40 MB; sumado al modelo base Qwen3-0.6B en fp16, el total ronda 1,2-1,5 GB. La variante w4a16 requiere unos 850 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para el adaptador con el base en fp16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna e incluso iGPU con memoria suficiente.
- Despliegue: `transformers` + `peft` para el adaptador; vLLM con la variante w4a16; llama.cpp con la variante GGUF (397 MB) para CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada. El limite de 24 tokens de salida y la decodificacion greedy sugieren una latencia muy baja, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| banking77-qwen3-0.6b-lora | 0,6B (base) + LoRA | no disponible | 85,6 % | apache-2.0 | Hugging Face |
| Qwen3-30B-A3B (profesor) | 30B totales (MoE) | no disponible | 85,6 % | no disponible | Hugging Face |
| banking77-qwen3-0.6b-gguf | 0,6B (base) + LoRA | no disponible | 84,9 % | apache-2.0 | Hugging Face |
| banking77-qwen3-0.6b-w4a16 | 0,6B (base) + LoRA | no disponible | 85,0 % | apache-2.0 | Hugging Face |

No se dispone de datos de otros clasificadores de Banking77 en la informacion proporcionada para una comparacion externa.

## Limitaciones y advertencias

- Dominio cerrado: solo clasifica en las 77 intenciones de Banking77; mensajes fuera de ese catalogo o de otros sectores no tienen una etiqueta valida.
- Dependencia del profesor: la calidad del alumno esta acotada por las etiquetas generadas por Qwen3-30B-A3B, que pueden contener errores sistematicos no detectados.
- Riesgo de alucinacion: aunque la tarea es de clasificacion, el modelo podria generar una etiqueta fuera del catalogo o texto adicional si el prompt no se controla estrictamente.
- Precision del 85,6 %: implica que aproximadamente 1 de cada 7 mensajes se clasifica de forma incorrecta; en produccion conviene un umbral de confianza o revision humana.
- Idiomas: no se especifica que idiomas soporta; Banking77 esta mayoritariamente en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-0.6B por separado.
- Resultados no verificados: las metricas proceden del model-index del autor y no han sido replicadas de forma independiente.
- El adaptador requiere cargar el modelo base completo; no es un modelo autonomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikan-research/banking77-qwen3-0.6b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Variante GGUF: https://huggingface.co/mikan-research/banking77-qwen3-0.6b-gguf
- Variante w4a16: https://huggingface.co/mikan-research/banking77-qwen3-0.6b-w4a16
- Dataset de destilacion: https://huggingface.co/datasets/mikan-research/banking77-distill
- Dataset original: https://huggingface.co/datasets/PolyAI/banking77
- Demo Space: https://huggingface.co/spaces/mikan-research/demo
- Repositorio del proyecto Mikan: https://github.com/mikan-research/mikan
- Guia de contribucion y reproduccion: https://github.com/mikan-research/mikan/blob/master/CONTRIBUTING.md
