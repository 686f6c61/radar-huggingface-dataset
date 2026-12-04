# lizabugir/mamaylm-4b-ukr-school-math-pot

## Resumen

`lizabugir/mamaylm-4b-ukr-school-math-pot` es un adaptador LoRA sobre el modelo `INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0`, un modelo de 4.000 millones de parametros derivado de Gemma 3 y ajustado para ucraniano por el INSAIT Institute. El adaptador lo publica el usuario lizabugir y esta especializado en resolver problemas matematicos de enunciado de quinto grado del sistema educativo ucraniano mediante la generacion de un pequeno programa Python que calcula la respuesta, en lugar de responder directamente.

El modelo surge del curso UCU AI 2026 y de la competicion de Kaggle *Ukrainian School Math with Small LLMs*. Su interes tecnico es doble: por un lado, demuestra que un ajuste LoRA pequeno (r=16, 5.769 ejemplos sinteticos) puede llevar la precision de validacion de un 0,980 a un 1,000 en un subconjunto estratificado de 458 problemas; por otro, ejemplifica el patron de "program-of-thought" con ejecucion externa, en el que el modelo no calcula sino que escribe codigo que el orquestador ejecuta.

El repositorio ocupa solo 0,3 GB, lo que refleja que unicamente contiene los pesos del adaptador y no el modelo base completo. La licencia es la de Gemma, por lo que se heredan sus restricciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA sobre las proyecciones q/k/v/o/gate/up/down |
| Parametros totales | 4.000 millones (modelo base); el adaptador LoRA anade una fraccion no especificada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors y bf16; la cuantizacion depende del modelo base) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft (entrenado con TRL + PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un transformer decoder-only de la familia Gemma 3 con 4.000 millones de parametros, ajustado por INSAIT para ucraniano. El entrenamiento del adaptador es un SFT con LoRA de rango 16, alpha 32 y dropout 0,05, aplicado a las proyecciones q, k, v, o, gate, up y down del modelo de lenguaje. Se usaron 2 epocas, learning rate 1e-4, batch size 4 con acumulacion de gradiente 4, bf16 y gradient checkpointing, sobre un total de 5.769 ejemplos de entrenamiento.

Los datos son enteramente sinteticos: problemas generados por plantillas Python propias con numeros aleatorios para cada una de las 29 habilidades evaluadas, con la respuesta exacta calculada por el generador. Las soluciones maestras (los programas Python de referencia) las produjo Qwen/Qwen3-8B en modo no-thinking y solo se conservaron aquellas cuya ejecucion devolvia exactamente la respuesta de referencia. No se usaron problemas de validacion ni de test, ni modelos propietarios. La innovacion principal es el formato de salida: el modelo escribe un programa Python corto que deja el resultado en la variable `answer`, y el codigo lo ejecuta el llamante (patron program-of-thought con ejecucion externa). Las respuestas se normalizan al formato de la competicion: entero, decimal con punto o fraccion reducida a/b.

## Capacidades

- Resolucion de problemas matematicos de enunciado de quinto grado del curriculo ucraniano, cubriendo 29 habilidades distintas.
- Generacion de codigo Python corto como intermediario de calculo (program-of-thought), con el resultado almacenado en la variable `answer`.
- Soporte de tool use / ejecucion externa: el modelo esta disenado para que un orquestador ejecute el codigo generado.
- Razonamiento aritmetico exacto delegado al interprete Python, lo que elimina errores de calculo del propio modelo.
- Capacidades multilingues limitadas al ucraniano para esta tarea (el modelo base podria tener mas, pero el adaptador esta especializado).
- No se documentan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Correccion automatica de deberes de matematicas: el modelo recibe el enunciado en ucraniano y devuelve un programa Python cuya ejecucion produce la respuesta exacta, adecuado para un pipeline de evaluacion escolar con verificacion determinista.
- Generacion de bancos de ejercicios con solucion verificable: dado un enunciado, el modelo produce codigo ejecutable que sirve como solucion de referencia y permite validar automaticamente el resultado.
- Tutoria educativa con explicacion calculada: integrado en una plataforma, el modelo puede generar el codigo de resolucion y el orquestador mostrar tanto el resultado como el procedimiento paso a paso.
- Evaluacion comparativa de LLMs pequenos en ucraniano: sirve como referencia de techo de rendimiento (1,000 de precision en validacion) para comparar otros modelos en la competicion de Kaggle.
- Extraccion de respuestas en formato normalizado: util en pipelines que necesitan enteros, decimales o fracciones reducidas de forma consistente, gracias a la normalizacion al formato de competicion.
- Prototipado rapido de asistentes matematicos para ucraniano: al ser un adaptador de 0,3 GB sobre un base de 4B, se puede desplegar en infraestructura modesta y sustituir o combinar con otros adaptadores.

## Benchmarks y rendimiento

Evaluacion sobre validacion: split fijo del 30% de `train.csv` de la competicion (458 problemas, estratificado por habilidad, semilla 42).

| Modelo | Prompt | Precision en validacion |
|---|---|---|
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 (sin fine-tuning) | potfs | 0,980 |
| Este adaptador | pot0 | 1,000 |

No se han publicado resultados en test ni en otros benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 4B en bf16 requiere aproximadamente 8-9 GB, y en cuantizacion de 4 bits unos 3-4 GB, aunque estos valores son estimaciones estandar y no datos publicados por el autor.
- GPU recomendadas: no especificadas; por tamano del base, una RTX 4090 o A100 son suficientes, y probablemente tambien GPU consumer de 8-12 GB en cuantizacion.
- Cabe en GPU consumer: si, previsiblemente en tarjetas de 8 GB o mas con cuantizacion, aunque no se documenta.
- Opciones de despliegue: no documentadas; al ser un adaptador PEFT, se puede cargar con la libreria `peft` sobre el modelo base y servirse con frameworks compatibles (vLLM, TGI, llama.cpp si se fusiona y convierte), aunque el autor no lo especifica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en validacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre MamayLM-Gemma-3-4B-IT-v1.0) | 4B + LoRA | no disponible | 1,000 | gemma | Hugging Face, 21 descargas |
| MamayLM-Gemma-3-4B-IT-v1.0 (base sin ajuste) | 4B | no disponible | 0,980 | gemma | Hugging Face (INSAIT) |
| Qwen/Qwen3-8B (usado como profesor) | 8B | no disponible | no evaluado en esta tarea | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos comparables en la misma tarea mas alla de los citados.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en problemas de matematicas escolares de quinto grado en ucraniano; su rendimiento fuera de ese dominio no esta evaluado.
- La evaluacion se realizo sobre un split de validacion de 458 problemas del propio conjunto de la competicion, no sobre test independiente, por lo que existe riesgo de sobreajuste al formato y a las plantillas sinteticas.
- Los datos de entrenamiento son sinteticos y generados por plantillas; pueden no cubrir la variabilidad real de enunciados escolares.
- El modelo depende de ejecucion externa de codigo: el llamante debe ejecutar el programa generado, lo que introduce riesgos de seguridad (codigo arbitrario) y requiere sandboxing.
- Riesgo de alucinacion en la generacion del programa Python si el enunciado se sale del dominio de las 29 habilidades entrenadas.
- Licencia Gemma: se heredan las restricciones de uso comercial y las condiciones de la licencia de Gemma, que deben revisarse antes de un despliegue en produccion.
- No se documentan sesgos especificos, pero al entrenarse solo con ucraniano y datos sinteticos, el comportamiento en otros idiomas o registros no esta garantizado.
- El repositorio solo contiene el adaptador; es necesario descargar el modelo base por separado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/lizabugir/mamaylm-4b-ukr-school-math-pot
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Competicion Kaggle *Ukrainian School Math with Small LLMs*: no disponible el enlace exacto en la informacion proporcionada
- Repositorio del proyecto con prompt y codigo de ejecucion: no disponible el enlace exacto en la informacion proporcionada
