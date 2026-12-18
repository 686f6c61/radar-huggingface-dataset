# arjunmnath/palamedes-182m-baseline

## Resumen

Palamedes 182M Baseline es un modelo de lenguaje causal tipo decoder-only de 182.529.120 parámetros, desarrollado por el usuario arjunmnath y publicado en Hugging Face. Se trata de un checkpoint de investigación de tamaño pequeño (182M) entrenado desde cero con una arquitectura propia que incorpora normalización mediante bloques Derf, RoPE, activación SwiGLU y embeddings atados (tied embeddings). La versión publicada corresponde a la ejecución final de SFT (supervised fine-tuning) asistente, en el paso global 287.460 (paso de etapa 1.308).

El modelo emplea un tokenizador propio de 16.387 identificadores y una ventana de contexto de 2.048 tokens. El preentrenamiento se realizó sobre un subconjunto del corpus Nemotron-ClimbMix de NVIDIA, en su versión aleatoria de Karpathy (climbmix-400b-shuffle), y el postentrenamiento (midtrain y SFT) sobre el conjunto palamedes-posttraining-492m del mismo autor. La perplexidad de validación final tras SFT fue de 4,2703 sobre grupos de validación fijos.

Su relevancia es principalmente académica y experimental: se publica como línea base reproducible de una arquitectura propia, con pesos en FP32, código Python personalizado incluido en el repositorio y licencia no comercial derivada de las condiciones CC BY-NC 4.0 del corpus de preentrenamiento. No está pensado para producción, sino para investigación sobre arquitecturas de decoder alternativas y para servir de referencia frente a iteraciones futuras de la familia Palamedes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only causal con normalizacion Derf, RoPE, SwiGLU y embeddings atados |
| Parametros totales | 182.529.120 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32; no se documentan versiones cuantizadas) |
| Idiomas soportados | No disponible (el corpus ClimbMix es predominantemente en ingles, pero la model card no declara idiomas) |
| Licencia | Other (checkpoint para investigacion no comercial; codigo Python bajo Apache 2.0) |
| Formato de pesos | Safetensors (repositorio de 0,7 GB) |

## Arquitectura y entrenamiento

El modelo es un decoder causal transformer con una variante de normalizacion denominada Derf block normalization, posiciones rotatorias (RoPE), capa feed-forward con activacion SwiGLU y matriz de embeddings atada a la cabeza de salida. El tokenizador propio cuenta con 16.387 identificadores. La inferencia, segun la model card, recalcula el prefijo completo en cada paso de generacion, lo que implica que no hay caché KV optimizada o, al menos, no se documenta su uso; el prompt y la continuacion deben caber conjuntamente en los 2.048 tokens de contexto.

El preentrenamiento utilizo un subconjunto del dataset Nemotron-ClimbMix de NVIDIA, tomado del espejo aleatorizado de Andrej Karpathy (climbmix-400b-shuffle). No se especifica el numero exacto de tokens de entrenamiento ni la composicion detallada del subconjunto. El postentrenamiento (midtrain y SFT) empleo el dataset palamedes-posttraining-492m del propio autor. La ejecucion de SFT publicada corresponde al paso de etapa 1.308 (paso global 287.460) y alcanzo una perplexidad de validacion de 4,2703 en los grupos fijos de validacion. No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion por preferencias.

## Capacidades

- Generacion de texto autoregresiva condicionada por plantilla de chat (`apply_chat_template`), orientada a conversacion de un solo turno o multi-turno dentro del limite de 2.048 tokens.
- Razonamiento basico y respuesta a preguntas generales, limitado por el tamano de 182M parametros y el corpus de entrenamiento.
- Generacion de codigo y matematicas: no se documenta capacitacion especifica ni benchmarks; la capacidad esperada es la derivada del corpus ClimbMix.
- Soporte de tool calling / function calling: no disponible; la model card no menciona plantillas de herramientas ni formato estructurado.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se documentan modos de pensamiento ni planificacion.
- Capacidades multilingues: no disponibles; no se declaran idiomas soportados.
- Capacidades especiales: no se documentan vision, audio, modo thinking ni decodificacion especulativa.

## Casos de uso

