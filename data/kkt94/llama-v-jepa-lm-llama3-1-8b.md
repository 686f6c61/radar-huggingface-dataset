# kkt94/Llama-V-JEPA-LM-Llama3.1-8B

## Resumen

Llama-V-JEPA-LM-Llama3.1-8B es un modelo de lenguaje y video (video-language model) desarrollado por el autor independiente kkt94. Combina un codificador de video congelado V-JEPA 2.1 (un modelo del mundo basado en ViT-g) con el modelo de lenguaje Llama-3.1-8B-Instruct de Meta, unidos mediante un puente espectral (spectral bridge) que convierte cada clip de 32 fotogramas en 1.024 tokens visuales. El resultado es un modelo multimodal capaz de responder preguntas sobre el contenido y la dinamica de secuencias de video.

El modelo aborda el problema de que los LLM puramente textuales no comprenden el movimiento, la direccion, la velocidad ni el orden temporal de los eventos. Para ello se entrena con supervision contrafactual: se generan variantes de videos publicos mediante transformaciones de pixeles cuyas respuestas quedan fijadas por construccion y solo difieren en como cambia la escena, de modo que el modelo aprende a leer la dinamica que el codificador del mundo ya captura.

Con 9.068.286.976 parametros totales (segun safetensors), un repositorio de 18,2 GB y entrenamiento sobre 4,53 millones de muestras publicas, el modelo alcanza una media de 70,51 en 12 puntuaciones sobre 11 benchmarks de video, por delante de los modelos abiertos de su clase de tamano (el mejor modelo abierto de la clase 8B seria PLM-8B, con 64,79). Es relevante ahora porque ofrece razonamiento espacio-temporal sobre video con un LLM de 8B ampliamente desplegable y con soporte reciente de inferencia rapida en vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM transformer (Llama-3.1-8B-Instruct) + codificador de video V-JEPA 2.1 (ViT-g) congelado, unidos por un puente espectral |
| Parametros totales | 9.068.286.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura acopla dos componentes: un codificador de video V-JEPA 2.1 basado en ViT-g que actua como modelo del mundo y permanece congelado, y el modelo de lenguaje Llama-3.1-8B-Instruct. El puente espectral transforma cada clip de 32 fotogramas en 1.024 tokens visuales que el LLM procesa como entrada. El modelo pertenece a la familia Llama-V-JEPA-LM, que incluye siete variantes segun la model card.

