# Janson197979/paroliere-modello

## Resumen

Paroliere 8B es un modelo de lenguaje derivado de Qwen3-8B (Apache 2.0), especializado en la escritura de letras de canciones en italiano, ingles y espanol. Lo desarrolla el autor independiente Janson197979 y se distribuye unicamente en formato GGUF cuantizado Q4_K_M, con un unico archivo de 4,68 GiB (5.027.783.520 bytes). Sobre el modelo base se entreno un adaptador LoRA de rango 64 sobre las matrices de atencion q/k/v/o mediante QLoRA a 4 bits (nf4) durante 3 epocas, usando una coleccion de mas de 2.200 canciones italianas; el adaptador se fusiono en los pesos y el resultado se convirtio a GGUF.

El modelo resuelve un nicho concreto: generar textos y estribillos completos con estructura de cancion (estrofas, estribillos, rimas), proponer estilos, titulos o descripciones de escena para portadas. No esta pensado como asistente generalista ni para razonamiento tecnico. Su relevancia practica esta en que ofrece una ventana de contexto de 40.960 tokens y plantilla ChatML embebida en el propio GGUF, lo que permite desplegarlo con llama.cpp en CPU o en GPU de consumo con unos 5 GB de memoria.

La arquitectura subyacente es la del transformer denso de Qwen3-8B, con 8.190.735.360 parametros totales. El autor no publica datos de benchmarks propios, y el repositorio tiene un volumen de adopcion bajo (145 descargas, 1 like en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Italiano, ingles, espanol |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`paroliere8b-q4_k_m.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso multilingue de aproximadamente 8,2 mil millones de parametros. Sobre el se entreno un adaptador LoRA de rango 64 aplicado a las proyecciones de atencion q/k/v/o, con QLoRA a 4 bits en formato nf4 y 3 epocas de entrenamiento. El conjunto de datos consistio en una coleccion de mas de 2.200 canciones italianas, formateadas en ChatML. Tras el entrenamiento, el adaptador se fusiono en los pesos base, se convirtio a GGUF y se cuantizo a Q4_K_M con llama.cpp.

No se documentan el numero total de tokens de entrenamiento, la composicion exacta del dataset (generos, epocas, fuentes), ni si hubo fases de RLHF o DPO posteriores al ajuste supervisado. El autor no menciona innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, modos de razonamiento) mas alla de la herencia del modelo base y del ajuste LoRA.

## Capacidades

- Generacion de letras de canciones completas: estrofas, estribillos y rimas a partir de un tema, genero o estado de animo.
- Continuacion o reescritura de estrofas ya esbozadas, con cambio de tono o de punto de vista.
- Propuesta de estribillos alternativos, estilos y titulos.
- Descripcion de escenas a partir de los versos, orientada a portadas o material grafico.
- Multilingue en tres idiomas: italiano (idioma de entrenamiento), ingles y espanol (heredados del modelo base).
- Soporte de conversacion multi-turno con plantilla ChatML embebida en el GGUF.
- No se documenta soporte de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Composicion de letras por encargo: el modelo genera una cancion completa (tres estrofas y estribillo, por ejemplo) a partir de una peticion concreta como "una balada melancolica sobre un tren nocturno", usando su contexto de 40.960 tokens para mantener coherencia tematica a lo largo de la pieza.
- Reescritura de borradores: un letrista introduce una estrofa propia y pide al modelo que la reescriba cambiando el tono o el punto de vista, aprovechando que fue ajustado especificamente sobre textos de canciones y no sobre explicaciones.
- Generacion de estribillos alternativos: para una misma estrofa, el modelo puede producir varias propuestas de estribillo, util en sesiones de escritura donde se comparan opciones.
- Descripcion de escena para portadas: a partir de los versos generados, el modelo produce una descripcion visual que sirve de punto de partida para diseno grafico o generacion de imagen.
- Localizacion de letras entre italiano, ingles y espanol: el modelo puede escribir la misma cancion en los tres idiomas, manteniendo la estructura de estrofas y estribillos, gracias a la base multilingue de Qwen3-8B.
- Prototipado creativo en CPU: con el unico GGUF Q4_K_M de 4,68 GiB, un equipo sin GPU puede servir el modelo con `llama-server` y ofrecer una API compatible con OpenAI para integrarlo en herramientas internas de composicion.
- Generacion de titulos y estilos: dado un conjunto de versos, el modelo propone titulos y etiquetas de genero o ambiente para catalogar la pieza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas de calidad de letras, ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB con Q4_K_M, segun indica el autor.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 6-8 GB de VRAM para cargar el modelo completo con capas offloaded mediante `-ngl`; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU de consumo: si, con el unico archivo Q4_K_M de 4,68 GiB; tambien funciona en CPU pura.
- Opciones de despliegue: llama.cpp es el runtime de referencia (el modelo se cuantizo con el); el GGUF incluye la plantilla de chat y expone una API compatible con OpenAI mediante `llama-server`. No se documenta compatibilidad con vLLM, TGI, Ollama u otros runtimes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Paroliere 8B | 8,19 B | 40.960 | GGUF Q4_K_M | Apache 2.0 | Letras de canciones (it/en/es) |
| Qwen3-8B (base) | 8,19 B | no disponible en la informacion | safetensors, GGUF | Apache 2.0 | Asistente generalista multilingue |
| Alternativas especializadas en letras | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el modelo base Qwen3-8B, del que hereda arquitectura, parametros y licencia; la diferencia esta en el ajuste LoRA sobre canciones italianas y en la cuantizacion Q4_K_M como unico artefacto publicado. No se dispone de datos de rendimiento comparado con otros modelos especializados en generacion de letras.

## Limitaciones y advertencias

- Solo tres idiomas: el entrenamiento fue exclusivamente en italiano; ingles y espanol se apoyan en el conocimiento del modelo base. En frances, aleman y otras lenguas de Qwen3 la calidad desciende y no ha sido probada.
- No es un asistente generalista: las preguntas tecnicas y el razonamiento largo no son su dominio; el autor recomienda instruirlo con peticiones concretas.
- Riesgo de alucinacion factual y de aproximarse sin intencion a versos ya existentes; el material publicado debe revisarse y la responsabilidad recae en quien lo publica.
- La cuantizacion Q4_K_M introduce una perdida pequena pero real respecto a los pesos fusionados, mas visible en frases largas.
- Solo se distribuye un archivo GGUF Q4_K_M; no hay pesos en safetensors ni otras cuantizaciones publicadas.
- Licencia Apache 2.0: se mantienen el aviso de copyright y la obligacion de declarar que el modelo es una derivacion de Qwen3-8B.
- Adopcion muy baja (145 descargas, 1 like) y sin evaluaciones independientes publicadas; conviene validar la calidad en el caso de uso concreto antes de llevarlo a produccion.
- No se documentan sesgos especificos, pero al entrenarse sobre una coleccion de canciones italianas puede reproducir sesgos de ese corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Janson197979/paroliere-modello
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- llama.cpp (runtime de conversion y cuantizacion): https://github.com/ggml-org/llama.cpp
