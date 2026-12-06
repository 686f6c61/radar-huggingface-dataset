# ghada25/tarqim-arabert-large-student

## Resumen

tarqim-arabert-large-student es un modelo de restauracion de puntuacion en arabe (tarea conocida como *tarqim*) desarrollado por el usuario ghada25 en el contexto de la competicion Tarqim / EXAI 2026. Se trata de un fine-tuning con destilacion de conocimiento sobre aubmindlab/bert-large-arabertv02, un encoder BERT large preentrenado especificamente para arabe. El modelo resuelve un problema concreto: insertar los signos de puntuacion ausentes (punto, coma arabe, interrogacion, dos puntos) en texto arabe plano, algo habitual en transcripciones, subtitulos y corpus sin normalizar.

Tecnicamente es un modelo de clasificacion de tokens (token-classification) de 369 millones de parametros, con una cabeza lineal que asigna una etiqueta de "hueco" por palabra, leida desde el primer sub-token de cada palabra. Las etiquetas posibles son N (sin puntuacion), P (`.`), C (`،`), Q (`؟`) y D (`:`). El modelo se diseno como parte de un ensemble: la model card indica que se usa con peso 2 en una mezcla 2:1 de modelos large y base, lo que sugiere que su rendimiento individual se complementa con otro modelo mas pequeno.

Su relevancia es acotada pero clara: los modelos de restauracion de puntuacion son componentes de preprocesado y postprocesado en pipelines de ASR, traduccion automatica y generacion de texto en arabe, donde la puntuacion correcta mejora la legibilidad y la calidad de los datos. No es un modelo generativo ni conversacional; es una herramienta especializada de etiquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (BERT large, 24 capas, hidden 1024) con cabeza lineal de clasificacion de tokens |
| Parametros totales | 369.423.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (arquitectura BERT large, tipicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | no disponible |
| Formato de pesos | safetensors (pesos del encoder) y head.pt (cabeza lineal en PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de aubmindlab/bert-large-arabertv02, un encoder BERT large (24 capas, 1024 dimensiones ocultas, 16 cabezas de atencion) preentrenado sobre grandes volumenes de texto arabe. Sobre esa base se anade una cabeza lineal que, para cada palabra, lee el estado oculto de su primer sub-token y produce una distribucion sobre cinco etiquetas de puntuacion (N, P, C, Q, D). Esta decision de leer solo el primer sub-token es una simplificacion deliberada que reduce el coste de la cabeza y evita ambiguedades en palabras segmentadas por el tokenizador.

El entrenamiento se realizo mediante fine-tuning con destilacion de conocimiento sobre los conjuntos de train y dev del dataset de la competicion Tarqim / EXAI 2026. La model card no detalla el numero de tokens de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo discriminativo de este tipo). La innovacion principal es el uso del modelo como parte de un ensemble ponderado (peso 2 en una mezcla 2:1 large:base) junto con un modelo base, lo que indica que el autor optimizo el sistema completo y no solo este checkpoint. No se documentan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Restauracion de puntuacion en texto arabe: inserta punto, coma arabe (`،`), signo de interrogacion (`؟`) y dos puntos (`:`) entre palabras.
- Clasificacion de tokens a nivel de palabra, con una etiqueta por palabra leida desde su primer sub-token.
- Procesamiento de texto arabe sin normalizar, incluyendo transcripciones y corpus planos.
- Integracion en ensembles: la model card lo describe como componente con peso 2 en una mezcla 2:1 large:base.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling ni function calling.
- No es un modelo de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada al arabe; no se documenta soporte de otros idiomas.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Postprocesado de transcripciones ASR en arabe: tras un sistema de reconocimiento de voz que produce texto sin puntuar, este modelo inserta puntos, comas e interrogaciones para mejorar la legibilidad de subtitulos y actas. Es adecuado porque opera a nivel de palabra y no requiere generar texto nuevo.
- Normalizacion de corpus arabes para entrenamiento: antes de usar un corpus plano en el entrenamiento de un LLM, se puede pasar por este modelo para anadir puntuacion y mejorar la calidad de los datos de instruccion y de dialogo.
- Preprocesado en pipelines de traduccion automatica: la puntuacion de origen ayuda al traductor a segmentar frases y a producir una salida mas fiel; el modelo actua como paso previo barato (369 M de parametros) frente a un traductor completo.
- Mejora de legibilidad en documentos escaneados con OCR: los OCR arabes suelen perder signos de puntuacion; este modelo los restaura sobre el texto extraido antes de publicarlo o archivarlo.
- Componente en un ensemble de restauracion de puntuacion: tal como indica la model card, se puede combinar con un modelo base en una mezcla 2:1 para mejorar la robustez frente a dominios variados.
- Etiquetado asistido para anotacion humana: el modelo puede pre-anotar puntuacion en corpus arabes y reducir el trabajo de revisores humanos en proyectos de anotacion linguistica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB solo para pesos (369 M de parametros), mas activaciones y overhead; en la practica, entre 2 y 3 GB.
- En fp16: alrededor de 0,75 GB de pesos, con un total estimado de 1,5 a 2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 4 GB en adelante) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch con Transformers (pipeline de token-classification), ONNX Runtime, o conversion a GGUF para llama.cpp si se desea, aunque no se documenta soporte oficial.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un encoder de 369 M de parametros, la inferencia por frase es del orden de milisegundos en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tarqim-arabert-large-student | 369 M | no disponible | Restauracion de puntuacion arabe | no disponible | Hugging Face |
| aubmindlab/bert-large-arabertv02 | ~368 M | 512 tokens (tipico BERT) | Modelo base arabe (MLM) | no disponible | Hugging Face |
| aubmindlab/bert-base-arabertv02 | ~136 M | 512 tokens (tipico BERT) | Modelo base arabe (MLM) | no disponible | Hugging Face |

