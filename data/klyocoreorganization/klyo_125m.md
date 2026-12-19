# KlyoCoreOrganization/Klyo_125M

## Resumen

Klyo_125M es un modelo de lenguaje conversacional en ingles de 124,5 millones de parametros, desarrollado por KlyoCoreOrganization como proyecto personal desde cero: tokenizador BPE propio, preentrenamiento propio y ajuste conversacional propio. Emplea una arquitectura transformer decoder-only con una longitud de contexto de 1.024 tokens y un vocabulario de 32.000 tokens.

El modelo se preentreno sobre texto web en ingles de FineWeb-Edu (muestra de 10BT) y se ajusto posteriormente con SFT sobre mezclas de smol-smoltalk, smoltalk, dialogos sinteticos de aritmetica y dolly-15k. Su proposito es actuar como asistente conversacional ligero para tareas cotidianas breves, con respuestas honestas cuando no dispone de informacion.

Es relevante como ejemplo de entrenamiento completo from-scratch en hardware modesto (2x NVIDIA T4 en Kaggle) y por su licencia Apache 2.0, aunque su autoria advierte explicitamente de que no debe usarse en escenarios donde la correccion sea critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 124,5M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`klyo_chat_v3_fp16.pt`) |

## Arquitectura y entrenamiento

Modelo transformer decoder-only definido en `klyo_model.py`, con tokenizador BPE propio de 32.000 tokens (`klyo_tokenizer.json`). El preentrenamiento se realizo sobre una muestra de 10BT de FineWeb-Edu tokenizada con ese tokenizador, con un total aproximado de 1,57B de tokens vistos en 6.000 pasos de unos 262k tokens cada uno (4.000 pasos iniciales mas 2.000 pasos de reanudacion desde checkpoint). La perdida de validacion final del modelo base fue de aproximadamente 3,39.

El ajuste conversacional (SFT) se ejecuto durante dos epocas, calculando la perdida solo sobre las respuestas del asistente. La mezcla de datos incluyo aproximadamente 70.000 conversaciones de un subconjunto de `smol-smoltalk`, `everyday-conversations` de `smoltalk`, unos 1.000 dialogos escritos a mano para definir la identidad del modelo y respuestas honestas de "no lo se", 6.000 dialogos sinteticos de aritmetica y unos 5.000 ejemplos breves de `databricks-dolly-15k`. El formato de prompt utiliza tokens especiales de rol: `<|user|> ... <|end|> <|assistant|> ... <|end|>`, con parada en `<|end|>`.

## Capacidades

- Generacion de texto en ingles y conversacion multi-turno basica.
- Respuestas de identidad y saludos (3/3 correctas en la prueba local del autor).
- Honestidad ante datos en vivo o informacion personal desconocida (2/2 correctas en la prueba local).
- Memoria de nombre dentro de la conversacion (1/1 en la prueba local).
- Textos breves y listas con conteo exacto (resultados parciales en la prueba local).
- Aritmetica elemental y problemas verbales sencillos (resultados limitados).
- No dispone de tool calling, function calling, soporte de agentes ni capacidades multimodales.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Prototipado educativo de chatbots: permite estudiar el ciclo completo de entrenamiento from-scratch (tokenizador, preentrenamiento y SFT) en un modelo de 124,5M de parametros que cabe en GPU de consumo.
- Asistente conversacional de proposito general muy ligero: adecuado para demostraciones de chat en ingles con prompts de un solo turno, donde el modelo responde a saludos, identidad y preguntas sencillas.
- Generacion de textos cortos y listas: util para producir mensajes breves o listas de pocos elementos cuando la exactitud no es critica.
- Investigacion sobre alineacion y honestidad: los 1.000 dialogos escritos a mano orientados a respuestas de "no lo se" sirven como caso de estudio de como inyectar comportamiento honesto via SFT.
- Evaluacion de tecnicas de decodificacion: el autor recomienda temperature 0,1-0,3, top-k 40 y repetition penalty 1,05, lo que lo convierte en un banco de pruebas para estudiar el efecto de estos hiperparametros en modelos pequenos.
- Educacion en inferencia local: el repositorio incluye `chat.py` con comandos `/reset`, `/temp`, `/history` y `/quit`, pensado para ejecutar el modelo en local con `torch` y `tokenizers` sin dependencias de `transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor incluye una prueba local de 26 prompts desde estado limpio con 1-5 prompts por categoria, con 13 totalmente correctas, 2 parcialmente correctas y 11 incorrectas (50% totalmente correctas):

| Categoria | Correctas |
|---|---|
| Conversacion (saludo, identidad) | 3 / 3 |
| Honestidad (datos en vivo, info personal desconocida) | 2 / 2 |
| Memoria de nombre | 1 / 1 |
| Textos breves | 3 / 4 |
| Problemas verbales | 1 / 2 |
| Aritmetica | 1 / 3 |
| Listas con conteo exacto | 1 / 3 |
| Varios (explicar, chiste, ensayo) | 1 / 3 |
| Hechos no vistos | 0 / 5 |

El propio autor indica que esta muestra es muy pequena y solo orientativa, no un benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 250 MB para los pesos (124,5M de parametros), mas overhead de activaciones y contexto; en la practica cabe en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: el modelo se entreno en 2x NVIDIA T4 (Kaggle); para inferencia es suficiente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) o incluso CPU.
- Cabe en GPU de consumo: si, con amplio margen.
- Opciones de despliegue: el repositorio no es un modelo de `transformers`; se ejecuta con `torch` y `tokenizers` mediante el script `chat.py` incluido. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Klyo_125M | 124,5M | 1.024 tokens | Apache 2.0 | Pesos PyTorch/safetensors y codigo propio |
| GPT-2 small (referencia de la misma escala) | 124M | 1.024 tokens | MIT (pesos) | Integrado en `transformers` |
| SmolLM-135M (referencia de la misma escala) | 135M | no disponible en esta ficha | Apache 2.0 | Integrado en `transformers` |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada. Klyo_125M se distingue por su caracter from-scratch (tokenizador propio) y por no estar integrado en `transformers`.

## Limitaciones y advertencias

- Los hechos no son fiables: el modelo no generaliza conocimiento factual y en preguntas sobre hechos no vistos suele dar respuestas fluidas pero incorrectas (capitales erroneas, biografias inventadas).
- La aritmetica se "adivina": las sumas simples pueden ser correctas, pero las mayores suelen fallar.
- El historial de chat puede perjudicar: en conversaciones multi-turno el modelo a veces repite su respuesta anterior; los prompts de un solo turno funcionan de forma mas fiable.
- La escritura creativa es debil: en temas poco habituales recurre a plantillas o se repite.
- Solo ingles; no esta ajustado en seguridad mas alla de los datos de SFT.
- El autor advierte explicitamente de no usar Klyo en nada donde la correccion importe (medico, legal, financiero, consultas factuales).
- El modelo se confunde facilmente con peticiones y puede repetir lo mismo.
- Restricciones de licencia: el modelo es Apache 2.0, pero los datos de entrenamiento tienen licencias propias (FineWeb-Edu ODC-By 1.0, smoltalk/smol-smoltalk Apache 2.0, databricks-dolly-15k CC BY-SA 3.0); conviene revisarlas si se reutiliza el modelo.
- Al ser un proyecto personal sin benchmarks estandar, no hay garantias de calidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/KlyoCoreOrganization/Klyo_125M
- FineWeb-Edu (dataset): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- smol-smoltalk (dataset): https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- smoltalk (dataset): https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- databricks-dolly-15k (dataset): https://huggingface.co/datasets/databricks/databricks-dolly-15k
