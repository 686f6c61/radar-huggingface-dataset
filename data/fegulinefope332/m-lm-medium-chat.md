# FegulineFope332/m-lm-medium-chat

## Resumen

m-lm-medium-chat es un transformer decoder-only de 98 millones de parametros entrenado desde cero con `lm`, una implementacion propia en Rust sobre el framework Burn. Lo desarrolla el usuario FegulineFope332 y se publica bajo licencia MIT en Hugging Face. El modelo sigue la estela de GPT clasico: 12 capas, anchura 768, 12 cabezas de atencion, vocabulario BPE de 8.192 tokens y embeddings no atados, con una ventana de contexto de solo 512 tokens. El entrenamiento combina un preentrenamiento sobre texto de FineWeb-Edu con 3.000 pasos de ajuste conversacional (loss calculada unicamente sobre las respuestas del asistente).

El interes del proyecto es mas pedagogico y de infraestructura que de rendimiento: demuestra un pipeline completo de entrenamiento e inferencia de un LM en Rust, con checkpoint en formato Burn (`model.bin`), `meta.json` y `tokenizer.json`, y utilidades de linea de comandos (`lm chat --checkpoint DIR`, `lm serve DIR --device cpu`). No hay pesos en safetensors ni GGUF, ni publicacion en frameworks de inferencia habituales.

Sus propias limitaciones declaradas son explicitas: modelo pequeno, propenso a inventar hechos y a perder el hilo en conversaciones largas, y no apto para tareas que requieran respuestas correctas. Las perdidas en held-out en el paso publicado son 3,27 nats/token en texto y 2,08 nats/token en chat. No hay datos de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT), 12 capas, anchura 768, 12 cabezas, MLP con GELU, LayerNorm, embeddings no atados |
| Parametros totales | 98 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (checkpoint en formato Burn; no se documentan variantes cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | Burn record (`model.bin`) + `meta.json` + `tokenizer.json`; sin safetensors ni GGUF |
| Vocabulario | BPE de 8.192 tokens |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only convencional de estilo GPT: 12 bloques con atencion multi-cabeza de 12 cabezas sobre una anchura de 768, capas feed-forward con activacion GELU y normalizacion LayerNorm. Usa embeddings de entrada y de salida no atados y una ventana de contexto fija de 512 tokens, con un tokenizador BPE propio de 8.192 tokens. La implementacion corre sobre Burn, el framework de tensores y entrenamiento escrito en Rust, y el checkpoint se serializa como registro nativo de Burn en lugar de los formatos habituales del ecosistema Python.

El entrenamiento tiene dos fases: preentrenamiento sobre texto de FineWeb-Edu y despues 3.000 pasos de ajuste conversacional con la perdida calculada solo sobre los tokens de las respuestas del asistente. No se documentan en la informacion disponible el numero total de tokens de preentrenamiento, la composicion exacta del dataset de chat, ni si hubo RLHF o DPO. La plantilla de chat es `<|system|>…<|end|><|user|>…<|end|><|assistant|>…<|end|>`. Las perdidas held-out reportadas en el paso publicado son 3,27 nats/token en texto y 2,08 nats/token en chat.

## Capacidades

- Generacion de texto en ingles y conversacion multi-turno basica siguiendo la plantilla de chat del autor.
- Respuesta a instrucciones de sistema y usuario mediante los tokens especiales `<|system|>`, `<|user|>` y `<|assistant|>`.
- Inferencia local en CPU a traves de `lm serve DIR --device cpu`, sin dependencia de GPU.
- Carga e interaccion por linea de comandos con `lm chat --checkpoint DIR`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue: solo ingles.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Prototipado de pipelines de LM en Rust: sirve para validar de extremo a extremo un flujo de tokenizacion, entrenamiento, serializacion de checkpoint e inferencia usando Burn, sin salir del ecosistema Rust.
- Pruebas de integracion en aplicaciones Rust: al exponerse con `lm serve` en CPU, puede actuar como backend de un servicio de chat de juguete para tests de integracion y de contrato, sin coste de GPU.
- Educacion y divulgacion: su tamano de 98M y su configuracion GPT clasica lo hacen util para explicar el funcionamiento interno de un transformer decoder-only y las fases de preentrenamiento y ajuste conversacional.
- Generacion de texto creativo sin requisitos de exactitud: borradores, variaciones de frases o texto de relleno en ingles donde el riesgo de alucinacion no sea critico.
- Evaluacion de tecnicas de ajuste conversacional: la perdida solo sobre respuestas del asistente y la plantilla con tokens especiales permiten experimentar con recetas de chat tuning a baja escala.
- Referencia para comparativas de eficiencia: permite medir latencia y throughput en CPU de un modelo de 98M con contexto de 512 tokens como linea base frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son las perdidas held-out del autor: 3,27 nats/token en texto y 2,08 nats/token en chat en el paso liberado.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 98M parametros; en precision completa (fp32) ocupa aproximadamente 0,4 GB de pesos, cifra coherente con el tamano del repo. En fp16 o bf16 serian unos 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; el modelo esta pensado para ejecutarse en CPU.
- Cabe holgadamente en GPU consumer y en CPU: el autor documenta `lm serve DIR --device cpu`.
- Opciones de despliegue: exclusivamente el runtime `lm` del propio autor sobre Burn (comandos `lm chat` y `lm serve`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no publicarse pesos en safetensors ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| m-lm-medium-chat | 98M | 512 | MIT | Burn (`model.bin`) | Hugging Face, runtime propio en Rust |
| GPT-2 small | 124M | 1.024 | MIT | safetensors, GGUF | Amplia en ecosistema Python y llama.cpp |
| GPT-2 medium | 355M | 1.024 | MIT | safetensors, GGUF | Amplia en ecosistema Python y llama.cpp |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | safetensors, GGUF | Amplia en transformers, llama.cpp y Ollama |

La comparativa se limita a tamano y disponibilidad: no hay benchmarks publicados de m-lm-medium-chat que permitan contrastar calidad. Frente a GPT-2 small y SmolLM-135M, la diferencia practica esta en el ecosistema (Burn/Rust frente a transformers/llama.cpp) y en la ventana de contexto, mas corta en este modelo (512 frente a 1.024-2.048 tokens).

## Limitaciones y advertencias

- El propio autor advierte que el modelo inventa hechos y no debe usarse para nada que requiera respuestas correctas.
- Pierde el hilo en conversaciones largas; el contexto esta limitado a 512 tokens.
- Solo soporta ingles, segun la etiqueta de idioma de la model card.
- Modelo de 98M parametros: capacidad de razonamiento, conocimiento factual y codigo muy limitados.
- No hay datos publicados de sesgos; al entrenarse sobre FineWeb-Edu cabe esperar los sesgos del corpus, no evaluados.
- Riesgo alto de alucinacion en cualquier consulta factual.
- La licencia MIT permite uso comercial, pero la falta de benchmarks y las limitaciones declaradas desaconsejan produccion.
- No hay pesos en formatos estandar (safetensors, GGUF), lo que ata el despliegue al runtime `lm` sobre Burn y complica la integracion con herramientas habituales.
- Repositorio sin descargas ni likes y con fecha de creacion posterior a la actual: tratar la madurez y el mantenimiento como no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/FegulineFope332/m-lm-medium-chat
- Repositorio del runtime `lm` (Rust, Burn): no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible
- Demo: no disponible
