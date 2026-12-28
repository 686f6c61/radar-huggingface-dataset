# cyttic/exp44-crnn-mishneh-pre-k2-f1

## Resumen

`cyttic/exp44-crnn-mishneh-pre-k2-f1` es un modelo de reconocimiento de texto manuscrito (HTR, por sus siglas en ingles) especializado en escritura hebrea sefardi medieval. Lo publica el usuario de Hugging Face `cyttic` como parte del experimento `exp44` sobre el metodo de paginas sin etiquetar, en la ejecucion `a_f1_pre_s42`: un lector CRNN con cabecera CTC, entrenado desde cero con semilla 42 y fold 1.

El modelo esta entrenado con 50.000 lineas sinteticas del conjunto local `mt_glyph_a_f1_50k` y esta orientado a lineas del manuscrito *Mishneh Torah* (Londres, British Library, Or. 10037, siglo XV, escritura sefardi). Cuenta con aproximadamente 5,33 millones de parametros, un tamano propio de un lector de lineas y no de un modelo de lenguaje general, por lo que su ambito de uso es el reconocimiento optico de escritura hebrea historica.

Su relevancia radica en que publica metricas concretas sobre paginas de desarrollo: CER de 0,2982 y WER de 0,9229 en modo greedy sobre 152 lineas de 2 paginas. Son tasas de error altas, propias de un experimento de investigacion en fase temprana, y la model card advierte de que ni las imagenes de linea ni los conjuntos sinteticos estan publicados. La licencia es MIT, aunque las transcripciones de referencia proceden de un repositorio con licencia CC BY-SA 4.0 y las imagenes pertenecen a la British Library y la National Library of Israel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con cabecera CTC (lector de lineas de texto manuscrito) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de imagen a secuencia, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (escritura sefardi historica); la model card no declara lista de idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal convolucional recurrente (CRNN) con decodificacion Connectionist Temporal Classification (CTC). Es el esquema clasico para reconocimiento de lineas manuscritas: una pila convolucional extrae caracteristicas de la imagen de linea, una capa recurrente modela las dependencias secuenciales y la salida CTC alinea la secuencia de caracteres sin necesidad de segmentacion a nivel de glifo.

El entrenamiento se realizo desde cero ("pretrain from scratch") con semilla 42 y fold 1, usando 50.000 lineas sinteticas generadas con el conjunto local `mt_glyph_a_f1_50k`. El nombre del modelo indica que se trata de una fase de preentrenamiento (`pre`) del ajuste `k2` y `f1`. La model card no detalla la composicion del dataset sintetico, el numero de epocas, la funcion de perdida mas alla de CTC, ni si hubo aumento de datos o tecnicas de decodificacion especulativa. Tampoco se documenta ningun proceso de RLHF o DPO, algo esperable en un modelo de reconocimiento y no de generacion de lenguaje.

La innovacion metodologica declarada es el "metodo de paginas sin etiquetar" (`unlabelled-pages method`), aplicado aqui a un segundo manuscrito de prueba. La validacion se hace sobre 2 paginas de desarrollo con 152 lineas y decodificacion greedy.

## Capacidades

- Reconocimiento de lineas de texto manuscrito en hebreo sefardi historico (imagen a transcripcion).
- Decodificacion CTC con estrategia greedy.
- Entrenamiento especifico sobre el manuscrito *Mishneh Torah*, Or. 10037, siglo XV.
- No dispone de generacion de texto libre, razonamiento, codigo ni matematicas: es un reconocedor, no un modelo de lenguaje.
- Sin soporte documentado de tool calling, function calling ni uso como agente.
- Capacidades multilingues no disponibles; la model card solo menciona hebreo.
- No se documenta modo de pensamiento, vision general ni audio.

## Casos de uso

