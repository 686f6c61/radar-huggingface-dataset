# Naru874/mini-gpt-indonesia

## Resumen

Mini-GPT Indonesia es un modelo de lenguaje de tipo decoder-only Transformer desarrollado por el usuario Naru874, presentado como un ejercicio de construccion integra desde cero ("from scratch") sin depender de PyTorch ni TensorFlow. La implementacion emplea un motor de autograd escrito en Python puro y un acelerador de operaciones matriciales en Rust (compilado como cdylib nativo para ARM64), con los pesos almacenados en formato Safetensors en precision F32. El modelo esta orientado exclusivamente al idioma indonesio y se distribuye bajo licencia MIT.

Con tan solo 453.444 parametros, una dimension de modelo de 96, tres capas y una ventana de contexto de 128 tokens, se trata de un modelo de escala educativa, no de un asistente de proposito general. Su relevancia no reside en el rendimiento bruto sino en su valor didactico y de referencia: permite inspeccionar de forma completa un pipeline moderno de LLM (tokenizador BPE a nivel de byte, RoPE, SwiGLU, RMSNorm con pre-norm, atencion causal multi-cabeza y KV cache) en un codigo compacto y auditable.

El modelo se publica como proyecto de aprendizaje y experimentacion sobre un conjunto de datos de conversacion en indonesio de escala reducida. No debe confundirse con un modelo de conocimiento general: su utilidad practica esta acotada al dominio conversacional con el que fue entrenado y a tareas de ensenanza o investigacion sobre arquitecturas Transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only Transformer (denominada "modern_rope_swiglu") |
| Parametros totales | 453.444 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens (max_seq_len) |
| Tipos de cuantizacion | No disponible; pesos publicados en F32 |
| Idiomas soportados | Indonesio (id) |
| Licencia | MIT |
| Formato de pesos | Safetensors (F32, con metadatos de config y vocabulario embebidos) |
| Dimension del modelo (d_model) | 96 |
| Numero de capas | 3 |
| Cabezas de atencion | 4 (atencion causal multi-cabeza con RoPE) |
| Feed-forward | SwiGLU (ff_mult = 2) |
| Normalizacion | RMSNorm (pre-norm) |
| Tokenizador | Byte-level BPE, vocab_size = 900, sin tokens desconocidos |
| Libreria | custom (implementacion propia) |

## Arquitectura y entrenamiento

La arquitectura es un Transformer decoder-only con las innovaciones habituales de los modelos modernos trasladadas a escala minima: embeddings posicionales rotatorios (RoPE) en lugar de posicionales aprendidos, capa feed-forward con activacion SwiGLU y factor de expansion 2, normalizacion RMSNorm aplicada en configuracion pre-norm y atencion causal multi-cabeza con 4 cabezas sobre una dimension de 96. El tokenizador es un BPE a nivel de byte con vocabulario de 900 entradas, disenado para no producir tokens desconocidos en indonesio. La inferencia incorpora KV cache mediante las funciones `forward_step` y `generate_stream`, lo que permite generacion por streaming.

