# DZER-Studios/Vexion-Image

## Resumen

Vexion-Image es un modelo experimental de generacion de imagen autoregresiva (text-to-image e image-to-image) desarrollado por DZER-Studios, disenado para entrenar e inferir en una unica GPU de consumo con 16 GB de VRAM. Combina un transformer causal decoder-only con 2D-RoPE, un autoencoder de compresion profunda (DC-AE) que reduce la imagen 32x en el espacio latente y una cabeza de prediccion continua basada en flow matching (FlowHead), evitando la cuantizacion discreta tipo VQGAN.

El proyecto se encuentra en estado de investigacion activa: la model card indica explicitamente que el codigo de entrenamiento y los checkpoints publicos se subiran al repositorio cuando se valide la primera ejecucion de entrenamiento a gran escala (mas de 1.000 imagenes). Los unicos resultados reportados provienen de un benchmark de escalado de capacidad realizado sobre un conjunto de prueba de solo 26 imagenes durante 10.000 pasos.

Su relevancia actual es limitada pero conceptual: propone una arquitectura unificada T2I/I2I que opera a 1080p con secuencias latentes cortas (en torno a 2.040 vectores latentes por fotograma de 1920x1088), lo que permite mantener el uso de VRAM por debajo de 16 GB sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only + DC-AE + FlowHead (flow matching) |
| Parametros totales | ~55M (variante Tiny, hidden_size 512) / ~1,3 horas de entrenamiento; variante Medium con hidden_size 1024 (parametros exactos no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (max_position_embeddings) |
| Tipos de cuantizacion | BF16 (tag del repositorio); no se documentan otras |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (custom_code, architecture VexionImageModel); no se menciona GGUF ni safetensors |

## Arquitectura y entrenamiento

Vexion-Image emplea cuatro componentes principales. Primero, un DC-AE (Deep Compression Autoencoder, modelo `mit-han-lab/dc-ae-f32c32-sana-1.0-diffusers`) que comprime la imagen espacialmente 32x a latentes continuos de dimension 32; un fotograma de 1920x1088 se convierte en aproximadamente 2.040 vectores latentes, unos 2.050-2.090 tokens incluyendo el prompt de texto. Segundo, un transformer causal decoder-only con soporte de KV-cache y 2D-RoPE, que codifica coordenadas espaciales (X, Y) explicitas para cada parche latente. Tercero, una FlowHead de 4 capas (flow_mlp_dim 1024) que predice vectores latentes continuos mediante flow matching en lugar de una softmax sobre vocabulario discreto, eliminando artefactos de cuantizacion. Cuarto, optimizaciones de VRAM: latentes DC-AE precacheados (el encoder se descarga durante el entrenamiento) y gradient checkpointing.

El entrenamiento se estandariza alrededor de 1080p, con cada imagen emparejada a una descripcion en lenguaje natural en archivos `.txt`. La estrategia de prompts es deliberadamente anti-plantilla: mezcla descripciones humanas manuales para escenas simples con descripciones conversacionales asistidas por IA para fotogramas complejos, con el objetivo de evitar que el modelo falle ante prompts humanos casuales. No se documenta el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El benchmark de escalado compara dos configuraciones (hidden_size 512 con 8 capas y 8 cabezas, ~55M de parametros; hidden_size 1024 con 20 capas y 16 cabezas) entrenadas sobre el mismo conjunto de 26 imagenes durante 10.000 pasos en una RTX 4060 Ti de 16 GB.

## Capacidades

- Generacion de imagen texto-a-imagen (T2I) autoregresiva con latentes continuos.
- Edicion imagen-a-imagen (I2I) dentro del mismo archivo de modelo y formato de contexto unificado.
- Generacion a resolucion Full HD (1080p, 1920x1088) con secuencias latentes cortas.
- Soporte de KV-cache para decodificacion autoregresiva.
- Codificacion posicional espacial 2D-RoPE para coordenadas (X, Y) de cada parche latente.
- Prediccion continua de latentes mediante flow matching (FlowHead de 4 capas).
- Ejecucion 100% local y offline en hardware de consumo, sin dependencias de nube.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio.

## Casos de uso

- Generacion de imagenes 1080p en estacion de trabajo local: el modelo esta disenado para producir fotogramas Full HD en una GPU de 16 GB, util para prototipado de pipelines de imagen sin coste de API ni envio de datos a terceros.
- Edicion de imagenes con instrucciones en lenguaje natural: al soportar I2I en el mismo modelo y contexto, permite flujos de retoque o variacion de escenas manteniendo coherencia con la imagen de entrada.
- Investigacion en arquitecturas autoregresivas de imagen: sirve como banco de pruebas para comparar flow matching continuo frente a tokenizacion discreta VQGAN en tareas de generacion de imagen.
- Experimentacion con 2D-RoPE en generacion visual: util para estudiar como la codificacion posicional espacial explicita afecta la fidelidad de texturas y detalles finos a resolucion alta.
- Generacion de assets para entornos offline o air-gapped: al no requerir conexion, encaja en entornos con restricciones de privacidad donde no se pueden usar servicios de imagen en la nube.
- Docencia y formacion en modelos generativos: el tamano reducido (~55M en la variante Tiny) y el tiempo de entrenamiento inferior a una hora en una RTX 4060 Ti lo hacen adecuado para demostraciones practicas de entrenamiento e inferencia.
- Prototipado de modelos de imagen escalables: la model card menciona una futura configuracion `Vexion-Image-XL`, por lo que el codigo actual sirve de base para experimentos de escalado de capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo reporta un benchmark interno de escalado de capacidad sobre 26 imagenes y 10.000 pasos:

| Variante | hidden_size | Capas / Cabezas | Parametros aprox. | Tiempo de entrenamiento (10k pasos) |
|---|---|---|---|---|
| Vexion-Image-Tiny | 512 | 8 / 8 | ~55M | < 1,0 hora |
| Vexion-Image-Medium | 1024 | 20 / 16 | No disponible | ~1,3 horas |

Observaciones cualitativas reportadas por el autor: escalar hidden_size de 512 a 1024 produce una mejora notable en fidelidad de textura (poros de piel, vello fino en dedos, reflejos de lente, grano de plastico mate y el logotipo GoPro se reconstruyen con precision). El autor afirma que en la pantalla LCD monocroma el texto original `05` cambia a `06` y la linea superior (`1080 60 W`) muestra distorsion tipica de caracteres neuronales, lo que presenta como prueba de sintesis latente genuina y no de copia de archivo. No hay metricas cuantitativas (FID, CLIP score, etc.) publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: disenado para mantenerse por debajo de 16 GB en generacion 1080p; no se publica una cifra exacta por configuracion.
- GPU recomendadas: RTX 4060 Ti 16 GB (hardware de referencia usado en el entrenamiento y benchmark del autor).
- Cabe en GPU de consumo: si, en tarjetas con 16 GB de VRAM como la RTX 4060 Ti 16 GB; no se documenta comportamiento en tarjetas de 8 o 12 GB.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el repositorio usa `custom_code` con arquitectura `VexionImageModel` y pesos en PyTorch/BF16.
- Latencia y throughput estimados: no disponibles. Solo se reporta tiempo de entrenamiento (menos de 1 hora para la variante Tiny y aproximadamente 1,3 horas para la Medium en 10.000 pasos sobre 26 imagenes).

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos comparables. A modo orientativo, se listan alternativas de la misma categoria (generacion de imagen autoregresiva o local en hardware de consumo), aunque no se han encontrado metricas comparables en la informacion disponible:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vexion-Image (Tiny) | ~55M | 4096 tokens | Apache 2.0 | Checkpoints publicos pendientes de subida segun la model card |
| Vexion-Image (Medium) | No disponible | 4096 tokens | Apache 2.0 | Checkpoints publicos pendientes de subida segun la model card |
| Alternativas de generacion de imagen autoregresiva | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Estado experimental: la model card indica que el codigo de entrenamiento y los checkpoints publicos se subiran cuando se valide la primera ejecucion de entrenamiento a gran escala (mas de 1.000 imagenes); el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- Entrenamiento limitado: el benchmark reportado se realizo sobre solo 26 imagenes y 10.000 pasos, por lo que la calidad de generacion general no esta validada.
- Riesgo de alucinacion visual y artefactos: el propio autor documenta distorsion de caracteres en texto generado y una costura de rejilla latente visible, lo que indica que el modelo no reproduce texto ni detalles finos de forma fiable.
- Sesgos conocidos: no disponibles; no se documenta composicion del dataset ni analisis de sesgos.
- Limitaciones de idioma: no se especifican idiomas soportados; la estrategia de captions se describe en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende del DC-AE `mit-han-lab/dc-ae-f32c32-sana-1.0-diffusers`, cuyos terminos deben verificarse por separado.
- Caveats para produccion: el uso de `custom_code` implica que la carga del modelo requiere codigo personalizado y confianza en el repositorio del autor; no hay soporte documentado en frameworks de despliegue estandar.
- No se documentan capacidades de texto, codigo, matematicas ni tool calling; el modelo es exclusivamente de imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DZER-Studios/Vexion-Image
- DC-AE de referencia: https://huggingface.co/mit-han-lab/dc-ae-f32c32-sana-1.0-diffusers
