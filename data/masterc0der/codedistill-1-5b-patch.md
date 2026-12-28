# masterc0der/CodeDistill-1.5B-Patch

## Resumen

CodeDistill-1.5B-Patch es un adaptador LoRA de rango 16 publicado por masterc0der (investigacion de Tarun Upadhyay, fase 9.8 del proyecto CodeDistill) sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct. No es un modelo completo: el repositorio contiene unicamente los tensores LoRA en formato safetensors (0,1 GB), sin pesos fusionados ni tokenizador. Su proposito es muy acotado: dada una funcion Python corta numerada linea a linea junto con una asercion que falla, el adaptador debe devolver exactamente una linea con el formato `N | replacement`, indicando el numero de linea (base 1) defectuoso y el codigo corregido sin indentacion.

El adaptador se ha entrenado con QLoRA (4 bits NF4 con doble cuantizacion, computo BF16) sobre una muestra aleatoria de 512 ejemplos derivados de nvidia/OpenCodeInstruct, con dos epocas y 64 actualizaciones de AdamW a una tasa de 5e-5. La evaluacion propia del autor sobre 72 problemas reporta 16 reparaciones completas (22,2%), 32 predicciones de linea correcta y 15 reparaciones completas entre esas 32. Es un proyecto de investigacion reciente (creado y actualizado el 28 de diciembre de 2026) con cero descargas y cero likes, orientado a reparacion de programas y no a generacion de codigo general.

Su relevancia es metodologica mas que practica: documenta un flujo de destilacion y parcheo linea a linea con mediciones pareadas e intervalos de confianza, y muestra que una muestra de entrenamiento mas dificil no aporto ventaja fiable frente a una muestra aleatoria (diferencia de 0,00 puntos porcentuales, IC 95% de -8,33 a +8,33).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA de rango 16 sobre atencion (q, k, v, o) y MLP (gate, up, down) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen2.5-Coder-1.5B-Instruct tiene 1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | QLoRA 4 bits NF4 con doble cuantizacion en entrenamiento; en inferencia, cuantizacion de la base en tiempo de carga (ejemplo oficial con bitsandbytes 4 bits NF4 y computo BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tensores LoRA PEFT; sin pesos base fusionados ni tokenizador) |
| Libreria | PEFT (`library_name: peft`) |
| Tamano del repositorio | 0,1 GB |
| Revision del modelo base | `2e1fd397ee46e1388853d2af2c993145b0f1098a` |
| Dataset de entrenamiento | nvidia/OpenCodeInstruct (muestra de 512 ejemplos) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de rango 16 (alpha 32, dropout 0,05) montado sobre Qwen/Qwen2.5-Coder-1.5B-Instruct en una revision fijada. Los modulos objetivo son las proyecciones de atencion q, k, v y o y las proyecciones MLP gate, up y down. El entrenamiento empleo 4 bits NF4 con doble cuantizacion, computo en BF16, mascara sobre los prompts, tamano de lote efectivo de 16 y dos epocas, en una GPU RTX 4060 Laptop de 8 GB. Cada checkpoint contiene el estado LoRA completo y solo debe cargarse un adaptador a la vez; no se incluyen pesos base fusionados.

La fase 9.8 parte de la fase 8.2: un modelo de parcheo anterior congelado selecciono 896 candidatos y este adaptador se entreno con una extraccion uniforme de 512, de los cuales 243 eran fallos previos. Las muestras aleatoria y dificil se solapaban en 331 tareas; ambas usaron dos epocas de 512 ejemplos y 64 actualizaciones de AdamW a 5e-5, con totales de tokens supervisados distintos segun la longitud de las respuestas. La inferencia de los estudios uso decodificacion voraz y ejecucion local de pruebas. La fase 9.9 evaluo un servicio de dos adaptadores (parcheo y reescritura) que aceptaba un parche solo tras analizarlo sintacticamente, conservar la firma y superar una asercion publica, guardando cinco comprobaciones adicionales.

## Capacidades

- Reparacion de una linea concreta en funciones Python cortas: recibe codigo numerado y una asercion fallida y devuelve `N | replacement`.
- Seleccion de linea defectuosa: en la evaluacion del autor, 32/72 problemas con la linea correcta identificada.
- Aplicacion controlada del parche: el flujo esperado valida que el indice este en rango, divide por la primera barra vertical y conserva la indentacion original de la linea.
- Generacion de texto tecnico en ingles limitada al formato de salida solicitado en el prompt de sistema.
- No dispone de soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades de vision, audio ni modo de razonamiento con etiquetas think documentadas.
- Capacidad multilingue: solo ingles, segun la model card.

