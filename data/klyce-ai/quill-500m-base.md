# klyce-ai/Quill-500M-Base

## Resumen

Quill-500M-Base es un modelo de lenguaje de 505 millones de parametros preentrenado desde cero por Klyce AI, con tokenizador BPE byte-level propio de 32.768 tokens y arquitectura LlamaForCausalLM. Emplea Grouped Query Attention (GQA) con proporcion 4:1, RoPE, RMSNorm, SwiGLU y embeddings atados, con 31 capas, dimension oculta de 1.024 y FFN de 4.096.

Se trata de un modelo base (no instruido) orientado a continuacion de texto y fine-tuning, entrenado sobre aproximadamente 0,41B de tokens con una mezcla de texto educativo web (45% fineweb-edu-dedup), textos sinteticos tipo libro de texto (35% cosmopedia-v2) y codigo Python limpio (20% codeparrot-clean). Su relevancia radica en ser un modelo pequeno, de licencia Apache 2.0, con pesos disponibles en safetensors BF16 y GGUF (Q8_0 y Q4_K_M), ademas de ficheros para Ollama, lo que facilita su despliegue en hardware modesto.

La ventana de contexto es de 2.048 tokens, lo que limita su uso a tareas de alcance corto. Existe una variante conversacional del mismo autor, Quill-500M-Instruct, pensada para uso como asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (GQA, RoPE, RMSNorm, SwiGLU, embeddings atados) |
| Parametros totales | 504.953.856 (~505M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | BF16 (safetensors), GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, Modelfile de Ollama |

Detalles adicionales de arquitectura: 31 capas, dimension oculta 1.024, FFN 4.096, 16 cabezas de consulta y 4 de clave-valor (GQA 4:1), tokenizador BPE byte-level propio de 32.768 tokens. Perdida final de entrenamiento 2,6988 y perplejidad 14,86. Tamano del repositorio: 1,9 GB.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM clasica de tipo transformer decoder-only, con normalizacion RMSNorm, activacion SwiGLU en la red feed-forward, atencion con RoPE y GQA 4:1 para reducir el coste de la cache KV. Los embeddings de entrada y salida estan atados. El tokenizador es un BPE byte-level de 32.768 tokens entrenado desde cero por el autor, no heredado de otro modelo.

El preentrenamiento se realizo sobre aproximadamente 0,41B de tokens con la siguiente composicion: 45% de fineweb-edu-dedup (texto web educativo), 35% de cosmopedia-v2 (libros de texto, guias e historias sinteticas) y 20% de codeparrot-clean (codigo Python limpio). La model card no menciona fases de RLHF, DPO ni SFT para esta version base. La perdida final reportada es 2,6988 y la perplejidad 14,86. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion y continuacion de texto en ingles.
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el volumen de preentrenamiento (~0,41B tokens).
- Generacion de codigo Python, dada la presencia de un 20% de codeparrot-clean en el entrenamiento.
- Capacidad multilingue: no disponible; la model card solo declara ingles.
- Tool calling / function calling: no disponible (modelo base sin post-entrenamiento para ello).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; requeriria fine-tuning.
- Modo thinking: no disponible.
- Vision o audio: no disponible.
- Fine-tuning: es su uso principal previsto, junto con la continuacion de texto.

## Casos de uso

- Prototipado de pipelines de generacion de texto en local: por su tamano (~505M) y sus versiones GGUF Q4_K_M y Q8_0, puede ejecutarse en CPU o en GPU de gama baja para validar infraestructura antes de pasar a modelos mayores.
- Fine-tuning especifico de dominio: al ser un modelo base con licencia Apache 2.0 y pesos en safetensors BF16, es adecuado como punto de partida para SFT en tareas acotadas (clasificacion, extraccion, resumen de textos cortos).
- Autocompletado de codigo Python en entornos de desarrollo: el 20% de codigo Python en el preentrenamiento lo hace util para continuacion de fragmentos, siempre dentro de la ventana de 2.048 tokens.
- Investigacion academica sobre entrenamiento desde cero: la model card documenta tokenizador propio, mezcla de datos y perdida final, lo que permite reproducir y comparar experimentos de preentrenamiento a pequena escala.
- Generacion de texto educativo o sintetico de dominio general: su mezcla de fineweb-edu y cosmopedia lo orienta a continuaciones de estilo expositivo, util para generar borradores o material de apoyo.
- Despliegue embebido con Ollama: los ficheros Modelfile y las etiquetas Q4_K_M y Q8_0 permiten lanzarlo con `ollama run hf.co/klyce-ai/Quill-500M-Base:Q4_K_M` en equipos de consumo, para demos o entornos sin GPU dedicada.
- Base para destilacion o experimentos de alineacion: al no estar instruido, sirve como referencia de partida para aplicar DPO o RLHF y medir el efecto frente a la version Instruct del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida final de entrenamiento (2,6988) y la perplejidad (14,86) sobre el conjunto de preentrenamiento, sin comparacion con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,1 GB en BF16 (505M parametros x 2 bytes), unos 0,55-0,6 GB en GGUF Q8_0 y unos 0,3-0,35 GB en GGUF Q4_K_M, mas la cache KV para 2.048 tokens (pequena gracias a GQA 4:1).
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 lo ejecutan sin problema, aunque el modelo esta muy por debajo de su capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU mediante llama.cpp u Ollama.
- Opciones de despliegue: transformers (safetensors BF16), llama.cpp (GGUF Q8_0 y Q4_K_M), Ollama (Modelfile incluido), text-generation-inference (la model card incluye la etiqueta `text-generation-inference` y `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Quill-500M-Base | ~505M | 2.048 | Apache 2.0 | safetensors, GGUF, Ollama | Base, entrenado desde cero, ~0,41B tokens |
| Quill-500M-Instruct | ~505M | no disponible | Apache 2.0 | no disponible | Variante conversacional del mismo autor |
| SmolLM-135M / 360M | 135M / 360M | no disponible | Apache 2.0 | safetensors, GGUF | Modelos pequenos de HuggingFaceTB; usados como fuente de datos (smollm-corpus) |
| Modelos Llama de 1B | ~1B | no disponible | licencia Llama | safetensors, GGUF | Mayor escala y contexto; licencia mas restrictiva que Apache 2.0 |

La comparativa se limita a datos de la informacion disponible; no se dispone de resultados de benchmarks que permitan comparar rendimiento entre estos modelos.

## Limitaciones y advertencias

- Es un modelo base sin instruccion: no sigue instrucciones de forma fiable y puede generar texto desalineado o factualmente incorrecto; la propia model card lo advierte.
- Volumen de preentrenamiento muy reducido (~0,41B tokens), lo que implica un conocimiento del mundo limitado y alta probabilidad de alucinacion en preguntas factuales.
- Ventana de contexto de solo 2.048 tokens: no apto para documentos largos ni conversaciones multi-turno extensas.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta documentado y previsiblemente sera pobre.
- Sesgos: no se documentan analisis de sesgo; al entrenarse sobre texto web y sintetico, hereda los sesgos de esas fuentes.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no hay restricciones adicionales documentadas.
- Para produccion se recomienda usar la variante Instruct o aplicar fine-tuning previo; el uso directo como asistente no es el proposito del modelo.
- No dispone de soporte nativo de tool calling, agentes ni modos de razonamiento extendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/klyce-ai/Quill-500M-Base
- Variante conversacional: https://huggingface.co/klyce-ai/Quill-500M-Instruct
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset codeparrot/codeparrot-clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
