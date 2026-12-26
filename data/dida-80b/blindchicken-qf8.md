# dida-80b/blindchicken-qf8

## Resumen

Blindchicken (QF8) es un modelo de decisión y ranking de tipo "System-1" desarrollado por el usuario dida-80b sobre el backbone Qwen/Qwen3.5-4B. No es un modelo conversacional: recibe un texto de estado (una pregunta, una situación, un documento o una petición) y una lista de opciones candidatas, y devuelve la opción con mayor similitud coseno. No genera tokens en ningún caso.

La arquitectura sigue el esquema de NVIDIA CLM: un backbone de lenguaje congelado con un adaptador LoRA fusionado en los pesos (tamaño oculto 2560, capas híbridas Gated-DeltaNet y atención completa) produce un vector por texto mediante pooling del último token, normalizado en L2 y truncado a 512 tokens. Sobre ese vector actúan dos cabezas MLP entrenadas (`state_head` y `action_head`, 7,08 M de parámetros cada una, 14,17 M en total) cuya similitud coseno determina la opción ganadora.

Su relevancia radica en que ofrece una alternativa de inferencia sin generación para tareas de selección cero-shot en alemán e inglés, con un único archivo GGUF de aproximadamente 4,5 GB que incluye backbone y cabezas en los metadatos, lo que facilita el despliegue con llama.cpp en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer híbrido (capas Gated-DeltaNet y atención completa) estilo NVIDIA CLM, con dos cabezas MLP sobre el vector del último token |
| Parametros totales | No disponible el total del backbone; las cabezas suman 14,17 M (7,08 M cada una) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens por texto (truncado desde el inicio); la configuración de llama.cpp usa -c 8192 para procesar estado y opciones juntos |
| Tipos de cuantizacion | Q8_0 (GGUF, ≈4,5 GB) y F16 (GGUF, ≈8,5 GB); pesos PyTorch en safetensors sin cuantizar |
| Idiomas soportados | Alemán (de) e inglés (en); comportamiento cross-lingual observado en pruebas ad hoc, no garantizado |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0 y F16), safetensors (backbone) y PyTorch `.pt` para las cabezas (`koepfe_qf8.pt`, 56,7 MB) |

## Arquitectura y entrenamiento

El backbone es Qwen/Qwen3.5-4B (Apache-2.0, hidden size 2560) con capas híbridas Gated-DeltaNet y atención completa, y un adaptador LoRA fusionado en los pesos (`AB_ohne`). Cada texto se codifica tomando el último token no padding de `last_hidden_state` tras la normalización final, con un máximo de 512 tokens y truncado desde el principio, y se normaliza en L2. Las dos cabezas son MLP independientes con la estructura 2560 → 1536 (GELU) → 1536 (LayerNorm, GELU) → 512, sin conexión residual; la puntuación es `z = normalize(state_head(v_state))`, `o = normalize(action_head(v_option))` y se elige `argmax cos(z, o)`. El checkpoint de cabezas (`koepfe_qf8.pt`, sha1 `d7ab7b73c77e5bc37372a892faaf30c935f88c3d`) se entrenó con escala de logits 15,92.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La model card indica que la evaluación se realizó sobre conjuntos de datos retenidos (splits de validación/test o prompts escritos nuevos) nunca usados en entrenamiento, y que el modelo no emplea generación, cadena de pensamiento ni herramientas externas durante la inferencia.

## Capacidades

