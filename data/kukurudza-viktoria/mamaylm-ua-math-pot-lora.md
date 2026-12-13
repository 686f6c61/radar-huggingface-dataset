# Kukurudza-Viktoria/mamaylm-ua-math-pot-lora

## Resumen

MamayLM-ua-math-pot-lora es un adaptador LoRA publicado por Kukurudza-Viktoria sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4.000 millones de parametros derivado de la familia Gemma 3. El adaptador especializa el modelo en la resolucion de problemas de matematicas de quinto de primaria en ucraniano mediante la tecnica de program-of-thought: en lugar de responder con el resultado numerico directamente, el modelo genera un pequeno programa en Python cuyo resultado se extrae de la variable `answer` tras ejecutarlo en un sandbox.

El modelo surge como entrega de la tarea 4 del curso UCU AI 2026, en el marco de la competicion de Kaggle *Ukrainian School Math with Small LLMs*. Su relevancia practica esta en que demuestra que un adaptador de apenas 29,8 millones de parametros entrenables (0,69 % del total) puede elevar la precision en validacion del 70,3 % en zero-shot al 98,4 % con un prompt corto, superando incluso al modelo base con un prompt largo artesanal (97,7 %). Es, por tanto, un caso de estudio util sobre destilacion de prompts y autodestilacion con rejection sampling aplicada a un dominio muy acotado.

