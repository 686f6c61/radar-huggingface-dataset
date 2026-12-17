# huzaifh02/shayar-gpt

## Resumen

Shayar-GPT es un modelo de lenguaje generativo a nivel de caracter entrenado desde cero para la generacion de poesia en urdu. Lo desarrolla huzaifh02 como proyecto educativo siguiendo el tutorial *Let's build GPT* de Andrej Karpathy, y se ha entrenado sobre 103.511 pareados (couplets) de ghazal de 62 poetas clasicos y contemporaneos, entre ellos Ghalib, Iqbal, Faiz, Meer y Jaun Elia.

El modelo tiene 10,89 millones de parametros y una arquitectura transformer decoder-only de 6 capas, 6 cabezas de atencion y 384 canales, con una ventana de contexto de 512 tokens. Su vocabulario es de solo 64 caracteres, lo que lo convierte en un modelo de caracteres en lugar de subpalabras, adecuado para capturar la ortografia y la metrica del urdu con un coste computacional muy bajo.

Su relevancia es principalmente practica y educativa: demuestra que un transformer pequeno entrenado desde cero puede generar ghazales estilisticamente coherentes en un idioma de bajos recursos como el urdu, y se distribuye en formato PyTorch y ONNX para facilitar su despliegue en entornos ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT), 6 capas, 6 cabezas, 384 canales |
| Parametros totales | 10,89 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | urdu (ur) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) y ONNX (.onnx) con metadatos en meta.json |

## Arquitectura y entrenamiento

Shayar-GPT es un transformer decoder-only de tipo GPT entrenado desde cero con tokenizacion a nivel de caracter (vocabulario de 64 caracteres). La configuracion es de 6 capas, 6 cabezas de atencion y 384 canales de embedding, con una longitud de contexto de 512 posiciones. El entrenamiento sigue la metodologia de Karpathy (*Let's build GPT*) y se realizo sobre 103.511 pareados de ghazal recopilados de 62 poetas de la tradicion urdu.

El corpus proviene de la Rekhta Foundation y el proyecto se presenta como educativo y no comercial. La perdida de validacion reportada es de 1,1219 de entropia cruzada por caracter. El modelo se exporta tambien a ONNX Runtime, devolviendo logits del siguiente caracter y los pesos de atencion de la ultima posicion. No se documenta el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Generacion de texto a nivel de caracter en urdu, orientada a la composicion de ghazales y pareados.
- Condicionamiento de estilo por poeta mediante una etiqueta al inicio del texto (por ejemplo, etiqueta del poeta seguida de un salto de linea), de modo que el modelo continua en el estilo del autor indicado.
- Generacion de poesia con estructura y metrica aproximadas, aprendidas de manera implicita del corpus de ghazal.
- Exportacion a ONNX Runtime con devolucion de logits y atencion de la ultima posicion, pensada para inspeccion y despliegue ligero.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al urdu (codigo de idioma `ur`).

## Casos de uso

- Generacion de ghazales por estilo de autor: el modelo acepta una etiqueta de poeta al inicio del prompt y continua el texto imitando su estilo, lo que permite explorar variaciones estilisticas de forma controlada.
- Prototipado educativo de transformers: al estar entrenado desde cero y con 10,89 M de parametros, sirve para ensenar tokenizacion a nivel de caracter, atencion y entrenamiento de GPT en un caso real y reproducible.
- Investigacion en idiomas de bajos recursos: el urdu tiene menos recursos que el ingles, y este modelo ofrece una linea base ligera para experimentos de generacion de texto y poesia en ese idioma.
- Aplicaciones creativas de escritura asistida: puede usarse como generador de borradores o continuaciones poeticas en herramientas de escritura para usuarios de urdu.
- Despliegue en entornos con recursos muy limitados: su tamano (repo de 0,2 GB) y la exportacion ONNX permiten ejecutarlo en CPU o en dispositivos de borde sin GPU dedicada.
- Analisis de atencion: el modelo ONNX expone los pesos de atencion de la ultima posicion, lo que permite estudiar que caracteres influyen en cada prediccion, util en investigacion interpretativa.
- Generacion de datos sinteticos de poesia urdu para tareas auxiliares como clasificacion de estilo o aumentacion de datasets, siempre que se respete el caracter educativo del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion de 1,1219 de entropia cruzada por caracter.

| Metrica | Valor |
|---|---|
| Perdida de validacion (entropia cruzada por caracter) | 1,1219 |
| Parametros | 10,89 M |
| Contexto | 512 tokens |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (unos 44 MB para los pesos en fp32, mas el estado de atencion y el vocabulario). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier tarjeta consumer (GTX 1060, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier modelo, e incluso en Raspberry Pi o dispositivos de borde.
- Opciones de despliegue: ONNX Runtime (archivo `model.onnx` con `meta.json`), PyTorch (archivo `shayar-gpt.pt` cargado con `sample.load_model` del repositorio de GitHub) y el Space de Hugging Face del autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar Shayar-GPT con modelos comparables de generacion de poesia en urdu. Como referencia de categoria, se trata de un modelo de caracter de ~11 M de parametros, muy por debajo de los modelos multilingues de proposito general. No se han encontrado alternativas directas documentadas en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Shayar-GPT | 10,89 M | 512 | MIT | Hugging Face (PyTorch + ONNX) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de caracter: no comprende palabras ni morfologia de forma explicita, por lo que puede producir palabras mal formadas o incoherentes.
- Riesgo de alucinacion y de repeticiones: al ser un modelo pequeno entrenado en poesia, puede generar versos sin sentido o bucles de texto, especialmente fuera del dominio del corpus.
- Contexto corto (512 caracteres), insuficiente para poemas largos o conversaciones multi-turno.
- Entrenado exclusivamente en urdu; no soporta otros idiomas ni traduccion.
- Sesgos: el corpus refleja 62 poetas y una seleccion concreta de la tradicion poetica urdu, por lo que el estilo generado esta sesgado hacia esa coleccion.
- Restricciones de licencia: la licencia del modelo es MIT, pero la model card indica que el proyecto es educativo y no comercial y que los datos provienen de la Rekhta Foundation; conviene revisar los terminos de uso de esos datos antes de un uso comercial.
- No apto para produccion como asistente general: carece de tool calling, agentes, razonamiento multi-paso y seguridad alineada.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/huzaifh02/shayar-gpt
- Repositorio GitHub (codigo, pipeline de datos y notebook de entrenamiento): https://github.com/huzaifh02/shayar-gpt
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/huzaifh02/shayar-gpt
- Fuente de los datos de poesia (Rekhta Foundation): https://www.rekhta.org
