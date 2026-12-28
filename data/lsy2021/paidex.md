# lsy2021/Paidex

## Resumen

Paidex es una familia de modelos vision-language-action (VLA) para manipulacion diestra, publicada por el usuario lsy2021 en Hugging Face como réplica del proyecto Paidex de Primotion. El modelo aprende a partir de videos en primera persona de demostraciones humanas emparejadas con trayectorias de manos, y produce acciones discretizadas para controlar manos roboticas.

Su propuesta técnica central son las "dense interaction captions": descripciones que detallan la escena, lo que hace cada mano y el objetivo de cada acción. Al alinear estas descripciones con el movimiento, el modelo distingue acciones distintas dentro de una misma escena y reconoce habilidades similares entre escenas diferentes. La familia incluye tres tamanos base (2B, 4B y 9B) y checkpoints especificos por benchmark.

Es relevante ahora porque el repositorio libera código de pre-entrenamiento y post-entrenamiento, pesos de los tres modelos base, el tokenizador RVQ de acciones y el benchmark Paidex-Instruction Following. El tamaño del repositorio es de 117,7 GB en formato safetensors. La licencia figura como no disponible en la información de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action; no se detalla la arquitectura interna (transformer, MoE o híbrida) en la información disponible |
| Parametros totales | Tres variantes: 2B, 4B y 9B (Paidex-2B, Paidex-4B, Paidex-9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en safetensors |
| Idiomas soportados | no disponible |
| Licencia | no disponible (existe un archivo THIRD_PARTY.md en el repo de Primotion) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Paidex combina percepción visual y predicción de acciones para manipulacion diestra. El pre-entrenamiento se realiza con predicción de acciones discretas y flow matching continuo, usando acciones tokenizadas mediante un codebook RVQ entrenado o cargado específicamente. El pipeline de datos filtra demostraciones, empaqueta ventanas de acciones de 32 frames y reetiqueta videos con un modelo de captioning (Qwen3.8-27B según la model card) para generar descripciones de la escena y de cada mano que después se alinean con las acciones.

No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El post-entrenamiento se hace mediante fine-tuning de Paidex-4B con configuración YAML por benchmark, y la model card indica que el código de reinforcement learning para robots reales está pendiente de publicación.

## Capacidades

- Generacion de acciones de manipulacion diestra a partir de entrada visual e instrucciones.
- Vision-language-action integrado: interpreta la escena y lo que hace cada mano.
- Prediccion de acciones discretas mediante tokenizacion RVQ.
- Prediccion continua de trayectorias mediante flow matching.
- Alineacion de dense interaction captions con movimiento para distinguir acciones y reconocer habilidades entre escenas.
- Adaptacion a distintas morfologias de mano (DexJoCo-X evalua siete disenos de mano).
- Seguimiento de instrucciones: benchmark Paidex-Instruction Following con pares de instrucciones que cambian la mano actuante o el objeto objetivo manteniendo imagen y pose inicial fijas.
- Soporte de fine-tuning por benchmark con interfaz de inferencia común.
- Capacidades multilingues: no disponible.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Control de brazos roboticos en entornos de laboratorio: el modelo traduce observaciones visuales en ventanas de 32 frames en acciones discretas y trayectorias continuas, adecuado para tareas de manipulacion repetitivas donde se dispone de demostraciones humanas en video.
- Adaptacion a manos roboticas heterogeneas: las evaluaciones en DexJoCo-X cubren siete disenos de mano, por lo que el modelo puede fine-tunearse para un hardware concreto de garra o mano antropomorfa.
- Imitacion de demostraciones humanas en primera persona: el pipeline de reetiquetado con captions densos permite convertir videos EgoDex en datos de entrenamiento para nuevas tareas.
- Generacion de instrucciones de referencia para evaluacion offline: el benchmark Paidex-Instruction Following (1.000 observaciones y 2.000 instrucciones emparejadas) permite medir la capacidad del modelo de distinguir mano actuante y objeto objetivo sin bucle cerrado.
- Investigacion en alineacion accion-lenguaje: los pares caption-accion generados servenn para estudiar cómo el lenguaje estructurado mejora la discriminacion de acciones en vision-language-action.
- Prototipado de pipelines de manipulacion diestra en entornos simulados: el código de evaluación y los checkpoints HandsOn, DexJoCo-X y Bench2Dex permiten reproducir resultados antes de pasar a robot real.
- Desarrollo de agentes fisicos con instrucciones en lenguaje natural: el modelo acepta instrucciones que especifican mano y objeto, lo que facilita interfaces de control hablado o escrito para tareas acotadas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Paidex |
|---|---|---|
| HandsOn Core-50 | Tasa de exito (mayor es mejor) | 50,3% |
| DexJoCo-X Training v1 | Tasa de exito media en siete manos (mayor es mejor) | 70,67% |
| Bench2Dex | Puntuacion compuesta (mayor es mejor) | 72,32 |
| Bench2Dex (Full) | Tasa de exito (mayor es mejor) | 61,62% |

Cada benchmark emplea un checkpoint y una configuracion dedicados con la misma interfaz de inferencia. No se han publicado en la información disponible resultados comparativos con modelos similares.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia orientativa segun el tamano de pesos en safetensors, un modelo de 2B en fp16 requiere aproximadamente 4-6 GB, uno de 4B unos 8-10 GB y uno de 9B unos 18-22 GB, más el coste de los módulos de visión y del codebook RVQ.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamano, las variantes 2B y 4B podrían caber en GPU de consumo como RTX 4090, 3090 o 4080; la variante 9B requeriría A100, H100 o GPUs de 24 GB o más.
- Cabe en GPU de consumo: probablemente para 2B y 4B; no confirmado en la información disponible.
- Opciones de despliegue: no se especifica vLLM, llama.cpp, Ollama ni TGI. El repositorio indica Linux con Python 3.11, CUDA Toolkit y compilador C++, con instalación mediante `requirements.txt` y ejecución desde la raíz del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos alternativos de vision-language-action con los que comparar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- La licencia figura como no disponible en la información de Hugging Face; no es posible confirmar si el uso comercial está permitido. El repo original incluye un archivo THIRD_PARTY.md con licencias de terceros que convendría revisar.
- Los idiomas soportados no están documentados; no se puede asumir un comportamiento multilingue.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto.
- La información disponible no detalla la arquitectura interna ni la longitud de contexto, lo que dificulta estimar el comportamiento en secuencias largas.
- El código de reinforcement learning para robots reales está marcado como pendiente de publicación en la model card, por lo que el despliegue en robot físico puede requerir trabajo adicional.
- Los benchmarks reportados son de simulación y evaluación offline; su traslado a robot real no está garantizado en la información disponible.
- El identificador de Hugging Face (lsy2021/Paidex) difiere del repositorio citado en la model card (primotion-ai/Paidex); conviene verificar la procedencia y el mantenimiento del paquete antes de usarlo en producción.

## Enlaces

- Hugging Face (copia del usuario): https://huggingface.co/lsy2021/Paidex
- Hugging Face (repositorio citado en la model card): https://huggingface.co/primotion-ai/Paidex
- Página del proyecto: https://primotion-ai.github.io/Paidex/
- Paper: https://primotion-ai.github.io/Paidex/Paidex.pdf
- Licencias de terceros: https://huggingface.co/primotion-ai/Paidex/blob/main/THIRD_PARTY.md
- Benchmarks: https://huggingface.co/primotion-ai/Paidex/tree/main/benchmark
- Pesos: https://huggingface.co/primotion-ai/Paidex/tree/main/weights
- Checkpoint HandsOn: https://huggingface.co/primotion-ai/Paidex/tree/main/weights/handson
- Checkpoint DexJoCo-X: https://huggingface.co/primotion-ai/Paidex/tree/main/weights/dexjoco-x
- Checkpoint Bench2Dex: https://huggingface.co/primotion-ai/Paidex/tree/main/weights/bench2dex
- Instruct Following (ZIP): https://huggingface.co/primotion-ai/Paidex/resolve/main/benchmark/Paidex-Instruction%20Following.zip
- Dataset de referencia Apple EgoDex: https://github.com/apple-aiml-research/ml-egodex
