# bartowski/OmniDimen_OmniDimen-e-GGUF

## Resumen

OmniDimen-e es un modelo de lenguaje y visión (image-text-to-text) de tipo chat, afinado a partir de Qwen3.8-27B y especializado en reconocimiento de emociones y generación de texto emocionalmente consciente, en chino e inglés. Lo desarrolla el colectivo OmniDimen y esta pensado para diálogo centrado en emociones y role-play, por lo que su rendimiento general puede ser inferior al de su modelo base.

El checkpoint original cuenta con aproximadamente 26.900 millones de parámetros (27B según la model card) y se distribuye bajo licencia MIT. Esta ficha describe la versión cuantizada en GGUF publicada por bartowski, generada con llama.cpp (release b12969) e imatrix, que permite ejecutar el modelo en hardware de consumo mediante diferentes niveles de cuantización.

La relevancia de esta publicación radica en que pone al alcance de equipos con GPU consumer un modelo multimodal de 27B especializado en interacción afectiva, con soporte de tool calling y un modo de razonamiento configurable mediante etiquetas think. La ficha se centra en la variante GGUF; los detalles de entrenamiento del modelo base no estan disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), afinado desde Qwen3.8-27B; detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (~26,9B; 27B según model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S (y otras en el repo) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |
| Vision | Si, requiere archivo mmproj para entrada de imagen |
| Decodificacion especulativa | No |
| Imatrix | Si |
| Tamano del repo | 438,1 GB |

## Arquitectura y entrenamiento

La información disponible indica que OmniDimen-e es un modelo vision-language chat afinado desde Qwen3.8-27B, orientado a reconocimiento de emociones y generación de texto emocionalmente consciente. Se trata, por tanto, de un transformer multimodal que acepta texto e imagen (esta última mediante el archivo mmproj en la distribución GGUF). No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La model card advierte que el modelo esta especializado en diálogo emocional y role-play y que puede no rendir de forma tan amplia como su modelo base. El formato de prompt emplea tokens de chat estilo ChatML (im_start/im_end) con un bloque de sistema que fija el esfuerzo de razonamiento en "xhigh", seguido de etiquetas think en la respuesta del asistente. Las cuantizaciones de bartowski se han generado con llama.cpp b12969 e incluyen calibración imatrix, lo que mejora la calidad de los formatos de baja precisión.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Reconocimiento de emociones y generación de respuestas emocionalmente conscientes.
- Diálogo multi-turno orientado a role-play.
- Comprensión de imágenes (image-text-to-text) con el archivo mmproj.
- Razonamiento configurable mediante etiquetas think y un bloque de sistema que ajusta el esfuerzo de razonamiento.
- Tool calling / function calling con formato XML específico (tool_call, function, parameter).
- Capacidades multilingües limitadas a chino e inglés.
- No se documentan capacidades de audio ni de visión avanzada más allá de la entrada de imagen.

## Casos de uso

- Chatbots de acompañamiento emocional: el modelo puede mantener conversaciones multi-turno centradas en el estado afectivo del usuario, reconociendo emociones en el texto y adaptando el tono de la respuesta.
- Role-play y narrativa interactiva: su afinado específico para role-play permite construir personajes con respuestas coherentes emocionalmente en chino e inglés.
- Análisis de sentimiento y emoción en imágenes con texto: gracias a la entrada multimodal (con mmproj) puede interpretar capturas, memes o imágenes con texto y describir la carga emocional.
- Asistentes de atención al cliente con matiz empático: integrado mediante tool calling en un backend de soporte, puede clasificar la emoción del cliente y derivar o responder con un tono adecuado.
- Prototipado en local con llama.cpp u Ollama: las cuantizaciones Q4_K_M (17,14 GB) permiten desplegar el modelo en una GPU consumer para pruebas de concepto de diálogo afectivo.
- Investigación en interacción afectiva humano-máquina: sirve como base para experimentos de reconocimiento emocional y generación condicionada por emoción en entornos académicos.
- Generación de contenido para videojuegos o agentes NPC: el modo de razonamiento y el formato de tool calling permiten integrarlo en lógicas de diálogo con llamadas a funciones del motor de juego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead aproximado):
  - bf16: ~54 GB de pesos, requiere ~60 GB o más de VRAM.
  - Q8_0: ~28,6 GB de pesos, requiere ~32 GB de VRAM.
  - Q6_K: ~23,5 GB de pesos, requiere ~27 GB de VRAM.
  - Q5_K_M: ~20,6 GB de pesos, requiere ~24 GB de VRAM.
  - Q4_K_M: ~17,1 GB de pesos, requiere ~20-22 GB de VRAM.
- GPU recomendadas: A100 80 GB o H100 para bf16/Q8_0; RTX 4090 (24 GB) para Q5_K_M o Q4_K_M; RTX 3090 (24 GB) para Q4_K_M con margen ajustado.
- Cabe en GPU consumer: sí, en RTX 4090/3090 con cuantizaciones Q4_K_M o Q5_K_M; en GPUs de 16 GB no cabe entero y requeriría offload a CPU.
- Opciones de despliegue: llama.cpp (versión b12969 o superior), Ollama, LM Studio y otros frontends compatibles con GGUF; para el modo multimodal es necesario cargar también el archivo mmproj.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniDimen-e (esta ficha, GGUF) | ~26,9B | no disponible | Sí (imagen + texto) | MIT | GGUF en HF |
| Qwen3.8-27B (modelo base) | ~27B | no disponible | no disponible | no disponible | no disponible |
| Alternativas de 27B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos comparables que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Modelo especializado: la model card advierte que puede no rendir de forma tan amplia como su modelo base fuera del dominio emocional y de role-play.
- Idiomas limitados a chino e inglés; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas.
- Sesgos: no se documentan sesgos conocidos, pero al estar afinado para emociones y role-play puede reflejar sesgos de los datos de afinado.
- Longitud de contexto no disponible; conviene validar el comportamiento en conversaciones largas antes de producción.
- La licencia MIT permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.8-27B, que no se detalla en la información proporcionada.
- El modo multimodal requiere cargar el archivo mmproj además de los pesos; sin él, la entrada de imagen no funciona.
- No usa decodificación especulativa, lo que puede limitar el throughput en comparación con modelos que sí la implementan.
- El repositorio GGUF tiene un tamaño de 438,1 GB por incluir todas las cuantizaciones; conviene descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/bartowski/OmniDimen_OmniDimen-e-GGUF
- Modelo base: https://huggingface.co/OmniDimen/OmniDimen-e
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b12969: https://github.com/ggml-org/llama.cpp/releases/tag/b12969
- Cuantización Q4_K_M: https://huggingface.co/bartowski/OmniDimen_OmniDimen-e-GGUF/blob/main/OmniDimen_OmniDimen-e-Q4_K_M.gguf
