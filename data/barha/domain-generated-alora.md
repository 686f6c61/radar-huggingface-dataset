# barha/domain-generated-alora

## Resumen

`barha/domain-generated-alora` es un adaptador aLoRA (Activated LoRA) de tipo PEFT que se monta sobre el modelo base `ibm-granite/granite-4.1-8b` de IBM y está especializado en una única tarea de seguridad: determinar si un nombre de dominio ha sido generado por un algoritmo de generación de dominios (DGA), el mecanismo que utiliza el malware para contactar con sus servidores de comando y control. La decisión se toma únicamente a partir del texto del nombre, sin resolver DNS, lo que permite clasificar dominios de forma pasiva y barata antes de cualquier consulta de red.

El adaptador se activa mediante el encabezado del asistente (`alora_invocation_tokens` [100264, 78191, 100265]) y está diseñado para encajar en el carril de dominios de Granite Switch for Security, de modo que el adaptador y el modelo guardián juzgan el mismo nombre a partir de un único prefill. El entrenamiento es pequeño y muy acotado: 19.800 nombres, 33 familias de DGA, una sola época y 26,4 minutos de cómputo, con particiones de desarrollo y test separadas por hash del nombre.

Su relevancia radica en que mejora de forma medible la precisión del modelo base en la tarea (0,968 de exactitud en test frente a 0,898 del base en su mejor corte, reduciendo los falsos negativos de 60 a 16) con un coste de almacenamiento de 0,4 GB y licencia Apache 2.0, lo que facilita su evaluación en pipelines de detección de infraestructura maliciosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador aLoRA (Activated LoRA) sobre transformer denso `ibm-granite/granite-4.1-8b`; rango 32, alpha 64, aplicado a q, k, v, o, gate, up y down_proj |
| Parametros totales | No disponible de forma explicita; el adaptador PEFT ocupa el repo (0,4 GB) sobre un base de aproximadamente 8 B |
| Parametros activos | No disponible (no es MoE; el base es un modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; no se documentan formatos cuantizados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/aLoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador aLoRA, no un modelo completo. Se aplica sobre el modelo base `ibm-granite/granite-4.1-8b` con rango 32 y alpha 64 en las proyecciones `q`, `k`, `v`, `o`, `gate`, `up` y `down_proj`, y se activa de forma condicional mediante la invocación asociada al encabezado del asistente con la secuencia de tokens `alora_invocation_tokens` [100264, 78191, 100265]. Este mecanismo de activación permite que el adaptador solo entre en juego cuando se detecta el encabezado, y ha sido diseñado para compartir la misma secuencia de entrada con Granite Switch for Security en su carril de dominios.

El entrenamiento usó el conjunto DGA de `harpomaxx/dga-detection` (fichero Argencon, CC BY 2.0, commit 26ab213), dividido en diez cubos por SHA-256 del nombre. Los cubos 2 a 9 se dedicaron a entrenamiento, tomando 300 nombres de cada una de las 33 familias con al menos 1000 muestras más el mismo número de nombres normales (Alexa y un 5 % de listas sospechosas de Bambenek no generadas), lo que suma 19.800 nombres (9.900 generados). El cubo 0 (600 nombres) se reservó como dev y el cubo 1 (1000) como test, sin solapamiento verificado de nombres. Se entrenó durante una época con lotes de 16, calculando la pérdida solo sobre la respuesta y en 26,4 minutos de cómputo.

## Capacidades

- Clasificación binaria de nombres de dominio: emite exactamente `{"generated": true}` o `{"generated": false}`.
- Detección de DGA sin resolución DNS: la decisión se basa únicamente en el texto del nombre, lo que permite análisis pasivos y offline.
- Formato de prompt específico: se introduce `Domain:` y el nombre en la línea siguiente, lo que facilita el encajado en el carril de dominios de Granite Switch for Security.
- Activación condicional mediante encabezado del asistente, compatible con el bucle de inferencia del modelo base.
- Integración con el modelo base de 8 B, que aporta las capacidades generales de Granite 4.1 (razonamiento, seguimiento de instrucciones y código); el adaptador no modifica esas capacidades, solo añade la cabecera de clasificación.
- No disponible: tool calling, razonamiento multi-paso, visión o audio, y cualquier capacidad multilingüe específica del adaptador.

## Casos de uso

- Filtrado pasivo de tráfico DNS: ante un registro de consultas, el modelo clasifica cada nombre antes de resolverlo y permite marcar o bloquear dominios sospechosos sin contactar con el servidor, reduciendo la superficie de redes de comando y control.
- Enriquecimiento de alertas SIEM: un SOC puede añadir el campo `generated` a cada evento de red para priorizar incidentes donde el malware intenta un paso de DGA, usando el adaptador como una etapa más de la pipeline de detección.
- Integración en Granite Switch for Security: el adaptador comparte formato de prompt y activación con el carril de dominios, por lo que puede reutilizar una única prefill de inferencia para juzgar el mismo nombre desde el guardián y desde el clasificador especializado.
- Evaluación de infraestructura de fraude: en analítica de phishing y servicios de abuso, clasificar nombres de dominios recién registrados o de baja reputación ayuda a separar dominios aleatorios generados algorítmicamente de marcas legítimas.
- Auditoría de reglas de filtrado: comparar las decisiones del modelo con las de listas negras y reglas heurísticas (entropía, n-gramas) permite identificar falsos negativos y ajustar los umbrales operativos.
- Investigación y formación en seguridad: con 19.800 muestras etiquetadas de 33 familias y particiones de dev/test separadas por hash, el adaptador sirve como línea base reproducible para estudiar la detección de DGA a nivel de texto.
- Detección en entornos con movilidad: al no requerir red ni resolución, puede ejecutarse en un gateway local o en un endpoint que inspecciona el nombre antes de emitir la consulta.

## Benchmarks y rendimiento

Resultados publicados por el autor comparando el adaptador con el modelo base con el criterio del carril de dominios, en su mejor corte de dev y a 0,5.

| Metrica | Adaptador (corte 0,6) | Adaptador (0,5) | Base (corte 0,66) | Base (0,5) |
|---|---|---|---|---|
| Exactitud dev (n=600) | 0,98 | 0,975 | 0,9017 | 0,8983 |
| F1 dev | 0,98 | 0,9753 | 0,9002 | 0,8995 |
| Exactitud test (n=1000) | 0,968 | 0,972 | 0,898 | 0,886 |
| F1 test | 0,968 | 0,9722 | 0,8961 | 0,8878 |
| TP test | 484 | 489 | 440 | 451 |
| FP test | 16 | 17 | 42 | 65 |
| FN test | 16 | 11 | 60 | 49 |

Metadatos del entrenamiento: 33 familias, 19.800 nombres totales (9.900 generados), 0 nombres solapados con las particiones reservadas, 26,4 minutos de entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Depende del modelo base `ibm-granite/granite-4.1-8b`; el adaptador en sí añade poco más de 0,4 GB en safetensors.
- GPU recomendadas: no documentadas por el autor. Un base de 8 B en fp16 suele requerir alrededor de 16 GB de VRAM; en cuantización de 4 bits (GGUF/NF4) cabe en tarjetas de 8-12 GB, si bien el adaptador se publicó como PEFT safetensors y no se distribuye una versión cuantizada.
- Cabe en GPU de consumo: no hay datos del autor; por el tamaño del base, sería viable en RTX 4070/4090 con cuantización, pero esto no está confirmado para este adaptador.
- Opciones de despliegue: el repo usa `peft`; no se documentan vLLM, llama.cpp, Ollama ni TGI. El entrenamiento requirió 26,4 minutos, lo que sugiere un coste bajo de ajuste si se quiere reproducir.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Tarea | Contexto | Rendimiento en DGA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `barha/domain-generated-alora` | Adaptador sobre 8 B | Clasificación DGA en texto | No disponible | Exactitud 0,968 test; F1 0,968 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `ibm-granite/granite-4.1-8b` (base con prompt del carril de dominios) | 8 B denso | Clasificación DGA en texto | No disponible | Exactitud 0,898 test en el mejor corte; F1 0,8961 | Apache 2.0 (según base) | Hugging Face |
| Modelos de detección DGA especializados (p. ej. clasificadores entrenados sobre `harpomaxx/dga-detection`) | Depende del clasificador | Clasificación DGA en texto | N/A | No disponible comparativa directa | Variable según dataset (CC BY 2.0 el conjunto) | Variable |

No se dispone de comparativa frente a otros adaptadores o clasificadores específicos de DGA en la información proporcionada.

## Limitaciones y advertencias

- El adaptador solo aporta la cabecera de clasificación DGA; cualquier comportamiento general depende del modelo base de 8 B.
- El respuesta está restringida a `{"generated": true/false}`; no se documenta capacidad para explicar la decisión ni para dar probabilidades calibradas.
- No se han documentado sesgos, idiomas ni comportamiento fuera del prompt `Domain:` + nombre; la tasa de falsos positivos es de 16-17 por 1000 en el test, lo que implica marcar dominios legítimos como generados.
- La licencia del adaptador es Apache 2.0, pero el conjunto de datos (`harpomaxx/dga-detection`, CC BY 2.0) y el modelo base tienen sus propias condiciones; conviene revisarlas antes de uso comercial.
- El autor verificó que no hay nombres compartidos entre particiones, pero el conjunto de entrenamiento es pequeño (19.800 nombres) y proviene de un único repositorio, por lo que puede no generalizar a familias DGA ausentes o a dominios de aspecto muy distinto.
- El modelo no resuelve el dominio: no puede detectar dominios maliciosos que no sigan un patrón generado, ni validar si el dominio existe o está activo.
- Publicado con 0 descargas y 0 likes y recién creado (diciembre de 2026); no hay evidencia externa de adopción ni de evaluación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barha/domain-generated-alora
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b
- Conjunto de datos: https://huggingface.co/datasets/harpomaxx/dga-detection
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web disponible.
