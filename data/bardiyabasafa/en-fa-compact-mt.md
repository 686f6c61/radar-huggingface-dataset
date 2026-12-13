# BardiyaBasafa/en-fa-compact-mt

## Resumen

en-fa-compact-mt es un modelo de traduccion automatica bidireccional ingles-persa desarrollado por BardiyaBasafa. Se trata de un transformer encoder-decoder de 52 millones de parametros entrenado desde cero en PyTorch puro sobre el corpus OPUS-100 (en-fa), con el objetivo explicito de funcionar en local sobre la CPU de un portatil, sin dependencias de servicios en la nube ni de la libreria transformers. El repositorio ocupa 0,3 GB e incluye pesos en float32, pesos cuantizados dinamicamente a INT8 para CPU y un vocabulario SentencePiece BPE conjunto de 16.000 piezas.

La direccion de traduccion se selecciona mediante una etiqueta de idioma destino al inicio de la secuencia fuente: la etiqueta de dos letras correspondiente a persa o a ingles. El modelo se distribuye con licencia Apache 2.0 y esta pensado para escenarios de traduccion offline de frases cortas y conversacionales.

Su relevancia actual reside en el nicho: frente a los grandes modelos multilingues, ofrece una huella minima (52M de parametros, cuantizable a INT8) y despliegue en CPU, a costa de una calidad limitada a dominios conversacionales. El autor no ha publicado evaluacion cuantitativa ("Not evaluated yet").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (implementacion propia en PyTorch, no usa transformers) |
| Parametros totales | 52 millones |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float32 y cuantizacion dinamica INT8 para CPU |
| Idiomas soportados | ingles (en) y persa (fa), bidireccional |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt), mas SentencePiece (.spm) y config.json |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder denso de 52M de parametros implementado en PyTorch nativo, sin clases de la libreria transformers; requiere clonar el repositorio del proyecto y usar la clase `Translator` incluida. La tokenizacion emplea un vocabulario SentencePiece BPE conjunto de 16.000 piezas compartido por ambos idiomas. La direccion de traduccion se controla con una etiqueta de idioma destino al inicio de la fuente (etiqueta para persa o etiqueta para ingles), lo que permite un unico modelo bidireccional en lugar de dos sistemas separados.

El entrenamiento se realizo desde cero sobre OPUS-100 (en-fa), en torno a un millon de pares de frases segun indica el autor, con un dataset dominado por subtitulos de peliculas. La model card no detalla el numero de tokens procesados, la composicion exacta del corpus, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado adicional. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal; la decodificacion por defecto es busqueda por haz (beam search, con beam_size configurable, por ejemplo 4).

## Capacidades

- Traduccion bidireccional ingles-persa y persa-ingles con un unico modelo, seleccionando la direccion mediante etiqueta de idioma destino.
- Generacion de traducciones con decodificacion por haz configurable (parametro beam_size).
- Inferencia offline en CPU, incluyendo pesos cuantizados dinamicamente a INT8 para reducir requisitos de memoria y acelerar en procesador.
- Procesamiento por lotes de frases (la API `translate` acepta una lista de cadenas).
- Rendimiento optimo en frases cortas y conversacionales (dominio de subtitulos).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion offline en el portatil: el modelo se ejecuta en CPU con pesos INT8, por lo que sirve para traducir frases sin conexion a internet en entornos con restricciones de red o privacidad.
- Preprocesado de datos conversacionales: util para traducir pares de subtitulos o dialogos cortos en la construccion de datasets bilingues en-fa, dado su entrenamiento sobre OPUS-100.
- Asistencia de traduccion en aplicaciones de escritorio: integrable en herramientas locales que necesiten traduccion instantanea de frases cortas sin depender de APIs externas.
- Prototipado rapido de pipelines de traduccion: su tamano de 0,3 GB y su API simple permiten validar flujos de traduccion en fases tempranas de desarrollo con coste minimo de infraestructura.
- Traduccion de mensajes en chats y soporte basico: adecuado para frases conversacionales cortas propias de interacciones tipo mensajeria, su dominio mas fuerte.
- Entorno educativo y de investigacion: sirve como referencia reproducible de un transformer de traduccion entrenado desde cero en PyTorch, util para experimentos docentes sobre arquitecturas encoder-decoder y cuantizacion.
- Filtrado o anotacion bilingue a gran escala en CPU: al no requerir GPU, puede desplegarse en flotas de CPU para tareas de traduccion masiva de frases cortas donde la precision estricta no sea critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente "Not evaluated yet" y no aporta cifras de sacrebleu ni chrF pese a listar ambas metricas en los metadatos.

## Requisitos de hardware

- VRAM: no requiere GPU; con 52M de parametros los pesos float32 ocupan aproximadamente 0,2 GB y la version INT8 en torno a 0,05 GB, por lo que la memoria necesaria es minima.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. Cualquier GPU consumer (por ejemplo RTX 3060 o superior) podria ejecutarlo, pero no es el objetivo.
- Cabe en cualquier portatil convencional; no necesita GPU dedicada.
- Opciones de despliegue: codigo propio del repositorio del proyecto (clase `Translator`), con soporte de cuantizacion INT8 para CPU. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| en-fa-compact-mt (este modelo) | 52M | no disponible | en, fa | Apache 2.0 | Entrenado desde cero, offline en CPU, sin evaluacion publicada |
| Helsinki-NLP opus-mt-en-fa | no disponible | no disponible | en, fa | no disponible | Familia Marian/OPUS-MT basada en OPUS, integrable en transformers |
| NLLB-200 (variantes pequenas) | no disponible | no disponible | multilingue (200 idiomas) | no disponible | Modelo multilingue de Meta, mucho mayor y orientado a cobertura amplia |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparacion se limita a parametros, licencia y enfoque de despliegue.

## Limitaciones y advertencias

- Entrenado sobre aproximadamente un millon de pares dominados por subtitulos de peliculas: rinde bien en frases cortas y conversacionales y flojea en texto largo, formal o tecnico.
- Puede omitir o inventar contenido, y traducir mal nombres propios y numeros; riesgo de alucinacion en la salida.
- No debe utilizarse para comunicacion medica, legal o de seguridad critica, segun advierte el propio autor.
- Sin evaluacion cuantitativa publicada: no hay cifras de sacrebleu ni chrF que respalden su calidad.
- Cobertura limitada a dos idiomas (ingles y persa); no soporta otros pares linguisticos.
- Requiere codigo propio del repositorio del proyecto; no es compatible directamente con la clase `AutoModel` de transformers, lo que complica su integracion en pipelines estandar.
- La licencia Apache 2.0 permite uso comercial, pero la falta de evaluacion y las limitaciones de dominio desaconsejan su uso en produccion sin validacion previa.
- La longitud de contexto no esta documentada, lo que impide planificar el procesamiento de documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BardiyaBasafa/en-fa-compact-mt
- Dataset de entrenamiento: https://huggingface.co/datasets/Helsinki-NLP/opus-100
- Repositorio del proyecto (referenciado en la model card para clonar el codigo): no disponible como URL explicita en la informacion proporcionada
