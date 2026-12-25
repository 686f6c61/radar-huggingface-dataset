# midagedev/GLM-5.4-GGUF

## Resumen

GLM-5.4-GGUF es una cuantización en formato GGUF del modelo zai-org/GLM-5.4, publicada por el usuario midagedev. Se trata de una compresión agresiva diseñada para ejecutar un modelo MoE de 743.377.032.194 parámetros totales en una única GPU de 32 GB (RTX 5090) manteniendo los expertos en memoria del sistema, con un requisito aproximado de 256 GB de RAM.

El paquete se distribuye en seis ficheros GGUF de 240,3 GB en total y emplea una mezcla de cuantizaciones: IQ2_XXS para las puertas y proyecciones up de los expertos, Q3_K para las proyecciones down y Q4_K para la atención y el resto del tronco. La matriz de importancia (imatrix) se generó con texto en inglés, coreano y código en formato de chat.

Su relevancia radica en que permite, con hardware de consumo y mucha RAM del sistema, ejecutar localmente un modelo de escala de centro de datos mediante llama.cpp (rama main posterior al 24 de diciembre de 2026, arquitectura `glm-loop`) o bloomery 0.4.16 o superior. No es la versión oficial de Z.AI, sino una derivación cuantizada de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (arquitectura `glm-loop` en llama.cpp), con capa MTP no incluida en este fichero |
| Parametros totales | 743.377.032.194 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de ejecución usan `-c 20480` en llama.cpp y contexto de 8.192 en las mediciones) |
| Tipos de cuantizacion | Expertos gate/up: IQ2_XXS; expertos down: Q3_K; atención y resto del tronco: Q4_K |
| Idiomas soportados | en, ko, zh |
| Licencia | other, GLM-5.4 License (licencia de Z.AI; requiere revisión previa para uso como servicio por encima de un umbral de ingresos) |
| Formato de pesos | GGUF (6 shards, 240,3 GB en total) |

Otros datos del repositorio: pipeline text-generation, region us, endpoint compatible, creaado el 25 de diciembre de 2026 y actualizado el mismo día. Descargas y likes: 0.

## Arquitectura y entrenamiento

GLM-5.4 es un modelo de mezcla de expertos (MoE) de 743,4 mil millones de parámetros totales desarrollado originalmente por Z.AI. Esta ficha no contiene información sobre el número de parámetros activos, el número de capas, la dimensión de los expertos ni el número de tokens de entrenamiento, por lo que esos datos se consideran no disponibles. El modelo base incorpora una capa de predicción del siguiente token (MTP) que, según el autor de la cuantización, no se incluye en este GGUF porque ningún motor la ejecuta actualmente desde este formato.

La cuantización se realizó directamente a partir de los pesos originales de zai-org/GLM-5.4, no desde otra cuantización intermedia. Se usó una imatrix construida con texto en inglés, coreano y código, formateado en el estilo de chat del modelo. La mezcla de tipos de cuantización reserva la mayor precisión (Q4_K) para la atención y el tronco, mientras comprime más agresivamente los expertos (IQ2_XXS en gate y up, Q3_K en down), una estrategia habitual para modelos MoE en los que la precisión de los expertos tolera más pérdida que el tronco.

El autor advierte explícitamente de que la calidad se comparó con otra cuantización propia de mayor tamaño (todos los expertos en Q3_K) y no con los pesos originales: un 83,3 % (± 0,8) de coincidencia en el token más probable siguiente, una divergencia KL media de 0,295 (mediana de 0,048) y una perplejidad de 3,19 frente a 2,70. Según el propio autor, el texto de conocimiento en inglés es lo que más pierde, y el coreano menos.

## Capacidades

- Generación de texto en inglés, coreano y chino.
- Modo de razonamiento obligatorio: el modelo siempre reflexiona antes de responder y el parámetro `reasoning_effort` controla la longitud de esa reflexión. La model card no detalla más sobre la implementación.
- Conversación multi-turno según la etiqueta "conversational" del Hub.
- La cuantización es solo de texto; no se mencionan capacidades de visión, audio u otras modalidades.
- No se documenta soporte de tool calling o function calling en la información disponible.
- No se documenta soporte de agentes o razonamiento multi-paso más allá del modo de razonamiento mencionado.
- La capa MTP (muestreo especulativo por predicción del siguiente token) está ausente, por lo que no hay decodificación especulativa desde este fichero.

## Casos de uso

- Ejecución local de un MoE de gran escala en una estación de trabajo: con una RTX 5090 de 32 GB y 256 GB de RAM, el modelo puede cargar los expertos en memoria del sistema y generar a unos 14,7 tok/s, lo que permite experimentar con un modelo de 743 mil millones de parámetros sin clúster.
- Investigación sobre cuantización de MoE: la model card publica métricas de fidelidad (coincidencia del token más probable, divergencia KL, perplejidad) frente a otra cuantización propia, lo que sirve como referencia reproducible para comparar estrategias de compresión.
- Procesamiento de texto multilingüe inglés-coreano-chino en entornos con restricciones de presupuesto de GPU, aprovechando que el modelo está entrenado y cuantizado con esos tres idiomas y que la pérdida en coreano es menor que en inglés según el autor.
- Pruebas de integración de motores de inferencia: la ficha documenta comandos concretos para bloomery y llama-server, útil para validar la arquitectura `glm-loop` en llama.cpp o el soporte GGUF en bloomery 0.4.16.
- Despliegue con contexto largo en un único proceso: el ejemplo de llama.cpp usa `-c 20480` y `-np 1`, adecuado para tareas de lectura y resumen de documentos largos siempre que la RAM del sistema sea suficiente.
- Evaluación comparativa de latencia en hardware de consumo: los datos de velocidad (14,7 tok/s de media, rango 13,9-15,5 en tres textos y tres rondas) permiten estimar viabilidad de prototipos interactivos sobre SSD y RAM amplia.
- Aplicaciones de generación de código: la imatrix incluye código y el modelo está etiquetado para generación de texto, aunque no hay benchmarks públicos en esta ficha que respalden su rendimiento en codificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K ni similares) en la información disponible. El autor solo publica una comparación frente a su propia cuantización Q3_K, no frente a los pesos originales:

