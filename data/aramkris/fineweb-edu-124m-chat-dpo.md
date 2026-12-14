# aramkris/fineweb-edu-124m-chat-dpo

## Resumen

FineWeb-Edu 124M chat (SFT + DPO) es un modelo de lenguaje de 124 millones de parámetros entrenado desde cero con arquitectura GPT por el autor aramkris, dentro del proyecto tinystories-ARM-model. Se trata de la variante conversacional del modelo base FineWeb-Edu 124M, obtenida tras una fase de ajuste supervisado (SFT) y una posterior optimización con DPO (Direct Preference Optimization) orientada específicamente a reducir la repetición en las respuestas.

El modelo responde en un formato plano de turnos `User: …` / `Assistant: …` sin tokens especiales, y cierra sus respuestas con el token `<|endoftext|>`. Su entrenamiento de DPO se realizó con 2.000 preguntas de smol-smoltalk, prefiriendo la respuesta de referencia frente a la respuesta greedy del modelo SFT, en una ejecución de 19 minutos sobre un Mac con chip M5.

Es relevante como ejemplo reproducible de pipeline completo (preentrenamiento, SFT y DPO) para modelos pequeños de investigación: demuestra que el DPO puede reducir a la mitad la repetición (del 12,4 % al 6,5 % de 4-gramas repetidos) y aumentar la tasa de respuestas que terminan solas (del 70 % al 86 %), con un coste mínimo en la pérdida sobre respuestas de referencia (de 1,156 a 1,196) y prácticamente sin variación en la media de benchmarks (38,5 frente a 38,4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT (transformer decoder-only) entrenado desde cero |
| Parametros totales | 124M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt, best_model_params.pt) |

## Arquitectura y entrenamiento

El modelo es un GPT decoder-only de 124 millones de parámetros entrenado desde cero en el framework tinystories-ARM-model. El preentrenamiento del modelo base utilizó los datasets BaoMinhTran/mini-fineweb-edu y HuggingFaceTB/cosmopedia. Sobre ese modelo base se aplicó primero un ajuste supervisado (SFT) con HuggingFaceTB/smol-smoltalk, dando lugar a aramkris/fineweb-edu-124m-chat-sft, y posteriormente una fase de DPO.

La fase de DPO se realizó con 2.000 preguntas de smol-smoltalk, donde la respuesta de referencia se prefirió frente a la respuesta greedy generada por el propio modelo SFT. El objetivo principal era penalizar la repetición. El proceso completo de DPO tardó 19 minutos en un Mac con chip M5. El modelo emplea la tokenización de GPT-2 (tiktoken, encoding "gpt2") y no utiliza tokens especiales de chat: el formato de conversación es texto plano con prefijos `User:` y `Assistant:` y terminación con `<|endoftext|>`.

## Capacidades

- Generación de texto conversacional en inglés en formato de turnos `User:` / `Assistant:`.
- Respuestas de una sola vuelta orientadas a preguntas generales; el modelo cierra la respuesta con `<|endoftext|>` en el 86 % de los casos medidos.
- Reducción de repetición mediante DPO: 6,5 % de 4-gramas repetidos frente al 12,4 % del modelo SFT.
- Capacidad de seguir instrucciones básicas heredada del ajuste SFT con smol-smoltalk.
- No dispone de soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Experimentación académica con pipelines de alineación: el modelo sirve como caso reproducible para estudiar el efecto del DPO sobre repetición y terminación de respuestas en modelos pequeños, con métricas publicadas (loss, 4-gramas repetidos, tasa de finalización).
- Prototipado de chatbots de juguete en local: puede ejecutarse en CPU o en portátiles modestos gracias a sus 124M de parámetros, útil para validar interfaces de chat antes de pasar a modelos mayores.
- Enseñanza de entrenamiento desde cero: el repositorio tinystories-ARM-model y las fases base, SFT y DPO documentan el ciclo completo, por lo que es adecuado como material didáctico de fine-tuning y DPO.
- Evaluación de técnicas de preferencia: permite comparar directamente el modelo SFT frente al SFT+DPO con las métricas del autor para estudiar el equilibrio entre fidelidad a la referencia y reducción de repetición.
- Generación de texto corto en inglés con baja repetición: adecuado para tareas donde importa que la salida termine de forma natural y no entre en bucles, como resúmenes breves o respuestas de una frase.
- Base para ablaciones de investigación: al ser un modelo pequeño y con licencia MIT, se puede reentrenar o ajustar con presupuestos de cómputo muy reducidos (el DPO completo tardó 19 minutos en un M5).

