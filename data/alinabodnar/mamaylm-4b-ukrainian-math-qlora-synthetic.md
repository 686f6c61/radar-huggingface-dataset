# alinabodnar/mamaylm-4b-ukrainian-math-qlora-synthetic

## Resumen

MamayLM-4B Ukrainian Math es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante en ucraniano de Gemma 3 de 4.000 millones de parametros. Lo desarrolla alinabodnar en el contexto de la asignatura de Inteligencia Artificial de la Universidad Catolica Ucraniana (Homework 4) y resuelve un problema muy concreto: la resolucion de problemas de matematicas de quinto de primaria en ucraniano, con respuesta numerica final.

Se trata de la segunda version del adaptador, que amplia el conjunto de entrenamiento con problemas sinteticos generados con funciones Python propias para reforzar las habilidades donde la primera version fallaba (multiplicacion de varios digitos, conversion de longitudes, potencias de diez). El resultado es una precision del 96,41% sobre un conjunto de validacion fijo de 306 problemas, frente al 76,47% del modelo base con CoT conciso.

Es relevante ahora porque demuestra un flujo de trabajo reproducible y de bajo coste (entrenamiento en una unica NVIDIA Tesla T4) para especializar un modelo multilingue pequeno en un dominio y un idioma de bajos recursos como el ucraniano, combinando destilacion de conocimiento desde Qwen3-4B y datos sinteticos dirigidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 4B) con adaptador LoRA |
| Parametros totales | Aproximadamente 4.000 millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | No aplica (no es MoE); aproximadamente 0,69% de parametros entrenados en el adaptador |
| Longitud de contexto | No disponible (heredada del base Gemma 3 4B; no especificada en la model card) |
| Tipos de cuantizacion | Entrenamiento en NF4 (QLoRA); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base completo |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un transformer decoder-only derivado de Gemma 3 de 4B parametros ajustado para ucraniano. El entrenamiento usa QLoRA con cuantizacion NF4, rango LoRA 16, alpha 32, dropout 0,05, learning rate 1e-4, dos epocas, batch size 1 con acumulacion de gradientes de 8, longitud maxima de secuencia 768, compute dtype FP32 y optimizador Paged AdamW de 8 bits, todo sobre una NVIDIA Tesla T4.

El conjunto de entrenamiento combina 1.181 soluciones verificadas generadas por Qwen3-4B (destilacion de conocimiento) y 710 problemas sinteticos creados con funciones Python personalizadas, sumando 1.891 ejemplos. Los ejemplos sinteticos se distribuyen por habilidad: 100 de operaciones con potencias de diez, 100 de divisibilidad, 100 de multiplicacion de varios digitos, 80 de minimo comun multiplo, 50 de conversion de longitudes, 80 de redondeo, 100 de fracciones mixtas y 100 de reduccion de fracciones. Los generadores sinteticos se usaron solo para crear ejemplos de entrenamiento, nunca para resolver el conjunto de validacion, que se mantuvo intacto con 306 problemas. El entrenamiento parte del modelo base original, no del primer adaptador, para aislar el efecto del dataset ampliado.

## Capacidades

- Generacion de texto conversacional en ucraniano orientada a la resolucion de problemas matematicos.
- Razonamiento aritmetico de nivel de quinto de primaria: potencias de diez, divisibilidad, multiplicacion de varios digitos, minimo comun multiplo, conversion de longitudes, redondeo, fracciones mixtas y reduccion de fracciones.
- Produccion de una solucion breve seguida de una respuesta numerica final, con una tasa de parseo de respuesta del 100% en validacion.
- Destilacion de conocimiento desde Qwen3-4B integrada en el estilo de respuesta.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).
- Capacidad multilingue limitada al ucraniano segun la model card; no se declaran otros idiomas.

## Casos de uso

