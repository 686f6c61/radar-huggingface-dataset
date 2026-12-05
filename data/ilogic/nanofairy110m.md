# ilogic/NanoFairy110M

## Resumen

NanoFairy110M es un modelo de lenguaje conversacional de muy pequeno tamano (110 millones de parametros) entrenado desde cero por el autor independiente ilogic. Se trata de un transformer con arquitectura de estilo GPT-2 (12 capas, 12 cabezas de atencion, dimension oculta de 768) con un tokenizador BPE a nivel de byte de 32.000 tokens y una ventana de contexto de solo 512 tokens. Su objetivo es ofrecer un modelo de chat ligero que sigue un formato de prompt basado en sistema, usuario y asistente, pensado para entornos con recursos muy limitados.

El modelo se preentreno con aproximadamente 2.000 millones de tokens del corpus FineWeb y despues se ajusto finamente con smol-smoltalk, Dolly-15k y PersonaChat, lo que le confiere capacidad de mantener conversaciones y de adoptar una persona definida en el prompt de sistema. Es relevante como ejemplo de pipeline completo de entrenamiento de un modelo conversacional minimo y como banco de pruebas para despliegues en CPU o en GPUs de gama baja.

Sus prestaciones son deliberadamente modestas: el propio autor advierte que falla a menudo en datos factuales, pierde el hilo en conversaciones largas y no es fiable para instrucciones complejas, codigo o uso de herramientas. Se distribuye bajo licencia MIT y en formato GGUF, lo que facilita su ejecucion con Ollama y Open WebUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo GPT-2, 12 capas, 12 cabezas, 768 de dimension |
| Parametros totales | 110.025.216 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | GGUF (el repo ofrece variantes; la model card menciona F16) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 0,2 GB); pesos originales en safetensors segun metadatos |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only clasico de estilo GPT-2 con 12 capas, 12 cabezas de atencion y una anchura de 768, con tokenizador BPE a nivel de byte de 32.000 tokens. No incorpora innovaciones como atencion lineal, mezcla de expertos ni decodificacion especulativa; es una implementacion convencional orientada a minimizar el coste computacional.

El entrenamiento se realizo en dos fases. Primero, un preentrenamiento con aproximadamente 2.000 millones de tokens del dataset FineWeb. Despues, un ajuste fino supervisado sobre smol-smoltalk, databricks-dolly-15k y bavard/personachat_truecased, lo que aporta capacidad conversacional, seguimiento de instrucciones basicas y adopcion de personajes. La model card no detalla si se aplicaron tecnicas de RLHF o DPO, ni la composicion exacta de las mezclas de ajuste fino.

## Capacidades

- Generacion de texto conversacional en ingles con formato de turnos sistema, usuario y asistente.
- Seguimiento de un prompt de sistema para definir una persona o un rol (por ejemplo, "Your persona: I love hiking. I have a cat.").
- Conversacion multiturno de corto alcance, limitada por la ventana de 512 tokens.
- Respuesta a instrucciones sencillas gracias al ajuste con Dolly-15k.
- Capacidad basica de mantener un estilo de personaje gracias a PersonaChat.
- No soporta de forma fiable tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento explicito.
- No dispone de capacidades de vision, audio ni modalidades adicionales.
- Multilingue: limitado al ingles segun la model card.

## Casos de uso

- Prototipado de asistentes conversacionales: sirve para validar pipelines de chat (formato de prompt, parada en el token de fin y en "\nUser:") antes de migrar a modelos mayores, gracias a su bajo coste de inferencia.
- Despliegue en dispositivos de bajos recursos: con 110M de parametros cabe en CPU y en GPUs integradas, lo que permite ejecutar un chatbot local con Ollama sin GPU dedicada.
- Pruebas de integracion con Open WebUI y Ollama: el modelo se distribuye en GGUF y se ejecuta con el comando `ollama run hf.co/ilogic/NanoFairy110M:F16`, lo que lo hace util para validar entornos de interfaz conversacional.
- Generacion de personajes para demos y juegos: el soporte de persona en el prompt de sistema permite crear dialogos con un tono definido en prototipos de videojuegos o experiencias interactivas.
- Educacion y experimentacion: adecuado para cursos y talleres sobre entrenamiento de modelos desde cero, ya que el pipeline completo (preentrenamiento con FineWeb y ajuste con smol-smoltalk, Dolly y PersonaChat) esta documentado.
- Generacion de respuestas cortas en ingles para tareas de relleno o clasificacion ligera, siempre que no se requiera precision factual.
- Base para experimentos de ajuste fino adicional: al ser pequeno y de licencia MIT, es un punto de partida barato para probar tecnicas de fine-tuning o destilacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cuantizacion F16 (110M de parametros, aproximadamente 0,22 GB de pesos mas overhead); en cuantizaciones de 4 u 8 bits, por debajo de 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU y en dispositivos de placa unica.
- Opciones de despliegue: Ollama (recomendado por el autor), Open WebUI, llama.cpp y cualquier runtime compatible con GGUF. No se menciona soporte explicito para vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia muy baja en hardware moderno, pero no hay cifras publicadas.
- Parametros de generacion recomendados: temperatura 0,7, contexto 512 y parada en `<|endoftext|>` y `\nUser:`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NanoFairy110M | 110M | 512 | MIT | GGUF, safetensors | Entrenado desde cero, solo ingles, conversacional |
| SmolLM-135M (HuggingFaceTB) | 135M | 2.048 | Apache 2.0 | safetensors, GGUF | Mayor contexto y ecosistema mas amplio; no disponible en la informacion proporcionada para comparar rendimiento |
| GPT-2 small (OpenAI) | 124M | 1.024 | MIT | safetensors | Base historica; no ajustado para chat de forma nativa |
| TinyLlama-1.1B | 1.100M | 2.048 | Apache 2.0 | safetensors, GGUF | Mucho mayor, mas capaz, pero mas exigente en recursos |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Modelo de muy pequeno tamano: el autor advierte que comete errores factuales con frecuencia y no es fiable para tareas importantes.
- Ventana de contexto de solo 512 tokens: pierde el hilo en conversaciones largas y no admite documentos extensos.
- No es fiable para instrucciones complejas, generacion de codigo ni uso de herramientas.
- Solo entrenado en ingles; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Riesgo elevado de alucinacion por la limitada capacidad del modelo y el volumen de preentrenamiento (unos 2.000 millones de tokens).
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse con FineWeb, puede heredar sesgos del corpus web.
- Licencia MIT: permite uso comercial, pero el autor desaconseja expresamente confiar en el modelo para aplicaciones criticas.
- No se han publicado benchmarks ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ilogic/NanoFairy110M
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset Dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
- Dataset PersonaChat truecased: https://huggingface.co/datasets/bavard/personachat_truecased
- Ollama: https://ollama.com
- Open WebUI: https://openwebui.com