El entrenamiento emplea supervision contrafactual: a partir de videos publicos se generan variantes mediante transformaciones de pixeles con respuestas balanceadas y fijadas por construccion, de modo que el modelo debe aprender las propiedades dinamicas (direccion, velocidad, orden, estado) que porta el codificador del mundo. El conjunto de entrenamiento suma 4,53 millones de muestras publicas e incluye el split FGQA de PLM-Video-Human, un output de Llama 3.2 sujeto a su propia licencia. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Respuesta a preguntas sobre video (video question answering) en ingles.
- Razonamiento espacio-temporal sobre secuencias: direccion, velocidad, orden de eventos y cambios de estado.
- Comprension de dinamica de escena gracias al codificador V-JEPA 2.1.
- Procesamiento de clips de 32 fotogramas convertidos en 1.024 tokens visuales.
- Inferencia por lotes con FlashAttention 2 y servicio mediante vLLM, SGLang y TokenSpeed.
- Capacidades de generacion de texto heredadas de Llama-3.1-8B-Instruct.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Analisis de vigilancia y seguridad: el modelo puede describir la direccion y el orden de eventos en un clip de 32 fotogramas, lo que resulta adecuado para revisar grabaciones y detectar secuencias anomalas sin vision humana continua.
- Moderacion de contenido en video: dado que aprende a leer cambios de estado y dinamica, puede clasificar clips con movimiento relevante en plataformas de contenido generado por usuarios.
- Descripcion automatica de video para accesibilidad: generar descripciones textuales de lo que ocurre y como ocurre en un clip, aprovechando el razonamiento temporal del modelo.
- Busqueda semantica sobre archivos de video: responder preguntas en lenguaje natural sobre un clip concreto, lo que permite indexar y consultar bibliotecas de video por su contenido dinamico.
- Analisis deportivo: responder sobre trayectorias, velocidad y orden de acciones en secuencias cortas, un escenario donde la comprension del movimiento es critica.
- Robotica y planificacion asistida: usar la comprension de dinamica de escena como componente de percepcion en pipelines que necesitan interpretar como evoluciona un entorno grabado.
- Investigacion en modelos del mundo: servir como banco de pruebas para estudiar como un LLM textual aprovecha las representaciones de un codificador V-JEPA congelado.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (accuracy, no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| MVBench | accuracy | 71,9 |
| PerceptionTest | accuracy | 75,0 |
| TVBench | accuracy | 71,8 |
| TempCompass | accuracy | 77,6 |
| TOMATO | accuracy | 55,5 |
| MotionBench | accuracy | 55,9 |
| NExT-QA | accuracy | 79,0 |
| MVP | pair accuracy | 57,6 |
| TemporalBench (binary) | accuracy | 72,3 |
| SSv2 (multiple choice) | accuracy | 92,3 |
| Vinoground text | text pair accuracy | 74,2 |
| Vinoground video | video pair accuracy | 63,0 |

Media declarada: 70,51 en 12 puntuaciones sobre 11 benchmarks de video. El autor indica que supera a todos los modelos abiertos de su clase de tamano, con PLM-8B (64,79) como mejor referencia de la clase 8B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9.068 millones de parametros en precision completa (16 bits) se situaria en torno a 18 GB solo para pesos, mas el codificador de video y las activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria esperar A100 o H100 para servicio por lotes; una RTX 4090 (24 GB) podria ser ajustada en precision reducida, pero no se confirma.
- Cabe en GPU de consumo: no confirmado; el tamano del repositorio (18,2 GB) sugiere que en 16 bits no cabe holgadamente en GPUs de 24 GB.
- Opciones de despliegue: transformers con FlashAttention 2 para inferencia por lotes, vLLM, SGLang y TokenSpeed (soporte anunciado en diciembre de 2026). Tambien existe una demo en ZeroGPU.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media 12 scores) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-V-JEPA-LM-Llama3.1-8B | 9.068 M | no disponible | 70,51 | llama3.1 | Hugging Face |
| PLM-8B | no disponible | no disponible | 64,79 | no disponible | no disponible |
| Otros modelos abiertos de clase 8B | no disponible | no disponible | inferior a 70,51 segun el autor | no disponible | no disponible |

La model card solo identifica a PLM-8B como referencia de la clase 8B; no se detallan mas alternativas comparables en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (verified: false).
- El codificador de video V-JEPA 2.1 esta congelado, por lo que la adaptacion al dominio visual depende del puente espectral y del ajuste del LLM.
- Cada clip se limita a 32 fotogramas y 1.024 tokens visuales; la longitud de contexto del LLM no se especifica.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en preguntas sobre eventos no presentes en el clip.
- Restricciones de licencia: uso sujeto a la Llama 3.1 Community License y a la Acceptable Use Policy de Llama 3.1. El componente de datos PLM-Video-Human esta sujeto a la Llama 3.2 Community License, que exige que los modelos entrenados con el lleven el prefijo "Llama".
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Para produccion conviene validar el rendimiento real en el dominio objetivo, dado que no hay datos de latencia ni throughput publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkt94/Llama-V-JEPA-LM-Llama3.1-8B
- Paper: https://arxiv.org/abs/2611.17831
- Codigo y reporte tecnico: https://github.com/kkt94/Llama-V-JEPA-LM
- Inferencia (vLLM, SGLang, TokenSpeed): https://github.com/kkt94/Llama-V-JEPA-LM/tree/main/inference
- Demo en vivo (ZeroGPU): https://huggingface.co/spaces/kkt94/llama-v-jepa-lm-8b
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- Politica de uso aceptable Llama 3.1: https://www.llama.com/llama3_1/use-policy/
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Dataset PLM-Video-Human: https://huggingface.co/datasets/facebook/PLM-Video-Human
