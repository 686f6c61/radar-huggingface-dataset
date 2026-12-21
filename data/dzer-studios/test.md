# DZER-Studios/Test

## Resumen

Vexion-Image es un modelo experimental de generacion de imagenes texto-a-imagen (T2I) e imagen-a-imagen (I2I) de tipo autorregresivo, desarrollado por DZER-Studios. Su propuesta principal es ejecutar todo el pipeline (desde el cacheo de latentes hasta la inferencia) de forma 100 % local en una unica GPU de consumo con 16 GB de VRAM, sin dependencias de nube. El repositorio corresponde a un estado de investigacion activa: la model card indica que el codigo de entrenamiento y los checkpoints publicos se subiran cuando se valide la primera ejecucion completa a gran escala (mas de 1000 imagenes).

La arquitectura combina un transformer causal decoder-only con RoPE 2D, un autoencoder de compresion profunda DC-AE (factor espacial 32x) y una cabeza de flow matching de 4 capas denominada FlowHead, que predice latentes continuos en lugar de tokens discretos. Con esta combinacion, una imagen de 1920x1088 se reduce a unos 2040 vectores latentes (aproximadamente 2050-2090 tokens incluyendo el prompt). La model card documenta dos configuraciones de capacidad: Tiny (hidden_size 512, 8 capas, ~55M de parametros) y Medium (hidden_size 1024, 20 capas, ~1,3 horas de entrenamiento frente a menos de 1 hora para Tiny, ambos con 10 000 pasos sobre una RTX 4060 Ti de 16 GB).

