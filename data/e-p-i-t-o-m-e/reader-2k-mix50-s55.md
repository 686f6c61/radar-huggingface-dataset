# e-p-i-t-o-m-e/reader-2k-mix50-s55

## Resumen

reader-2k-mix50-s55 es un adaptador LoRA entrenado por el usuario e-p-i-t-o-m-e sobre el modelo base Qwen3-4B-Instruct-2507 (en su variante cuantizada a 4 bits de Unsloth). No se trata de un modelo completo, sino de un ajuste fino ligero destinado a una tarea muy concreta: actuar como "reader" (lector) dentro de un pipeline de RAG multi-salto (multi-hop) sobre el conjunto de datos HotpotQA en configuracion distractor.

El adaptador recibe una pregunta y cinco parrafos numerados (mezcla de evidencia relevante y distractores) y devuelve una respuesta estructurada en JSON con dos campos: la respuesta a la pregunta y las supporting facts (pares parrafo/oracion que justifican la respuesta). Esta especializacion lo hace util para sistemas de pregunta-respuesta que requieren trazabilidad de la evidencia, no solo una respuesta final.

El modelo es relevante por su bajo coste de entrenamiento (45 minutos en una unica GPU T4 de Kaggle) y por demostrar mejoras medibles sobre el modelo base en la tarea de extraccion de evidencia, especialmente en el escenario de una sola evidencia dorada, donde el modelo base practicamente falla al identificar las supporting facts (SP EM de 0.002 frente a 0.002 del adaptador, con SP F1 de 0.465). Es un ejemplo de ajuste fino eficiente y de nicho, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507) con adaptador LoRA |
| Parametros totales | Aproximadamente 4.000 millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (max_seq_length configurado en el ejemplo de uso) |
| Tipos de cuantizacion | Base cargado en 4 bits (bnb-4bit de Unsloth); el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible (el dataset HotpotQA es predominantemente en ingles) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en formato Unsloth 4-bit |
| Rango LoRA | r=16, alpha=16 |
| Modulos adaptados | q/k/v/o/gate/up/down projections |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4.000 millones de parametros. El ajuste se realiza mediante LoRA con rango 16 y alpha 16 sobre las proyecciones de atencion (query, key, value, output) y las proyecciones del bloque MLP (gate, up, down). El modelo base se carga en cuantizacion de 4 bits mediante la libreria Unsloth, lo que permite el entrenamiento en una unica GPU T4.

El entrenamiento utilizo 1.995 preguntas del split de entrenamiento de HotpotQA (semilla 55), cada una con cinco parrafos. La mezcla de evidencia fue del 50% con ambos parrafos dorados, 40% con uno solo y 10% sin ninguno (el resto distractores). Se realizo una epoca con learning rate 2e-4 lineal, batch efectivo de 16 (2 x acumulacion de gradiente 8), packing de secuencias y calculo de la perdida unicamente sobre la respuesta. El proceso completo consto de 132 pasos y 45 minutos en una T4, con una perdida final de entrenamiento de 0,238. No se menciona uso de RLHF ni DPO; es un ajuste supervisado (SFT) puro.

## Capacidades

- Generacion de respuestas extractivas a preguntas multi-salto sobre un conjunto de cinco parrafos proporcionados.
- Extraccion de supporting facts en formato estructurado `[[parrafo, oracion], ...]`, lo que aporta trazabilidad de la evidencia.
- Salida en JSON con los campos `answer` y `supporting_facts`.
- Manejo de distractores: entrenado explicitamente con parrafos irrelevantes en la mezcla.
- Capacidad de responder incluso cuando falta parte de la evidencia dorada (escenario "one gold").
- No soporta tool calling ni function calling de forma nativa para esta tarea.
- No esta documentado como agente multi-paso autonomo; su funcion es la de un componente "reader" dentro de un pipeline mayor.
- Capacidades multilingues no documentadas; el entrenamiento es en ingles (HotpotQA).

## Casos de uso

- Componente reader en pipelines de RAG multi-salto: el adaptador se situa tras un retriever que aporta cinco parrafos y devuelve la respuesta junto con las oraciones de evidencia, permitiendo auditar la respuesta.
- Pregunta-respuesta con trazabilidad en dominios documentales: util en entornos donde se exige citar la fuente exacta (por ejemplo, soporte legal o compliance interno) porque el modelo devuelve los pares parrafo/oracion que sustentan la respuesta.
- Evaluacion de retrievers: al comparar la calidad de las supporting facts predichas frente a las doradas, se puede medir si el retriever esta aportando la evidencia correcta.
- Prototipado rapido en hardware de gama baja: al ser un adaptador LoRA sobre una base de 4 bits, se puede desplegar en una unica GPU consumer para experimentar con RAG sin infraestructura dedicada.
- Filtrado y validacion de respuestas: el JSON estructurado permite descartar respuestas sin evidencia suficiente (cuando `supporting_facts` esta vacio) antes de mostrarlas al usuario.
- Investigacion academica sobre multi-hop QA: sirve como linea base reproducible (semilla 55, mezcla 50/40/10) para comparar estrategias de entrenamiento de readers.
- Generacion de conjuntos de datos de entrenamiento: las salidas estructuradas pueden usarse para destilar respuestas con evidencia en otros modelos o para aumentar datos.

