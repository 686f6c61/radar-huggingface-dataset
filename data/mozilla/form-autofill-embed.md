# Mozilla/form-autofill-embed

## Resumen

form-autofill-embed es un codificador de texto (encoder) desarrollado por Mozilla para la cumplimentación automática de formularios de direcciones en Firefox. Se trata de un modelo derivado de Multilingual-MiniLM podado a 4 capas y con un vocabulario reducido de 14.596 tokens, entrenado para extraer representaciones (embeddings) de campos de formulario y clasificarlos dentro de una taxonomía de 66 etiquetas. No es un modelo generativo: su pipeline es feature-extraction y su función es alimentar una cabeza de clasificación que decide qué dato de dirección corresponde a cada campo.

La versión v1.0.0 (worldwide) sustituye a los modelos separados multilingüe (v0.3.4), alemán (v0.3.5) e inglés (v0.3.6) por un único modelo que cubre todos los locales, con mejoras notables en japonés (94,1 % frente a 79,1 %) y polaco (96,3 % frente a 90,3 %). Se distribuye como un par con `Mozilla/form-autofill-head` en la misma revisión y se publica en formato ONNX cuantizado a int8, con un tamaño total de descarga de 17,62 MB.

Su relevancia práctica es que demuestra un caso de uso de modelos de lenguaje muy pequeño, cuantizado y embebido en un navegador de escritorio, optimizado para latencia y tamaño más que para capacidad general. El modelo está pensado exclusivamente para la tarea de autocompletado de direcciones y no para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (Multilingual-MiniLM podado a 4 capas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (per-channel + reduce_range, con comprobación de rango); 4-bit evaluado y descartado |
| Idiomas soportados | multilingüe (worldwide); incluye locales como ja, de, pl, en y 41 locales de cola |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 0,5 GB; descarga int8 de 17,62 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT derivado de Multilingual-MiniLM, podado a 4 capas y con vocabulario de 14.596 tokens. Emplea pooling de media enmascarada sobre `last_hidden_state` y produce embeddings que se combinan con una cabeza de dos vías (twoHead) cuyo input fusionado es de 1920 dimensiones, correspondiente a la concatenación de los vectores `[cur, prev, next, cur−prev, cur−next]`. El modelo usa las características `regex_hint`, `select_option` e `input_attributes` (modelo con hints) y clasifica sobre una taxonomía de 66 etiquetas.

Los datos de entrenamiento no se detallan en la información disponible (número de tokens, composición del dataset, uso de RLHF/DPO). La model card sí documenta la evaluación en particiones held-out: japonés (951 filas, 101 formularios, 62 dominios), alemán (16.113 filas, 2.479 formularios disjuntos por dominio), polaco (7.838 filas), idiomas de cola (3.577 filas, 41 locales), tail gold (1.375 filas, 1.092 formularios) e inglés (878 filas). La cuantización int8 se describe como prácticamente sin pérdida, con una desviación máxima de 0,11 puntos sobre unas 26.000 filas held-out.

## Capacidades

- Extracción de embeddings de campos de formulario para clasificación de direcciones.
- Clasificación en una taxonomía de 66 etiquetas (nombre, apellidos, dirección, código postal, etc.).
- Manejo de hints por regex, opciones de `select` y atributos de `input`.
- Soporte multilingüe worldwide, con cobertura destacada en japonés, alemán, polaco e inglés.
- Integración con la cabeza `Mozilla/form-autofill-head` para la predicción final.
- Ejecución en navegador mediante transformers.js y ONNX.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Autocompletado de direcciones en Firefox: el modelo genera embeddings de cada campo del formulario y la cabeza asociada predice qué dato de la libreta de direcciones corresponde, reduciendo la intervención manual del usuario.
- Relleno de formularios de comercio electrónico: clasifica campos como nombre, dirección, ciudad o código postal en páginas de checkout multilingües, gracias a su cobertura de 41 locales de cola.
- Formularios localizados en Asia oriental: la mejora en japonés (94,1 %) lo hace adecuado para sitios con campos de nombre y dirección en japonés, con la salvedad del tratamiento parcial de furigana.
- Formularios en mercados europeos: el rendimiento en alemán (96,8 %) y polaco (96,3 %) permite su uso en páginas de registro y envío de esos mercados.
- Despliegue embebido de bajo coste: con 17,62 MB en int8, puede incluirse en el binario del navegador o descargarse bajo demanda sin penalizar el arranque.
- Clasificación de campos en pipelines de terceros: cualquier proyecto que necesite etiquetar campos de formulario puede reutilizar el par encoder+cabeza bajo licencia Apache 2.0, siempre que respete el contrato de entrada (features y concatenación de 1920 dimensiones).
- Investigación sobre modelos compactos: sirve como referencia de poda y cuantización int8 con pérdida despreciable para tareas de clasificación.

## Benchmarks y rendimiento

| Partición | v1.0.0 | v0.3.4 (multilingüe) |
|---|---|---|
| Japonés (951 filas, 101 formularios, 62 dominios) | 94,1 % | 79,1 % |
| Alemán (16.113 filas, 2.479 formularios) | 96,8 % | 92,9 % |
| Polaco (7.838 filas) | 96,3 % | 90,3 % |
| Idiomas de cola (3.577 filas, 41 locales) | 90,4 % | 90,0 % |
| Tail gold (1.375 filas, 1.092 formularios) | 71,1 % | 66,9 % |
| Inglés (878 filas) | 95,3 % | 95,6 % |

En alemán, la model card indica que el resultado está estadísticamente empatado con el especialista alemán v0.3.5 en los únicos datos limpios para ambos (789 filas, p=0,81). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en int8; el modelo completo pesa 17,62 MB (encoder 13,30 MB + tokenizer 1,24 MB + cabeza 3,05 MB).
- GPU recomendadas: no requiere GPU; está diseñado para ejecución en CPU dentro del navegador mediante transformers.js y ONNX Runtime.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; también es viable en dispositivos móviles.
- Opciones de despliegue: transformers.js (librería declarada), ONNX Runtime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mozilla/form-autofill-embed v1.0.0 | 4 capas, vocab 14.596 (total no disponible) | no disponible | 94,1 % ja / 96,8 % de / 96,3 % pl | Apache 2.0 | Hugging Face |
| Mozilla/form-autofill-embed v0.3.4 (multilingüe) | similar, sin poda documentada | no disponible | 79,1 % ja / 92,9 % de / 90,3 % pl | Apache 2.0 | Hugging Face (sustituido) |
| Mozilla/form-autofill-embed v0.3.5 (alemán) | especialista de | no disponible | empatado con v1.0.0 en datos limpios (p=0,81) | Apache 2.0 | Hugging Face (sustituido) |
| Mozilla/form-autofill-embed v0.3.6 (inglés) | especialista en | no disponible | 95,6 % en (frente a 95,3 % de v1.0.0) | Apache 2.0 | Hugging Face (sustituido) |

No se dispone de comparación con modelos de terceros para esta tarea específica en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en clasificación de campos de formulario; no es apto para generación de texto ni tareas generales.
- El tratamiento de furigana en japonés es parcial: en el corpus de prueba de Firefox, 9 de 10 campos `phonetic-*` seguían clasificándose como `given-name`/`family-name`; la supresión de furigana es un objetivo de entrenamiento, no una garantía contractual.
- El rendimiento en idiomas de cola (90,4 %) y en tail gold (71,1 %) es notablemente inferior al de los idiomas principales, con mayor riesgo de error en formularios poco comunes.
- Requiere emparejarse con `Mozilla/form-autofill-head` en la revisión correspondiente; usar una cabeza distinta puede romper el contrato de dimensiones (1920) y de features.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificación errónea en campos ambiguos o con etiquetas atípicas.
- No se documentan sesgos específicos ni composición del dataset de entrenamiento, lo que limita la auditoría de equidad entre locales.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y la model card no documenta evaluación fuera de los conjuntos held-out de Mozilla.
- La cuantización int8 está validada con comprobación de rango (50 tensores INT8 dentro de ±64); modificar el proceso de cuantización puede degradar la precisión.

## Enlaces

- Hugging Face: https://huggingface.co/Mozilla/form-autofill-embed
- Cabeza asociada: https://huggingface.co/Mozilla/form-autofill-head
- Mozilla (organización): https://www.mozilla.org/
- Firefox: https://www.firefox.com/
