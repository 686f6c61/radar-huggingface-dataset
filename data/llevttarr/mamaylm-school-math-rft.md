# llevttarr/MamayLM-school-math-rft

## Resumen

MamayLM-school-math-rft es un ajuste fino por rechazo de muestras (rejection sampling fine-tuning, RFT) del modelo ucraniano INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, desarrollado por el usuario llevttarr. El objetivo es resolver problemas de matematicas de quinto de primaria del sistema educativo ucraniano, un dominio estrecho donde el modelo base ya obtenia resultados notables (0,856 de exactitud en modo greedy con estrategia de codigo). El ajuste eleva esa cifra a 0,929 en greedy y a 0,963 mediante voto mayoritario sobre seis muestras.

Se distribuye como adaptador LoRA (PEFT) sobre el modelo base y como dos ficheros GGUF ya fusionados (Q4_K_M y Q8_0) listos para llama.cpp. El adaptador entrena solo 29,8 millones de parametros, el 0,69% del total de 3.880 millones, en una unica Tesla T4 durante unas dos horas. Es un ejemplo de especializacion barata y reproducible sobre un modelo pequeno con licencia Gemma.

La relevancia practica esta en el pipeline: combina generacion de codigo ejecutado en sandbox con cadena de pensamiento y voto mayoritario, todo sobre un modelo de 4B que cabe en GPU de consumo. La model card es transparente sobre el alcance limitado y los riesgos de sobreajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 4B) con adaptador LoRA |
| Parametros totales | 3.880.263.168 (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Parametros entrenables | 29,8 M (0,69%) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso fija 2048 tokens en llama-server y el entrenamiento uso 1024 |
| Tipos de cuantizacion | Q4_K_M y Q8_0 en GGUF; adaptador en safetensors (fp16/bf16) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Gemma (terminos de uso de Google para Gemma) |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (modelo fusionado) |

## Arquitectura y entrenamiento

El modelo base es Gemma 3 de 4B parametros, un transformer decoder-only con torre de vision que en este ajuste permanece congelada. El entrenamiento aplica QLoRA: el modelo base se carga en 4 bits y se anaden adaptadores LoRA de rango 16 y alpha 32 sobre todas las proyecciones de atencion y MLP del modelo de lenguaje. Se usa Unsloth junto con TRL SFTTrainer, con la perdida calculada unicamente sobre el turno del asistente, 2 epocas y 436 pasos, batch efectivo de 16, learning rate 1e-4 con schedule coseno, warmup del 5%, weight decay 0,01 y optimizador adamw_8bit. La longitud maxima de secuencia fue de 1024 tokens y la semilla 69.

Los datos proceden del split de entrenamiento del dataset "Ukrainian School Math with Small LLMs" de UCU AI 2026, con dev y val reservados. El propio modelo base genero las respuestas: cada problema se resolvio 4 veces con estrategia de codigo y 4 veces con cadena de pensamiento, conservando solo las respuestas cuyo resultado final coincidia con la solucion de referencia, con un maximo de 2 por estrategia y problema. El resultado son 3476 ejemplos (1752 de codigo, 1724 de CoT) sobre 972 problemas, sin datos de otros modelos. No se menciona RLHF ni DPO; la innovacion es el filtrado por rejection sampling sobre salidas del propio modelo.

## Capacidades

- Resolucion de problemas de matematicas de quinto de primaria en ucraniano, con respuesta final en formato numerico estricto (entero, decimal con punto o fraccion a/b).
- Generacion de codigo Python para resolver el problema, pensado para ejecutarse en sandbox y devolver el resultado.
- Razonamiento paso a paso mediante cadena de pensamiento con verificacion de calculos.
- Formato de respuesta controlado: la respuesta se extrae del numero tras la marca "Відповідь:".
- Conversacion de un solo turno de usuario con el prompt de entrenamiento; no esta disenado para dialogos multi-turno.
- Soporte de tool calling, function calling y agentes: no disponible ni documentado.
- Capacidades multilingues: solo ucraniano; el resto de idiomas del modelo base no se han evaluado tras el ajuste.
- Capacidades de vision: la torre de vision existe en el modelo base pero se congelo durante el entrenamiento y no se evaluo.

## Casos de uso

- Evaluacion academica automatizada de problemas de primaria en ucraniano: el modelo devuelve un numero en formato fijo, lo que permite corregir por comparacion exacta sin postprocesado complejo.
- Generacion de soluciones con verificacion por codigo: se pide al modelo el script Python, se ejecuta en sandbox y se contrasta con la respuesta de la cadena de pensamiento, aprovechando que fue entrenado con ambas estrategias.
- Voto mayoritario para alta precision: con seis muestras (3 de codigo y 3 de CoT, la primera greedy y el resto a temperatura 0,7) se alcanza 0,963 en validacion, adecuado cuando el coste de un error es alto.
- Tutor de matematicas con respuesta corta: las respuestas greedy son breves (90 tokens en codigo, 49 en CoT), lo que reduce latencia y coste en despliegues con muchos usuarios.
- Despliegue en hardware modesto: el GGUF Q4_K_M corre en llama.cpp con `-ngl 999` en una sola GPU de consumo, util para prototipos o entornos educativos sin infraestructura dedicada.
- Investigacion sobre RFT en dominios estrechos: sirve como referencia reproducible de como un modelo de 4B mejora tareas especificas con rejection sampling y menos de 30 M de parametros entrenables.

## Benchmarks y rendimiento

Resultados sobre la particion de validacion (382 problemas), Q4_K_M en llama.cpp, voto mayoritario sobre codigo y CoT, 3 rondas (primera greedy, despues temperatura 0,7):

| Modelo | Codigo greedy | CoT greedy | Voto, 6 muestras |
|---|---|---|---|
| MamayLM base | 0,856 | 0,851 | 0,940 |
| Este modelo | 0,929 | 0,867 | 0,963 |

Longitud media de respuesta en greedy: codigo de 105 a 90 tokens, CoT de 58 a 49 tokens. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA solo requiere cargar el modelo base de 4B en 4 bits; el entrenamiento se completo en una Tesla T4 de 16 GB en unas 2 horas.
- Inferencia con GGUF Q4_K_M: aproximadamente 2,5-3 GB de VRAM, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- GGUF Q8_0: alrededor de 4-5 GB, tambien viable en GPUs de consumo con 8 GB o mas.
- Despliegue recomendado: llama.cpp con `llama-server` y `--jinja`; el flujo de voto mayoritario usa el script `scripts/vote.py` del repositorio del autor.
- Alternativas de despliegue como vLLM, TGI u Ollama no estan documentadas en la model card para este ajuste.
- Latencia y throughput estimados: no disponibles; el contexto de 2048 tokens y las respuestas cortas sugieren tiempos de generacion bajos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MamayLM-school-math-rft) | 3,88 B (29,8 M entrenables) | no disponible | 0,963 con voto de 6 muestras; 0,929 greedy en codigo | Gemma | Hugging Face, GGUF y adaptador |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 3,88 B | no disponible | 0,940 con voto; 0,856 greedy en codigo | Gemma | Hugging Face |
| Otros modelos de matematicas en ucraniano de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se entreno y evaluo sobre el dataset de problemas de matematicas de quinto de primaria de las competiciones de UCU AI 2026; el rendimiento fuera de ese dominio no se ha medido.
- El ajuste fino en una tarea estrecha puede degradar capacidades generales del modelo base.
- Los ejemplos de entrenamiento se conservaron solo si el numero final coincidia con la solucion, por lo que puede haber respuestas acertadas con razonamiento defectuoso en los datos.
- El modelo espera un prompt concreto de un solo turno de usuario; no esta pensado para dialogos multi-turno ni para instrucciones genericas.
- Solo soporta ucraniano; no hay evaluacion de otros idiomas tras el ajuste.
- Riesgo de alucinacion en problemas fuera de distribucion o con formatos de respuesta distintos al entrenado.
- La licencia Gemma impone restricciones de uso comercial segun los terminos de Google; conviene revisarlos antes de un despliegue en produccion.
- El aviso de la model card advierte que la capacidad general no se ha medido y que el modelo puede empeorar en todo lo demas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/llevttarr/MamayLM-school-math-rft
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Repositorio del pipeline de evaluacion: https://github.com/llevttarr/ucu-ai-hw4
- llama.cpp: https://github.com/ggml-org/llama.cpp
