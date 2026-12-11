# KlyoCoreOrganization/Klyo_125M

## Resumen

Klyo_125M es un modelo de lenguaje conversacional en inglés de 124,5 millones de parámetros desarrollado por KlyoCoreOrganization como proyecto personal. Se trata de un modelo entrenado completamente desde cero: tokenizador propio (BPE de 32.000 tokens), preentrenamiento propio y ajuste fino conversacional propio, sin partir de ningún modelo base existente. Su objetivo es actuar como un asistente pequeño que mantiene conversaciones naturales, ayuda en tareas cotidianas breves y admite honestamente cuando no sabe algo.

Arquitectónicamente es un transformer decoder-only con una longitud de contexto de 1.024 tokens, entrenado sobre texto web en inglés de FineWeb-Edu y ajustado con instrucciones mediante SFT sobre mezclas de smol-smoltalk, smoltalk, dolly-15k y diálogos sintéticos. El modelo vio aproximadamente 1.570 millones de tokens durante el preentrenamiento, con una pérdida de validación final de 3,39 en el modelo base.

Es relevante como ejemplo didáctico de pipeline completo de entrenamiento de un modelo pequeño desde cero, con decisiones documentadas sobre tokenizador, formato de prompt y mezcla de datos. No obstante, sus capacidades son muy limitadas: el propio autor advierte que no debe usarse en contextos donde la corrección sea crítica. El modelo se distribuye con licencia Apache 2.0 y pesos en fp16 (safetensors y .pt), acompañados del código de definición del modelo y un script de chat por línea de comandos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 124,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y PyTorch .pt (fp16) |

## Arquitectura y entrenamiento

Klyo_125M es un transformer decoder-only implementado en PyTorch puro (archivo `klyo_model.py`), sin integración con la librería `transformers`. Emplea un tokenizador BPE propio de 32.000 tokens (`klyo_tokenizer.json`) entrenado específicamente para este proyecto. El prompt sigue el formato con tokens especiales de rol: `<|user|> {mensaje} <|end|> <|assistant|> {respuesta} <|end|>`, y la generación debe detenerse en `<|end|>`.

El preentrenamiento se realizó sobre una muestra de 10B tokens de FineWeb-Edu (tokenizada con el tokenizador propio), con un total de aproximadamente 1.570 millones de tokens vistos en 6.000 pasos de unas 262.000 tokens cada uno: una primera ejecución de 4.000 pasos y una segunda fase de 2.000 pasos reanudada desde el checkpoint. La pérdida de validación final del modelo base fue de aproximadamente 3,39. El ajuste fino supervisado (SFT) se extendió durante dos épocas con la pérdida calculada únicamente sobre las respuestas del asistente, usando una mezcla de unas 70.000 conversaciones de smol-smoltalk, conversaciones cotidianas de smoltalk, alrededor de 1.000 diálogos escritos a mano que definen la identidad del modelo y sus respuestas honestas, 6.000 diálogos sintéticos de aritmética y unos 5.000 ejemplos breves de databricks-dolly-15k. El entrenamiento se ejecutó en Kaggle con 2 GPU NVIDIA T4. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés con respuestas breves y listas cortas.
- Conversación multi-turno básica, aunque con tendencia a repetir respuestas previas.
- Respuestas de identidad y saludos definidas mediante diálogos escritos a mano.
- Comportamiento de honestidad aprendido: admite no poder consultar datos en vivo o no conocer información personal.
- Aritmética simple (sumas pequeñas), con errores frecuentes en operaciones mayores.
- Memoria de nombres dentro de una conversación (caso validado en las pruebas del autor).
- No soporta tool calling ni function calling de forma documentada.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Prototipado educativo de pipelines de entrenamiento: sirve para estudiar de extremo a extremo cómo se entrena un tokenizador BPE, se preentrena un transformer pequeño y se aplica SFT con formato de roles, gracias a que el repositorio incluye código y tokenizador.
- Asistente de demostración en entornos controlados: puede gestionar saludos, identidad y conversaciones cotidianas breves en inglés, adecuado para demos y pruebas de interfaz de chat sin requisitos de corrección.
- Generación de textos cortos y listas: produce respuestas breves y listas de pocos elementos, útil para maquetar ejemplos de UI o pruebas de formato de salida.
- Investigación sobre calibración y honestidad en modelos pequeños: los diálogos escritos a mano que enseñan a admitir desconocimiento permiten estudiar cómo se comporta un modelo de 125M ante preguntas sin respuesta.
- Banco de pruebas de inferencia en hardware modesto: con 124,5M de parámetros y pesos fp16 (unos 250 MB), permite validar scripts de chat, muestreo y gestión de contexto en GPU de consumo o incluso CPU.
- Experimentos de ajuste fino posteriores: al ser Apache 2.0 y estar en PyTorch puro, sirve como base para probar técnicas de SFT, DPO o cuantización en un modelo de juguete antes de escalar a modelos mayores.
- Evaluación de límites de contexto: con 1.024 tokens, es útil para medir el impacto de la longitud de contexto en la coherencia de conversaciones multi-turno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor incluye una prueba local cualitativa con 26 prompts desde estado limpio, con 1-5 prompts por categoría, cuyos resultados se reproducen a continuación como indicación, no como benchmark:

