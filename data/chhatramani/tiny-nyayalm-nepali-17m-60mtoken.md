# chhatramani/tiny-nyayalm-nepali-17m-60mtoken

## Resumen

Tiny NyayaLM V2 es un modelo de lenguaje base de 17 millones de parametros desarrollado por Chhatramani Yadav, orientado a la finalizacion de texto en nepali. Se trata de un modelo causal (causal-lm) de arquitectura tipo Llama, entrenado sobre una mezcla de textos legales nepaleses, material de gramatica, articulos enciclopedicos y texto web general. Su proposito es servir como banco de pruebas para estudiar como un modelo pequeno aprende las estructuras del nepali en distintos dominios.

El checkpoint final, en el paso 29.296, alcanzo una perplejidad ponderada de validacion de 25,7720, con 8,6448 en el subconjunto legal y 4,5479 en el material de gramatica nepali. El entrenamiento proceso 119.996.416 tokens a lo largo de 29.296 pasos. El modelo es relevante como ejemplo de entrenamiento de modelos de lenguaje de muy bajo coste para idiomas de bajos recursos, aunque su utilidad practica es limitada y experimental.

La licencia no esta especificada en la informacion disponible, lo que supone una barrera importante para su uso en produccion o en contextos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (tipo Llama) |
| Parametros totales | 19.472.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | nepali (ne) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal de tipo Llama, con 19,47 millones de parametros en los pesos segun los metadatos del Hub, aunque el nombre del repositorio y la model card lo describen como un modelo de 17 millones. Se entreno durante 29.296 pasos, procesando 119.996.416 tokens en total, lo que equivale a una media de 4.096 tokens por paso. La perdida final de entrenamiento fue de 3,1456 (perplejidad 23,2337) y la perdida de validacion final de 3,2493 (perplejidad 25,7720).

El corpus de entrenamiento combino textos legales nepaleses (Nepali Legal Acts), gramatica nepali (Nepali Vyakaran), articulos de Wikipedia en nepali, el corpus Nepali Corpus 200K y texto web general de CC100 Nepali. La model card no especifica el numero de tokens unicos ni cuantas veces se repitio cada documento, y tampoco detalla si se aplicaron tecnicas de RLHF, DPO u otro tipo de ajuste por preferencias. No se documentan innovaciones tecnicas destacables como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion y finalizacion de texto en nepali (text completion), no instrucciones.
- Continuacion de fragmentos de texto legal, gramatical, enciclopedico y web.
- Generacion de texto en dominio legal nepali, aunque sin garantia de precision normativa.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue: solo nepali.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Experimentos de investigacion sobre modelos de lenguaje de bajos recursos: el checkpoint sirve para estudiar el aprendizaje del nepali con un presupuesto de entrenamiento minimo y comparar el efecto de distintos dominios en la perplejidad.
- Comparacion de dominios durante el preentrenamiento: las perplejidades por subconjunto (legal 8,6448, gramatica 4,5479, Wikipedia 32,5713, CC100 58,2327) permiten analizar que tipos de texto resultan mas faciles o dificiles de modelar.
- Punto de partida para fine-tuning posterior: al ser un modelo base con tokenizador y pesos en safetensors, puede usarse como inicializacion para tareas especificas en nepali.
- Generacion de borradores de texto administrativo o legal: el modelo puede completar fragmentos de frases legales, pero cualquier referencia a articulos o leyes debe verificarse contra una fuente oficial.
- Pruebas de repeticion y degradacion en decodificacion: util para estudiar el comportamiento de modelos pequenos con decodificacion codiciosa frente a muestreo (21,30 % de trigramas repetidos con greedy frente a 11,51 % con sampling).
- Docencia y demostraciones sobre entrenamiento de LLM: sirve como ejemplo didactico de un run completo con metricas de perdida y perplejidad documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta perplejidad de validacion por subconjunto:

| Conjunto de validacion | Loss | Perplejidad |
|---|---:|---:|
| CC100 Nepali | 4,0644 | 58,2327 |
| Nepali Legal Acts | 2,1570 | 8,6448 |
| Nepali Corpus 200K | 1,9834 | 7,2673 |
| Nepali Vyakaran | 1,5147 | 4,5479 |
| Nepali Wikipedia | 3,4834 | 32,5713 |
| Ponderado global | 3,2493 | 25,7720 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB en fp16 para los 19,47 millones de parametros (el repositorio completo ocupa 0,1 GB).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer y en CPU con memoria suficiente para el proceso de Python y PyTorch.
- Opciones de despliegue: Transformers (AutoModelForCausalLM y AutoTokenizer); no se documenta soporte verificado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor indica que el ejemplo de Python no ha sido probado contra esta revision del repositorio.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia cualitativa, existiria una comparacion natural con otros modelos base de muy bajo tamano para idiomas de bajos recursos, pero no se dispone de cifras verificables para incluir en una tabla.

## Limitaciones y advertencias

- Riesgo alto de alucinacion en dominio legal: el modelo puede inventar nombres de leyes o numeros de articulo; la propia model card advierte de que la perplejidad baja no implica capacidad de explicar una ley ni de citar el articulo correcto.
- Tendencia a la repeticion: un 21,30 % de trigramas repetidos con decodificacion codiciosa y un 11,51 % con muestreo; en un caso concreto con sampling se alcanzo un 33,33 % y deriva tematica hacia instituciones no relacionadas.
- Puede convertir una pregunta parcial en una pregunta completa en lugar de responderla.
- No se ha evaluado la capacidad de seguir instrucciones ni la precision en preguntas y respuestas legales.
- Solo soporta nepali; no hay evidencia de capacidades multilingues.
- Licencia no disponible: no puede asumirse uso comercial sin aclaracion del autor.
- La evaluacion se realizo con una muestra pequena de cinco prompts, insuficiente para estimar el rendimiento en texto nepali general.
- Los pesos reportados (19.472.640) no coinciden con la etiqueta "17M" del nombre; conviene verificar el checkpoint concreto antes de usarlo.
- La model card no especifica la longitud de contexto, lo que limita su uso en tareas que requieran ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chhatramani/tiny-nyayalm-nepali-17m-60mtoken