## Benchmarks y rendimiento

Resultados sobre 500 preguntas retenidas del split de entrenamiento de HotpotQA (no usadas en entrenamiento), con metricas oficiales de HotpotQA:

| Modelo | Evidencia | EM | F1 | SP EM | SP F1 |
|---|---|---|---|---|---|
| Base, zero-shot | ambos dorados | 0,562 | 0,697 | 0,250 | 0,603 |
| Este adaptador | ambos dorados | 0,618 | 0,760 | 0,494 | 0,811 |
| Base, zero-shot | uno dorado | 0,332 | 0,403 | 0,002 | 0,275 |
| Este adaptador | uno dorado | 0,450 | 0,563 | 0,002 | 0,465 |

La mejora mas notable se produce en la identificacion de supporting facts cuando ambos parrafos dorados estan presentes (SP F1 de 0,603 a 0,811). En el escenario de una sola evidencia, el SP EM se mantiene practicamente nulo (0,002) en ambos casos, lo que indica que el modelo no logra acertar el conjunto exacto de supporting facts, aunque el SP F1 mejora de 0,275 a 0,465.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con el modelo base en 4 bits y el adaptador LoRA cargado (el repo del adaptador ocupa 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM. Funciona en T4, RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer moderna con 8 GB o mas.
- Opciones de despliegue: la model card muestra uso con Unsloth (`FastLanguageModel.from_pretrained` con `load_in_4bit=True`). Tambien es posible fusionar el adaptador con la base y servir con vLLM, TGI o llama.cpp, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles. El entrenamiento completo se realizo en 45 minutos en una T4, lo que sugiere una inferencia rapida en hardware similar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reader-2k-mix50-s55 | ~4B (base) + LoRA | 2.048 tokens | Reader especializado en HotpotQA multi-hop | No disponible | Hugging Face (adaptador) |
| Qwen3-4B-Instruct-2507 (base) | ~4B | No disponible en la informacion | Modelo generalista de instrucciones | No disponible | Hugging Face |
| Adaptadores reader de la misma familia (otras semillas/mezclas) | ~4B (base) + LoRA | 2.048 tokens | Variantes del mismo pipeline | No disponible | No disponible |

No se dispone de datos publicados de otros adaptadores comparables en la informacion proporcionada. La comparativa mas directa es contra el propio modelo base sin ajustar, cuyos resultados se recogen en la tabla de benchmarks.

## Limitaciones y advertencias

- El adaptador solo funciona con el prompt exacto con el que fue entrenado (`structure/src/reader/prompts.py` del repositorio del proyecto); cualquier variacion en el formato puede degradar gravemente el rendimiento.
- No es un modelo de proposito general: no debe usarse para generacion libre, codigo, matematicas ni conversacion abierta.
- Entrenado exclusivamente sobre HotpotQA (ingles, dominio Wikipedia); el rendimiento en otros dominios o idiomas no esta validado.
- En el escenario de una sola evidencia dorada, el SP EM es practicamente nulo (0,002), por lo que la identificacion exacta de supporting facts es fragil cuando falta evidencia.
- Riesgo de alucinacion en la respuesta cuando los cinco parrafos no contienen la informacion necesaria; el modelo puede forzar una respuesta aunque no haya evidencia.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base Qwen3-4B-Instruct-2507 y del dataset HotpotQA por separado.
- El modelo base se distribuye en cuantizacion 4-bit de Unsloth, lo que introduce una perdida de precision frente al modelo original en punto flotante.
- Solo hay 1 like y 0 descargas en el momento de la ficha, lo que indica escasa validacion por parte de la comunidad.
- El contexto maximo documentado es de 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/e-p-i-t-o-m-e/reader-2k-mix50-s55
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Dataset HotpotQA: https://huggingface.co/datasets/hotpotqa/hotpot_qa
- Repositorio del proyecto (referenciado en la model card, ruta `structure/src/reader/prompts.py` y `structure/src/reader/config.py`): no disponible como URL publica en la informacion proporcionada.