## Benchmarks y rendimiento

El autor publica métricas medidas sobre 100 preguntas reservadas con decodificación greedy:

| Modelo | Loss en respuestas de referencia | 4-gramas repetidos | Respuestas que terminan | Media en benchmarks |
|---|---|---|---|---|
| SFT | 1,156 | 12,4 % | 70 % | 38,5 |
| Este modelo (SFT + DPO) | 1,196 | 6,5 % | 86 % | 38,4 |
| Modelo base | no disponible | no disponible | no disponible | 42,3 |

El autor indica que el ajuste de instrucciones cuesta unos 4 puntos de media en los cinco benchmarks evaluados (de 42,3 del base a 38,4-38,5 en las variantes chat). No se detallan los nombres de los cinco benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 124M de parámetros en precisión completa (FP32) el modelo ocupa aproximadamente 0,5 GB, y en FP16 alrededor de 0,25 GB.
- GPU recomendadas: no se especifican; el autor ejecuta la inferencia en CPU y el entrenamiento DPO en un Mac con chip M5.
- Cabe en cualquier GPU de consumo e incluso en CPU; el ejemplo de uso del autor carga el modelo en CPU.
- Opciones de despliegue: el repositorio tinystories-ARM-model incluye scripts propios (`infra.model_store`, `inference.load_model`, `sft.answer`); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el único dato temporal es que el DPO completo tardó 19 minutos en un M5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| fineweb-edu-124m-chat-dpo (este) | 124M | no disponible | MIT | SFT + DPO contra repetición; media 38,4 en cinco benchmarks |
| aramkris/fineweb-edu-124m-chat-sft | 124M | no disponible | MIT | Mismo modelo antes de DPO; 12,4 % de 4-gramas repetidos, 70 % de respuestas terminadas |
| aramkris/fineweb-edu-124m-base | 124M | no disponible | MIT | Modelo base sin ajuste; media 42,3 en los mismos cinco benchmarks |
| GPT-2 124M (referencia de tamaño) | 124M | 1.024 tokens | MIT | Alternativa de tamaño comparable; no se dispone de comparación directa en la información proporcionada |

No se dispone de comparaciones con otros modelos de 124M fuera de la familia del autor.

## Limitaciones y advertencias

- Conocimiento factual muy limitado: el propio autor advierte que el modelo responde con la forma correcta pero con el conocimiento del modelo base, por lo que sus respuestas son verosímiles y a menudo incorrectas en datos factuales.
- Riesgo alto de alucinación en preguntas de conocimiento general, dado el tamaño de 124M y el entrenamiento desde cero.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El modelo solo soporta inglés; no hay capacidades multilingües.
- La longitud de contexto no está documentada, lo que dificulta planificar conversaciones multi-turno largas.
- El formato de chat es texto plano (`User:` / `Assistant:`) sin tokens especiales; no es compatible directamente con plantillas de chat estándar de servidores de inferencia.
- El ajuste de instrucciones degrada la media de benchmarks en unos 4 puntos respecto al modelo base (42,3 frente a 38,4).
- Licencia MIT: permite uso comercial, pero el modelo no está pensado para producción por su fiabilidad factual.
- No hay soporte de tool calling, agentes ni multimodalidad.

## Enlaces

- Hugging Face: https://huggingface.co/aramkris/fineweb-edu-124m-chat-dpo
- Modelo base: https://huggingface.co/aramkris/fineweb-edu-124m-base
- Modelo SFT: https://huggingface.co/aramkris/fineweb-edu-124m-chat-sft
- Repositorio de entrenamiento: https://github.com/a-ramakrishnan/tinystories-ARM-model
- Dataset mini-fineweb-edu: https://huggingface.co/datasets/BaoMinhTran/mini-fineweb-edu
- Dataset cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