- Selección de opciones cero-shot: dado un estado (pregunta, situación, documento o petición) y una lista de candidatos, devuelve el más similar semánticamente mediante similitud coseno.
- Recuperación de pasajes, clasificación de intención y asignación de temas (evaluados en el conjunto Prüfsatz v2).
- Selección de herramientas (tool choice) entre opciones predefinidas.
- Comprensión de roles y semántica en alemán e inglés.
- Manejo de emoji y texto con caracteres no estándar en las evaluaciones realizadas.
- Evaluación de opciones relacionadas con seguridad (el aviso de la model card cita seguridad entre sus fortalezas).
- Modo de extracción de características (`pipeline_tag: feature-extraction`) mediante la librería transformers.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible` en los tags).

## Casos de uso

- Enrutamiento de intenciones en asistentes de voz o chat: el modelo recibe la transcripción del usuario y una lista de intenciones predefinidas (por ejemplo, "reservar", "cancelar", "consultar saldo") y devuelve la más probable, sin generar texto y con baja latencia al evitar la decodificación autorregresiva.
- Selección de herramientas en agentes: dado un mensaje y el catálogo de herramientas disponibles (nombre y descripción como opciones), el modelo elige cuál invocar antes de pasar el control a otro componente que ejecute la acción.
- Clasificación de documentos y búsqueda de pasajes: a partir de una ventana de documento (máximo 512 tokens) y una pregunta, se rankean pasajes candidatos para alimentar un pipeline RAG; los datos de la model card indican 62,2 % (DE) y 65,9 % (EN) en tareas de recuperación de pasajes e intención.
- Filtrado de contenido y decisión de seguridad: comparar un texto de entrada con opciones como "seguro", "ofensivo" o "requiere revisión" para construir una primera capa de moderación sin generación.
- Desambiguación en sistemas de diálogo: con el historial reciente como estado y las posibles respuestas o entidades como opciones, el modelo resuelve referencias ambiguas antes de pasar al componente generativo.
- Selección de jugadas o acciones en entornos de juego o simulación: el estado del tablero se serializa como texto y las jugadas legales como opciones; el modelo elige la jugada sin necesidad de entrenamiento específico del juego (la model card cita "game moves" entre las entradas previstas).
- Deduplicación semántica de catálogos: generar el embedding de cada ítem y comparar con un conjunto de etiquetas canónicas mediante las cabezas, útil para normalizar productos o tickets en alemán e inglés.

## Benchmarks y rendimiento

Los datos disponibles corresponden al conjunto principal Prüfsatz v2 (macro) y al conjunto de 230 tareas de exhibición `schau_v1.jsonl`, todos en precisión top-1 con argmax sobre coseno:

| Conjunto | Alemán | Inglés | Referencia aleatoria |
|---|---|---|---|
| Prüfsatz v2 (macro, 9 tareas: recuperación de pasajes, intención, tema) | 62,2 % | 65,9 % | No disponible |
| Prüfsatz v2 DE→EN | 66,8 % | — | No disponible |
| Schaufenster (230 tareas nuevas no antrenadas) | 67 % (global) | 67 % (global) | 25 % |

La model card detalla además debilidades observadas: aritmética 14 %, negación y lógica de conjuntos, y prompt injection. No se han publicado resultados completos por tarea ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ≈4,5 GB con la cuantización Q8_0 (archivo GGUF recomendado); ≈8,5 GB con F16; ≈8,4 GB para el backbone en safetensors más 57 MB para las cabezas en PyTorch.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para Q8_0; para F16 se recomienda 12 GB o más. No se especifican modelos concretos en la model card, pero por tamaño encaja en RTX 3060 Ti/4060 Ti de 8 GB o superiores, RTX 4070/4080/4090, A10, L4, A100 y H100.
- Cabe en GPU de consumo: sí, con Q8_0 en tarjetas de 8 GB o más. La configuración de llama.cpp emplea `-ngl 99 -c 8192 -b 8192 -ub 8192` para descargar todas las capas en GPU.
- Opciones de despliegue: llama.cpp (`llama-embedding` para extraer embeddings y leer las cabezas desde los metadatos `blindchicken.*` del GGUF) o PyTorch/Transformers (backbone `backbone/` más `koepfe_qf8.pt`).
- Latencia y throughput: no disponibles. Al no existir generación autorregresiva, la inferencia se limita a una pasada de forward por texto y las operaciones de las dos cabezas MLP.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas frente a otros modelos de decisión o de embeddings del mismo orden de tamaño. Los modelos de referencia conceptual son los CLM de NVIDIA (NVIDIA CLM v0.1), que inspiran la arquitectura, pero no se aportan cifras comparativas directas.

| Modelo | Parametros | Contexto | Licencia | Tipo |
|---|---|---|---|---|
| Blindchicken (QF8) | Backbone Qwen3.5-4B + 14,17 M en cabezas | 512 tokens por texto | Apache-2.0 | Decisión/ranking zero-shot (DE/EN) |
| NVIDIA CLM v0.1 | No disponible | No disponible | No disponible | Arquitectura de referencia de decisión |
| Modelos de embeddings de propósito general | No disponible | No disponible | No disponible | Embeddings sin cabezas de decisión |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni cadena de razonamiento; solo devuelve la opción más similar de una lista dada.
- Aritmética débil: precisión del 14 % en las pruebas de cálculo de la model card.
- Negación y lógica de conjuntos: se documentan como puntos débiles.
- Vulnerabilidad a prompt injection, según la model card.
- Limite de 512 tokens por texto, con truncado desde el inicio; los documentos más largos deben trocearse en ventanas.
- Idiomas: solo alemán e inglés están soportados oficialmente; el comportamiento cross-lingual se observó en pruebas ad hoc sin garantía.
- Sesgos: no se documentan sesgos específicos en la información disponible; al heredar el backbone Qwen3.5-4B y datos de entrenamiento no detallados, conviene auditar el comportamiento en dominios sensibles.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución, pero no se detallan restricciones adicionales por parte del autor.
- Para desplegar con llama.cpp es necesario truncar manualmente cada texto a 512 tokens y aplicar las cabezas leyendo los metadatos del GGUF; `llama-embedding` por sí solo no realiza la decisión.
- La model card está parcialmente en alemán; las cifras de evaluación corresponden a conjuntos propios del autor, sin validación independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dida-80b/blindchicken-qf8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- NVIDIA CLM (arquitectura de referencia): https://github.com/NVIDIA/clm
- Taller Vizuara CLM mencionado en la model card: referencia disponible solo por nombre en la información proporcionada, sin URL.