El entrenamiento se realizo con un motor de autograd propio en Python y un backend de aceleracion en Rust multi-core que implementa matmul, atencion causal, el optimizador Adam y el bucle de entrenamiento paralelo. Los pesos se serializan en Safetensors F32 con la configuracion y el vocabulario embebidos como metadatos. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO; la model card solo indica que se uso un dataset de conversacion en indonesio de escala pequena. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en indonesio dentro del dominio de charla con el que fue entrenado.
- Razonamiento basico y continuacion de texto a muy corta distancia (contexto de 128 tokens).
- Generacion por streaming gracias al KV cache (`generate_stream`), adecuada para interfaces de chat en terminal o web.
- Interfaz de chat CLI (`chat_ai.py`) y servidor web local con streaming SSE y funcion "ensenar a la IA" (`web_chat.py`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al indonesio; no se documenta soporte de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Entrenamiento incremental desde la interfaz web mediante la funcion de ensenanza integrada.

## Casos de uso

- Material didactico para cursos de LLM: el repositorio expone de forma completa tokenizador BPE, RoPE, SwiGLU, RMSNorm, KV cache y autograd en un codigo pequeno, lo que permite recorrer el pipeline entero en una sesion practica.
- Prototipado de interfaces de chat: los scripts `chat_ai.py` y `web_chat.py` sirven como base para construir demos de chat con streaming SSE sin dependencias de frameworks pesados.
- Experimentacion con entrenamiento desde cero: el backend Rust y el trainer permiten reproducir el ciclo completo de entrenamiento en hardware modesto y medir el efecto de cambios en arquitectura o tokenizador.
- Pruebas de integracion de Safetensors y metadatos embebidos: util para validar flujos de carga de checkpoints que incluyen config y vocabulario en el propio fichero.
- Demostracion de inferencia con KV cache: sirve para ilustrar el coste y los beneficios del cache en generacion autoregresiva a escala controlada.
- Base para un chatbot de dominio acotado en indonesio: tras un ajuste fino con datos propios, puede emplearse en respuestas breves dentro de un dominio muy restringido, siempre con expectativas limitadas por sus 453 mil parametros.
- Referencia para comparativas de eficiencia: util para medir throughput de implementaciones propias frente a librerias establecidas en un modelo de juguete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en F32 (453.444 parametros x 4 bytes ≈ 1,8 MB de pesos, mas overhead de activaciones y KV cache); cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU con soporte de operaciones basicas es suficiente. El cuello de botella real es el motor de autograd en Python, no el hardware.
- Cabe en GPU consumer: si, en cualquier modelo (RTX 3060, RTX 4090, etc.), aunque no es necesario.
- Opciones de despliegue: scripts propios (`chat_ai.py`, `web_chat.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato custom lo hace improbable sin conversion.
- Aceleracion: compilacion opcional del backend Rust con `cargo build --release` para entrenamiento e inferencia mas rapidos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Mini-GPT Indonesia (Naru874) | 453.444 | 128 | MIT | From scratch, educativo, indonesio |
| GPT-2 small (OpenAI) | 124 M | 1024 | MIT | Transformer decoder-only, ingles |
| TinyLlama (Zhang et al.) | 1,1 B | 2048 | Apache 2.0 | LLM compacto, multilingue |
| SmolLM-135M (HuggingFace) | 135 M | 2048 | Apache 2.0 | LLM compacto, multilingue |

La comparativa es meramente orientativa: Mini-GPT Indonesia esta dos o tres ordenes de magnitud por debajo en parametros y contexto que los modelos compactos de referencia, y su proposito es educativo, no de produccion. No se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- Escala muy reducida: con 453 mil parametros y 3 capas, la capacidad de conocimiento general y de razonamiento es practicamente nula.
- Contexto de solo 128 tokens, insuficiente para conversaciones multi-turno extensas o documentos.
- Entrenado sobre un dataset de conversacion en indonesio de escala pequena; el dominio cubierto es limitado y no se documenta su composicion.
- Riesgo alto de alucinacion y de respuestas incoherentes fuera del dominio de entrenamiento.
- Solo idioma indonesio; no se garantiza comportamiento correcto en castellano ni en otros idiomas.
- No soporta tool calling, agentes, vision ni audio.
- Licencia MIT: permite uso comercial, pero el modelo no esta pensado ni validado para produccion.
- La implementacion custom (autograd en Python, sin PyTorch/TensorFlow) puede presentar problemas de rendimiento y de compatibilidad con herramientas del ecosistema.
- No se documentan sesgos especificos, pero al entrenarse con datos conversacionales no filtrados puede reproducir sesgos presentes en ellos.
- La fecha de creacion del repositorio (2026-12-12) es posterior a la de esta ficha; conviene verificar la vigencia del contenido antes de reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Naru874/mini-gpt-indonesia
- Repositorio del modelo (clonable): https://huggingface.co/Naru874/mini-gpt-indonesia
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
