# KlyoCore/Klyo_125M

## Resumen

Klyo_125M es un modelo de lenguaje conversacional en ingles de 124,5 millones de parametros, desarrollado por KlyoCore como proyecto personal y entrenado completamente desde cero: tokenizador propio, preentrenamiento propio y ajuste fino conversacional propio. No se apoya en ningun modelo base existente, lo que lo convierte en un ejercicio inusual de entrenamiento end-to-end a pequena escala.

El modelo emplea una arquitectura transformer decoder-only con un vocabulario de 32.000 tokens (BPE propio) y una longitud de contexto de 1.024 tokens. Se entreno sobre una muestra de FineWeb-Edu (sample-10BT) durante aproximadamente 1,57B tokens en dos fases, seguidas de una fase de ajuste fino supervisado (SFT) con mezcla de smol-smoltalk, smoltalk, dialogos escritos a mano y ejemplos de databricks-dolly-15k.

Su relevancia es principalmente didactica y experimental: demuestra el ciclo completo de construccion de un modelo conversacional con recursos minimos (2x NVIDIA T4 en Kaggle) y una licencia permisiva Apache 2.0. No obstante, sus capacidades factuales y aritmeticas son muy limitadas, y el propio autor advierte que no debe usarse en escenarios donde la correccion sea critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (definida en `klyo_model.py`) |
| Parametros totales | 124,5M |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`klyo_chat_v3_fp16.pt`) y safetensors (`model.safetensors`), fp16 |

## Arquitectura y entrenamiento

Klyo_125M es un transformer decoder-only denso con vocabulario propio de 32.000 tokens generado mediante un tokenizador BPE entrenado especificamente para este proyecto (`klyo_tokenizer.json`). El preentrenamiento utilizo texto web en ingles de FineWeb-Edu (muestra sample-10BT), cubriendo aproximadamente 1,57B tokens en 6.000 pasos de unos 262.000 tokens cada uno: una primera ejecucion de 4.000 pasos y una segunda fase de 2.000 pasos reanudada desde el checkpoint. La perdida de validacion final del modelo base fue de aproximadamente 3,39.

La fase de ajuste fino supervisado (SFT) consistio en dos epocas con la perdida calculada unicamente sobre las respuestas del asistente. La mezcla de datos incluyo un subconjunto de smol-smoltalk (unas 70.000 conversaciones), el subconjunto `everyday-conversations` de smoltalk, aproximadamente 1.000 dialogos escritos a mano para definir la identidad del modelo y sus respuestas honestas de "no lo se", 6.000 dialogos aritmeticos sinteticos y unos 5.000 ejemplos cortos de databricks-dolly-15k. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El formato de prompt emplea tokens especiales de rol (`<|user|>`, `<|assistant|>`, `<|end|>`) y la generacion debe detenerse en `<|end|>`.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat multi-turno mediante tokens especiales de rol.
- Conversacion cotidiana breve: saludos, presentacion de identidad y respuestas honestas ante informacion que no puede verificar (datos en vivo, datos personales desconocidos).
- Memoria de nombre dentro de una conversacion (verificado en las pruebas del autor).
- Textos cortos y listas de elementos (con precision limitada cuando se exige un recuento exacto).
- Aritmetica simple y problemas verbales sencillos, con precision irregular.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento extendido (no se mencionan etiquetas think).
- Multilingue: no; exclusivamente ingles.

## Casos de uso

- Prototipado educativo de pipelines de entrenamiento: sirve como referencia completa de tokenizador propio, preentrenamiento y SFT en un unico repositorio, util para quienes quieren replicar el ciclo desde cero con recursos limitados.
- Demos de chatbot ligero en local: con 124,5M de parametros en fp16 (unos 0,25 GB de pesos) puede ejecutarse en CPU o en GPUs de gama baja para demostraciones de conversacion basica.
- Experimentos de investigacion sobre SFT a pequena escala: la mezcla documentada de datos (smol-smoltalk, dialogos manuales, aritmetica sintetica) permite estudiar el efecto de cada componente en un modelo diminuto.
- Pruebas de formato de prompt y tokenizacion: util para validar implementaciones de plantillas de chat con tokens especiales en entornos de ensenanza.
- Generacion de respuestas cortas y plantillas: para tareas de texto breve donde no se requiera precision factual, como saludos o mensajes de relleno en prototipos de interfaz.
- Evaluacion comparativa de modelos pequenos: como linea base de 125M en pruebas internas de calidad conversacional frente a otros modelos diminutos.
- No es adecuado para atencion al cliente en produccion, generacion de codigo, consultas factuales, calculo fiable ni tareas multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor incluye una prueba local propia de 26 prompts desde estado limpio, que no constituye un benchmark:

