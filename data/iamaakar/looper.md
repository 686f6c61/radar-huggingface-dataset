# iamaakar/looper

## Resumen

looper es un retrofit experimental del backbone de texto de LiquidAI/LFM3-VL-2B convertido en un transformer con bucles (looped transformer) al estilo de Inkling-2-Mini. Lo desarrolla el usuario independiente iamaakar y su objetivo no es entregar un modelo de produccion, sino validar si repetir el paso por el nucleo de la red con pesos compartidos aporta ganancias de razonamiento en matematicas dificiles frente a un ajuste fino convencional con el mismo presupuesto de parametros.

El modelo parte de los 24 bloques del backbone de LFM3-VL-2B, elimina la torre de vision y el proyector multimodal, y reorganiza la red en prelude (capas 0-5, una pasada), core (capas 6-17, dos pasadas con pesos compartidos) y coda (capas 18-23, una pasada). Sobre esa estructura se anaden modulos de bucle entrenables de 20,8 M de parametros, manteniendo congelado el modelo base. El entrenamiento se hizo sobre 4.123 ejemplos de matematicas dificiles de OpenR1-Math-220k y MATH nivel 4-5.

La relevancia es doble: por un lado documenta con rigor un resultado negativo (la perdida de validacion baja, pero la precision no mejora de forma significativa y la latencia de decodificacion se duplica); por otro, libera el checkpoint en el paso 0 sin entrenar, lo que lo convierte en una base util para reproducir o ampliar el experimento. Los pesos suman 1.749.592.832 parametros en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) sobre backbone LFM3 de 24 capas; prelude/core/coda con pesos compartidos en el core |
| Parametros totales | 1.749.592.832 |
| Parametros activos | no aplica (no es MoE); 20.791.296 parametros de bucle entrenables |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0, heredada del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone original de 24 capas se divide en tres tramos: prelude (capas 0-5, ejecutadas una vez), core (capas 6-17, ejecutadas dos veces con pesos compartidos) y coda (capas 18-23, ejecutadas una vez). Los modulos anadidos son tres: lectores entre pasadas (CrossPassReader) sobre los checkpoints de la pasada 0 en las capas 9, 13 y 17; controladores de olvido/ganancia (CrossPassController) de rango 64 sobre las entradas de operador y FFN de cada capa del core; y adaptadores PassAwareLoRALinear de rango 16 en las proyecciones del core para la pasada 1. Todo ello en FP32 y con el modelo base congelado.

El entrenamiento consistio en SFT congelado sobre 4.123 ejemplos de matematicas dificiles (2.976 de open-r1/OpenR1-Math-220k y 1.147 de MATH nivel 4-5 generados por el propio modelo), 8,11 M de tokens de completado validos, una epoca, 302 pasos de optimizador, learning rate 5e-4 con schedule coseno. Se comparo contra un control LoRA de parametros equivalentes (21,1 M en las 24 capas, una sola pasada). No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto y razonamiento matematico de varios pasos, orientado a problemas de competicion (MATH nivel 4-5, GSM8K).
- Razonamiento con cadenas largas: el checkpoint se evalua con max_new_tokens=4096 y produce respuestas de ~950 tokens de media.
- Modelo solo texto: la torre de vision y el proyector multimodal del modelo base han sido eliminados.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step tool use: no disponible.
- Capacidades multilingues: no disponible; la model card no documenta idiomas.
- Modo thinking: no disponible como funcionalidad explicita; el modelo genera razonamiento en texto plano.

## Casos de uso

- Investigacion sobre looped transformers: el checkpoint permite reproducir el experimento de retrofit y comparar el paso 0 sin entrenar (revision 0c7b774cfec0c61c4433650c8b96978a7fe6698a) con el checkpoint entrenado bajo las mismas condiciones de evaluacion.
- Baseline para estudios de eficiencia: sirve para medir el coste real de duplicar pasadas por el core (aprox. 2,5 veces menos throughput de decodificacion) frente a alternativas de ajuste fino con el mismo numero de parametros entrenables.
- Generacion de soluciones matematicas paso a paso en entornos de evaluacion controlados: con 87,1 % en GSM8K (256) y 75,6 % en MATH-500 en el modelo base, es util para construir pipelines de verificacion de razonamiento donde la latencia no es critica.
- Ajuste fino posterior sobre dominios matematicos especificos: al mantener el backbone congelado y solo 20,8 M de parametros de bucle, el coste de reentrenamiento es bajo y puede adaptarse a otros corpus de problemas con recursos modestos.
- Docencia y divulgacion: el diseno prelude/core/coda con pesos compartidos es un ejemplo didactico claro de como se implementa un transformer con bucles y de como se evalua su utilidad real.
- Pruebas de integracion con transformers 5.24.1: el wrapper replica la implementacion nativa de LFM3 y requiere trust_remote_code, por lo que es util para validar flujos de carga de modelos con codigo personalizado.

