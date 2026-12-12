# d1mdeV/mamaylm-4b-ukr-math-pot-lora

## Resumen

MamayLM-4B ukr math PoT LoRA es un adaptador LoRA (PEFT) sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4 mil millones de parametros derivado de la familia Gemma 3 y ajustado por el INSAIT Institute para el idioma ucraniano. El adaptador, publicado por el usuario d1mdeV en el contexto de un trabajo academico (UCU AI 2026, tarea 4), especializa el modelo en la resolucion de problemas de matematicas de quinto de primaria en ucraniano mediante la tecnica de program-of-thought: en lugar de responder directamente, el modelo genera un pequeno programa Python cuya ultima linea es `answer = ...`, que se ejecuta para obtener el resultado exacto.

El problema que resuelve es la falta de fiabilidad aritmetica de los modelos de lenguaje en problemas verbales: al delegar el calculo a un interprete Python con tipos exactos (`Fraction` para fracciones, `Decimal` para decimales) se eliminan los errores de redondeo y de calculo mental. El adaptador se entrena con QLoRA de 4 bits sobre una unica GPU T4, con rango 16 y 2 epocas, lo que lo hace reproducible con recursos muy modestos.

Es relevante ahora porque demuestra que un ajuste fino ligero y verificado por ejecucion (rejection sampling) puede elevar la precision de un modelo de 4B de un 94,8 % a un 99,3 % en un dominio acotado, con un coste de entrenamiento minimo. El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (base Gemma 3 4B IT) |
| Parametros totales | No disponible (adaptador LoRA r=16, alpha=16; modelo base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no especificada en la model card) |
| Tipos de cuantizacion | Base entrenada en QLoRA 4-bit; el adaptador se distribuye en safetensors (precision del adaptador no especificada) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre todas las proyecciones de atencion y MLP del modelo de lenguaje del base MamayLM-Gemma-3-4B-IT-v1.0. El entrenamiento usa QLoRA con el modelo base cuantizado a 4 bits y la libreria Unsloth sobre una sola GPU T4, con rango LoRA r=16, alpha=16, 2 epocas, batch efectivo de 16, learning rate 0,0002 con decaimiento lineal y 5 % de warm-up, optimizador AdamW de 8 bits, longitud maxima de 512 tokens y calculo de la perdida solo sobre la respuesta. La variante entrenada se denomina `ft1_pool`.

Los datos de entrenamiento son 1228 problemas de un fichero `train.csv` (excluyendo el split de validacion de 290 problemas) y 0 problemas sinteticos. Las soluciones fueron generadas por el modelo profesor Qwen/Qwen3-4B-Instruct-2507 en modo greedy con hasta 2 reintentos de muestreo, y se conservaron unicamente si la ejecucion del programa reproducia exactamente la respuesta conocida (rejection sampling). Para los problemas en los que el profesor fallo (principalmente por redondeo) se usaron soluciones few-shot del propio MamayLM base, con la misma verificacion. No se usaron problemas de test. La innovacion tecnica clave es el filtrado por ejecucion exacta del programa generado, que garantiza que las etiquetas de entrenamiento son correctas por construccion.

## Capacidades

- Generacion de programas Python para resolver problemas verbales de matematicas de quinto de primaria en ucraniano.
- Aritmetica exacta mediante `Fraction` (fracciones) y `Decimal` (decimales) en el codigo generado.
- Formato de salida program-of-thought: bloque de codigo Python cuya ultima linea es `answer = ...`.
- Razonamiento multi-paso implicito en la descomposicion del problema en operaciones programables.
- Especializacion linguistica en ucraniano para el dominio matematico escolar.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Correccion automatica de deberes de matematicas: el adaptador genera un programa verificable cuya ejecucion produce la respuesta exacta, lo que permite auditar el resultado paso a paso en lugar de confiar en una respuesta de texto libre.
- Tutoria educativa en ucraniano: integrado en una plataforma de aprendizaje, el modelo puede resolver problemas de quinto de primaria y mostrar el codigo Python como explicacion del procedimiento.
- Generacion de datasets matematicos verificados: al producir programas ejecutables, se pueden generar pares problema-solucion con garantia de correccion para entrenar otros modelos.
- Evaluacion de robustez aritmetica: sirve como referencia para comparar la fiabilidad de modelos de lenguaje en calculo exacto frente a calculo mental, gracias a la separacion entre razonamiento y ejecucion.
- Pipeline de respuesta con sandbox de ejecucion: el bloque Python generado se ejecuta en un entorno aislado y el valor de `answer` se devuelve al usuario, eliminando errores de redondeo en produccion.
- Investigacion en program-of-thought: el adaptador es un caso reproducible (T4, QLoRA, rejection sampling) para estudiar como el filtrado por ejecucion afecta a la precision en dominios acotados.
- Prototipado de asistentes educativos multilingues: como punto de partida para adaptar la tecnica a otros idiomas o niveles educativos con el mismo esquema de verificacion.

## Benchmarks y rendimiento

Resultados de validacion sobre 290 problemas (10 por habilidad) del split de validacion de `train.csv`:

| Configuracion | Precision |
|---|---|
| MamayLM base, mejor prompting (few-shot program-of-thought) | 94,8 % |
| Este adaptador, greedy | 99,3 % |
| Este adaptador, 5 muestras + voto mayoritario | 99,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- Entrenamiento realizado en una unica GPU T4 con QLoRA de 4 bits y Unsloth, lo que confirma que el ajuste cabe en hardware consumer de gama media.
- Inferencia: el modelo base de 4B en 4 bits requiere aproximadamente 3-4 GB de VRAM; en 8 bits, unos 5-6 GB; en fp16, unos 8-9 GB. Estas cifras son estimaciones por tamano, no datos publicados en la model card.
- Cabe en GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB, y en T4 de 16 GB.
- GPUs de datacenter recomendadas para mayor throughput: A100, H100.
- Opciones de despliegue: el adaptador es compatible con PEFT y, por herencia del base Gemma 3, con vLLM, TGI, llama.cpp y Ollama (estos ultimos requiriendo fusion del adaptador con el base y conversion a GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (MamayLM-4B ukr math PoT LoRA) | 4B (base) + LoRA r=16 | No disponible | Program-of-thought en ucraniano | No disponible | Hugging Face (PEFT) |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4B | No disponible | Modelo base instructivo en ucraniano | No disponible | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible | Instructivo general, usado como profesor | No disponible | Hugging Face |

La comparativa se limita a los modelos mencionados en la informacion disponible; no se dispone de datos de benchmarks cruzados entre ellos.

## Limitaciones y advertencias

- Dominio muy acotado: solo problemas de matematicas de quinto de primaria en ucraniano; el rendimiento fuera de ese dominio no esta documentado.
- Dependencia de un interprete Python para obtener la respuesta; el texto generado por si solo no es la solucion.
- Posibles errores en problemas que requieran redondeo, segun la propia model card (el profesor fallo principalmente en casos de redondeo).
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor y al modelo base.
- El adaptador no incluye el modelo base; es necesario descargar INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 por separado.
- Sin datos publicados de sesgos, alucinacion o comportamiento fuera de distribucion.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni validacion externa.
- La fecha de creacion indicada (2026-12-11) es futura respecto a la mayoria de referencias, lo que conviene verificar antes de citar el recurso.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/d1mdeV/mamaylm-4b-ukr-math-pot-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
