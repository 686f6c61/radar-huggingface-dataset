# Alptekinege/OmniVR

## Resumen

OmniVR es un framework de restauración conjunta de audio y vídeo para metraje de archivo, desarrollado por investigadores de la University of Science and Technology of China (Xin Lu, Zihao Fan, Jie Huang, Mingchen Zhong, Hexin Zhang, Xueyang Fu y Zheng-Jun Zha). El modelo aborda un problema que la mayoría de los sistemas de restauración tratan por separado: las degradaciones visuales y acústicas del material histórico suelen estar acopladas, y restaurarlas de forma independiente produce resultados incoherentes entre imagen y sonido. OmniVR se presenta como el primer framework sistemático que cubre construcción de datos, adaptación de modelo, inferencia eficiente y evaluación.

Técnicamente, OmniVR parte de un modelo preentrenado de generación texto-a-audio-vídeo (T2AV) al que se adapta mediante condiciones de audio-vídeo degradadas (TAV2AV) y, posteriormente, sustituyendo progresivamente los captions de muestra por un prompt de restauración fijo con rehearsal de caption/nulo, hasta obtener un modelo AV2AV que no requiere texto del usuario. El repositorio de Hugging Face contiene un adaptador LoRA (librería PEFT) sobre el modelo base Lightricks/LTX-2.3, con un tamaño de repo de 18,6 GB y pipeline declarado de vídeo-a-vídeo.

La relevancia actual del modelo radica en su variante OmniVR-Flash, que combina condicionamiento de vídeo a resolución reducida, destilación de un paso basada en MeanFlow y un Turbo VAE, alcanzando aproximadamente 38 fps a 1K y 18 fps a 2K en una única GPU B200. El trabajo incluye además OmniVRBench, un banco de evaluación con cuatro dimensiones complementarias (calidad visual, calidad de audio, consistencia temporal y sincronía audio-visual). Según la model card, los pesos multistep públicos, los ficheros de benchmark y las salidas de referencia están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) audiovisual conjunto, adaptado desde Lightricks/LTX-2.3; adaptador LoRA (PEFT) |
| Parametros totales | 22B (backbone según la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de vídeo por inferencia; el último fotograma restaurado ancla la siguiente ventana) |
| Tipos de cuantizacion | no disponible (inferencia en BF16) |
| Idiomas soportados | en |
| Licencia | ltx-2-community (license: other) |
| Formato de pesos | PEFT/LoRA sobre safetensors del modelo base (repo de 18,6 GB) |

## Arquitectura y entrenamiento

OmniVR se construye sobre un DiT audiovisual conjunto preentrenado para generación texto-a-audio-vídeo (T2AV), que se adapta primero a TAV2AV introduciendo condiciones de audio-vídeo degradadas y después a AV2AV mediante un esquema de *condition annealing*: se sustituyen gradualmente los captions de muestra por un prompt de restauración fijo, manteniendo rehearsal de caption y de condición nula. Bajo un modelo de aprendizaje residual compatible, los autores demuestran que esta programación reduce la varianza del gradiente y el riesgo esperado de restauración frente a una adaptación directa con prompt fijo con el mismo presupuesto de entrenamiento. El resultado es un modelo que no necesita texto proporcionado por el usuario en inferencia.

Los datos de entrenamiento proceden de un corpus audiovisual de alta calidad con captions detalladas, construido a partir de planos sincronizados de 3 a 20 segundos que pasan operadores de calidad y seguridad; Gemini combina contexto del plano, fotogramas y evidencia de audio en un caption estructurado, y un pipeline de degradación conjunta genera pares limpios/degradados alineados. La variante OmniVR-Flash incorpora tres innovaciones de eficiencia: condicionamiento de vídeo a resolución reducida antes de la codificación e inyección en el DiT (preservando salidas de alta resolución), destilación de un paso basada en MeanFlow (AV MeanFlow) con una única actualización de Euler y sigma = [1, 0], y un Turbo VAE (UltraTinyVAE) para codificación y decodificación rápida. La inferencia multistep usa el VAE de vídeo completo de LTX con pasos Euler configurables, CFG y STG.

## Capacidades

- Restauración conjunta de vídeo y audio en una sola pasada, sin necesidad de prompt de texto del usuario.
- Restauración de vídeo: recuperación de detalle visual y reducción de artefactos en metraje degradado.
- Restauración y mejora de audio: corrección de degradaciones acústicas alineadas con la imagen.
- Sincronía audio-visual: mantiene coherencia temporal entre pistas restauradas.
- Procesamiento por ventanas con anclaje del último fotograma restaurado para continuidad entre ventanas.
- Modo rápido (OmniVR-Flash): una sola actualización de Euler para inferencia en un paso.
- Modo multistep: pasos Euler configurables con CFG y STG para mayor control de calidad.
- Condicionamiento a resolución reducida en Flash para abaratar el coste de condicionamiento.
- Soporte de VAE tiling y offload de modelo en la inferencia multistep.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés (en).
- Tool calling, function calling y razonamiento multi-paso de agentes: no aplicables (modelo generativo de vídeo/audio, no un LLM).

## Casos de uso

