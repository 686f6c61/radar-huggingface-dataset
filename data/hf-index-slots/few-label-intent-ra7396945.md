# hf-index-slots/few-label-intent-ra7396945

## Resumen

Este repositorio contiene un clasificador de intents pensado para enrutar tickets de soporte hacia una de 20 categorias predefinidas. No es una red neuronal ni un modelo generativo: se trata de un ensemble de tres clasificadores TF-IDF combinados con regresion logistica multinomial, empaquetado en un fichero de aproximadamente 13 MB. Lo publica el usuario `hf-index-slots` dentro de su espacio de experimentos de clasificacion con pocas etiquetas.

El enfoque combina 50 tickets etiquetados a mano con 4.000 tickets sin etiquetar que se anotaron tras agruparlos en el espacio de embeddings con KMeans (k=220) y aplicar una segunda pasada de reetiquetado con validacion cruzada en los clusters mezclados o distractores. El resultado declarado es un 98 % de exactitud y 0,98 de macro-F1 sobre los 50 tickets reservados.

Su relevancia practica esta en el coste computacional: se ejecuta solo en CPU, sin acceso a red, con una latencia declarada de aproximadamente 1 ms por ticket y dependencias limitadas a `numpy`, `scipy` y `scikit-learn`. Sirve como linea base ligera para sistemas de enrutado de tickets, previa a cualquier megamodelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de 3 clasificadores TF-IDF + regresion logistica multinomial (scikit-learn) |
| Parametros totales | No disponible (no es un modelo neuronal; modelo serializado de ~13 MB en `model/router.pkl`) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponibles |
| Licencia | no disponible |
| Formato de pesos | Pickle de scikit-learn (`model/router.pkl`) |

## Arquitectura y entrenamiento

La arquitectura no es un transformer, sino un pipeline clasico de procesamiento de lenguaje natural: tres bloques TF-IDF con tokenizacion en palabras de 1 a 2 gramos y en caracteres `char_wb` de 3 a 6 gramos, con ponderacion sublineal, alimentando sendos clasificadores de regresion logistica multinomial. La salida es una de 20 clases definidas en `data/intents.json`.

El entrenamiento combina 50 tickets etiquetados manualmente con 4.000 tickets sin etiquetar. Estos ultimos se etiquetaron tras agruparlos con KMeans (k=220) en el espacio de embeddings y se reetiquetaron en una segunda pasada con validacion cruzada para los clusters mezclados. Sobre los 50 tickets de validacion reservados se reporta 98 % de exactitud y 0,98 de macro-F1. No consta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion de texto en un conjunto cerrado de 20 intents a partir de tickets en formato JSONL con campos `id` y `text`.
- Inferencia por lotes desde linea de comandos: `python predict.py --input <dir> --output <file>`.
- Ejecucion en CPU sin acceso a red y sin GPU.
- Latencia declarada de ~1 ms por ticket.
- No soporta generacion de texto, razonamiento, codigo, vision ni audio.
- No consta soporte de tool calling, agentes ni razonamiento multietapa.
- Capacidad multilingue: no disponible.

## Casos de uso

- Enrutado inicial de tickets de soporte: la herramienta lee `tickets.jsonl` y genera `predictions.jsonl` con `{"id","intent"}` por linea, adecuado para preclasificar volumen alto en un pipeline de atencion al cliente con coste negligente de computo.
- Triaje previo en mesas de ayuda: clasificar los tickets entrantes en una de 20 categorias para despues asignarlos a colas especializadas, dejando la revision humana para los casos dudosos.
- Procesamiento por lotes en entornos sin GPU ni red externa: el requisito de ejecucion exclusivamente en CPU y sin conexion permite desplegarlo en entornos aislados o air-gapped.
- Filtrado y enrutado de formularios o correos: el modelo puede aplicarse a cualquier texto corto que se mapee a las 20 categorias definidas en `data/intents.json`, siempre que el dominio sea similar al de entrenamiento.
- Linea base para comparativas: sirve como referencia de rendimiento (98 % de exactitud sobre 50 tickets) frente a clasificadores generativos o modelos neurales más costosos en la misma tarea de enrutado.
- Automatizacion en CI/CD de un servicio de soporte: dado su tamano (~13 MB) y sus dependencias acotadas, se puede incluir como artefacto de un contenedor ligero o como paso de validacion de clasificaciones.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son sobre el conjunto de validacion reservado de 50 tickets:

| Metrica | Valor |
|---|---|
| Exactitud | 98 % |
| Macro-F1 | 0,98 |
| Latencia por ticket | ~1 ms (CPU) |
| Tamano del modelo | ~13 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) ni comparativas contra otros modelos.

## Requisitos de hardware

- Inferencia solo en CPU; no se requiere GPU.
- Memoria RAM: no disponible de forma explicita, pero el fichero `model/router.pkl` ocupa ~13 MB y las dependencias (`numpy`, `scipy`, `scikit-learn`) son ligeras, por lo que huelga en cualquier equipo convencional.
- GPU recomendadas: ninguna; el modelo no las usa.
- Cabe en cualquier equipo consumidor, incluidos portatiles modestos.
- Opciones de despliegue: ejecucion directa con Python y la CLI proporcionada (`predict.py`); no constan soportes de vLLM, llama.cpp, Ollama ni TGI al no ser un modelo neuronal.
- Latencia declarada: ~1 ms por ticket en CPU; throughput no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. Cualquier alternativa de la misma categoria (clasificadores TF-IDF + regresion logistica sobre tickets de soporte) presentaria un perfil similar en tamaño y latencia, pero los datos concretos no estan disponibles.

## Limitaciones y advertencias

- El repositorio aparece con 0 descargas, 0 likes y tamano de repo de 0,0 GB, por lo que no se puede descargar el contenido del modelo actualmente; `model/router.pkl` no esta disponible en el repositorio segun los metadatos.
- La licencia no esta declarada: el uso comercial queda sin marco legal explicito.
- Los idiomas soportados no estan especificados; el pipeline se apoya en tokenizacion TF-IDF sobre palabras y caracteres, por lo que el rendimiento fuera del idioma de los tickets de entrenamiento es incierto.
- La validacion se realizo sobre solo 50 tickets, por lo que la cifra de 98 % de exactitud tiene una incertidumbre alta y no es extrapolable sin una muestra mayor.
- El modelo solo cubre las 20 classes de `data/intents.json`: textos fuera de ese dominio o de las categorias definidas no tienen salida adecuada.
- Riesgo de sesgo ligado a los datos etiquetados manualmente, que pueden reflejar decisiones humanas ideosincraticas.
- Al no generar texto, el riesgo de alucinacion se limita a clasificaciones incorrectas en fronteras entre intents; no hay alucinacion linguistica, pero si posibles errores de confianza sin mecanismo de calibracion declarado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hf-index-slots/few-label-intent-ra7396945
- Articulo o paper: no disponible
- Blog o documentacion adicional: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