| Categoria | Aciertos |
|---|---|
| Conversación (saludo, identidad) | 3 / 3 |
| Honestidad (datos en vivo, información personal desconocida) | 2 / 2 |
| Memoria de nombres | 1 / 1 |
| Textos cortos | 3 / 4 |
| Problemas verbales | 1 / 2 |
| Aritmética | 1 / 3 |
| Listas con recuento exacto | 1 / 3 |
| Varios (explicar, chiste, ensayo) | 1 / 3 |
| Hechos no vistos | 0 / 5 |
| Total | 13 correctas, 2 parciales, 11 incorrectas (50 % correctas) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 250 MB en fp16 para los pesos; el consumo real depende del runtime y del tamaño de lote, pero cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: el autor entrenó en 2 GPU NVIDIA T4; para inferencia basta una T4, una RTX 3060 o cualquier GPU con al menos 1-2 GB de VRAM libre.
- Cabe en GPU de consumo: sí, en cualquier GPU con 2 GB o más (GTX 1650, RTX 3050, RTX 4090, etc.). También puede ejecutarse en CPU, dado el tamaño reducido.
- Opciones de despliegue: el repositorio no es un modelo `transformers`, por lo que vLLM, TGI u Ollama no lo soportan de forma nativa sin conversión. El despliegue documentado es mediante PyTorch puro con `chat.py` y la dependencia `tokenizers`. Sería necesaria una conversión manual para integrarlo en otros runtimes.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Formato |
|---|---|---|---|---|---|
| Klyo_125M | 124,5 M | 1.024 | Apache 2.0 | Inglés | safetensors / .pt |
| GPT-2 small | 124 M | 1.024 | MIT | Inglés | safetensors |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Inglés | safetensors |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | Multilingüe | safetensors |

La comparación se limita a parámetros, contexto, licencia e idiomas, ya que no hay benchmarks publicados de Klyo_125M que permitan contrastar rendimiento. GPT-2 small y SmolLM-135M son los equivalentes más cercanos en tamaño; Qwen2.5-0.5B se incluye como referencia de la siguiente escala, con contexto muy superior. Klyo_125M se distingue por su naturaleza didáctica (tokenizador y código propios) y por un ajuste conversacional específico, pero carece de la integración con `transformers` y del ecosistema de herramientas de los modelos citados.

## Limitaciones y advertencias

- Los hechos no son fiables: el modelo no generaliza conocimiento factual y ante preguntas sobre hechos no vistos suele responder con fluidez pero de forma incorrecta (capitales erróneas, biografías inventadas).
- La aritmética es aproximada: las sumas simples pueden acertar, pero las operaciones mayores suelen fallar.
- El historial de chat puede perjudicar: en conversaciones multi-turno tiende a repetir su respuesta anterior; los prompts de un solo turno funcionan de forma más fiable.
- La escritura creativa es débil: ante temas poco habituales recurre a plantillas o se repite.
- Solo inglés, sin soporte multilingüe.
- No está ajustado en seguridad más allá de los datos de entrenamiento descritos.
- El autor desaconseja explícitamente su uso en contextos donde la corrección sea crítica (médico, legal, financiero, consultas factuales).
- La licencia del modelo es Apache 2.0, pero los datos de entrenamiento tienen sus propias licencias (FineWeb-Edu ODC-By 1.0, smoltalk/smol-smoltalk Apache 2.0, dolly-15k CC BY-SA 3.0); conviene revisarlas si se reutiliza el modelo.
- No es un modelo `transformers`: requiere descargar todos los archivos, instalar `torch` y `tokenizers`, y ejecutar `chat.py`; el muestreo recomendado es temperatura 0,1-0,3, top-k 40 y penalización de repetición de aproximadamente 1,05.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KlyoCoreOrganization/Klyo_125M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset databricks-dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k
