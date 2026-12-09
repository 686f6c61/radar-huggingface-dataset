# i-good-ai/I.Good-1.4-brut

## Resumen

I.Good-1.4-brut es un modelo de lenguaje de pequeno tamano (SLM) en ruso, desarrollado por i-good-ai, especializado en dialogos conversacionales cortos de caracter cotidiano. Se trata de una rama afinada mediante SFT (supervised fine-tuning) sobre el modelo base I.Good-1.4-mini, y su proposito no es competir con asistentes generalistas, sino ofrecer una pieza compacta para experimentacion y despliegue local en conversaciones breves en ruso.

Arquitectonicamente es un decoder estilo Llama con 16 capas, hidden size de 384, 6 cabezas de atencion (y 6 KV heads) y FFN de 1024. El modelo declara aproximadamente 34,6 millones de parametros unicos, aunque el fichero safetensors contiene 40.907.136 parametros totales (la diferencia corresponde a embeddings y pesos no compartidos). Su ventana de contexto es de solo 1024 tokens y emplea un tokenizador BPE de 16.384 entradas.

Su relevancia actual es limitada pero concreta: demuestra que es posible entrenar y distribuir un modelo conversacional funcional en un idioma minoritario como el ruso con un coste de computo minimo, publicando pesos en safetensors, PyTorch y GGUF (F16, Q8_0, Q4_K_M), lo que lo hace ejecutable en CPU y en hardware de gama baja. La licencia Apache-2.0 facilita su reutilizacion y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (transformer) |
| Parametros totales | 40.907.136 (safetensors); ~34,6 M unicos declarados por el autor |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF); pesos originales en FP32 |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, PyTorch (.pt), GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de tipo Llama con 16 capas, hidden size 384, 6 cabezas de atencion y 6 KV heads (sin GQA, ya que coinciden), FFN de 1024 y tokenizador BPE de 16.384 tokens. Los tokens especiales de chat son etiquetas user, assistant y endoftext, con un chat template en formato Jinja. El contexto maximo es de 1024 tokens, por lo que la historia de conversacion se trunca.

El entrenamiento consistio en un SFT sobre el modelo base I.Good-1.4-mini, con un mix de 43.514 pares unicos: 20.000 dialogos y replicas cortas, 300 saludos e intercambios breves y 25.000 ejemplos de aritmetica. Se entrenaron 2 epocas con perdida calculada solo sobre los tokens del asistente (assistant-only loss), alcanzando una mejor validation loss de 3,8362. Los datos fueron deduplicados para evitar pares user/assistant repetidos. No se menciona RLHF, DPO ni tecnicas de alignment o safety tuning.

## Capacidades

- Generacion de texto conversacional corto en ruso, orientado a dialogos cotidianos.
- Estilo coloquial, en ocasiones brusco o descortes, segun declara el autor.
- Saludos, presentaciones y respuestas breves de tipo domestico.
- Generacion simple de continuaciones de texto.
- Soporte de chat mediante plantilla Jinja y tokens especiales de rol.
- Compatibilidad con endpoints OpenAI (tag endpoints_compatible) y con llama-server para /v1/chat/completions.
- No dispone de tool calling nativo, ni de modo thinking, ni de vision, ni de audio.
- Razonamiento multi-paso, matematicas fiables y conocimiento factual: no soportados de forma fiable.

## Casos de uso

- Prototipado de chatbots conversacionales en ruso: el modelo permite montar un asistente de charla breve con llama-server y la API compatible con OpenAI, sin necesidad de GPU dedicada.
- Experimentacion academica con SLM: util para estudiar el comportamiento de modelos de menos de 50 M de parametros en tareas de dialogo y para comparar estrategias de SFT y cuantizacion.
- Generacion de respuestas de relleno en demos y entornos de prueba: su bajo coste permite ejecutarlo en CPU para validar pipelines de inferencia antes de escalar a modelos mayores.
- Educacion y divulgacion: sirve como ejemplo didactico de arquitectura Llama minima, formato de chat y publicacion de pesos en safetensors y GGUF.
- Despliegue en dispositivos con recursos muy limitados: con Q4_K_M (~30,5 MB) cabe en entornos embebidos o contenedores pequenos para tareas de generacion de texto muy acotadas.
- Base para fine-tuning posterior en dominios rusos especificos: al ser Apache-2.0 y de tamano reducido, es un punto de partida economico para ajustes con datos propios de nicho.
- Generacion de variantes de saludos y respuestas cotidianas para sistemas de entretenimiento o juegos de texto en ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta una mejor validation loss de 3,8362 durante el SFT y advierte explicitamente que el modelo no es lider en benchmarks ni tiene razonamiento solido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (~156 MB de pesos); aproximadamente 80 MB en F16, 43 MB en Q8_0 y 31 MB en Q4_K_M.
- GPU recomendadas: cualquier GPU consumer moderna es sobredimensionada; funciona en CPU sin problema. Una RTX 4090 o A100 no aportan ventaja significativa frente a CPU para este tamano.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, integradas) e incluso en Raspberry Pi y dispositivos embebidos con la cuantizacion Q4_K_M.
- Opciones de despliegue: Transformers (PyTorch/FP32), llama.cpp (llama-cli, llama-server), y cualquier runtime compatible con GGUF. No se menciona soporte verificado de vLLM, TGI u Ollama, aunque Ollama podria importar el GGUF.
- Latencia y throughput: no disponibles. Por el tamano, se espera generacion en tiempo real incluso en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| I.Good-1.4-brut | ~40,9 M totales | 1024 | Ruso | Apache-2.0 | SLM conversacional ruso, sin benchmarks publicados |
| SmolLM-135M (HuggingFace) | 135 M | 2048 | Ingles (multilingue limitado) | Apache-2.0 | Mayor tamano y contexto, pero no especializado en ruso |
| Qwen2.5-0.5B | 494 M | 32.768 | Multilingue | Apache-2.0 | Mucho mayor capacidad y contexto, coste superior |
| TinyLlama-1.1B | 1,1 B | 2048 | Ingles | Apache-2.0 | Mayor tamano y calidad general, no orientado a ruso coloquial |

La comparacion es aproximada: no existen resultados de benchmarks publicados para I.Good-1.4-brut que permitan una confrontacion cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Aritmetica no fiable: el propio autor advierte que puede producir respuestas plausibles pero incorrectas; recomienda usar calculadora o tool calling externo.
- Conocimiento factual no fiable: no debe emplearse como fuente de referencia.
- Razonamiento largo e instrucciones complejas: rendimiento deficiente.
- Contexto muy limitado (1024 tokens): la historia de conversacion se trunca y no admite documentos largos.
- Ausencia de alignment y safety tuning: las respuestas pueden ser bruscas, descorteses o inapropiadas.
- Sin garantia de correccion en ambitos legales, medicos, financieros u otros criticos.
- Unicamente ruso: no soporta castellano ni otros idiomas de forma fiable.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias de ningun tipo; conviene evaluar el modelo en el dominio concreto antes de produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/i-good-ai/I.Good-1.4-brut
- Modelo base: I.Good-1.4-mini (referenciado en la model card, sin URL directa disponible)
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales.
