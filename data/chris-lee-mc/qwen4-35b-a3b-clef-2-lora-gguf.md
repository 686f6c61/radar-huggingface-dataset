# chris-lee-mc/Qwen4-35B-A3B-Clef-2-LoRA-GGUF

## Resumen

`chris-lee-mc/Qwen4-35B-A3B-Clef-2-LoRA-GGUF` es un adaptador LoRA en formato GGUF, extraído de forma no oficial del modelo de decisión Clef 2 de Cloudflare y montado sobre el modelo base Qwen/Qwen4-35B-A3B (mixture-of-experts de 35B parámetros totales y 3B activos, según la nomenclatura del autor). Su propósito es añadir a un servidor `llama-server` ya en marcha la capacidad de responder decisiones binarias (sí/no) y de opción múltiple con una probabilidad calibrada por opción, sin sacrificar el comportamiento conversacional normal del modelo base.

La pieza clave es que el adaptador se activa por petición: las peticiones de chat ordinarias se atienden con Qwen 4 sin adaptador y las peticiones de decisión lo encienden solo para esa llamada. No hay recarga de modelo, por lo que un único `llama-server` con un solo Qwen 4 en memoria cubre ambas tareas. Es relevante porque permite añadir una cabeza de clasificación/decision a un MoE grande sin duplicar el coste de memoria del modelo base.

No es un modelo completo: requiere un GGUF de Qwen4-35B-A3B, un `llama-server` compilado con un parche incluido en el repo y la cabeza de decisión en `head/`. El autor declara explícitamente que es una extracción comunitaria no oficial, no avalada por Cloudflare ni por Alibaba Cloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter) sobre Qwen4-35B-A3B, que es un mixture-of-experts; el adaptador se aplica en formato GGUF para llama.cpp |
| Parametros totales | No disponible para el adaptador; el modelo base es Qwen4-35B-A3B (35B totales según nomenclatura, sin verificar) |
| Parametros activos | No disponible para el adaptador; ~3B activos en el base según nomenclatura, sin verificar |
| Longitud de contexto | No especificada para el adaptador; los ejemplos de despliegue usan `-c 32768` en el servidor |
| Tipos de cuantizacion | Q8_0, F16 y Q4_0 (Q4_0 marcado como experimental) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA); cabeza de decisión en `head/` |

Tamaños de los ficheros publicados:

| Fichero | Tamano | Notas |
|---|---:|---|
| `Qwen4-35B-A3B-Clef-2-LoRA-small-Q8_0.gguf` | 0.40 GB | Recomendado para empezar |
| `Qwen4-35B-A3B-Clef-2-LoRA-Q8_0.gguf` | 3.07 GB | Adaptador completo: más confianza, más lento |
| `Qwen4-35B-A3B-Clef-2-LoRA-small-F16.gguf` | 0.74 GB | Small sin cuantizar |
| `Qwen4-35B-A3B-Clef-2-LoRA-F16.gguf` | 5.77 GB | Completo sin cuantizar |
| `Qwen4-35B-A3B-Clef-2-LoRA-small-Q4_0.gguf` | 0.22 GB | Experimental, probado en un solo base |
| `Qwen4-35B-A3B-Clef-2-LoRA-Q4_0.gguf` | 1.64 GB | Experimental, probado en un solo base |

No existe versión Q4_K_M del adaptador porque algunas filas del adaptador completo son demasiado cortas para ese formato. La variante "small" omite los cambios en los expertos enrutados.

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA en GGUF que se superpone a las capas de un Qwen4-35B-A3B, un transformer con mezcla de expertos. El adaptador se carga con la opción `--lora-scaled` de `llama-server` y se activa de forma selectiva por petición, de modo que el mismo proceso atiende chat convencional y decisiones. La cabeza de decisión incluida en `head/` consume las representaciones obtenidas mediante la ruta de embeddings del servidor (`--embeddings --pooling none`), por lo que el parche `embeddings-lora.patch` es necesario para que el servidor admita LoRA en esa ruta.