- Investigacion sobre arquitecturas de decoder alternativas: el modelo sirve como linea base reproducible para comparar la normalizacion Derf frente a LayerNorm o RMSNorm en modelos de ~180M parametros, gracias a que se publican pesos FP32 y codigo de arquitectura.
- Experimentos academicos de preentrenamiento y SFT a pequena escala: permite validar recetas de postentrenamiento (midtrain + SFT asistente) con un presupuesto de computo reducido, usando el dataset palamedes-posttraining-492m como referencia.
- Evaluacion de tokenizadores propios: al incluir un tokenizador de 16.387 identificadores, es util para estudiar el impacto del vocabulario en perplexidad y eficiencia en modelos pequenos.
- Docencia y formacion en NLP: su tamano (0,7 GB en FP32) y su contexto de 2.048 tokens permiten ejecutarlo en entornos educativos y analizar el ciclo completo de preentrenamiento, SFT e inferencia con Transformers.
- Pruebas de integracion con Transformers 5.27.1 y `trust_remote_code`: sirve para verificar flujos de carga de modelos con codigo personalizado y fijado de commits en pipelines de investigacion.
- Generacion de texto conversacional de prototipo en entornos de investigacion no comercial: respuestas cortas (por ejemplo, 64 tokens nuevos) a preguntas simples dentro de la ventana de 2.048 tokens, siempre que se respete la restriccion de uso no comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado es la perplexidad de validacion final tras SFT: 4,2703 sobre los grupos fijos de validacion.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,73 GB solo para pesos (182,5M parametros x 4 bytes), mas overhead de activaciones y del recalculo completo del prefijo en cada paso, que incrementa el consumo de memoria y computo con la longitud de la secuencia.
- En cuantizacion de 16 bits (si se convierte manualmente, no publicada): alrededor de 0,37 GB de pesos; en 8 bits, unos 0,18 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100. La model card menciona ejecuciones en Kaggle con GPU T4.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, dado el tamano del checkpoint.
- Opciones de despliegue: Transformers 5.27.1 con `trust_remote_code=True` (unico flujo documentado). No se documentan soporte en vLLM, llama.cpp, Ollama ni TGI; al requerir codigo Python personalizado y no publicarse GGUF, estas alternativas no estan disponibles de forma directa.
- Latencia y throughput estimados: no disponibles. La model card advierte de que la generacion recalcula el prefijo completo en cada paso, lo que penaliza la latencia en secuencias largas dentro del limite de 2.048 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Palamedes 182M Baseline | 182,5M | 2.048 | Other (no comercial) | Hugging Face, codigo custom | Normalizacion Derf, tokenizador propio de 16.387 IDs, FP32 |
| GPT-2 (124M) | 124M | 1.024 | MIT | Hugging Face, ampliamente soportado | Arquitectura estandar, ecosistema maduro |
| GPT-2 Medium (355M) | 355M | 1.024 | MIT | Hugging Face | Mayor tamano, licencia permisiva |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Hugging Face, vLLM/llama.cpp | Entrenado con corpus web curado, soporte de herramientas estandar |

La comparativa se basa en caracteristicas publicas de modelos de tamano similar; no se dispone de benchmarks del modelo Palamedes para comparar rendimiento numerico frente a estas alternativas. La principal diferencia de Palamedes es su licencia no comercial y la dependencia de codigo personalizado, frente a las licencias permisivas de GPT-2 y SmolLM.

## Limitaciones y advertencias

- Licencia no comercial: el checkpoint se publica para investigacion no comercial, ya que el corpus ClimbMix subyacente tiene terminos CC BY-NC 4.0. El codigo Python incluido es Apache 2.0 (LICENSE-code). No es apto para uso comercial sin autorizacion.
- Codigo personalizado: la carga requiere `trust_remote_code=True`; la model card recomienda revisar el codigo y fijar un commit antes de cargarlo, lo que supone un riesgo de seguridad en produccion.
- Contexto limitado: 2.048 tokens, con la restriccion adicional de que prompt y continuacion deben caber juntos; no hay margen para conversaciones largas ni documentos extensos.
- Inferencia ineficiente: la generacion recalcula el prefijo completo en cada paso, lo que aumenta la latencia y el coste computacional en secuencias largas.
- Riesgo de alucinacion: por su tamano (182M) y su entrenamiento principalmente en ingles, es esperable una tasa alta de errores factuales, incoherencias y respuestas inventadas; no se documentan evaluaciones de fidelidad.
- Idiomas no declarados: no se especifican idiomas soportados; el rendimiento en castellano es incierto y probablemente bajo.
- Sin alineacion documentada: no se menciona RLHF, DPO ni filtros de seguridad, por lo que no hay garantias de comportamiento seguro o util en produccion.
- Sin benchmarks publicados: no hay datos comparativos de MMLU, HumanEval, GSM8K ni similares, lo que dificulta evaluar su calidad objetiva.
- Adopcion minima: 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso comunitario ni mantenimiento continuado.
- Perplexidad de validacion de 4,2703: es un dato interno sobre grupos fijos de validacion, no comparable directamente con perplexidades de otros modelos por diferencias de tokenizador y corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arjunmnath/palamedes-182m-baseline
- Tokenizador: https://huggingface.co/arjunmnath/palamedes-tokenizer
- Dataset de postentrenamiento: https://huggingface.co/datasets/arjunmnath/palamedes-posttraining-492m
- Ejecucion de SFT (Kaggle): https://www.kaggle.com/code/rakeshsinghk/palamedes-sft-t4-s1/2
- Dataset Nemotron-ClimbMix (NVIDIA): https://huggingface.co/datasets/nvidia/Nemotron-ClimbMix
- Espejo aleatorizado de ClimbMix (Karpathy): https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- SHA-256 del checkpoint original: `c2e02e9d0c00e2317080733e636c9a736501a1af6670ad7ea13b1183f52be3eb`
