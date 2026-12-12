# KOTAYE/MamayLM-4B-uk-math5-pot-lora

## Resumen

MamayLM-4B-uk-math5-pot-lora es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4 mil millones de parametros derivado de la familia Gemma 3. Lo desarrolla el usuario KOTAYE en el contexto del curso UCU AI 2026 y de la competicion de Kaggle "Ukrainian School Math with Small LLMs". El adaptador especializa el modelo base en la resolucion de problemas de matematicas escolares de quinto grado en ucraniano mediante la tecnica de program-of-thought (PoT): en lugar de responder directamente, el modelo genera un pequeno programa en Python que calcula la respuesta en una variable `answer`, que despues se ejecuta y se formatea de forma canonica.

El problema que resuelve es muy concreto: mejorar la precision en aritmetica de enunciados verbales en ucraniano sin necesidad de un modelo mayor. Segun la model card, el adaptador eleva la exactitud en el split de validacion (300 problemas) del 85,3 % del modelo base con PoT al 98,0 %, superando incluso al profesor Qwen3-4B (93,0 %) usado para destilar las soluciones. Es relevante como ejemplo de destilacion de datos verificada por ejecucion y de ajuste fino eficiente (solo 29,8 M de parametros entrenables en una RTX 5060 de 8 GB en unos 25 minutos).

Se trata de un adaptador pequeno (repo de 0,2 GB) que no incluye pesos completos del modelo base: para usarlo hay que cargar MamayLM-Gemma-3-4B-IT-v1.0 y aplicar el adaptador con PEFT. No es un modelo de proposito general, sino una pieza especializada para un benchmark educativo muy delimitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA) sobre transformer decoder-only Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | No disponible en la informacion (modelo base de 4B; adaptador con 29,8 M parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso max length 768) |
| Tipos de cuantizacion | Base cargado en 4-bit NF4 (bitsandbytes) para entrenamiento e inferencia; el adaptador se distribuye en safetensors |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en sus formatos originales |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de la familia Gemma 3 (4B). El ajuste es QLoRA: el modelo base se carga en 4-bit NF4 con computo en bf16 mediante bitsandbytes, y se entrenan adaptadores LoRA con r = 16, alpha = 32 y dropout 0,05 sobre todas las proyecciones de atencion y MLP del modelo de lenguaje, lo que resulta en 29,8 M de parametros entrenables. El entrenamiento duro 2 epocas con learning rate 2e-4 con decaimiento coseno, batch efectivo de 16 (1 x 16 de acumulacion de gradientes), longitud maxima de 768 y perdida calculada solo sobre los tokens de la respuesta. Se realizo en una unica RTX 5060 de 8 GB en aproximadamente 25 minutos.

Los datos de entrenamiento son 1.226 problemas del `train.csv` de la competicion, con un split de validacion fijo y estratificado por habilidad de 300 problemas. Las soluciones se obtuvieron por destilacion del modelo abierto Qwen/Qwen3-4B (sin modo thinking) usando el mismo prompt PoT que en inferencia; una solucion solo se conservaba si su ejecucion producia exactamente la respuesta de referencia (decodificacion greedy con hasta 2 reintentos muestreados), quedando 1.199 de 1.226 soluciones verificadas. No se usaron modelos propietarios ni datos de test. La innovacion clave es el paradigma program-of-thought verificado por ejecucion: el modelo aprende a emitir codigo Python cuyo resultado se ejecuta y se normaliza, lo que reduce errores aritmeticos frente a la generacion directa.

## Capacidades

