# boldbug1/nanostories

## Resumen

NanoStories es un modelo de lenguaje de tipo GPT decoder-only desarrollado por el usuario boldbug1 y publicado en Hugging Face. Con aproximadamente 16 millones de parametros, se ha entrenado desde cero sobre el dataset TinyStories y posteriormente se ha ajustado mediante supervisión (SFT) para generar historias cortas de estilo infantil a partir de indicaciones tematicas. Su proposito es servir como proyecto educativo y experimental ejecutable en hardware de consumo, no como un modelo de proposito general.

La arquitectura es un transformer decoder-only compacto de 8 bloques, con embeddings de 384 dimensiones, 6 cabezas de atencion con RoPE y normalizacion RMSNorm pre-norm. Emplea un tokenizador BPE a nivel de byte con vocabulario de 4096 tokens y una ventana de contexto de 512 tokens. El repositorio ocupa aproximadamente 0,1 GB y los pesos se distribuyen en formato PyTorch (.pth).

Su relevancia es acotada: resulta util para estudiar el ciclo completo de entrenamiento y ajuste de un modelo pequeno, para experimentar con tecnicas de generacion en entornos con recursos limitados y como banco de pruebas docente. No compite con modelos de gran escala en razonamiento, codigo o capacidades multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT), 8 bloques, atencion con RoPE, RMSNorm pre-norm |
| Parametros totales | ~16 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos distribuidos en .pth; cuantizacion no documentada) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pth, checkpoint `finetuned_checkpoint.pth`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas con `n_head = 6` y `head_dim = 64`, dimension de embedding 384 y capa feed-forward de 1536 unidades con activacion GELU. Usa RoPE para codificacion posicional, RMSNorm en pre-norm y atencion implementada con `F.scaled_dot_product_attention`. Los pesos del embedding de tokens y de la cabeza de lenguaje estan compartidos (weight tying) y las capas lineales no tienen sesgo. El tokenizador es un BPE a nivel de byte con vocabulario de 4096 tokens incluido en `tokenizer.json`.

El preentrenamiento se realizo desde cero sobre 100 MB del split `train` de `roneneldan/TinyStories`, con precision mixta en bfloat16, warmup lineal con decaimiento coseno del learning rate, recorte de gradiente y almacenamiento en fragmentos binarios mediante `np.memmap`. Posteriormente se aplico un ajuste supervisado sobre pares de la forma `User: ... \nAssistant: ...<|endoftext|>` con mascara de perdida `-100` sobre prompt y padding, de modo que el modelo aprende a responder a indicaciones tematicas y a detenerse con el token de fin de texto. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto narrativo corto en ingles, orientado a historias de estilo infantil.
- Respuesta a indicaciones tematicas del tipo "I want to hear a story about a lion and a rabbit".
- Detencion controlada de la generacion mediante el token `<|endoftext|>` aprendido en el ajuste supervisado.
- Ejecucion interactiva mediante el script `generate.py` incluido en el repositorio.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Docencia y aprendizaje: permite recorrer de principio a fin el pipeline de preentrenamiento y SFT de un transformer, con scripts de entrenamiento y ajuste incluidos en el repositorio.
- Generacion de cuentos infantiles: dado un tema sencillo, produce historias breves coherentes con la distribucion de TinyStories, apropiadas para prototipos de aplicaciones de lectura infantil.
- Pruebas de infraestructura de inferencia: su tamano (~16M parametros) permite validar pipelines de generacion, tokenizacion y empaquetado en entornos con recursos minimos antes de migrar a modelos mayores.
- Experimentacion con tokenizadores: el vocabulario reducido de 4096 tokens y el BPE a nivel de byte facilitan estudios comparativos sobre eficiencia de tokenizacion en corpus pequenos.
- Generacion de datos sinteticos de baja complejidad: util para crear corpus de historias cortas en ingles destinados a pruebas de sistemas de filtrado o clasificacion.
- Demostraciones educativas en hardware de consumo: se ejecuta en CPU o en GPU de gama baja, lo que permite talleres y sesiones practicas sin infraestructura especializada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (bfloat16), dado el tamano de ~16M parametros.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, incluidas GTX 1050, GTX 1650, RTX 3050 y modelos inferiores; tambien funciona en CPU.
- Opciones de despliegue: inferencia nativa con PyTorch mediante los scripts `model.py` y `generate.py` del repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| NanoStories | ~16M | 512 | en | MIT | PyTorch (.pth) |
| TinyStories baseline (referencia del dataset) | del orden de 1M-33M segun variante | no disponible | en | no disponible | no disponible |
| GPT-2 small | 124M | 1024 | en | MIT | safetensors, PyTorch |
| SmolLM-135M | 135M | 2048 | en y otros | Apache 2.0 | safetensors, GGUF |

La comparacion con TinyStories baseline se ofrece solo como referencia de categoria, ya que no se dispone de especificaciones detalladas en la informacion proporcionada. Frente a GPT-2 small y SmolLM-135M, NanoStories es entre 8 y 10 veces menor en parametros y con contexto mas reducido, lo que limita su uso a tareas narrativas simples.

## Limitaciones y advertencias

- Capacidad muy reducida (~16M parametros): funciona bien solo con historias cortas y simples cercanas a la distribucion de TinyStories.
- Indicaciones fuera de distribucion: tramas complejas, restricciones multi-paso o temas ausentes en TinyStories tienden a producir plantillas genericas de historia.
- Riesgo de alucinacion y de incoherencia narrativa en prompts largos o no habituales.
- Contexto limitado a 512 tokens, insuficiente para conversaciones multi-turno extensas o documentos largos.
- Solo ingles; no se documenta soporte de otros idiomas.
- No dispone de tool calling, agentes ni razonamiento multi-paso, por lo que no es apto para automatizacion de tareas.
- Licencia MIT: permite uso comercial y modificacion, pero el autor lo declara como proyecto educativo y experimental; no se ofrecen garantias de calidad en produccion.
- Pesos en formato PyTorch (.pth) sin versiones GGUF ni safetensors documentadas, lo que limita su integracion directa con herramientas de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/boldbug1/nanostories
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