| Categoria | Correctas |
|---|---|
| Conversacion (saludo, identidad) | 3 / 3 |
| Honestidad (datos en vivo, informacion personal desconocida) | 2 / 2 |
| Memoria de nombre | 1 / 1 |
| Textos cortos | 3 / 4 |
| Problemas verbales | 1 / 2 |
| Aritmetica | 1 / 3 |
| Listas con recuento exacto | 1 / 3 |
| Varios (explicar, chiste, ensayo) | 1 / 3 |
| Hechos no vistos | 0 / 5 |
| Total | 13 completamente correctas, 2 parcialmente correctas, 11 incorrectas (50% completamente correctas) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,25 GB para los pesos en fp16; en la practica cabe holgadamente en cualquier GPU con 1 GB o mas, y puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU moderna; el autor entreno con 2x NVIDIA T4 en Kaggle. No requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo actual (GTX 1650, RTX 3060, RTX 4090, etc.) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el repositorio no es un modelo de `transformers`; se ejecuta con PyTorch puro mediante `chat.py` y requiere `torch` y `tokenizers` (y `safetensors` si se usa `model.safetensors`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, la generacion en GPU es practicamente instantanea, pero no se aportan cifras medidas.
- Parametros de muestreo recomendados por el autor: temperatura 0,1-0,3, top-k 40 y penalizacion de repeticion de aproximadamente 1,05.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Klyo_125M | 124,5M | 1.024 | Apache 2.0 | Hugging Face (PyTorch puro) | Entrenado desde cero, solo ingles, sin benchmarks estandar |
| SmolLM-135M (HuggingFaceTB) | 135M | 2.048 | Apache 2.0 | Hugging Face, transformers, GGUF | Modelo pequeno con evaluaciones publicadas y amplio ecosistema |
| GPT-2 small (OpenAI) | 124M | 1.024 | MIT (pesos) | Hugging Face, transformers | Referencia historica; no es un modelo de chat por si mismo |
| Qwen2.5-0.5B (Alibaba) | 494M | 32.768 | Apache 2.0 | Hugging Face, transformers, GGUF | Mayor tamano y contexto, multilingue, con benchmarks publicados |

La comparacion con SmolLM-135M y Qwen2.5-0.5B es la mas directa en la categoria de modelos diminutos con licencia permisiva; ambos ofrecen contextos mayores y evaluaciones publicadas, mientras que Klyo_125M destaca unicamente por su naturaleza from-scratch y su documentacion transparente del proceso.

## Limitaciones y advertencias

- Los hechos no son fiables: el modelo no generaliza conocimiento factual y ante preguntas no vistas suele producir respuestas fluidas pero incorrectas (capitales erroneas, biografias inventadas).
- La aritmetica es aproximada: las sumas simples pueden acertar, pero las operaciones mayores suelen fallar.
- El historial de chat puede perjudicar: en conversaciones multi-turno a veces repite su respuesta anterior; los prompts de un solo turno funcionan de forma mas fiable.
- La escritura creativa es debil: en temas poco habituales recurre a plantillas o se repite.
- Solo ingles; no hay soporte multilingue.
- No esta ajustado en seguridad mas alla de los datos de entrenamiento descritos (sin RLHF ni filtros de seguridad documentados).
- El autor advierte explicitamente de no usarlo en contextos donde la correccion sea critica: medicina, legal, finanzas o consultas factuales.
- Restricciones de licencia: el modelo es Apache 2.0, pero los datos de entrenamiento tienen sus propias licencias (FineWeb-Edu ODC-By 1.0, smoltalk/smol-smoltalk Apache 2.0, databricks-dolly-15k CC BY-SA 3.0); conviene revisarlas si se reutiliza el modelo.
- El repositorio no es un modelo de `transformers`: requiere cargar el codigo y los pesos manualmente, lo que complica su integracion en pipelines estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KlyoCore/Klyo_125M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset databricks-dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