## Casos de uso

- Reparacion automatica en un asistente de codigo: el adaptador actua como segundo paso en una herramienta que pasa una funcion fallida numerada y una asercion a un LLM pequeno, y aplica la linea propuesta tras validar indice y sintaxis; encaja porque el formato de salida es una sola linea verificable.
- Correccion de errores en funciones de una unica pantalla: utiles en tareas de tipo `sum_positive`, filtros de listas o agregaciones sencillas, donde el modelo base de 1,5B cabe en GPU domestica.
- Bucle de parcheo con reescritura como respaldo: combinar este adaptador con un adaptador de reescritura completa y reenviar los parches rechazados; el autor reporto 39/72 problemas resueltos con dos adaptadores frente a 30/72 con reescritura directa, aunque el resultado es del servicio conjunto.
- Evaluacion de investigacion sobre localizacion de fallos: mide la capacidad de predecir la linea erronea (32/72) separadamente de la de escribir la sustitucion correcta (15/32 entre aciertos de linea), lo que sirve para estudiar si el cuello de botella esta en la localizacion o en la sintesis del parche.
- Generacion de datos de entrenamiento para modelos mayores: puede usarse como filtro o anotador de bajo coste que propone parches de linea a ejecutar contra pruebas, aprovechando que ya cabe en 8 GB de VRAM.
- Validacion en integracion continua de pruebas unitarias: integrar como sugerencia de parche para desarrolladores cuando falla una asercion publica, con rechazo automatico si el parser no puede extraer un `N | replacement` valido.
- Prototipado docente de destilacion y QLoRA: el repositorio documenta hiperparametros, particiones y pruebas pareadas reutilizables como plantilla para ajustes LoRA sobre modelos de codigo pequenos.

## Benchmarks y rendimiento

Resultados de reparacion del propio autor (fase 9.8, decodificacion voraz, ejecucion local):

| Medida | Resultado |
|---|---|
| Reparaciones completas | 16/72 (22,2%) |
| Linea correcta predicha | 32/72 |
| Reparaciones completas entre aciertos de linea | 15/32 |
| Programa sin cambios | 24/72 |
| Tokens generados totales | 912 |
| Diferencia pareada frente a adaptador aleatorio | 0,00 pp (IC 95%: -8,33 a +8,33) |

Comparacion interna de politicas reportada por el autor:

| Politica | Problemas resueltos | Llamadas | Notas |
|---|---:|---:|---|
| Parche fase 9.8 (este adaptador) | 16/72 | 72 | Comparte 11 arreglos con el otro adaptador de parche |
| Parche conjunto anterior | 12/72 | No disponible | Evaluacion en el mismo estudio |
| Reescritura directa | 20/72 | 72 | Fase 9.8 |
| Servicio dos adaptadores (parche + reescritura) | 39/72 | 115 | Sobre 72 problemas distintos (fase 9.9), cambio pareado +12,50 pp [+4,17, +20,83] |
| Reescritura directa (fase 9.9) | 30/72 | 72 | Mismos 72 problemas |

Latencia en caliente de la fase 9.9 (media / mediana / p95, en segundos): servicio con dos adaptadores 9,78 / 11,76 / 18,65 frente a reescritura directa 10,92 / 10,76 / 15,85; cada reintento fue mas lento y el intervalo de la diferencia de medias incluia cero.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni autres benchmarks generales en la informacion disponible. Los intervalos de confianza usan 10.000 remuestreos pareados por tarea, estratificados por familia de error, y no corrigen por comparaciones multiples.

## Requisitos de hardware