## Benchmarks y rendimiento

Evaluacion en Modal A100-40GB, decodificacion greedy, max_new_tokens=4096:

| Modelo | GSM8K (256) | Tokens medios | MATH-500 (500) | Perdida validacion (math dificil) |
|---|---|---|---|---|
| Stock LFM3-VL-2B (1 pasada) | 87,1 % | 880 | 75,6 % | 0,3097 |
| lora-openr1-v1 (control, 1 pasada) | 85,5 % | 974 | 75,6 % | 0,2421 |
| loop-openr1-v1 (2 pasadas) | 87,1 % | 953 (4,7 % truncados) | no disponible | 0,2473 |

El autor indica que la mejora de perdida de validacion no se traduce en una ganancia de precision significativa frente al modelo stock ni frente al control LoRA, y que el coste es aproximadamente el doble de latencia de decodificacion (unas 2,5 veces menos throughput).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 3,5 GB solo para pesos (1,75 B de parametros), mas overhead de activaciones y cache KV; con contexto de 4096 tokens conviene reservar 8-12 GB.
- GPU recomendadas: A100-40GB (la usada en la evaluacion del autor), H100 para mayor throughput; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes para bfloat16.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas en bfloat16; en 8 GB requeriria cuantizacion, que no esta documentada para este checkpoint.
- Opciones de despliegue: transformers 5.24.1 con trust_remote_code=True (unica via documentada). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el codigo personalizado del wrapper complica su integracion en esos motores.
- Latencia y throughput: el autor reporta aproximadamente 2,5 veces menos throughput de decodificacion que la version de una pasada; no se publican tokens por segundo absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| looper (loop-openr1-v1) | 1,75 B (20,8 M entrenables) | no disponible | 87,1 % | no disponible | LFM Open License v1.0 | Hugging Face, 358 descargas |
| LiquidAI/LFM3-VL-2B (stock) | ~2 B (con vision) | no disponible | 87,1 % | 75,6 % | LFM Open License v1.0 | Hugging Face, modelo base |
| lora-openr1-v1 (control del autor) | 1,75 B (21,1 M entrenables) | no disponible | 85,5 % | 75,6 % | no disponible | no disponible como repo independiente |

## Limitaciones y advertencias

- Resultado negativo documentado: la mejora de cross-entropy en validacion no se traduce en precision superior frente al modelo stock ni frente al control LoRA, con el doble de latencia de decodificacion.
- El checkpoint es solo texto; se ha eliminado la torre de vision y el proyector multimodal del modelo base, por lo que no puede procesar imagenes.
- Un 4,7 % de las generaciones en GSM8K se truncan con max_new_tokens=4096, lo que indica tendencia a cadenas de razonamiento largas.
- Requiere transformers 5.24.1 exacto y trust_remote_code=True; versiones distintas pueden romper la carga.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingue; no hay evaluacion de seguridad ni de alucinacion.
- Licencia LFM Open License v1.0: es necesario revisar los terminos del fichero LICENSE del repo antes de cualquier uso comercial, ya que impone condiciones heredadas del modelo base.
- Modelo de investigacion con 0 likes y 358 descargas: no hay garantia de mantenimiento ni de soporte por parte del autor.
- No se han publicado resultados de benchmarks para MATH-500 en la variante loop-openr1-v1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamaakar/looper
- Checkpoint paso 0 sin entrenar: https://huggingface.co/iamaakar/looper/tree/0c7b774cfec0c61c4433650c8b96978a7fe6698a
- Codigo y write-up del experimento: https://github.com/aakar-mutha/looper
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
