# Lidasokha/mamaylm-gemma3-4b-ua-math-lora

## Resumen

MamayLM-Gemma3-4B-UA-Math-LoRA es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario Lidasokha sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante búlgara de Gemma 3 de 4.000 millones de parametros ajustada para instrucciones. El adaptador especializa el modelo base en la resolucion de problemas matematicos en ucraniano, segun se desprende de los datos de entrenamiento descritos en la model card (5114 soluciones filtradas por respuesta correcta).

El adaptador se distribuye como pesos PEFT en formato safetensors con un tamano de repositorio de 0,3 GB, lo que corresponde a un rango LoRA de 32 sobre un modelo de 4B. El autor indica que se entreno con QLoRA durante 2 epocas con una tasa de aprendizaje de 0,0002, y reporta una precision de validacion de 0,933 sobre 300 tareas. No se especifican la licencia, los idiomas soportados ni el pipeline en los metadatos de Hugging Face.

La relevancia de esta ficha es limitada pero concreta: se trata de un adaptador de investigacion academica (referencia "HW4, UCU AI 2026") con cero descargas y cero likes en el momento de la consulta, pensado para experimentacion con ajuste eficiente de parametros en tareas matematicas sobre un modelo base multilingue de tamano contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Gemma 3) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (entrenado con QLoRA; no se detallan los formatos de publicacion) |
| Idiomas soportados | no disponible (los datos de entrenamiento son en ucraniano; el modelo base es multilingue) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA con rango 32 sobre el modelo base MamayLM-Gemma-3-4B-IT-v1.0, que a su vez es un ajuste del Gemma 3 de 4B de Google orientado a instrucciones y adaptado al bulgaro por INSAIT-Institute. El entrenamiento se realizo con QLoRA, es decir, cuantizando el modelo base a baja precision y entrenando los adaptadores de bajo rango en precision superior, con una tasa de aprendizaje de 0,0002 y 2 epocas.

Los datos de entrenamiento consisten en 5114 soluciones generadas por Qwen/Qwen3-4B, de las cuales 2845 corresponden a tareas sinteticas creadas por codigo, y todas ellas fueron filtradas por respuesta correcta. El autor reporta una precision de validacion de 0,933 sobre un conjunto de 300 tareas. No se detalla la composicion exacta del dataset, el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO adicionales.

## Capacidades

- Resolucion de problemas matematicos, presumiblemente en ucraniano, segun los datos de entrenamiento descritos.
- Generacion de texto y razonamiento paso a paso heredados del modelo base Gemma 3 de 4B.
- Capacidad multilingue heredada del modelo base (no confirmada explicitamente para este adaptador).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion academica en ajuste eficiente de parametros: el adaptador sirve como referencia reproducible para comparar QLoRA con r=32 frente a otros rangos en tareas matematicas sobre modelos de 4B.
- Evaluacion de especializacion matematica en ucraniano: permite medir hasta que punto un adaptador pequeno mejora la precision del modelo base en un idioma y dominio concretos, partiendo de la precision de validacion reportada de 0,933.
- Generacion de soluciones paso a paso para problemas aritmeticos y algebraicos: el modelo puede emplearse como generador de cadenas de razonamiento en un entorno controlado, siempre con verificacion posterior.
- Construccion de tutores automaticos de matematicas para hablantes de ucraniano: el adaptador puede integrarse en un pipeline que reciba el enunciado y devuelva la solucion, con supervision humana en produccion.
- Investigacion sobre destilacion de datos sinteticos: los 2845 problemas generados por codigo permiten estudiar el efecto de datos sinteticos filtrados por respuesta correcta en el rendimiento final.
- Base para futuros ajustes multi-dominio: al ser un adaptador PEFT de 0,3 GB, puede combinarse o sustituirse por otros adaptadores sobre el mismo modelo base sin recargar los pesos completos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Precision de validacion | 0,933 | 300 tareas (no especificado el benchmark) |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 4B parametros, por lo que en FP16 requeriria aproximadamente 8 GB y en cuantizacion de 4 bits alrededor de 3-4 GB, aunque estos valores no estan confirmados en la informacion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: probablemente si, dado el tamano del modelo base, pero no confirmado.
- Opciones de despliegue: PEFT sobre el modelo base; no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lidasokha/mamaylm-gemma3-4b-ua-math-lora | LoRA sobre 4B | no disponible | no disponible | Hugging Face |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | no disponible | no disponible | Hugging Face |
| Qwen/Qwen3-4B (generador de datos) | 4B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de un modelo base multilingue y entrenarse con datos sinteticos generados por otro modelo, puede heredar sesgos de ambos.
- Riesgo de alucinacion: presente en cualquier modelo generativo; la precision de validacion reportada (0,933) no garantiza correccion en produccion.
- Limitaciones de contexto o idioma: el adaptador se entreno con datos en ucraniano y no se confirma su comportamiento en otros idiomas.
- Restricciones de licencia: la licencia no esta disponible, por lo que no puede confirmarse el uso comercial.
- Caveat para produccion: el repositorio tiene cero descargas y cero likes, y procede de un contexto academico; no hay evidencia de uso en produccion ni de validacion independiente.
- Los datos de entrenamiento son sinteticos y filtrados por respuesta correcta, lo que puede introducir sesgo de seleccion hacia problemas con solucion verificable.

## Enlaces

- Hugging Face: https://huggingface.co/Lidasokha/mamaylm-gemma3-4b-ua-math-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Generador de datos: https://huggingface.co/Qwen/Qwen3-4B