El autor no entrenó nada: el adaptador fue extraído de Clef 2, un modelo de decisión entrenado por Cloudflare. No se publican en la información disponible detalles sobre el dataset de entrenamiento, número de tokens, composición, ni si hubo RLHF, DPO u otras técnicas de alineación. Tampoco se describe la innovación de extracción más allá de la remisión a la página principal del proyecto, donde se documentan los métodos de extracción y las versiones MLX y PEFT.

El funcionamiento interno relevante para la integración: el servidor no procesa en paralelo peticiones con el adaptador activado y desactivado, de modo que una petición de decisión que llegue durante un chat se responde cuando ese chat termina. En las pruebas del autor con 12 chats y 12 decisiones alternadas, todas las respuestas de chat fueron idénticas a las de un servidor sin adaptador, y las decisiones coincidieron en opción y probabilidades con las obtenidas en bloque; una decisión inmediatamente posterior a un chat tardó unos 10 ms más.

## Capacidades

- Clasificación de texto en formato de decisión: preguntas de sí/no y de opción múltiple con una probabilidad por cada opción.
- Convivencia con chat generativo: el modelo base sigue respondiendo como Qwen 4 cuando el adaptador está desactivado.
- Conmutación por petición del adaptador, sin recarga del modelo.
- Cabeza de decisión incluida en el repositorio (`head/`) y cliente de referencia `clef_client.py`.
- Soporte de peticiones arbitrarias mediante `--request request.json` en el cliente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, uso de agentes, visión, audio o modo de razonamiento: no disponibles en la información proporcionada.

## Casos de uso

- Enrutado de peticiones en producción: decidir con probabilidad si una consulta entrante debe ir a un flujo A o B (por ejemplo, soporte humano frente a bot) aprovechando la cabecera de opciones y sus probabilidades.
- Moderación y verificación de contenido: formular juicios binarios del tipo "¿cumple esta política?" con una probabilidad que permita fijar umbrales y escalar los casos ambiguos a revisión humana.
- Clasificación de documentos y tickets: preguntas de opción múltiple sobre categoría, prioridad o intención, reutilizando el mismo servidor que atiende el chat de cara al usuario.
- Automatización de atención al cliente: un mismo `llama-server` gestiona la conversación multi-turno (Qwen 4 sin adaptador) y las decisiones de negocio que surgen de ella (con adaptador), como el ejemplo de facturas del autor, que eligió `overdue` con 0.98 y determinó que el total superaba 1.000 USD con 0.96.
- Validación de formularios y datos estructurados: decidir si un campo o una respuesta es correcto o incoherente, con la probabilidad como señal de confianza antes de aceptar el dato.
- Pipelines de extracción y revisión documental: clasificar fragmentos en lotes y usar las probabilidades para ordenar el trabajo de revisión manual.
- Experimentación con cabezas de decisión sobre MoE: evaluar la sustitución de prompts de juicio por un adaptador ligero (0.40 GB) para reducir latencia en comparación con preguntas generativas.

## Benchmarks y rendimiento

El único dato de evaluación publicado en la información disponible es la precisión del adaptador sobre 900 preguntas públicas, medida en MLX:

| Variante | Precision (900 preguntas publicas, MLX) |
|---|---:|
| Small | 91.0% |
| Completo | 91.6% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco hay comparaciones con modelos de la misma categoría.

## Requisitos de hardware