- Restauración de archivo cinematográfico: digitalización de metraje histórico con degradaciones simultáneas de imagen y sonido, usando el modo AV2AV sin prompt para procesar lotes de planos de 3 a 20 segundos de forma desatendida.
- Preservación de fondos audiovisuales de televisiones y filmotecas: restauración de grabaciones analógicas donde la degradación acústica y visual está acoplada, aprovechando la coherencia audio-visual del modelo para evitar desincronizaciones.
- Postproducción de documentales con material de archivo: inserción de clips restaurados en un montaje moderno, usando OmniVR-Flash para previsualización rápida a 38 fps en 1K y el modo multistep para el render final de alta calidad.
- Restauración de grabaciones musicales y conciertos históricos: el modelo trata conjuntamente la pista de audio degradada y la imagen, útil para recuperar actuaciones filmadas con equipos antiguos.
- Mejora de material para plataformas de streaming: pipelines de ingestión que restauran contenido antiguo antes de su publicación, con procesamiento por ventanas ancladas para mantener continuidad en planos largos.
- Investigación en restauración multimodal: uso de OmniVRBench y de los pares limpios/degradados para evaluar y comparar métodos en las cuatro dimensiones (visual, audio, consistencia temporal y sincronía).
- Evaluación de calidad automatizada: integración de OmniVRBench en flujos de control de calidad de estudios de restauración para medir sincronía audio-visual y consistencia temporal de manera objetiva.

## Benchmarks y rendimiento

La model card indica que OmniVR alcanza resultados state-of-the-art en benchmarks públicos y en OmniVRBench, pero no se incluyen cifras numéricas de MMLU, HumanEval, GSM8K ni de las métricas de restauración en la información proporcionada. Los únicos datos cuantitativos disponibles son de rendimiento de inferencia:

| Metrica | Valor |
|---|---|
| Throughput OmniVR-Flash a 1K | ~38 fps en una GPU B200 |
| Throughput OmniVR-Flash a 2K | ~18 fps en una GPU B200 |
| Pasos de muestreo (Flash) | 1 actualización Euler, sigma = [1, 0] |

No se han publicado resultados de benchmarks detallados en la información disponible.

## Requisitos de hardware

- Backbone de 22B parámetros: requiere GPU con soporte BF16; el backbone y la ventana de vídeo deben caber en el dispositivo seleccionado.
- VRAM estimada: no disponible de forma explícita; por el tamaño del backbone (22B) y el repo de 18,6 GB, se necesita una GPU de gran capacidad (clase B200, H100 o A100 de 80 GB) para mantener los modelos residentes.
- GPU recomendadas: NVIDIA B200 (referencia de los benchmarks de velocidad); presumiblemente H100 y A100 para el modo multistep con offload.
- OmniVR-Flash mantiene los modelos residentes en una sola GPU; la inferencia multistep soporta VAE tiling y offload de modelo, lo que reduce el pico de VRAM.
- Ninguno de los dos comandos fragmenta un vídeo entre varias GPU: no hay paralelismo multi-GPU por vídeo.
- Despliegue: scripts `infer.py` (Flash) e `infer_multistep.py` (multistep) del repositorio GitHub; requiere Python 3.12, PyTorch 2.9.1 con CUDA 12.8, torchaudio 2.9.1, torchvision 0.24.1 y FFmpeg con codificación H.264/AAC.
- Latencia y throughput: ~38 fps a 1K y ~18 fps a 2K en B200 con OmniVR-Flash; no disponible para el modo multistep.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniVR (este modelo) | 22B (backbone) | Ventana de vídeo por inferencia; planos de 3-20 s en entrenamiento | Restauración conjunta audio-vídeo (AV2AV) sobre LTX-2.3 | ltx-2-community | Pesos LoRA en Hugging Face, código en GitHub |
| Lightricks/LTX-2.3 | no disponible | no disponible | Generación texto-a-vídeo/audio base | ltx-2-community | Público en Hugging Face |
| Sistemas de restauración unimodal de vídeo | no disponible | no disponible | Restauración solo visual | variable | Variable |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada; la comparación se limita a enfoque, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre metraje de archivo, puede heredar sesgos de representación del corpus.
- Riesgo de alucinación: al ser un modelo generativo, puede reconstruir detalles no presentes en el original; en restauración de archivo esto puede comprometer la fidelidad histórica del material.
- Limitaciones de idioma: solo declara inglés (en); el soporte de audio en otros idiomas no está confirmado.
- Restricciones de licencia: licencia ltx-2-community (license: other), heredada del modelo base Lightricks/LTX-2.3; es necesario revisar el fichero LICENSE antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 7 de diciembre de 2026) sin validación comunitaria.
- La inferencia no fragmenta un vídeo entre varias GPU: los vídeos largos deben procesarse por ventanas y caber en una sola GPU.
- El modo Flash usa un VAE reducido (UltraTinyVAE) y una sola actualización Euler, lo que puede implicar menor calidad que el modo multistep; la elección depende del caso de uso.
- Requiere un entorno concreto (Python 3.12, PyTorch 2.9.1, CUDA 12.8, FFmpeg con H.264/AAC), lo que limita la portabilidad a stacks ya existentes.
- El tamaño del backbone (22B) y del repo (18,6 GB) exigen hardware de gama alta; no es viable en GPU de consumo convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alptekinege/OmniVR
- Modelo base: https://huggingface.co/Lightricks/LTX-2.3
- arXiv: https://arxiv.org/abs/2608.04224
- Manuscrito: https://xin1u.github.io/OminiVR_PAGE/assets/OmniVR.pdf
- Página del proyecto: https://xin1u.github.io/OminiVR_PAGE/
- Código fuente: https://github.com/xin1u/OminiVR
- Modelos y código (organización del autor): https://huggingface.co/xin1u/OmniVR
