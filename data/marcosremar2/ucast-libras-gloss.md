# marcosremar2/ucast-libras-gloss

## Resumen

ucast-libras-gloss es un modelo de traduccion de texto en portugues a glosas de Libras (Lengua Brasileira de Signos), desarrollado por el usuario marcosremar2 dentro del proyecto ucast.me. Su funcion es convertir una frase escrita en portugues en la secuencia de glosas que el avatar de signos de ucast.me reproduce, es decir, actua como capa intermedia entre el texto y la animacion del signo. La version publicada corresponde a un estudiante destilado (kd) de un modelo base PTT5 v2, con fecha de creacion del repositorio en diciembre de 2026.

Tecnicamente es un modelo de traduccion neuronal de arquitectura Marian (Bergamot), con un encoder de 6 capas y un decoder SSRU de 4 capas, y un total de 37 millones de parametros. Se distribuye exclusivamente en formato ONNX cuantizado a int8, junto con los ficheros de tokenizacion SentencePiece y el vocabulario de signos, lo que lo orienta a inferencia ligera en el navegador o en entornos con recursos limitados.

Su relevancia es acotada pero especifica: cubre una tarea de nicho (texto a glosa de Libras) con un modelo muy pequeno y desplegable en ONNX, entrenado sobre VLibrasBD y datos derivados de YODAS2. No obstante, el propio autor advierte de que no ha sido evaluado por personas sordas ni por interpretes, por lo que debe tratarse como un componente experimental y no como sustituto de un interprete humano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (Bergamot): encoder de 6 capas, decoder SSRU de 4 capas |
| Parametros totales | 37 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | portugues (pt) como entrada; salida en glosas de Libras |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX int8 (`encoder_model.int8.onnx`, `decoder_model_merged.int8.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian en su variante Bergamot, pensada para traduccion automatica de bajo coste computacional: un encoder transformer de 6 capas y un decoder SSRU (Simple Recurrent Unit simplificada) de 4 capas, con 37 millones de parametros en total. La salida no es texto libre, sino un vocabulario cerrado formado por los nombres del paquete de signos AutoLibras, lo que convierte la tarea en una traduccion a un conjunto finito de etiquetas de glosa. El input debe comenzar con el prefijo `= `, siguiendo la convencion de glosas humanas.

El modelo se inicializo a partir del estudiante pt→en de Firefox Translations de Mozilla (licencia MPL-2.0) y se reentreno con etiquetas generadas por un modelo base PTT5 v2, en un esquema de destilacion de conocimiento (kd). Los datos de entrenamiento combinan VLibrasBD (UFPB/LAViD, glosado por interpretes de Libras, CC BY-SA 4.0), lineas de habla en portugues de YODAS2 (CC BY) glosadas por un modelo y lineas retrotraducidas. El autor indica explicitamente que no se uso el Corpus de Libras. La licencia CC BY-SA 4.0 de los pesos deriva de la licencia de VLibrasBD.

## Capacidades

- Traduccion de texto en portugues a secuencias de glosas de Libras correspondientes al paquete de signos AutoLibras.
- Generacion de secuencias de glosa con formato de convencion humana, incluyendo el prefijo `= ` en la entrada.
- Tokenizacion SentencePiece para el texto de origen y vocabulario cerrado de signos para la salida.
- Inferencia en formato ONNX int8, adecuada para ejecucion en navegador o en dispositivos con recursos limitados.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento extendido.
- Soporte multilingue limitado al portugues como unico idioma de entrada.

## Casos de uso

- Subtitulado accesible en portugués: integrado en una web o aplicacion, el modelo recibe una frase escrita y devuelve la glosa que el avatar de ucast.me reproduce, permitiendo generar contenido en Libras a partir de texto sin intervencion manual.
- Generacion de glosas para videos educativos: un pipeline puede tomar los subtitulos en portugues de un curso y producir la secuencia de glosas para que un avatar la anime, reduciendo el coste de producir material accesible.
- Prototipado de interfaces de accesibilidad: al ser un modelo de 37 M en ONNX int8, puede ejecutarse en el propio navegador del usuario, lo que facilita demos y pruebas de concepto sin infraestructura de servidor.
- Preprocesado en sistemas de traduccion a lengua de signos: la glosa generada puede servir como entrada intermedia para un sistema de sintesis de animacion, separando la conversion texto-glosa de la renderizacion del avatar.
- Investigacion en traduccion a lenguas de signos: sirve como linea base pequena y reproducible para comparar tecnicas de destilacion y de glosado automatico frente a modelos mayores.
- Normalizacion de vocabulario de signos: dado que la salida se restringe a los nombres del paquete AutoLibras, puede usarse para mapear texto libre a un conjunto controlado de signos en herramientas de anotacion o de gestion de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB, dado el tamano del modelo (37 M de parametros) y su cuantizacion int8 en ONNX.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es mas que suficiente si se desea acelerar.
- Cabe en cualquier GPU consumer e incluso en navegador mediante ONNX Runtime Web.
- Opciones de despliegue: ONNX Runtime (Python, C++, JavaScript/Web), con los ficheros `encoder_model.int8.onnx` y `decoder_model_merged.int8.onnx`; no se proporcionan pesos en safetensors ni GGUF, por lo que llama.cpp u Ollama no son aplicables directamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ucast-libras-gloss | 37 M | no disponible | Texto pt → glosa Libras | CC BY-SA 4.0 | Hugging Face (ONNX int8) |
| Modelo base PTT5 v2 | no disponible | no disponible | Texto pt (generico) | no disponible | no disponible en la informacion |
| Estudiante pt→en de Firefox Translations (Mozilla) | no disponible | no disponible | Traduccion pt→en | MPL-2.0 | no disponible en la informacion |

No se dispone de datos publicos de benchmarks ni de modelos comparables de la misma categoria (traduccion texto-glosa para Libras) en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- El autor indica que el modelo no ha sido evaluado por personas sordas ni por interpretes, y que no sustituye a un interprete humano.
- Riesgo de alucinacion y de glosas incorrectas: al ser un estudiante destilado de un modelo base y entrenarse en parte con etiquetas generadas automaticamente, puede producir secuencias de glosa no validas o poco naturales.
- La salida esta restringida al vocabulario del paquete AutoLibras; no cubre signos fuera de ese conjunto.
- Solo soporta portugues como idioma de entrada; no hay soporte multilingue.
- No se uso el Corpus de Libras en el entrenamiento, lo que puede limitar la cobertura y la calidad en registros o variantes no representadas en VLibrasBD y YODAS2.
- La licencia CC BY-SA 4.0 impone compartir bajo la misma licencia las obras derivadas y exige atribucion; conviene revisar las implicaciones para uso comercial y para la combinacion con otros componentes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado resultados de evaluacion, por lo que su calidad en produccion es incierta.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar el procesamiento de frases largas.

## Enlaces

- Hugging Face: https://huggingface.co/marcosremar2/ucast-libras-gloss
- Proyecto ucast.me: no disponible en la informacion proporcionada
- VLibrasBD (UFPB/LAViD): no disponible en la informacion proporcionada
- Firefox Translations (Mozilla): no disponible en la informacion proporcionada
- YODAS2: no disponible en la informacion proporcionada