La relevancia actual del modelo es fundamentalmente metodologica: demuestra que un enfoque autorregresivo con latentes continuos de alta compresion puede mantener longitudes de secuencia cortas y caber en hardware de consumo, a costa de un entrenamiento todavia muy limitado (conjunto de prueba de 26 imagenes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only autorregresivo + RoPE 2D + FlowHead (flow matching, 4 capas) + DC-AE (compresion espacial 32x) |
| Parametros totales | ~55M (variante Tiny, hidden_size 512); variante Medium con hidden_size 1024 (parametros totales no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (max_position_embeddings) |
| Tipos de cuantizacion | BF16 (formato de entrenamiento/publicacion); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (BF16), con custom_code; no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only con soporte de KV-cache. Cada parche latente recibe una codificacion posicional explicita (X, Y) mediante RoPE 2D, lo que permite manejar la estructura espacial de la imagen sin aplanarla en una secuencia 1D. La salida no pasa por una capa softmax de vocabulario discreto: una FlowHead de 4 capas con dimension MLP de 1024 predice directamente vectores latentes continuos mediante flow matching, lo que elimina artefactos de cuantizacion propios de los enfoques VQGAN. El DC-AE utilizado es `mit-han-lab/dc-ae-f32c32-sana-1.0-diffusers` con factor de escala 0.41407 y latent_dim 32; el encoder se descarga de memoria durante el entrenamiento porque los latentes se precalculan.

El entrenamiento documentado es muy reducido: dos configuraciones (hidden_size 512 y 1024) entrenadas sobre el mismo conjunto de prueba de 26 imagenes durante 10 000 pasos (3000 iniciales + 7000 de continuacion) en una RTX 4060 Ti de 16 GB, con gradient checkpointing. Las captions se emparejan como ficheros `.txt` por imagen y se mezclan deliberadamente descripciones humanas manuales para escenas simples con descripciones asistidas por IA de estilo conversacional para escenas complejas, con el objetivo de evitar el sobreajuste a captions sinteticas hiperestructuradas. No se documenta RLHF, DPO ni datos de preferencias. El vocabulario es de 32 000 tokens, con bos_token_id y eos_token_id iguales a 8, y se aplica ruido de entrada con desviacion estandar 0.15.

## Capacidades

- Generacion de imagenes texto-a-imagen (T2I) autorregresiva a resolucion estandarizada en torno a 1080p.
- Edicion imagen-a-imagen (I2I) dentro del mismo modelo y el mismo formato de contexto unificado.
- Generacion de latentes continuos sin artefactos de cuantizacion gracias a FlowHead.
- Soporte de KV-cache para inferencia autoregresiva.
- Entrenamiento e inferencia 100 % locales en una GPU de consumo de 16 GB.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio mas alla de la generacion de imagen.

## Casos de uso

- Prototipado de generacion de imagen en estacion de trabajo local: el modelo permite iterar sobre prompts T2I sin coste de API ni subida de datos a terceros, ya que todo el pipeline cabe en 16 GB de VRAM; es adecuado para exploracion rapida de ideas visuales en entornos con requisitos de privacidad.
- Edicion de imagenes existentes con I2I: al compartir formato de contexto con T2I, se puede partir de una imagen de entrada y aplicar transformaciones descritas en lenguaje natural, util para retoque asistido en flujos internos de diseno.
- Investigacion sobre arquitecturas autorregresivas de imagen: el codigo y las configuraciones publicadas (hidden_size 512 frente a 1024, FlowHead, RoPE 2D) sirven como banco de pruebas reproducible para estudiar el efecto del ancho del modelo en la fidelidad visual.
- Experimentos de flow matching aplicado a latentes de DC-AE: la combinacion DC-AE + FlowHead es un caso de estudio concreto para investigadores que quieran comparar prediccion continua de latentes frente a vocabularios discretos tipo VQGAN.
- Generacion de imagenes en entornos aislados o air-gapped: al no requerir nube, encaja en laboratorios o entornos industriales con conectividad restringida donde se necesite sintetizar imagenes de forma controlada.
- Docencia y formacion en modelos generativos: el tamano reducido (~55M en la variante Tiny) y los tiempos de entrenamiento inferiores a una hora en una RTX 4060 Ti permiten ilustrar el ciclo completo de entrenamiento e inferencia en aula o taller.
- Evaluacion comparativa de escalado de capacidad: con dos configuraciones documentadas sobre el mismo conjunto de 26 imagenes, sirve para analisis internos de como escala la fidelidad de textura con el ancho del transformer.

## Benchmarks y rendimiento

La model card no publica metricas cuantitativas estandar (FID, CLIP score, MMLU, HumanEval, GSM8K u otras). El unico dato comparativo disponible es cualitativo y se refiere a una comparacion visual entre las variantes de hidden_size 512 y 1024 sobre una imagen de prueba (camara GoPro Hero 5 Black):

| Variante | hidden_size | Capas / Cabezas | Parametros aprox. | Tiempo de entrenamiento (10k pasos) | Observacion cualitativa |
|---|---|---|---|---|---|
| Vexion-Image-Tiny | 512 | 8 / 8 | ~55M | < 1,0 hora | Menor fidelidad de textura |
| Vexion-Image-Medium | 1024 | 20 / 16 | no disponible | ~1,3 horas | Mayor fidelidad en poros, pelo, reflejos y logo |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: disenado para caber en 16 GB de VRAM, incluyendo el DC-AE y el transformer; no se detalla el desglose por componente ni el uso pico exacto.
- GPU recomendadas: RTX 4060 Ti 16 GB es la GPU de referencia usada para entrenamiento e inferencia; no se documentan pruebas en A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo: si, explicitamente en tarjetas de 16 GB; no se confirma compatibilidad con tarjetas de 8 o 12 GB.
- Opciones de despliegue: el modelo se distribuye con custom_code y pesos PyTorch BF16; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La model card no incluye comparativas con modelos de generacion de imagen de terceros. Como referencia estructural de la misma categoria (generacion autorregresiva de imagen con latentes comprimidos), se pueden considerar los siguientes, con datos no disponibles en la informacion proporcionada para todos los campos:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vexion-Image | ~55M (Tiny) | 4096 tokens | Sin metricas publicadas | Apache 2.0 | Checkpoints publicos pendientes de validacion |
| Sana (DC-AE) | no disponible | no disponible | no disponible | no disponible | Referencia citada como encoder DC-AE |
| Otros modelos T2I autorregresivos | no disponible | no disponible | no disponible | no disponible | no disponible |

Dado que el modelo es un experimento de investigacion con entrenamiento sobre 26 imagenes, no existe una comparativa cuantitativa publicada frente a alternativas.

## Limitaciones y advertencias

- Estado experimental: la model card indica que el codigo de entrenamiento y los checkpoints publicos se subiran tras validar la primera ejecucion completa (mas de 1000 imagenes); el repositorio actual no contiene un modelo listo para produccion.
- Entrenamiento extremadamente limitado: 10 000 pasos sobre un conjunto de prueba de 26 imagenes implica riesgo alto de sobreajuste y generalizacion pobre a prompts fuera de la distribucion.
- Riesgo de alucinacion visual y artefactos: la propia model card documenta deformaciones tipicas de caracteres en texto de la imagen (por ejemplo, el `05` del LCD que pasa a `06` y texto superior con warping neuronal) y una costura de rejilla latente visible en el borde derecho.
- Sesgos conocidos: no documentados; con un dataset tan reducido, los sesgos de composicion del conjunto de entrenamiento pueden ser severos.
- Limitaciones de contexto e idioma: la ventana es de 4096 tokens y una imagen 1080p consume aproximadamente 2050-2090 tokens, lo que deja margen limitado para prompts largos; no se documentan idiomas soportados y los ejemplos estan en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el caracter experimental y la ausencia de checkpoints validados hacen desaconsejable su uso en produccion.
- Dependencia de custom_code: requiere cargar codigo personalizado del repositorio, con las implicaciones de seguridad que ello conlleva en despliegues.
- Sin datos de cuantizacion: solo se publica BF16; no hay pesos GGUF ni cuantizados para hardware con menos VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DZER-Studios/Test
- Autoencoder DC-AE referenciado en la configuracion: https://huggingface.co/mit-han-lab/dc-ae-f32c32-sana-1.0-diffusers
- Imagen de portada de la model card: https://cdn-uploads.huggingface.co/production/uploads/683cc817f3e4d66ed5c658db/ay3zVtFmfFdRiL35ilXGh.jpeg
- Ejemplos visuales de la model card (ground truth y variantes 512/1024): https://github.com/user-attachments/assets/abacf20b-3162-45f0-831b-56b5866f0530 , https://github.com/user-attachments/assets/781b3898-efde-4572-a01e-4e09cad6e794 , https://github.com/user-attachments/assets/5947c52a-6f73-4c49-a95d-0f5b1ad35136