- VRAM estimada: el entrenamiento completo se realizo en 8 GB (RTX 4060 Laptop) con QLoRA 4 bits NF4; la inferencia del ejemplo oficial carga la base de 1,5B con bitsandbytes 4 bits y computo BF16, por lo que el adaptador anade solo megabytes (repo de 0,1 GB) a la huella de la base y deberia ser viable en GPUs de 8 GB.
- GPU recomendadas: RTX 4060 y superiores para 4 bits; A100/H100 no son necesarias dado el tamano, pero aceleran la carga y la ejecucion.
- Cabe en GPU de consumo: si, en RTX 4060, RTX 4070, RTX 4090 o equivalentes con al menos 6-8 GB de VRAM; el autor exige GPU NVIDIA compatible con BF16.
- Opciones de despliegue: PEFT con Transformers y bitsandbytes (unico flujo probado y documentado, con PyTorch 2.13.0+cu126, Transformers 4.57.6, PEFT 0.18.1, Accelerate 1.12.0 y bitsandbytes 0.49.2); no hay instrucciones de vLLM, llama.cpp, Ollama, TGI ni GGUF, y al ser un adaptador PEFT no existe artefacto GGUF publicado.
- Latencia: no medida de forma aislada para este adaptador; las cifras de la fase 9.9 (mediana de 11,76 s y p95 de 18,65 s para el servicio de dos adaptadores) incluyen respuestas mas largas de reescritura y generacion de hasta cientos de tokens por consulta.
- Eficiencia de tokens: 912 tokens generados para 72 consultas (aproximadamente 12,7 tokens por respuesta), lo que reduce coste y latencia frente a reescrituras completas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeDistill-1.5B-Patch (este adaptador) | LoRA r11? no, rango 16 sobre base de 1,5B | No disponible | 16/72 reparaciones completas; 32/72 lineas correctas | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | No disponible en esta ficha | No evaluado como parcheador en la informacion, pero actua como generador general de codigo | Apache 2.0 | Hugging Face, ampliamente descargado |
| CodeDistill-1.5B-Rewrite (adaptador hermano) | LoRA sobre el mismo base | No disponible | 30/72 con reescritura directa en fase 9.9; 20/72 en fase 9.8 | Apache 2.0 (proyecto CodeDistill) | Referenciado en la model card |
| Adaptador de parche conjunto anterior (fase previa) | LoRA sobre el mismo base | No disponible | 12/72 | No disponible | Referenciado en la model card |

No hay comparacion publicada frente a modelos de reparacion de codigo genericos (por ejemplo, variantes de 7B o mayores con destilacion de razonamiento) en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo autonómo: requiere cargar el adaptador sobre Qwen/Qwen2.5-Coder-1.5B-Instruct en la revision exacta `2e1fd397ee46e1388853d2af2c993145b0f1098a`, y la primera ejecucion necesita el modelo base o una cache poblada de Hugging Face.
- Solo produce reparaciones de una linea: no reescribe funciones completas, no corrige errores de varias lineas y no conserva la indentacion por si mismo, ya que el flujo esperado la restaura al aplicar el parche.
- Rendimiento bajo: 22,2% de reparaciones completas y 24/72 respuestas que dejan el programa sin cambios. Un servicio que acepte el parche solo tras ejecutar pruebas reduce el riesgo, pero la mayoria de las propuestas no resuelve el fallo.
- Riesgo documentado de atajos incorrectos: el propio autor senala que superar la asercion publica puede ocultar soluciones equivocadas; en una tarea de conteo de flujos de trabajo, ambas politicas de parcheo superaron la prueba publica con codigo incorrecto.
- Sobreasjuste al formato y al dominio: entrenado con 512 ejemplos de nvidia/OpenCodeInstruct, solo en ingles y solo para funciones Python cortas; se espera baja generalizacion a otros lenguajes, libros de codigo mayores o prompts sin el protocolo de numeracion.
- Efecto de muestra no demostrado: la fase 9.8 no mostro ventaja frente a la seleccion aleatoria (0,00 pp, IC 95% -8,33 a +8,33) y el estudio no corrige por comparaciones multiples ni variacion de semilla.
- Restricciones de uso: licencia Apache 2.0, sin clausulas adicionales conocidas; el modelo base Qwen2.5-Coder-1.5B-Instruct es igualmente Apache 2.0, por lo que el uso comercial no esta restringido por la informacion disponible, aunque el autor lo presenta explicitamente como trabajo de investigacion.
- Senales de madurez escasas: 0 descargas, 0 likes y publicacion reciente (28 de diciembre de 2026); los enlaces a GitHub, paper y datos de reparaciones se encuentran fuera de Hugging Face y no se han verificado en esta ficha.
- Sesgos: no documentados; por el dominio (OpenCodeInstruct, ingles) se espera sesgo hacia convenciones de nombres y estilo de codigo anglosajon y problemas sinteticos de reparacion.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/masterc0der/CodeDistill-1.5B-Patch
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct/tree/2e1fd397ee46e1388853d2af2c993145b0f1098a
- Dataset: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Repositorio GitHub del proyecto CodeDistill: https://github.com/Tarun-Upadhyay05/CodeDistill
- Caso de estudio interactivo: https://tarun-upadhyay-portfolio.vercel.app/projects/codedistill/
- Paper de investigacion: https://tarun-upadhyay-portfolio.vercel.app/codedistill/CodeDistill.pdf
- Mediciones pareadas de reparacion: https://tarun-upadhyay-portfolio.vercel.app/codedistill/repairs.csv