| Metrica | Este fichero (IQ2_XXS/Q3_K/Q4_K) frente a Q3_K |
|---|---|
| Coincidencia del token más probable | 83,3 % (± 0,8) |
| Divergencia KL, media / mediana | 0,295 / 0,048 |
| Perplejidad | 3,19 frente a 2,70 |

Rendimiento medido por el autor:

| Escenario | Valor |
|---|---|
| Velocidad de generación | 14,7 tok/s |
| Rango | 13,9 - 15,5 tok/s |
| Condiciones | bloomery (build de desarrollo previo a 0.4.16), 1 x RTX 5090, 251 GiB de RAM, contexto 8192, 256 tokens generados, media de tres textos y tres rondas, modelo ya cargado en RAM |
| Velocidad de prompt | no disponible (el autor indica que se publicará con 0.4.16) |
| Comparativa con llama.cpp | no disponible (pendiente de publicar) |

## Requisitos de hardware

- VRAM: una GPU de 32 GB (RTX 5090 según el autor) aloja el tronco y parte del modelo; los expertos quedan en memoria del sistema.
- RAM del sistema: aproximadamente 256 GB; con menos memoria los expertos se leen de disco y la inferencia se vuelve lenta.
- Almacenamiento: SSD recomendado; desde disco mecánico el primer arranque y la primera respuesta tardan minutos.
- GPU recomendadas por el autor: RTX 5090 (32 GB). No se especifican otras.
- Caben en GPU de consumo: sí, el fichero está diseñado para una RTX 5090, pero depende de 256 GB de RAM del sistema.
- Motores de despliegue: bloomery 0.4.16 o superior (no publicada el 25 de diciembre de 2026; la 0.4.15 no abre este fichero) o llama.cpp compilado desde main con fecha igual o posterior al 24 de diciembre de 2026 (arquitectura `glm-loop`). Ejemplos:
  - `bloomery-serve --model glmloop -m GLM-5.4-bloomery-IQ2_XXS-Q3_K-00001-of-00006.gguf`
  - `llama-server -m GLM-5.4-bloomery-IQ2_XXS-Q3_K-00001-of-00006.gguf -c 20480 -np 1 --jinja`
- Latencia y throughput estimados: 14,7 tok/s de generación en el escenario descrito; latencia de prompt no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-GGUF (este fichero) | 743.377.032.194 totales | no disponible | 14,7 tok/s en 1x RTX 5090 + 251 GiB RAM; calidad frente a Q3_K: 83,3 % de coincidencia y KL media 0,295 | GLM-5.4 License (Z.AI) | Hugging Face, GGUF, 240,3 GB, 6 shards; requiere bloomery >= 0.4.16 o llama.cpp >= 2026-12-24 |
| Cuantizacion Q3_K propia del autor (referencia) | 743.377.032.194 totales | no disponible | Perplejidad 2,70 frente a 3,19 del fichero IQ2_XXS/Q3_K/Q4_K | GLM-5.4 License (Z.AI) | referenciada en la model card, no se indica repositorio público |
| zai-org/GLM-5.4 (pesos originales) | 743.377.032.194 totales | no disponible | no disponible | GLM-5.4 License (Z.AI) | Hugging Face, modelo base de esta cuantización |

No hay datos disponibles sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Compresión agresiva: el autor afirma explícitamente que la calidad se degrada apreciablemente, con pérdida notable de conocimiento en inglés y algo menor en coreano; recomienda usar una cuantización mayor si hay memoria suficiente.
- Riesgo de alucinación: no se documenta evaluación de alucinación; la pérdida de fidelidad frente a los pesos originales (perplejidad 3,19 frente a 2,70) implica un riesgo mayor que en el modelo sin cuantizar.
- Idioma: solo se declaran inglés, coreano y chino; no hay soporte declarado para castellano ni otros idiomas.
- Modalidad: solo texto; no hay visión, audio ni otras entradas.
- Capa MTP ausente: no se puede usar decodificación especulativa basada en MTP desde este fichero.
- Licencia: GLM-5.4 License de Z.AI; las empresas que ofrezcan el modelo como servicio por encima de un límite de ingresos deben pasar antes por la revisión de Z.AI. Conviene leer `LICENSE` antes de cualquier uso comercial.
- Compatibilidad de motores: el fichero no se abre con bloomery 0.4.15 ni con versiones de llama.cpp anteriores al 24 de diciembre de 2026; exige compilar desde main o esperar a bloomery 0.4.16.
- Hardware: requiere en la práctica unos 256 GB de RAM y SSD; con menos memoria o disco mecánico, el rendimiento cae drásticamente.
- Fichero de terceros: no es la versión oficial de Z.AI; la model card lo declara explícitamente y no hay revisión independiente publicada.
- Fecha de publicación muy reciente (25 de diciembre de 2026) y 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria todavía.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/midagedev/GLM-5.4-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Motor bloomery: https://github.com/midagedev/bloomery
- Licencia: `LICENSE` dentro del repositorio de Hugging Face
- Papers, blogs y demos: no disponibles en la información proporcionada.