- Modelo base: los ejemplos del autor requieren unos 23 GiB de memoria de GPU con `Qwen4-35B-A3B-Q4_K_M`, y unos 26 GiB con `UD-Q4_K_XL` de Unsloth (unos 36 GB de disco en ese caso, frente a ~35 GB en el caso Q4_K_M).
- Adaptador: añade aproximadamente 0.6 GiB en la variante small y unos 2.5 GiB en la completa sobre un base de 23 GiB.
- GPU recomendadas: no disponibles en la información proporcionada. Los ejemplos del autor corresponden a un Mac con GPU integrada ratificada por `-ngl 99`, no hay pruebas publicadas en A100, H100 ni RTX 4090.
- GPU de consumo: no constan pruebas en tarjetas consumer; por tamaño de pesos (base de ~23 GiB en cuantización 4 bits más el adaptador), cabría esperar necesidad de aceleradores con al menos ~24 GiB o mayor, pero es una inferencia no verificada.
- Despliegue: `llama-server` de llama.cpp compilado con el parche `embeddings-lora.patch` sobre el commit `a83f1919fa053dd218e2bec17b59624feb70541a`. No se admite LM Studio, Ollama ni llama.cpp sin parchear para la funcionalidad de decisiones.
- Latencia y throughput: no se publican cifras de throughput. Se indica que una decisión a continuación de un chat tardó aproximadamente 10 ms más, y que una petición de decisión concurrente con un chat en curso espera a que este termine. No se probó carga paralela pesada; el autor advierte que llama.cpp puede variar el texto al agrupar peticiones (2 de 12 chats cambiaron sin adaptador cargado).

## Comparativa con modelos similares

| Aspecto | Qwen4-35B-A3B-Clef-2-LoRA-GGUF | ggml-org/Clef-2-GGUF | Qwen/Qwen4-35B-A3B |
|---|---|---|---|
| Tipo | Adaptador LoRA sobre el base | Modelo completo de decisión (según el autor, no probado) | Modelo base de chat |
| Tamaño | 0.22–5.77 GB según fichero | No disponible | 35B totales, ~3B activos (sin verificar) |
| Función | Decisiones + chat según petición | Solo decisiones | Solo chat |
| Licencia | apache-2.0 | No disponible en la información proporcionada | No disponible en la información proporcionada |
| Disponibilidad | GGUF para llama.cpp parcheado | GGUF | Qwen 4 |
| Precisión | 91.0% (small) / 91.6% (completo) sobre 900 preguntas, MLX | No disponible | No aplica |

## Limitaciones y advertencias

- No es un modelo autónomo: sin un GGUF de Qwen4-35B-A3B, sin `llama-server` parcheado y sin la cabeza de `head/`, no produce decisiones.
- Cargar el LoRA en LM Studio, Ollama o un llama.cpp sin el parche no da decisiones.
- Extracción no oficial: no está creada, avalada, patrocinada ni revisada por Cloudflare ni por Alibaba Cloud; el autor no entrenó nada.
- Concurrencia: las decisiones esperan a que termine un chat en curso, por lo que no sirve si se necesitan decisiones rápidas durante respuestas largas.
- No se han probado cargas paralelas intensas; el autor documenta que llama.cpp puede cambiar el texto al agrupar peticiones incluso sin adaptador.
- Las variantes Q4_0 están marcadas como experimentales y solo se probaron en un modelo base.
- No hay datos publicados de sesgos, idiomas soportados ni comportamiento fuera del dominio de las decisiones de Clef 2.
- Riesgo de alucinación en la ruta de chat heredado del modelo base; no hay evaluación publicada específica.
- Licencia apache-2.0 en el adaptador, pero las condiciones del modelo base y de Clef 2 no constan en la información disponible, por lo que conviene verificarlas antes de uso comercial en producción.
- Las cifras de precisión (91.0%/91.6%) proceden de 900 preguntas públicas en MLX, no de una evaluación en GGUF con llama.cpp.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/chris-lee-mc/Qwen4-35B-A3B-Clef-2-LoRA-GGUF
- Página principal del proyecto (extracción, versión MLX y PEFT): https://huggingface.co/chris-lee-mc/Qwen4-35B-A3B-LoRA-extracted-from-Clef-2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo de decisión Clef 2 de Cloudflare: https://huggingface.co/Cloudflare/clef-2
- Clef 2 GGUF alternativo (no probado por el autor): https://huggingface.co/ggml-org/Clef-2-GGUF
- Base GGUF usada en los ejemplos: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF (revisión `3491e7cd686ae33d406931faf76db98fc6cb9c06`)
- Base GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF (revisión `3260a77d6f04ad2a5b227b1915b6a1d148140fad`)
- llama.cpp: https://github.com/ggml-org/llama.cpp (commit `a83f1919fa053dd218e2bec17b59624feb70541a`)
