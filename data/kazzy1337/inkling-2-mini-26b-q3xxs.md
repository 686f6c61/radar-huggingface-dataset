# kazzy1337/Inkling-2-Mini-26B-Q3XXS

## Resumen

Inkling-2-Mini-26B-Q3XXS es una cuantizacion GGUF en formato Q3XXS del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario `kazzy1337`. El modelo base tiene 26.070.385.152 parametros (aproximadamente 26,1 mil millones) y esta etiquetado en el Hub con el pipeline `image-text-to-text`, lo que indica que acepta imagenes y texto como entrada. La cuantizacion emplea `imatrix` (matriz de importancia) para minimizar la perdida de calidad al comprimir los pesos a 3 bits, lo que reduce el tamano del repositorio a 27,9 GB.

La relevancia de esta publicacion radica en que permite ejecutar un modelo multimodal de ~26B en hardware con VRAM limitada, algo imposible con los pesos originales en precision completa. Al tratarse de una cuantizacion agresiva (Q3XXS), el interes principal es el equilibrio entre huella de memoria y fidelidad respecto al modelo base. No obstante, la ficha del repositorio es extremadamente escasa: no se documentan idiomas, licencia, arquitectura interna ni resultados de evaluacion.

Esta ficha se redacta a partir de los metadatos disponibles en Hugging Face y de la model card (practicamente vacia). Cualquier dato no presente en esa informacion se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text) |
| Parametros totales | 26.070.385.152 (~26,1B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q3XXS con imatrix |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 27,9 GB |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base `thinkingmachines/Inkling-2-Mini` en los datos proporcionados: no se especifica si es un transformer denso, un modelo MoE, un hibrido o una arquitectura SSM. El etiquetado `image-text-to-text` sugiere un componente de vision acoplado a un decodificador de lenguaje, pero no hay detalles sobre el codificador visual, el mecanismo de fusion ni la resolucion de imagen soportada.

Tampoco se documentan los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica informacion tecnica concreta es que la cuantizacion se realizo con `imatrix`, una tecnica que calibra la importancia de cada capa o tensor para asignar bits de forma no uniforme y preservar mejor la calidad en cuantizaciones de baja precision como Q3XXS.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Procesamiento de entradas imagen-texto (pipeline `image-text-to-text`), es decir, comprension de imagenes combinada con instrucciones en texto.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que facilita su despliegue mediante la infraestructura de inferencia de Hugging Face.
- Razonamiento, codigo, matematicas, tool calling, agentes y capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Asistente multimodal en local: desplegar el modelo con llama.cpp u Ollama para responder preguntas sobre imagenes (capturas de pantalla, fotografias, diagramas) en equipos con GPU de consumo, aprovechando la cuantizacion Q3XXS para reducir la VRAM necesaria.
- Analisis de documentos escaneados: enviar imagenes de facturas o formularios junto con una instruccion de extraccion de campos, integrando el modelo en un pipeline de automatizacion documental.
- Prototipado de aplicaciones conversacionales: usar el tag `endpoints_compatible` para exponer el modelo como endpoint y validar flujos de chat multimodal antes de invertir en hardware mayor.
- Evaluacion de cuantizaciones: servir como referencia para medir la degradacion de calidad de Q3XXS frente al modelo base `Inkling-2-Mini` en tareas de descripcion de imagenes y VQA.
- Educacion e investigacion: ejecutar un modelo de ~26B en laboratorios con presupuesto de VRAM reducido para experimentos de vision-lenguaje sin depender de APIs externas.
- Generacion de descripciones accesibles: producir texto alternativo para imagenes en flujos de publicacion de contenido, con la ventaja de que la inferencia local evita enviar datos a servicios de terceros.
- Chat de soporte con adjuntos visuales: atender consultas de usuarios que envian capturas de errores o productos, siempre que se valide previamente la calidad de la cuantizacion en el dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 27,9 GB, por lo que se necesita al menos ~28 GB de VRAM o memoria unificada para cargar los pesos Q3XXS completos, mas overhead de contexto KV y del codificador visual.
- GPU recomendadas: A100 40GB, H100, L40S o A6000 para inferencia comoda; en GPUs de consumo solo es viable con memoria unificada o descarga parcial.
- GPU de consumo: no cabe en RTX 4090 (24 GB) con todos los pesos en VRAM; puede ejecutarse con offload a RAM del sistema mediante llama.cpp, a costa de latencia.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos alternativos: no hay informacion sobre el rendimiento del modelo base, su licencia ni sus especificaciones de contexto, por lo que cualquier comparacion cuantitativa seria especulativa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Inkling-2-Mini-26B-Q3XXS | ~26,1B | no disponible | no disponible | GGUF Q3XXS |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cuantizacion agresiva: Q3XXS es una precision muy baja; es esperable degradacion en tareas sensibles como matematicas, codigo o lectura precisa de texto en imagenes. No hay evaluaciones publicadas que cuantifiquen esta perdida.
- Licencia desconocida: al no indicarse la licencia del modelo base ni de la cuantizacion, no se puede confirmar la legalidad de un uso comercial. Es imprescindible consultar la ficha de `thinkingmachines/Inkling-2-Mini` antes de desplegar en produccion.
- Idiomas no documentados: se desconoce el soporte multilingue real, incluido el castellano.
- Contexto desconocido: no se especifica la longitud de contexto, lo que impide planificar casos de uso con conversaciones largas o documentos extensos.
- Riesgo de alucinacion: inherente a los modelos generativos; sin benchmarks ni model card detallada no hay datos sobre su tasa de error.
- Repositorio sin validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de que la cuantizacion haya sido probada por terceros.
- Model card vacia: no se documentan hiperparametros de cuantizacion, metodo exacto de imatrix ni comandos de uso, lo que dificulta reproducir la conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kazzy1337/Inkling-2-Mini-26B-Q3XXS
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
