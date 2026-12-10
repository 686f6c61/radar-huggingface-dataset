# BasselNashaat/SmolLM3-3B-everyday-lora

## Resumen

SmolLM3-3B-everyday-lora es un adaptador LoRA entrenado sobre el modelo base HuggingFaceTB/SmolLM3-3B-Base, desarrollado por BasselNashaat en el contexto de la Unidad 1 (supervised fine-tuning) del curso smol-course de Hugging Face. Su objetivo es ensenar al modelo base a mantener conversaciones cotidianas y a razonar dentro de etiquetas think antes de responder, alineando el estilo de salida con el dataset smoltalk2_everyday_convs_think.

Se trata de un experimento de aprendizaje de alcance muy limitado: 100 actualizaciones de entrenamiento (800 ejemplos, aproximadamente el 0,43 del conjunto de datos) sobre una GPU Colab T4 en 50,6 minutos. El autor lo describe explicitamente como "una ejecucion corta de aprendizaje, no un modelo de chat terminado". El adaptador modifica el estilo de respuesta mas que el conocimiento factual del modelo.

El interes de esta ficha es, por tanto, documental y educativo: muestra como un SFT con LoRA de rango bajo (r=8) y apenas 15,1 millones de parametros entrenables (0,49% del total) puede desplazar el comportamiento de un modelo de 3.090 millones de parametros hacia un formato de razonamiento explicito, sin necesidad de recursos de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only SmolLM3-3B-Base |
| Parametros totales | 3.090.212.864 (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Parametros entrenables (adaptador) | 15.114.240 (0,49% del total) |
| Longitud de contexto | 2048 tokens (longitud maxima usada en entrenamiento; contexto nativo del base no disponible en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT, 60,5 MB) |
| Libreria | peft |
| Rango LoRA | r=8, alpha=16, dropout 0,05 |
| Capas objetivo | todas las lineales (q, k, v, o, gate, up, down) |
| Dataset de entrenamiento | HuggingFaceTB/smoltalk2_everyday_convs_think |

## Arquitectura y entrenamiento

El adaptador se aplica sobre SmolLM3-3B-Base, un transformer decoder-only de 3.090 millones de parametros. El entrenamiento consistio en un SFT (supervised fine-tuning) con TRL y LoRA mediante PEFT, con rango 8, alpha 16 y dropout 0,05 sobre todas las capas lineales del modelo (q, k, v, o, gate, up, down). Se uso tasa de aprendizaje 2e-4 con schedule coseno, batch efectivo de 8 ejemplos (1 x 8 de acumulacion de gradientes) y 100 actualizaciones, lo que supone 800 ejemplos vistos, aproximadamente el 0,43 del dataset de entrenamiento. La longitud maxima de secuencia fue de 2048 tokens.

El entrenamiento se ejecuto en una Colab T4 en 50,6 minutos. La perdida de entrenamiento cayo de 1,600 en el paso 5 a 0,725 en el paso 100, y la perdida de validacion bajo de 0,837 (paso 25) a 0,760 (paso 100) sin senales de sobreajuste, aunque se mantuvo casi plana al final al acercarse la tasa de aprendizaje a cero. La precision de token de validacion se estabilizo en el 77,5%. El autor advierte de un problema conocido en esta ejecucion: el marcador de fin de turno se anadio dos veces a cada ejemplo de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles con estilo de razonamiento previo: el modelo produce razonamiento interno dentro de etiquetas think antes de la respuesta final.
- Ajuste de estilo conversacional hacia el formato del dataset smoltalk2_everyday_convs_think (razonamiento natural tipo "Okay, the user asked...").
- Cierre correcto de la seccion de razonamiento en la mayoria de los casos observados (aunque el autor documenta un caso en el que no lo hizo).
- Soporte de plantilla de chat via apply_chat_template del tokenizer.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues mas alla del ingles.
- No se documenta modo thinking conmutable: el razonamiento previo es el comportamiento aprendido por defecto.

## Casos de uso

- Estudio de SFT con LoRA: sirve como ejemplo reproducible de como aplicar PEFT y TRL sobre un modelo de 3B en hardware gratuito (Colab T4) para cursos y talleres.
- Prototipado de formato de razonamiento: util para experimentar con plantillas de etiquetas think y evaluar como un adaptador de bajo rango desplaza el estilo de salida del modelo base.
- Comparacion base vs adaptador: permite demostrar empiricamente el efecto de un SFT corto sobre el comportamiento conversacional, con las metricas de perdida y precision de token documentadas.
- Generacion de respuestas conversacionales cotidianas en ingles para demos internas, siempre que no se requiera precision factual.
- Base para experimentos de fine-tuning posteriores: el adaptador puede servir como punto de partida para ejecuciones mas largas o con mas datos.
- Docencia sobre limitaciones de evaluacion: el ejemplo de las dos preguntas leidas a mano ilustra por que la perdida de validacion no equivale a calidad de respuesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de entrenamiento y validacion:

| Paso | Perdida de entrenamiento | Perdida de validacion | Precision de token (validacion) |
|---|---|---|---|
| 25 | 0,843 | 0,837 | 76,0% |
| 50 | 0,803 | 0,782 | 77,1% |
| 75 | 0,802 | 0,763 | 77,5% |
| 100 | 0,725 | 0,760 | 77,5% |

El autor advierte que la precision de token cuenta todos los tokens predichos, incluidos los faciles, por lo que no es una medida de calidad de respuesta. La comparacion cualitativa se limita a dos preguntas leidas a mano.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion. Como referencia orientativa, un modelo de 3B en precision completa (fp16) requiere aproximadamente 6 GB solo para pesos, mas memoria para KV cache y activaciones; el adaptador anade unos 60,5 MB.
- GPU de entrenamiento utilizada: NVIDIA T4 (Colab), 50,6 minutos para 100 actualizaciones con batch efectivo de 8 y longitud maxima de 2048.
- GPU recomendadas: no documentadas por el autor. El entrenamiento se valido en T4; para inferencia cabe en GPUs consumer con suficiente VRAM para el base en fp16 o en cuantizacion.
- Despliegue: el autor solo documenta el uso con transformers y peft (PeftModel.from_pretrained). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota practica del autor: es necesario generar suficientes tokens nuevos (el ejemplo usa max_new_tokens=600) para superar la seccion de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM3-3B-everyday-lora (este) | 3.090 M (15,1 M entrenables) | 2048 en entrenamiento | Adaptador LoRA sobre SmolLM3-3B-Base | apache-2.0 | Hugging Face, 17 descargas |
| HuggingFaceTB/SmolLM3-3B-Base | 3.090 M | no disponible en la informacion | Modelo base completo | no disponible en la informacion | Hugging Face |
| Otros adaptadores del curso smol-course | no disponible | no disponible | LoRA / SFT | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de comparaciones de rendimiento con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento muy corto: 800 ejemplos y 100 actualizaciones; cambia el estilo mas que el conocimiento del modelo.
- No evaluado en ningun benchmark; solo se reportan perdida de validacion y dos respuestas leidas a mano.
- En la comparacion cualitativa, las respuestas "antes" se limitaron a 120 tokens y las "despues" a 300, por lo que las longitudes no son comparables; ambas respuestas "despues" alcanzaron el limite de 300 tokens y una no salio de la seccion de razonamiento.
- El fine-tuning no corrige hechos: el base y el adaptador discrepan sobre si los cometas o los asteroides son generalmente mas grandes. No es fiable para datos factuales.
- Problema conocido: el marcador de fin de turno se anadio dos veces a cada ejemplo de entrenamiento.
- Idioma limitado al ingles; no se documentan capacidades multilingues.
- Licencia apache-2.0 para el adaptador, pero la licencia de los datos de entrenamiento debe consultarse en la pagina del dataset.
- No apto para produccion: el propio autor lo describe como una ejecucion de aprendizaje, no como un modelo de chat terminado.
- Riesgo de alucinacion y de sesgos: no evaluado en la informacion disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/BasselNashaat/SmolLM3-3B-everyday-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2_everyday_convs_think
- Curso smol-course (Unidad 1, SFT): no disponible enlace directo en la informacion
- Repositorios de TRL y PEFT: no disponibles enlaces directos en la informacion