- Generacion de programas Python (program-of-thought) para resolver problemas verbales de matematicas de quinto grado en ucraniano.
- Calculo aritmetico delegado a la ejecucion de codigo, con la respuesta depositada en la variable `answer`.
- Razonamiento matematico de enunciados verbales (problemas escolares: operaciones, proporciones, unidades, etc.).
- Salida en formato canonico tras ejecutar y formatear el resultado.
- Capacidad multilingue limitada al ucraniano para esta tarea (el modelo base Gemma 3 es multilingue, pero el adaptador esta especializado en uk).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Correccion automatica de ejercicios de matematicas escolares en ucraniano: el modelo genera el programa PoT, se ejecuta y se compara el resultado con la solucion del alumno, aprovechando la exactitud del 98 % en validacion.
- Tutoria educativa paso a paso: mostrar al estudiante el codigo Python que resuelve el problema sirve como explicacion verificable del procedimiento aritmetico.
- Generacion de bancos de problemas resueltos: dado un enunciado, producir solucion ejecutable y respuesta canonica para alimentar plataformas de practica.
- Evaluacion de modelos pequenos en benchmarks educativos: usar el adaptador como referencia fuerte de PoT para comparar otros modelos en tareas de matematicas en ucraniano.
- Pipeline de anotacion semiautomatica: ejecutar el codigo generado y validar respuestas antes de incorporarlas a un dataset, reduciendo el ruido de anotaciones manuales.
- Prototipado de asistentes educativos de bajo coste: al requerir solo una GPU consumer de 8 GB, permite desplegar un resolvedor de problemas en local o en entornos con recursos limitados.
- Investigacion en destilacion verificada: servir de ejemplo reproducible de como destilar un profesor mayor con filtrado por ejecucion para especializar un modelo pequeno.

## Benchmarks y rendimiento

Resultados en el split de validacion (300 problemas, exact match tras formateo canonico), segun la model card:

| Modelo / prompting | Exactitud |
|---|---|
| MamayLM-4B, zero-shot chain-of-thought | 75,3 % |
| MamayLM-4B, zero-shot PoT (codigo ejecutado) | 85,3 % |
| Qwen3-4B profesor, zero-shot PoT | 93,0 % |
| MamayLM-4B + este adaptador, PoT | 98,0 % |

En el leaderboard publico de Kaggle (test) el resultado reportado es 0,98689. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3-4 GB con el modelo base en 4-bit NF4 mas el adaptador; el entrenamiento se realizo en una GPU de 8 GB.
- GPU recomendadas: RTX 5060 (8 GB) es suficiente para entrenamiento e inferencia; tambien valen RTX 3060/4060 de 8 GB o superiores; A100/H100 no son necesarias.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM usando cuantizacion 4-bit.
- Opciones de despliegue: transformers + PEFT + bitsandbytes (el flujo documentado); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles; el entrenamiento completo tardo unos 25 minutos en una RTX 5060.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B + este adaptador (PoT) | 4B + 29,8 M adaptador | No disponible (entreno a 768) | 98,0 % | gemma | Hugging Face (adaptador) |
| MamayLM-4B base (PoT) | 4B | No disponible | 85,3 % | gemma | Hugging Face |
| Qwen3-4B (profesor, PoT) | 4B | No disponible | 93,0 % | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion muy estrecha: solo problemas de matematicas de quinto grado en ucraniano; el rendimiento fuera de ese dominio no esta evaluado y probablemente sea deficiente.
- Dependencia de ejecucion de codigo: el flujo requiere ejecutar el Python generado, lo que introduce riesgos de seguridad si el codigo no se aisla en un sandbox.
- Riesgo de alucinacion en el codigo generado: aunque el filtrado por ejecucion reduce errores en entrenamiento, en produccion un programa invalido o con resultado incorrecto puede pasar desapercibido si no se valida.
- Sesgos: no documentados; el dataset procede de una competicion concreta y puede no representar la diversidad de enunciados reales.
- Licencia gemma: impone restricciones de uso comercial y obligaciones de la licencia Gemma; revisar los terminos antes de desplegar en produccion.
- El adaptador no incluye los pesos del modelo base; hay que descargar y cargar MamayLM-Gemma-3-4B-IT-v1.0 por separado.
- Sin datos publicados de benchmarks generales ni de latencia/throughput; validar en el entorno de destino antes de usar en produccion.
- Fecha de creacion del repo (2026-12-12) y ausencia de descargas/likes: ecosistema de validacion muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KOTAYE/MamayLM-4B-uk-math5-pot-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Codigo del proyecto: https://github.com/KOTAYE/AI_HW_4
- Modelo profesor (Qwen3-4B): https://huggingface.co/Qwen/Qwen3-4B
