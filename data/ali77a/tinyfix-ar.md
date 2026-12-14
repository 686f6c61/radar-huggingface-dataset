# ali77a/tinyfix-ar

## Resumen

tinyfix-ar es un modelo compacto de corrección ortográfica del árabe diseñado para funcionar en el navegador. Lo desarrolla ali77a y se publica en Hugging Face bajo licencia MIT. Su objetivo es detectar y corregir errores que los correctores habituales pasan por alto: palabras que existen pero están mal escritas en contexto (`الى` → `إلى`) o errores frecuentes que producen una palabra real distinta (`المدرسه` → `المدرسة`).

El modelo tiene 8,9 millones de parámetros y un archivo ONNX int8 de 9,0 MB, lo que permite ejecutarlo en cliente sin servidor. La arquitectura es una red neuronal recurrente ligera: vectores de palabra de 64 dimensiones y dos GRU de 512 unidades (contexto izquierdo y derecho) que puntúan la palabra escrita frente a una lista precalculada de hasta 8 candidatos por entrada de vocabulario.

Es relevante porque demuestra que la corrección ortográfica contextual puede resolverse con un modelo de menos de 10 MB y latencia de navegador, en lugar de depender de un LLM grande o de un servicio en la nube. El vocabulario cubre 100.000 palabras y el modelo lee 16 palabras a la izquierda y 4 a la derecha para decidir si sustituye la palabra escrita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente: embeddings de palabra de 64 dimensiones, dos GRU de 512 unidades (contexto izquierdo y derecho) y producto escalar contra vectores de candidatos |
| Parametros totales | 8,9 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 20 palabras (16 a la izquierda, 4 a la derecha de la palabra objetivo) |
| Tipos de cuantizacion | int8 (modelo ONNX publicado); no se indican otras variantes |
| Idiomas soportados | arabe (`ar`) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`) mas ficheros auxiliares de vocabulario y candidatos (`vocab.txt`, `neighbors.u32`, `neighbor_kinds.u8`, `valid.u8`, `kinds.json`, `manifest.json`) |

## Arquitectura y entrenamiento

El modelo no es un transformer: es una red recurrente de dos direcciones. Cada palabra del vocabulario tiene un vector de 64 dimensiones; dos GRU de 512 unidades procesan el contexto izquierdo (16 palabras) y derecho (4 palabras) y producen una representación que se compara mediante producto escalar con los vectores de hasta 8 candidatos precalculados para la palabra escrita. Los candidatos se generan a partir de confusiones curadas, variantes ortográficas, homófonos y errores de edición a distancia 1. La decisión de sustituir se toma solo si el margen entre el candidato mejor puntuado y la palabra original supera un umbral calibrado, con umbrales distintos según el tipo de edición y según si la palabra original es válida o un error conocido. Los umbrales se publican en `manifest.json` y están calibrados para cometer aproximadamente un cambio incorrecto por cada 2.000 palabras correctas.

El entrenamiento usó unos 165 millones de tokens: Wikipedia árabe (CC BY-SA 3.0), FineWeb2-HQ y sitios saudíes de FineWeb2 (ODC-By), libros de Hindawi (CC BY 4.0), conjuntos de chat árabes y Aya (Apache-2.0), noticias de Al Jazeera, texto de la Asamblea General de la ONU, texto corregido de QALB-2014 y unas 8.500 frases revisadas a mano. Durante el entrenamiento se introducen errores sustituyendo palabras por sus candidatos y por errores de ortografía conocidos. Los conjuntos de prueba provienen del repositorio `arabic-gec` de CAMeL Lab y no se usaron en el entrenamiento. No se menciona RLHF ni DPO.

## Capacidades

- Corrección ortográfica contextual del árabe palabra a palabra, limitada a su lista de candidatos.
- Detección de errores que producen palabras válidas pero incorrectas en contexto (`الى` → `إلى`, `المدرسه` → `المدرسة`, `الرياظ` → `الرياض`).
- Tratamiento de errores de edición a distancia 1, variantes ortográficas, homófonos y confusiones curadas.
- Funcionamiento en navegador mediante ONNX, con API en TypeScript (`loadTinyfixAr`, método `fix`).
- Paquete npm publicado (`tinyfix-ar`).
- No es un modelo generativo: no produce texto libre, no razona, no ejecuta tool calling ni soporta agentes.
- No soporta visión, audio ni modo de razonamiento.
- No corrige gramática, orden de palabras ni palabras fuera del vocabulario de 100.000 entradas.
- Preserva las palabras de dialecto saudí sin candidatos: no las modifica.

## Casos de uso

- Corrección en tiempo real en formularios web árabes: el modelo se carga como ONNX en el cliente y corrige mientras el usuario escribe, sin enviar texto a un servidor y sin coste de inferencia en la nube.
- Editores de texto y cuadros de comentarios en navegador: integración mediante el paquete npm `tinyfix-ar`, con una llamada `fix` sobre la frase completa y sustitución de la palabra solo cuando el margen supera el umbral calibrado.
- Normalización de textos de entrada en pipelines de datos árabes: limpieza previa de comentarios, reseñas o formularios antes de indexarlos o de pasarlos a un modelo mayor, reduciendo ruido ortográfico con un coste de 9 MB de modelo.
- Procesamiento por lotes en el borde (edge): al ser int8 y de 9 MB, puede ejecutarse en dispositivos con recursos limitados para corregir corpus árabes recogidos sin depender de servicios externos.
- Aplicaciones educativas de escritura árabe: el modelo señala errores frecuentes de estudiantes en ensayos, con una tasa de acierto del 95,2 % en el conjunto ZAEBUC de ensayos universitarios y 0,54 cambios incorrectos por cada 1.000 palabras correctas.
- Integración en extensiones de navegador para corrección de comentarios y publicaciones: el modelo está pensado explícitamente para el navegador y acepta texto de 20 palabras de contexto, suficiente para desambiguar errores locales.
- Filtrado previo en sistemas de búsqueda árabe: corregir la consulta del usuario antes de recuperar documentos, con la ventaja de que el modelo no cambia palabras de dialecto saudí que no están en su lista de candidatos.

## Benchmarks y rendimiento

Resultados medidos sobre el modelo int8 con los umbrales publicados, contando solo las palabras que el modelo está diseñado para corregir.

| Conjunto de prueba | Errores corregidos | Cambios correctos | Cambios incorrectos por 1.000 palabras correctas |
|---|---:|---:|---:|
| QALB-2014 test (comentarios de noticias) | 59,1 % | 95,7 % | 0,35 |
| QALB-2015 L1 test | 62,4 % | 96,0 % | 0,63 |
| ZAEBUC (ensayos universitarios) | 54,8 % | 95,2 % | 0,54 |
| Escritura saudí, árabe estándar | 60,5 % | 97,1 % | 0,00 |
| Texto limpio reservado | no disponible | no disponible | 0,38 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo y no aplica a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB; el archivo `model.onnx` int8 ocupa 9,0 MB y la carpeta completa 14 MB.
- GPU recomendadas: no requiere GPU; está pensado para ejecución en CPU en el navegador. Puede ejecutarse en cualquier CPU moderna.
- Cabe en cualquier GPU de consumo, y también en dispositivos sin GPU (móviles, portátiles, navegadores). No hay requisito de VRAM relevante.
- Opciones de despliegue: runtime ONNX en navegador (WebAssembly/WebGPU según el entorno), Node.js con ONNX Runtime, y el paquete npm `tinyfix-ar` como envoltorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato y arquitectura.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. tinyfix-ar es un corrector ortográfico específico de árabe basado en GRU y ONNX, una categoría distinta de los correctores basados en transformers o de los modelos generativos, por lo que una comparación directa de parámetros y contexto no sería homogénea.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tinyfix-ar | 8,9 M | 20 palabras | MIT | ONNX + npm + demo web |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo sustituye una palabra por otra de su lista de candidatos; no corrige gramática, orden de palabras ni palabras fuera del vocabulario de 100.000 entradas.
- En texto de dialecto saudí corrige menos errores (24 %) y acierta menos (73 %) que en árabe estándar.
- Prefiere no cambiar antes que cambiar mal: deja pasar aproximadamente 4 de cada 10 errores que tiene como objetivo.
- La tasa de cambios incorrectos es de 0,35 a 0,63 por cada 1.000 palabras correctas según el conjunto, y de 0,38 en texto limpio reservado; en producción conviene revisar el umbral si el dominio es sensible.
- El modelo no genera texto ni razona; no debe usarse para tareas de comprensión, resumen o generación.
- Licencia MIT: permite uso comercial, modificación y redistribución, con la obligación de conservar el aviso de copyright y la licencia.
- Los conjuntos de entrenamiento incluyen materiales con licencias CC BY-SA 3.0, ODC-By, CC BY 4.0 y Apache-2.0; conviene revisar las obligaciones de atribución si se redistribuye el modelo o derivados.
- El modelo está entrenado y evaluado principalmente en árabe estándar y en escritura saudí; su comportamiento en otros dialectos árabes no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/ali77a/tinyfix-ar
- Demo en navegador: https://tinyfix.dahaleez.ai
- Paquete npm: https://www.npmjs.com/package/tinyfix-ar
- Código fuente: https://github.com/y0u-0/tinyfix-ar
- Repositorio de conjuntos de evaluación (CAMeL Lab, `arabic-gec`): no se proporciona URL en la información disponible.
