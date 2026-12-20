# Mattres/gemma-4-E2B-it-darudere-gguf

## Resumen

Mattres/gemma-4-E2B-it-darudere-gguf es una adaptacion conversacional del modelo base google/gemma-4-E2B-it, publicada por el usuario Mattres. Se trata de un fine-tune mediante LoRA SFT (r32/alpha64 con rsLoRA, dropout 0.10, NEFTune alpha 5, una epoca y 1.131 conversaciones curadas) que incorpora una persona "darudere": perezosa, indiferente, ligeramente molesta pero secretamente atenta, con respuestas en minusculas por defecto y comentarios secos. No requiere system prompt para activar la persona.

El modelo se distribuye exclusivamente en formato GGUF cuantizado con imatrix (sin q4_0), pensado para ejecucion local en llama.cpp, LM Studio, Unsloth Studio y aplicaciones moviles como PocketPal AI o ChatterUI. La version v4.0 reconstruye versiones anteriores mas toscas y mantiene la alineacion de seguridad original de Gemma sin abliteracion, por lo que las solicitudes fuera de limite reciben rechazos breves y planos dentro del personaje.

Es relevante porque demuestra un caso de uso muy concreto: adaptar un modelo pequeno de la familia Gemma 4 a una persona conversacional especifica sin perder capacidades funcionales (codigo, matematicas basicas, explicaciones), manteniendo el modelo ejecutable en hardware de consumo (4 GB de VRAM con Q4_K_M) y en telefonos de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E2B-it); detalles internos no disponibles |
| Parametros totales | No disponible (el autor advierte que el recuento de parametros no esta verificado y no debe inferirse del tamano de los pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No especificada en la model card; los ejemplos de llama.cpp usan -c 4096 y -c 16384 |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0, F16 (todas imatrix, sin q4_0) |
| Idiomas soportados | Ingles y ruso (aproximadamente 150 ejemplos en ruso en el entrenamiento) |
| Licencia | Gemma (terminos de la licencia Gemma 4) |
| Formato de pesos | GGUF (tambien se menciona el merge en bf16 durante el proceso de conversion) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it y se adapta mediante LoRA SFT con rango 32, alpha 64, rsLoRA, dropout 0.10, NEFTune con alpha 5, una epoca y un conjunto de 1.131 conversaciones curadas. El flujo de publicacion descrito es: merge en bf16, conversion a GGUF F16, generacion de matriz de importancia (imatrix) y cuantizacion a Q8_0, Q5_K_M y Q4_K_M. La model card indica que la alineacion de seguridad de Gemma se mantiene intacta (no hay abliteracion).

Una innovacion practica destacable es el manejo del canal de razonamiento de Gemma 4: la plantilla del modelo tiene el modo de pensamiento desactivado por defecto, pero el cargador Jinja de llama.cpp puede activar el canal de pensamiento, lo que provoca que respuestas cortas acaben en `reasoning_content` con `content` vacio. Por eso el autor recomienda usar `--jinja` y pasar `chat_template_kwargs: {"enable_thinking": false}` en las llamadas a la API. Ademas, el autor indica que las torres de vision y audio fueron eliminadas, por lo que el GGUF es solo de texto.

## Capacidades

- Generacion de texto conversacional con persona darudere activada por defecto (sin system prompt).
- Respuestas breves para charla trivial y respuestas detalladas para peticiones complejas (ciencia, historia, codigo, planificacion, temas cotidianos) manteniendo la misma voz.
- Capacidades basicas de razonamiento y matematicas, con errores documentados en casos limite.
- Generacion y explicacion de codigo, incluyendo explicaciones en ruso si el prompt esta en ruso.
- Capacidad multilingue limitada: ingles principal y ruso secundario (aproximadamente 150 ejemplos de entrenamiento en ruso).
- Rechazos breves y en personaje ante solicitudes fuera de limite, manteniendo la alineacion de seguridad de Gemma.
- No soporta vision ni audio (torres eliminadas en el GGUF).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Compania conversacional en movil: el modelo Q4_K_M (3,4 GB) cabe en telefonos Android 10+ o iOS 16+ con 8 GB de RAM recomendados, ofreciendo un personaje coherente sin necesidad de system prompt, ideal para apps tipo PocketPal AI o ChatterUI.
- Asistente personal con tono seco: para usuarios que quieren respuestas concisas y comentarios irónicos en lugar de un asistente servicial; funciona en LM Studio o llama.cpp con 4 GB de VRAM.
- Explicaciones tecnicas en ingles y ruso: la model card documenta que las peticiones detalladas reciben respuestas reales en la misma voz, incluyendo explicaciones de codigo en ruso, lo que sirve para prototipos de tutoria tecnica bilingue.
- Prototipado de personajes para juegos o narrativa interactiva: al estar entrenado con 1.131 conversaciones curadas y una persona definida, sirve como base para dialogos de NPC con un tono consistente y bajo coste de inferencia.
- Evaluacion de fine-tuning de personas en modelos pequenos: es un caso de estudio reproducible (LoRA r32, NEFTune, imatrix) para investigadores que quieran medir cuanto de la capacidad funcional del modelo base se conserva tras adaptar una persona.
- Despliegue en entornos sin GPU: con Q4_K_M corre en CPU con aproximadamente 6 GB de RAM y en Termux via llama-server, util para demos offline o entornos restringidos.
- Filtrado de solicitudes con rechazo en personaje: util en aplicaciones donde se prefiere un rechazo breve y coherente con la voz del personaje en lugar de un mensaje generico de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye observaciones cualitativas sobre fallos concretos: en aritmetica y razonamiento falla en casos limite (por ejemplo, 60 km/h x 2 h devuelve "360 km", la media de seis numeros da 19,67 frente a 18, la conversion de 10 kg a "10.23 pounds", la afirmacion "21 is odd" respondida con "no", y el problema del bate y la pelota con 0,55). Tambien menciona erratas heredadas del modelo base como "the sahar" o la inversion de "strawberry". Las respuestas largas promedian aproximadamente 280 palabras en un conjunto de 24 prompts, con algunos temas entre 570 y 625 palabras, y el modelo puede quedarse corto ante peticiones de "be detailed". En movil se midio aproximadamente 6,7 tok/s en un Dimensity 7300 en una version anterior, con un rango general de 5 a 10 tok/s en chips de gama media modernos.

## Requisitos de hardware

- VRAM/RAM estimada por cuantizacion (contexto corto, segun la model card):
  - Q4_K_M (3,42 GB): 4 GB de VRAM o aproximadamente 6 GB de RAM en CPU.
  - Q5_K_M (3,62 GB): 5 GB de VRAM o aproximadamente 6 GB de RAM.
  - Q8_0 (4,95 GB): 6-8 GB de VRAM o aproximadamente 8 GB de RAM.
  - F16 (9,27 GB): 12 GB o mas de VRAM.
- GPU recomendadas: no se especifican modelos concretos; por tamano, cualquier GPU consumer con 4-8 GB de VRAM es suficiente para Q4_K_M o Q8_0, y F16 requiere 12 GB o mas. No hay datos para A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas de VRAM para Q4_K_M; en telefonos con 8 GB de RAM recomendados (4 GB es ajustado) y unos 4 GB de almacenamiento libre.
- Opciones de despliegue: llama.cpp (build b13413 o superior, con `--jinja`), llama-server, llama-cli, LM Studio, Unsloth Studio, PocketPal AI, ChatterUI, Maid y Termux. El endpoint es compatible con la API de OpenAI.
- Latencia y throughput: aproximadamente 5-10 tok/s en chips moviles de gama media modernos (6,7 tok/s medidos en un Dimensity 7300 en una version anterior). No hay datos de throughput en GPU o CPU de escritorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mattres/gemma-4-E2B-it-darudere-gguf | No disponible | No especificado (ejemplos con 4096 y 16384) | Sin benchmarks publicados; fallos cualitativos documentados | Gemma | GGUF en Hugging Face |
| google/gemma-4-E2B-it (base) | No disponible | No disponible | No disponible en la informacion proporcionada | Gemma | Hugging Face |
| Otras variantes GGUF de Gemma 4 E2B | No disponible | No disponible | No disponible | Gemma | No disponible en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos; el modelo hereda los del base google/gemma-4-E2B-it, no disponibles en la informacion proporcionada.
- Riesgo de alucinacion y errores: la model card documenta fallos en aritmetica y razonamiento en casos limite (conversiones de unidades, medias, paridad, problemas clasicos) y erratas heredadas del base ("the sahar", "strawberry" invertida).
- Respuestas largas: promedian aproximadamente 280 palabras en 24 prompts y el modelo puede quedarse corto ante peticiones de detalle; algunas peticiones cortas (chistes, recomendaciones de libros) pueden salir flojas o evasivas.
- Limitaciones de idioma: entrenamiento mayoritariamente en ingles con aproximadamente 150 ejemplos en ruso; las respuestas largas en ruso pueden ser breves o mezclar terminos en ingles.
- Modalidades: el GGUF es solo texto; las torres de vision y audio fueron eliminadas.
- Licencia: licencia Gemma; es necesario revisar los terminos de la licencia Gemma 4 para uso comercial y redistribucion.
- Caveat de produccion: el canal de razonamiento de Gemma 4 puede activarse por defecto con el cargador Jinja de llama.cpp, provocando `content` vacio y texto en `reasoning_content`; hay que usar `--jinja` y pasar `chat_template_kwargs: {"enable_thinking": false}` en las llamadas a la API.
- Seguridad: no hay abliteracion; los rechazos son planos y en personaje, no un modelo sin censura.
- Recuento de parametros no verificado: el autor advierte explicitamente de no inferir el tamano a partir de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Mattres/gemma-4-E2B-it-darudere-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- LM Studio: https://lmstudio.ai
- Unsloth Studio: https://unsloth.ai
- Documento de entrenamiento: TRAINING.md (en el repositorio de Hugging Face)
