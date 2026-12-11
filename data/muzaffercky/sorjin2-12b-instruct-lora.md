# muzaffercky/Sorjin2-12B-Instruct-LoRA

## Resumen

Sorjin2-12B-Instruct-LoRA es un adaptador LoRA de ajuste por instrucciones para el modelo kurdo Sorjin2-12B-Instruct, desarrollado por el usuario muzaffercky. Su funcion es corregir el idioma de respuesta del modelo base: mientras que Sorjin2-12B-Instruct (gemma-4-12B-it con el adaptador de preentrenamiento continuo Sorjin2-LoRA fusionado) responde en turco a preguntas en kurmanji, este adaptador le ensena a responder en kurmanji (kurdo septentrional, escritura latina).

El adaptador se entrena sobre un subconjunto limpio del dataset kurdish-ins, compuesto por 29.985 conversaciones de entrenamiento (17,5 millones de tokens) y 537 de evaluacion. Solo se entrenan las proyecciones de atencion y MLP de las 48 capas de texto, con un total de 131 millones de parametros entrenables (1,1% del modelo de 12,2 mil millones). El checkpoint publicado corresponde al paso 3.700, con la menor perdida de evaluacion (1,932 frente a 3,235 antes del entrenamiento).

Es relevante porque aborda un problema practico concreto: la transferencia de capacidades de un modelo grande multilingue a una lengua de bajos recursos como el kurmanji, con evidencia cuantitativa del cambio de idioma en las respuestas (de 8,1% de letras exclusivamente turcas a 0%). El adaptador no es autonomo: requiere cargar el modelo base Sorjin2-12B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (gemma-4-12B-it via Sorjin2-12B-Instruct) |
| Parametros totales | 12,2 mil millones (modelo base); 131 millones entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (maximo de las conversaciones de entrenamiento); contexto del modelo base no disponible |
| Tipos de cuantizacion | no disponible (entrenado en bfloat16 sin cuantizacion) |
| Idiomas soportados | ku, kmr (kurdo kurmanji, escritura latina) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32 con alpha 64 y dropout 0,05 sobre las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` de las 48 capas de texto del modelo base, sumando 328 modulos objetivo. El entrenamiento se realizo en bfloat16 sin cuantizacion, con batch de 16 conversaciones (4 x 4 de acumulacion de gradientes), 3.750 pasos (dos epocas), tasa de aprendizaje 1e-4 con schedule coseno y 3% de warmup, weight decay 0,01 y clipping de gradiente 1,0. Todo ello en una sola H100 de 80 GB durante aproximadamente 4,5 horas.

Los datos provienen de una copia limpiada de muzaffercky/kurdish-ins: preguntas en kurmanji generadas por Gemini con respuestas copiadas literalmente de fineweb-2 `kmr_Latn` y tesis en kurmanji. El script de limpieza repara letras corruptas (por ejemplo, `þ` por `ş`) y descarta los pares sin forma correcta unica, conservando 30.927 de 32.991 pares; despues se eliminan 338 duplicados y 67 conversaciones de mas de 2.048 tokens (las respuestas largas se descartan enteras, no se truncan). Cada conversacion es una secuencia unica: el prompt renderizado por la plantilla de chat, seguido de la respuesta y el marcador de fin de turno `<turn|>`; solo se entrena sobre la respuesta y el marcador. Un cuarto de las conversaciones comienza con uno de dos system prompts en kurmanji. El modelo se entreno sin modo de razonamiento: cada prompt termina con el bloque de pensamiento vacio de la plantilla.

## Capacidades

- Generacion de texto conversacional en kurdo kurmanji (escritura latina), con respuestas en el idioma del usuario.
- Ajuste por instrucciones sobre el modelo base, incluyendo el uso de system prompts en kurmanji.
- Respuesta a preguntas de conocimiento general y academicas, heredando el conocimiento multilingue del modelo base.
- Capacidad multilingue del modelo base (gemma-4-12B-it), aunque el adaptador esta orientado a kurmanji.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- No se documenta capacidad de vision ni audio en la informacion disponible.
- No se documenta modo de pensamiento (thinking mode): el entrenamiento excluye explicitamente el bloque de pensamiento.

## Casos de uso

- Atencion al cliente en kurmanji: el modelo puede mantener conversaciones multi-turno en kurmanji con respuestas en el idioma del usuario, corrigiendo el comportamiento del modelo base que respondia en turco.
- Generacion de contenido editorial en kurmanji: redaccion de articulos o resumenes en registro web y academico, aprovechando que las respuestas de entrenamiento provienen de textos reales y tesis.
- Traduccion asistida turco-kurmanji: el modelo base conserva capacidades multilingues y el adaptador fuerza la salida en kurmanji, util para flujos de traduccion con revision humana.
- Investigacion en procesamiento de lenguas de bajos recursos: el adaptador sirve como caso de estudio reproducible de ajuste por instrucciones sobre un modelo grande con datos escasos (17,5 millones de tokens).
- Educacion y divulgacion: respuestas a preguntas en kurmanji sobre temas academicos, con la advertencia de que el registro es de texto web y tesis, no de asistente.
- Prototipado de asistentes conversacionales en kurmanji: integracion mediante la libreria PEFT y transformers, con la plantilla de chat original de gemma-4-12B-it.
- Evaluacion de sesgos linguisticos: el modelo permite medir la transferencia de idioma en modelos multilingues mediante la proporcion de letras exclusivas de cada idioma.

## Benchmarks y rendimiento

| Metrica | Antes del adaptador | Despues del adaptador |
|---|---|---|
| Perdida de evaluacion (entropia cruzada por token de respuesta) | 3,235 | 1,932 |
| Letras exclusivamente turcas en respuestas (7 preguntas, decodificacion greedy) | 8,1% | 0% |
| Letras exclusivamente kurmanji en respuestas | 0,1% | 10-12% |

El modelo base gemma-4-12B-it presenta un 12,0% de letras exclusivamente kurmanji en las mismas pruebas. El autor indica que los resultados de benchmarks y las comparaciones con gemma-4-12B-it y Sorjin1.1 se anadiran mas adelante.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA anade 131 millones de parametros (unos 0,26 GB en bfloat16) al modelo base de 12,2 mil millones de parametros (aproximadamente 24 GB en bfloat16).
- GPU recomendadas: H100 80 GB o A100 80 GB para inferencia en bfloat16 sin cuantizacion; el entrenamiento se realizo en una H100 80 GB durante 4,5 horas.
- GPU de consumo: no se documenta el comportamiento en GPUs de consumo; con cuantizacion de 4 bits el modelo base podria caber en tarjetas de 24 GB, pero no hay datos publicados.
- Opciones de despliegue: transformers con la libreria PEFT (carga del adaptador sobre el modelo base), tal como muestra la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sorjin2-12B-Instruct-LoRA | 12,2B (131M entrenables) | 2.048 tokens de entrenamiento | Ajuste por instrucciones en kurmanji | no disponible | Hugging Face (6 descargas) |
| Sorjin2-12B-Instruct | 12,2B | no disponible | gemma-4-12B-it + preentrenamiento continuo en kurmanji | no disponible | Hugging Face |
| gemma-4-12B-it | 12,2B | no disponible | Modelo base multilingue | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Con decodificacion greedy, algunas respuestas entran en bucle y repiten una frase hasta el limite de tokens; se recomienda muestreo y, si es necesario, una penalizacion de repeticion suave.
- Las respuestas de entrenamiento son pasajes web y de tesis, no respuestas de asistente; el modelo tiende a responder en ese registro, con parrafos largos y continuos en lugar de respuestas breves y estructuradas.
- Las preguntas fueron escritas por un modelo y las respuestas no se redactaron para ellas, por lo que algunas respuestas solo responden parcialmente a la pregunta.
- El adaptador no se aplica directamente a google/gemma-4-12B-it, solo a Sorjin2-12B-Instruct.
- La licencia no esta disponible, lo que impide confirmar si se permite el uso comercial.
- El contexto de entrenamiento esta limitado a 2.048 tokens; no se documenta el comportamiento con contextos mas largos.
- El adaptador esta orientado exclusivamente al kurmanji en escritura latina; no se documenta soporte de otros dialectos kurdos ni de la escritura arabe.
- Riesgo de alucinacion inherente al modelo base, no evaluado especificamente para este adaptador.
- No se documentan sesgos conocidos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muzaffercky/Sorjin2-12B-Instruct-LoRA
- Modelo base: https://huggingface.co/muzaffercky/Sorjin2-12B-Instruct
- Adaptador de preentrenamiento continuo: https://huggingface.co/muzaffercky/Sorjin2-LoRA
- Modelo gemma-4-12B-it: https://huggingface.co/google/gemma-4-12B-it
- Dataset: https://huggingface.co/datasets/muzaffercky/kurdish-ins
- Script de limpieza: https://github.com/cikay/kurdish_ins