- Correccion automatica de deberes de matematicas: el adaptador genera la solucion y la respuesta final en un formato parseable, lo que permite comparar con la respuesta esperada de forma automatica en plataformas educativas ucranianas.
- Tutoria escolar en ucraniano: integrado en un chatbot educativo, explica paso a paso problemas de quinto de primaria y ofrece la respuesta final, aprovechando el estilo de solucion breve entrenado.
- Generacion de ejercicios y soluciones: combinado con los mismos generadores sinteticos del autor, se puede usar para producir bancos de problemas con solucion para practicas escolares.
- Evaluacion comparativa de modelos multilingues: sirve como referencia de especializacion de bajo coste en un idioma de bajos recursos para experimentos academicos.
- Prototipado rapido de asistentes educativos: al ser un adaptador LoRA pequeno (0,2 GB de repo), se puede cargar sobre el base en entornos con recursos limitados y una sola GPU consumer.
- Investigacion sobre datos sinteticos: permite reproducir el experimento de medir la ganancia de anadir datos sinteticos dirigidos a errores concretos de validacion.
- Filtrado previo en pipelines de evaluacion: como primera pasada para resolver problemas aritmeticos sencillos antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de validacion fijo de 306 problemas con coincidencia exacta de respuesta:

| Metodo | Precision de validacion |
|---|---:|
| MamayLM Zero-shot | 67,65% |
| MamayLM CoT | 73,20% |
| MamayLM CoT conciso | 76,47% |
| QLoRA V1 | 95,10% |
| QLoRA V2 con datos sinteticos | 96,41% |

El modelo resuelve correctamente 295 de 306 problemas. La segunda version corrige siete errores de la primera pero introduce tres nuevos. Las mayores mejoras se observan en multiplicacion de varios digitos, conversion de longitudes y operaciones con potencias de diez.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar el modelo base Gemma 3 4B; en FP16 aproximadamente 8-9 GB, en cuantizacion de 4 bits en torno a 3-4 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA Tesla T4; para inferencia son suficientes GPUs consumer con 8 GB o mas, como RTX 3060, RTX 4060 o RTX 4090.
- Cabe en GPU consumer: si, con el modelo base cuantizado en 4 bits.
- Opciones de despliegue: Transformers junto con PEFT (metodo indicado por el autor); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en validacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B Ukrainian Math (este) | 4B + LoRA r16 | No disponible | 96,41% | Gemma Terms of Use | Hugging Face |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | No disponible | 76,47% (CoT conciso) | Gemma Terms of Use | Hugging Face |
| Qwen3-4B (profesor de destilacion) | 4B | No disponible | No evaluado en este conjunto | Apache 2.0 (segun su model card) | Hugging Face |

La comparativa se limita al modelo base y al profesor de destilacion porque la model card no ofrece comparaciones con otros modelos especializados en matematicas en ucraniano.

## Limitaciones y advertencias

- Disenado exclusivamente para problemas de matematicas de quinto de primaria en ucraniano; su rendimiento fuera de ese dominio no esta caracterizado.
- Los errores restantes se concentran en divisibilidad, minimo comun multiplo, aritmetica, redondeo y formato de respuesta.
- El dataset ampliado tambien aumento el numero de pasos de entrenamiento, por lo que la mejora no puede atribuirse exclusivamente a los datos sinteticos.
- Las categorias de datos sinteticos se eligieron a partir de resultados de validacion previos, por lo que la precision de validacion puede no representar del todo el rendimiento en datos no vistos.
- Riesgo de alucinacion en la solucion intermedia aunque la respuesta final sea correcta; no se documentan sesgos especificos.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a esas condiciones y a la Gemma Prohibited Use Policy.
- Es un adaptador, no un modelo completo: requiere descargar y cargar el modelo base MamayLM-Gemma-3-4B-IT-v1.0.
- No se documentan capacidades de tool calling, vision ni agentes; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/alinabodnar/mamaylm-4b-ukrainian-math-qlora-synthetic
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Qwen3-4B (profesor de destilacion): https://huggingface.co/Qwen/Qwen3-4B
- Paper QLoRA: https://arxiv.org/abs/2305.14314
- Paper LoRA: https://arxiv.org/abs/2106.09685
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