El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador en formato safetensors, no el modelo completo. La licencia es la de Gemma, heredada del modelo base, lo que impone las condiciones de uso de Google para Gemma 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder de Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | Aproximadamente 4.000 millones en el modelo base; el adaptador anade 29,8 millones entrenables (0,69 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en la configuracion de inferencia indicada (`max_seq_length=4096`); el entrenamiento uso 1.024 |
| Tipos de cuantizacion | QLoRA 4-bit para el entrenamiento; la inferencia de referencia se hace con `load_in_4bit=False` (precision completa del adaptador sobre el base) |
| Idiomas soportados | Ucraniano (entrenamiento y evaluacion); la model card declara `uk` y los tags de Hugging Face indican `en` |
| Licencia | gemma (terminos de uso de Gemma) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un transformer decoder de la familia Gemma 3 con torre de vision. El LoRA se inserta en todas las proyecciones de atencion y MLP del modelo de lenguaje, dejando la torre de vision congelada. La configuracion es r = 16, alpha = 16 y dropout = 0, con 29,8 millones de parametros entrenables. El entrenamiento se hizo con QLoRA (base en 4 bits) usando Unsloth 2026.12.3, Transformers 5.17, TRL 1.15 y torch 2.11 sobre una GPU Kaggle T4 sin bf16, por lo que el computo se hizo en fp32. Se entrenaron 2 epocas con tasa de aprendizaje 2e-4 (lineal, 10 pasos de warm-up), AdamW de 8 bits, weight decay 0,01, longitud maxima 1.024, empaquetado de secuencias activado y perdida calculada solo sobre la respuesta del asistente. El tiempo de entrenamiento fue de aproximadamente 13 minutos y la perdida final de entrenamiento quedo en torno a 0,03.

Los datos de entrenamiento proceden del dataset Kukurudza-Viktoria/ua-math-pot-sft, con 1.215 problemas y soluciones en Python verificadas, construido por autodestilacion con rejection sampling. El `train.csv` original de la competicion (1.526 problemas) se dividio en 1.220 para entrenamiento y 306 para validacion fija, estratificada por habilidad con `random_state=42`; los conjuntos de validacion y test nunca se usaron para entrenar. El modelo base, con un prompt largo artesanal denominado `pot4` (instrucciones, referencia de unidades, pistas de herramientas y una demostracion sobre un problema inventado), resolvio cada problema del conjunto de entrenamiento de forma greedy; el codigo generado se ejecuto y se conservo solo si el resultado coincidia con la respuesta de referencia (1.185 de 1.220). Para los 35 fallos restantes se muestrearon 4 respuestas adicionales con temperatura 0,8 y top-p 0,95, conservando la primera correcta, hasta alcanzar 1.215 de 1.220. En los ejemplos de entrenamiento el prompt largo se sustituyo por el prompt corto de inferencia, de modo que el modelo aprende a comportarse como si hubiera recibido las instrucciones completas. No se usaron modelos ni datos externos.

## Capacidades

- Generacion de codigo Python a partir de enunciados de problemas matematicos en ucraniano, con salida en un unico bloque ` ```python `.
- Razonamiento matematico mediante program-of-thought: el resultado se obtiene ejecutando el programa, no leyendolo del texto.
- Resolucion de problemas verbales de quinto de primaria de 29 habilidades distintas del curriculo ucraniano.
- Uso de herramientas predefinidas en el sandbox: `Fraction`, `math`, `Decimal` sustituido por `Fraction` exacta (acepta coma decimal, por ejemplo `Decimal('3,139')`) y `round_to(x, step)` para redondeo half-up a multiplos de 10, 100, 1000, etc.
- Generacion conversacional en un unico turno de usuario, sin system prompt y sin ejemplos en el prompt de inferencia.
- Parada controlada mediante el token `<end_of_turn>` y `max_new_tokens=400`.
- No se documentan capacidades de tool calling general, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think en el adaptador.

## Casos de uso

- Correccion automatica de deberes de matematicas de primaria en ucraniano: el modelo recibe el enunciado y una habilidad, genera un programa Python y el sistema ejecuta el codigo en un sandbox para obtener la respuesta exacta, evitando errores de calculo aritmetico del propio modelo.
- Generacion de soluciones paso a paso verificables: al producir codigo ejecutable, cada respuesta puede auditarse y reproducirse, lo que resulta adecuado para entornos educativos que exigen trazabilidad del resultado.
- Construccion de un banco de ejercicios resueltos: dado un conjunto de problemas nuevos del mismo curriculo, el adaptador genera programas que sirven como soluciones de referencia tras validacion automatica contra la respuesta esperada.
- Integracion en pipelines de evaluacion educativa: el adaptador puede desplegarse junto al modelo base para comparar estrategias (zero-shot, chain-of-thought y program-of-thought) sobre el mismo conjunto de validacion, como se hizo en la model card.
- Prototipado de tutores conversacionales en ucraniano: con un contexto de 4.096 tokens y un unico turno, encaja en flujos donde el estudiante envia un problema y recibe una solucion ejecutable, sin necesidad de memoria multi-turno.
- Investigacion sobre destilacion de prompts: el adaptador es un ejemplo reproducible de como un prompt largo con demostraciones puede comprimirse en un prompt corto mediante ajuste fino, util para estudiar tecnicas de autodestilacion con rejection sampling.
- Despliegue en hardware modesto para experimentacion: al ser un adaptador de 0,2 GB sobre un base de 4.000 millones de parametros, puede cargarse en GPUs de consumo con cuantizacion del base, lo que facilita pruebas locales del pipeline de generacion y ejecucion de codigo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de validacion (306 problemas de `train.csv`, 29 habilidades), decodificacion greedy y exact match tras normalizacion al formato de la competicion:

| Modelo | Prompt | Precision en validacion |
|---|---|---|
| MamayLM (base) | zero-shot | 70,3 % |
| MamayLM (base) | chain-of-thought | 83,7 % |
| MamayLM (base) | program-of-thought, `pot4` (largo) | 97,7 % |
| MamayLM + este LoRA | prompt corto | 98,4 % |
| MamayLM + este LoRA | `pot4` (largo) | 97,7 % |

En la clasificacion publica de Kaggle (30 % del conjunto de test): base + `pot4` obtuvo 0,97284 y este LoRA + prompt corto obtuvo 0,98689.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa 0,2 GB; el modelo base de 4.000 millones de parametros requiere aproximadamente 8 GB en fp16 y alrededor de 3-4 GB con cuantizacion de 4 bits, mas el espacio del adaptador y del contexto.
- GPU recomendadas: el entrenamiento se realizo en una Kaggle T4 (16 GB). Para inferencia, una RTX 4090 (24 GB) o una A100/H100 permiten cargar el base en fp16 con holgura; una RTX 3060 de 12 GB o similar es suficiente con el base cuantizado a 4 bits.
- Cabe en GPU de consumo: si, con cuantizacion del modelo base; en precision completa del adaptador sobre base fp16 se recomienda al menos 16 GB.
- Opciones de despliegue: la model card usa Unsloth (`FastModel.from_pretrained` con `load_in_4bit=False` y `max_seq_length=4096`); al ser un adaptador PEFT sobre Gemma 3, es compatible con el ecosistema de Transformers y PEFT, y previsiblemente con vLLM y TGI si se fusiona o se sirve como adaptador, aunque no se documenta en la model card. No se menciona soporte de llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. La generacion de referencia es greedy con `max_new_tokens=400`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en validacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM + este LoRA | ~4.000 M (29,8 M entrenables) | 4.096 tokens | 98,4 % (prompt corto) | gemma | Hugging Face, adaptador PEFT |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | ~4.000 M | no disponible | 97,7 % (prompt `pot4` largo) | gemma | Hugging Face |
| MamayLM base con chain-of-thought | ~4.000 M | no disponible | 83,7 % | gemma | Hugging Face |
| MamayLM base zero-shot | ~4.000 M | no disponible | 70,3 % | gemma | Hugging Face |

No se dispone de datos de otros modelos de la competicion en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Requiere un sandbox de ejecucion de codigo con `Fraction`, `math`, `Decimal` sustituido por `Fraction` exacta y `round_to(x, step)`; el modelo no emite el resultado numerico final por si mismo.
- Errores residuales documentados: conversiones de unidades de masa (a veces usa 1 t = 100 c en lugar de 10 c) y problemas de porcentajes en los que la cantidad dada es el descuento y no el precio.
- Entrenado y evaluado unicamente con problemas de quinto de primaria de la competicion; no hay evidencia de generalizacion a otros niveles, otros curriculos ni otras lenguas.
- La model card declara ucraniano como idioma, mientras que los tags de Hugging Face indican `en`; conviene verificar el comportamiento real fuera del ucraniano.
- Licencia gemma: el uso comercial y la redistribucion estan sujetos a los terminos de Gemma, no a una licencia permisiva generica.
- Riesgo de alucinacion en el codigo generado: programas sintacticamente validos pero logicamente incorrectos pueden producir respuestas erroneas si no se valida el resultado; el diseno del pipeline debe incluir comprobaciones y manejo de excepciones.
- El prompt de inferencia debe ser exactamente el corto documentado (un unico turno, sin system prompt ni ejemplos) para reproducir las cifras reportadas.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kukurudza-Viktoria/mamaylm-ua-math-pot-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/Kukurudza-Viktoria/ua-math-pot-sft
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Competicion de Kaggle: *Ukrainian School Math with Small LLMs* (no se proporciona URL directa en la informacion disponible)
- Curso UCU AI 2026, tarea 4 (no se proporciona URL directa en la informacion disponible)