- Digitalizacion de manuscritos hebreos medievales: el modelo convierte imagenes de linea en transcripciones y puede integrarse en un pipeline de HTR para fondos como el de la British Library o el proyecto Ktiv.
- Investigacion en humanidades digitales: permite obtener transcripciones borrador de codices sefardies para estudios codicologicos, linguisticos o filologicos, revisandolas despues manualmente dado el WER elevado.
- Generacion de datos de entrenamiento: al ser un lector de lineas, sus salidas pueden servir como pseudoetiquetas para iterar el metodo de paginas sin etiquetar en otros manuscritos.
- Linea base de referencia (baseline): el experimento `exp44` con semilla 42 y fold 1 sirve para comparar variantes de arquitectura, cuantizacion o datos sinteticos en un mismo manuscrito.
- Indexacion y busqueda de corpus: combinado con un motor de busqueda, permite localizar pasajes en facsimiles digitalizados a partir de transcripciones ruidosas.
- Educacion y transcripcion asistida: como asistente de transcripcion para paleografos que corrijan la salida del modelo linea a linea.
- Validacion de metodos de aumento sintetico: dado que se entreno con 50.000 lineas sinteticas, permite evaluar hasta que punto el dominio sintetico transfiere al manuscrito real.

## Benchmarks y rendimiento

La model card solo publica metricas de desarrollo sobre 2 paginas (152 lineas) con decodificacion greedy:

| Conjunto | Lineas | CER | WER |
|---|---|---|---|
| Paginas de desarrollo (Mishneh Torah, Or. 10037) | 152 | 0,2982 | 0,9229 |

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni comparaciones con otros lectores HTR).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 5,33 millones de parametros el modelo es muy pequeno y cabe holgadamente en cualquier GPU consumer, pero no se publican cifras de memoria.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer (por ejemplo RTX 3060 o superior) seria suficiente, aunque no hay datos confirmados.
- Cabe en GPU consumer: si, por numero de parametros; no se especifica el formato de ejecucion.
- Opciones de despliegue: no disponible; al usar safetensors no se garantiza compatibilidad con llama.cpp, Ollama, vLLM o TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. El modelo pertenece a la categoria de lectores HTR de lineas (CRNN+CTC) para hebreo historico, y no se dispone de datos de alternativas como Kraken, Calamari o Transkribus en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp44-crnn-mishneh-pre-k2-f1 | 5.329.926 | no disponible | CER 0,2982 / WER 0,9229 (152 lineas) | MIT | Hugging Face |
| Alternativas HTR para hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tasas de error muy altas: CER de 0,2982 y WER de 0,9229 sobre solo 152 lineas de desarrollo; no es apto para transcripcion automatica sin revision humana.
- Evaluacion muy limitada: 2 paginas y 152 lineas, sin conjunto de test independiente ni validacion cruzada completa.
- Dominio restringido: entrenado para un manuscrito concreto (Mishneh Torah, Or. 10037) y escritura sefardi; no hay evidencia de generalizacion a otros manuscritos o estilos.
- Datos no reproducibles: las imagenes de linea y los conjuntos sinteticos no estan publicados, por lo que no se puede reproducir el entrenamiento ni auditar el dataset.
- Riesgo de sobreajuste al dominio sintetico: el entrenamiento usa 50.000 lineas sinteticas; la transferencia al manuscrito real no esta cuantificada mas alla de las metricas citadas.
- Licencias de terceros: aunque el modelo es MIT, las transcripciones de referencia son CC BY-SA 4.0 y las imagenes pertenecen a la British Library y la National Library of Israel; su uso comercial o redistribucion requiere revisar esas condiciones.
- Sin informacion sobre sesgos, idiomas adicionales ni cuantizacion; la model card no documenta nada al respecto.
- Cero descargas y cero likes en el Hub en el momento de la consulta: no hay evidencia de uso o mantenimiento por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp44-crnn-mishneh-pre-k2-f1
- Repositorio de transcripciones (HTR Winter School 2025, grupo de hebreo): https://github.com/HTR-School-Vienna/2025-hebrew
- Proyecto Ktiv (imagenes, The National Library of Israel): no se proporciona URL en la model card
- British Library, manuscrito Or. 10037: no se proporciona URL en la model card