La comparativa con otros modelos especificos de restauracion de puntuacion en arabe no esta disponible en la informacion proporcionada. Los modelos de la familia AraBERT son los parientes directos, ya que este checkpoint deriva de ellos; la diferencia es que tarqim-arabert-large-student esta especializado en una tarea discriminativa concreta y no en representaciones generales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre un corpus de competicion, puede heredar sesgos de dominio y estilo de ese corpus.
- Riesgo de alucinacion: bajo en el sentido generativo (no genera texto libre), pero puede insertar puntuacion incorrecta en estructuras sintacticas ambiguas o en dominios alejados del entrenamiento.
- Limitaciones de contexto: la arquitectura BERT large limita la longitud de entrada (tipicamente 512 tokens); textos mas largos requieren segmentacion previa.
- Limitaciones de idioma: solo arabe; no se documenta soporte de dialectos especificos ni de texto mixto arabe-latino.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; es imprescindible contactar con el autor antes de integrarlo en produccion.
- Caveat de produccion: el modelo se diseno como parte de un ensemble (peso 2 en mezcla 2:1 large:base); usarlo de forma aislada puede degradar el rendimiento respecto al sistema completo descrito en la model card.
- La cabeza lineal se distribuye como head.pt, un formato PyTorch separado de los safetensors del encoder; hay que cargar ambos artefactos correctamente.
- No hay informacion sobre el dataset de entrenamiento, el numero de ejemplos ni las metricas de validacion, lo que dificulta evaluar su robustez fuera del dominio de la competicion.

## Enlaces

- Hugging Face: https://huggingface.co/ghada25/tarqim-arabert-large-student
- Modelo base: https://huggingface.co/aubmindlab/bert-large-arabertv02
- Repositorio de la solucion (mencionado en la model card como predict.py): no disponible como URL concreta en la informacion proporcionada
- Paper o blog de la competicion Tarqim / EXAI 2026: no disponible en la informacion proporcionada
