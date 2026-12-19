# jihun1050/duru_model_1

## Resumen

duru_model_1 es un modelo de lenguaje causal de 125,36 millones de parametros desarrollado por el usuario jihun1050 y publicado en Hugging Face bajo licencia Apache 2.0. Su particularidad es la arquitectura: un transformer "looped" o de profundidad recurrente en el que cada token atraviesa 45 aplicaciones de capa, pero el modelo solo almacena 10 capas unicas. Seis de esas capas se reutilizan en bucle seis veces, con realimentacion de la salida de la penultima capa (L9) y una inyeccion lineal del estado del preludio en cada iteracion.

El modelo se entrena desde cero con texto web en ingles (FineWeb) y codigo Python (starcoderdata-python-edu), con soporte de fill-in-the-middle (FIM) para completar codigo. El checkpoint publicado corresponde a 2,5 mil millones de tokens de entrenamiento con tasa de aprendizaje constante, antes de la fase final de decaimiento, por lo que es un modelo base sin ajuste de instrucciones. Su contexto es de 1024 tokens y su tokenizador es GPT-2 BPE ampliado con tres tokens FIM.

La relevancia de este modelo es fundamentalmente experimental: explora si un modelo pequeno puede lograr mayor profundidad efectiva mediante reutilizacion de capas y salida temprana por token, reduciendo el numero de parametros almacenados frente a un transformer de profundidad equivalente. No obstante, se trata de un checkpoint temprano, sin benchmarks publicados y con capacidades limitadas, por lo que su uso en produccion no esta recomendado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con capas en bucle (looped transformer, recurrent depth) |
| Parametros totales | 125,36 M (embedding 38,63 M, atado con la cabeza LM) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos en PyTorch, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | Ingles y Python (codigo) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`) con codigo propio (`model.py`, `model124.py`, `generate.py`) |

## Arquitectura y entrenamiento

El modelo sigue un diseno decoder-only con 10 capas unicas: dos capas de preludio (L1 y L2), seis capas compartidas que se ejecutan en bucle, una capa L9 dentro del bucle y una capa final L10. En cada uno de los seis bucles, la salida de L9 se realimenta al bucle y la salida del preludio se reinyecta mediante un adaptador lineal aplicado sobre las salidas normalizadas con RMSNorm. El estado inicial del bucle es aleatorio. En total, cada token pasa por 45 aplicaciones de capa (2 + 7x6 + 1). La dimension oculta es 768 y la FFN es de 3072 con SwiGLU; la atencion usa GQA con 12 cabezas de consulta y 3 de clave/valor, dimension de cabeza 64, QK-norm y RoPE. El coste de entrenamiento es de 2,80 GFLOP por token, aproximadamente 3,5 veces el de GPT-2 124M.

El entrenamiento se realizo sobre 2,50 mil millones de tokens: aproximadamente 1,8 mil millones de FineWeb (muestra de 10B tokenizada con GPT-2) y 0,7 mil millones de Python procedente de starcoderdata-python-edu, filtrando ficheros con puntuacion educativa mayor o igual a 3. El 50 % de los documentos de entrenamiento se formatearon en FIM (PSM). Se uso AdamW con beta 0,9 y 0,95, weight decay 0,1, clipping de gradiente 1,0, precision bf16 con torch.compile, batch de 524.288 tokens y una planificacion WSD con calentamiento lineal hasta 6e-4 durante 350 M tokens seguido de tasa constante (sin decaimiento aplicado en este checkpoint). El entrenamiento se ejecuto en una unica RTX 5080 de 16 GB a unos 25,6 mil tokens por segundo durante aproximadamente 27 horas. En inferencia se admite salida temprana por token: el bucle se detiene cuando la norma relativa entre estados consecutivos cae por debajo de un umbral tau, con un minimo de dos bucles.

## Capacidades

- Generacion de texto en ingles: continuacion de documentos con gramatica y estilo fluidos.
- Generacion y completado de codigo Python, incluido relleno entre prefijo y sufijo mediante tokens FIM (`<CURSOR>`).
- Razonamiento implicito por profundidad recurrente: el modelo puede ajustar el numero de bucles por token en inferencia.
- Salida temprana configurable (`/tau`) y control del numero de bucles (`/loops`).
- Controles de generacion en el script de ejemplo: temperatura, top-k, top-p, penalizacion de repeticion, penalizacion de frecuencia y n-gramas.
- No soporta instrucciones ni preguntas-respuestas (es un modelo base).
- No dispone de tool calling, function calling, capacidades de agente, vision ni audio.
- Capacidades multilingues limitadas a ingles y Python.

## Casos de uso

- Investigacion sobre arquitecturas recurrentes: el modelo permite estudiar el efecto del numero de bucles y de la salida temprana en la calidad de la generacion, comparando perdidas de validacion frente a transformers de profundidad fija.
- Experimentos de eficiencia de parametros: util para evaluar si reutilizar capas reduce el coste de almacenamiento sin degradar la perplejidad en tareas de continuacion de texto.
- Completado de codigo Python en entornos de prototipado: con prompts que incluyan `<CURSOR>`, el modelo rellena fragmentos entre un prefijo y un sufijo, util para pruebas de FIM en pipelines de investigacion.
- Generacion de texto de relleno en tareas de aumento de datos: al ser un modelo base pequeno, puede producir continuaciones de documentos en ingles para conjuntos sinteticos de baja exigencia factual.
- Estudio de la dinamica de bucles: los comandos `/stats` y `/loops` permiten analizar cuantos bucles consume cada token, lo que sirve para investigar la relacion entre profundidad efectiva y dificultad del token.
- Docencia y formacion: por su tamano reducido y su codigo autocontenido, es adecuado para explicar mecanismos de atencion, RoPE, GQA y arquitecturas recurrentes en cursos de IA.
- Evaluacion de tecnicas de decodificacion: los controles de temperatura, top-k, top-p y n-gramas permiten comparar estrategias de muestreo en un modelo pequeno y rapido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta perdidas de validacion en nats por token:

| Tokens de entrenamiento | FineWeb | Python |
|---|---|---|
| 0,1 B | 6,186 | 3,353 |
| 0,5 B | 4,129 | 1,442 |
| 1,0 B | 3,768 | 1,230 |
| 2,0 B | 3,541 | 1,121 |
| 2,5 B | 3,478 | 1,112 |

El propio autor advierte de que estas cifras no son directamente comparables con GPT-2 o llm.c porque el 27 % de los datos es Python y el checkpoint no ha recibido el decaimiento de la tasa de aprendizaje.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,3 GB en el repositorio; en bf16 o fp16 el modelo de 125 M parametros requiere aproximadamente 0,25 GB de pesos mas el estado de activaciones, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entreno en una RTX 5080 de 16 GB, pero para inferencia bastan GPUs como RTX 3060, RTX 4060, RTX 4090 o incluso CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas.
- Opciones de despliegue: no hay integracion con vLLM, llama.cpp, Ollama ni TGI; el autor indica usar el codigo del repositorio (`model.py`, `model124.py`, `generate.py`) con PyTorch y tiktoken.
- Latencia y throughput estimados: no disponibles para inferencia; durante el entrenamiento se registraron unos 25,6 mil tokens por segundo en una RTX 5080.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| duru_model_1 | 125,36 M | 1024 | Looped transformer (10 capas unicas, 45 aplicaciones) | Apache 2.0 | Hugging Face, codigo propio |
| GPT-2 124M | 124 M | 1024 | Transformer decoder-only estandar | MIT | Hugging Face, ampliamente soportado |
| GPT-2 124M (llm.c) | 124 M | 1024 | Transformer decoder-only estandar | MIT | Repositorio llm.c |
| Pythia 160M | 160 M | 2048 | Transformer decoder-only estandar | Apache 2.0 | Hugging Face, vLLM, TGI |

La comparativa se limita a modelos de tamano similar porque no hay benchmarks publicados de duru_model_1 que permitan contrastar rendimiento en tareas estandar. Frente a GPT-2 124M, duru_model_1 incorpora FIM para codigo y salida temprana por token, pero carece de ecosistema de despliegue y de evaluaciones publicas.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: continua documentos, no responde preguntas ni sigue ordenes.
- Errores factuales frecuentes y autocontradicciones, pese a una gramatica y estilo fluidos.
- El codigo Python generado suele ser sintacticamente correcto pero logicamente erroneo; el autor recomienda usarlo solo para completados cortos.
- Tendencia a la repeticion si no se aplican los controles de repeticion de `generate.py`.
- Solo ingles y Python; no hay soporte multilingue.
- Entrenado con exactamente 6 bucles: usar menos bucles en inferencia queda fuera de la distribucion de entrenamiento.
- Checkpoint temprano (2,5B tokens, tasa de aprendizaje constante sin decaimiento), por lo que su calidad esta por debajo de la version final que el autor pudiera publicar.
- La licencia del modelo es Apache 2.0, pero los datos de Python derivan de The Stack via StarCoderData, por lo que su uso debe respetar los terminos de The Stack y las licencias del codigo original; FineWeb se distribuye bajo ODC-By 1.0.
- No hay integracion con frameworks de despliegue estandar (vLLM, TGI, llama.cpp), lo que complica su uso en produccion.
- Riesgo de alucinacion alto por el reducido tamano y la ausencia de ajuste por preferencias.

## Enlaces

- Hugging Face: https://huggingface.co/jihun1050/duru_model_1
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset starcoderdata-python-edu: https://huggingface.co/datasets/jon-tow/starcoderdata-python-edu
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
