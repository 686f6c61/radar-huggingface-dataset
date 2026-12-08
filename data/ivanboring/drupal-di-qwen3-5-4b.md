# ivanboring/drupal-di-qwen3.5-4b

## Resumen

drupal-di-qwen3.5-4b es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-4B, fusionado a 16 bits, especializado en una unica tarea: refactorizar clases de Drupal 11 que invocan servicios a traves de llamadas estaticas `\Drupal::` para convertirlas a inyeccion de dependencias. El modelo lo publica el usuario ivanboring en Hugging Face y esta disenado para integrarse en flujos de modernizacion de codigo Drupal, un caso de uso muy concreto dentro del ecosistema PHP.

El modelo resuelve un problema recurrente en el mantenimiento de modulos Drupal: la migracion de codigo legacy con llamadas estaticas al contenedor de servicios hacia patrones de inyeccion de dependencias recomendados por las guias de Drupal 11. A diferencia de un modelo general, el ajuste incorpora reglas especificas por tipo de clase (plugins, formularios, controladores, servicios, event subscribers, entity handlers y clases de hooks) y distingue cuando debe dejar las llamadas estaticas intactas, por ejemplo en entidades o metodos estaticos.

Con 4.659.865.088 parametros totales (aproximadamente 4,66 mil millones) y un repositorio de 9,3 GB en safetensors, el modelo se apoya en la arquitectura multimodal del Qwen3.5-4B base (etiqueta image-text-to-text), aunque el ajuste se orienta exclusivamente a generacion de texto y codigo PHP. Su relevancia actual radica en que demuestra como un ajuste fino pequeno y muy dirigido puede superar de forma notable al modelo base en una tarea de refactorizacion estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B, etiqueta image-text-to-text) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (max_seq_length de entrenamiento: 8192) |
| Tipos de cuantizacion | no disponible (pesos publicados en 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,66 mil millones de parametros con capacidades multimodales de entrada imagen-texto segun las etiquetas del repositorio. Sobre esa base se aplico un ajuste fino LoRA con rango 16, alpha 32, tasa de aprendizaje 0,0002, 2 epocas, acumulacion de gradiente 8 y longitud maxima de secuencia de 8192 tokens, posteriormente fusionado a 16 bits. El entrenamiento completo requirio 938 segundos y alcanzo una perdida de entrenamiento de 0,0121 y una perdida de evaluacion de 0,0196.

Los datos de entrenamiento se construyeron a partir de clases de Drupal core 11.4 que ya utilizan inyeccion de dependencias: a cada clase se le elimino la inyeccion de forma mecanica para generar la entrada, y el fichero original se uso como respuesta. Se anadieron tambien clases cuyas llamadas `\Drupal::` deben permanecer intactas, y la particion entre entrenamiento y evaluacion se hizo por modulo, garantizando que los modulos de evaluacion nunca se vieron durante el entrenamiento. La innovacion principal no es arquitectonica sino de formato: el prompt incluye el fichero PHP, la entrada de `services.yml` si procede y una lista de hechos del codigo (tipo de clase, constructor padre, propiedades heredadas y servicio asociado a cada llamada `\Drupal::`), y el modelo responde con el fichero completo y, si cambia, la entrada actualizada de `services.yml`.

## Capacidades

- Refactorizacion de codigo PHP de Drupal 11: transforma llamadas estaticas `\Drupal::` en inyeccion de dependencias segun el tipo de clase.
- Diferenciacion por tipo de clase: aplica inyeccion por constructor en servicios y event subscribers, `ContainerFactoryPluginInterface` en plugins, `create()` en plugins, formularios y controladores, `createInstance()` en entity handlers y parametros autowireados en clases de hooks.
- Preservacion de comportamiento: mantiene las llamadas estaticas en metodos estaticos y en clases que no admiten inyeccion de dependencias, como entidades.
- Generacion de ficheros completos: devuelve el fichero PHP integro en un bloque de codigo y la entrada actualizada de `services.yml` en un bloque YAML cuando es necesario.
- Respeto del estilo de codigo existente y evitacion de redeclarar propiedades ya declaradas por la clase padre.
- Generacion de texto y codigo en formato conversacional (pipeline text-generation).
- Capacidades multimodales heredadas del modelo base (etiqueta image-text-to-text), aunque no documentadas para esta tarea.
- Soporte de modo thinking desactivable; el autor recomienda usar el modelo con thinking off.

## Casos de uso

- Migracion de modulos Drupal 11 a inyeccion de dependencias: el modelo recibe una clase con llamadas `\Drupal::` y devuelve la version refactorizada con los servicios inyectados por el mecanismo adecuado, reduciendo el trabajo manual en auditorias de codigo legacy.
- Modernizacion de plugins y formularios: para clases que implementan `ContainerFactoryPluginInterface` o que usan `create()`, el modelo genera el metodo de creacion y la firma del constructor con las dependencias tipadas por interfaz.
- Actualizacion de ficheros `services.yml`: cuando la refactorizacion requiere registrar argumentos en el contenedor, el modelo devuelve la entrada YAML modificada junto al PHP, manteniendo la coherencia entre ambos ficheros.
- Revision automatizada en integracion continua: integrado en un pipeline que ejecute `php -l` y `phpstan-drupal` sobre la salida, puede proponer parches de refactorizacion que se validen mecanicamente antes de fusionarse.
- Refactorizacion de event subscribers y clases de hooks: el modelo conoce las particularidades de cada tipo, inyectando por constructor en subscribers y mediante parametros autowireados en clases de hooks.
- Preservacion deliberada de codigo: en clases de entidades o metodos estaticos donde la inyeccion no procede, el modelo devuelve el fichero sin cambios, lo que evita introducir regresiones en revisiones masivas.
- Formacion y documentacion interna: sirve como ejemplo de ajuste fino LoRA dirigido a una tarea de refactorizacion concreta, util para equipos que quieran replicar la metodologia con otros frameworks.

## Benchmarks y rendimiento

El autor publica una evaluacion con comprobaciones mecanicas (`php -l`, `phpstan-drupal` e instanciacion del contenedor) sobre 209 casos reservados de modulos de Drupal core nunca usados en entrenamiento. Las columnas indican casos superados y desgloses por categoria: `leave_alone` (casos que debian quedar sin cambios), `real` (refactorizaciones reales), `reverse` (casos inversos) y `smoke` (pruebas de humo).

| Modelo | Superados | leave_alone | real | reverse | smoke |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | 43/209 | 6/10 | 31/155 | 3/35 | 3/9 |
| Qwen/Qwen3.5-4B + skill `drupal-di` | 40/209 | 2/10 | 30/155 | 5/35 | 3/9 |
| Este modelo | 110/209 | 10/10 | 70/155 | 24/35 | 6/9 |

El ajuste fino mas que duplica los casos superados respecto al modelo base (110 frente a 43) y multiplica por ocho el rendimiento en la categoria `reverse` (24 frente a 3). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: en torno a 9-10 GB solo para pesos, mas memoria para el contexto y el estado de activaciones; el repositorio ocupa 9,3 GB.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 5-6 GB; con 4 bits, en torno a 3-4 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para despliegues de produccion con contexto largo; RTX 4090 (24 GB) para inferencia en 16 bits con margen.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en 16 bits con contexto moderado, y en tarjetas de 8 GB si se cuantiza.
- Opciones de despliegue: transformers (libreria declarada), vLLM o TGI para servidores, llama.cpp u Ollama si se generan pesos GGUF (no publicados en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drupal-di-qwen3.5-4b | 4,66 B | no disponible (entrenado a 8192) | 110/209 en la evaluacion del autor | no disponible | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,66 B | no disponible | 43/209 en la misma evaluacion | no disponible | Hugging Face |
| Qwen/Qwen3.5-4B + skill `drupal-di` | 4,66 B | no disponible | 40/209 en la misma evaluacion | no disponible | Hugging Face |

La comparativa se limita al modelo base y a su variante con prompt de habilidad, los unicos datos publicados. No se dispone de informacion sobre otros ajustes finos comparables de refactorizacion Drupal.

## Limitaciones y advertencias

- Especializacion extrema: el modelo esta entrenado para una unica tarea (refactorizacion de inyeccion de dependencias en Drupal 11) y su rendimiento en tareas generales de codigo o texto no esta documentado.
- Solo Drupal 11.4: los datos de entrenamiento provienen de esa version de Drupal core; el comportamiento en versiones anteriores o posteriores no esta validado.
- Tasa de exito parcial: supera 110 de 209 casos en la evaluacion mecanica, por lo que aproximadamente la mitad de las salidas requieren revision o correccion manual.
- Riesgo de alucinacion: puede generar entradas de `services.yml` o firmas de constructor incorrectas; se recomienda validar siempre con `php -l`, `phpstan-drupal` e instanciacion del contenedor antes de aplicar cambios.
- Dependencia del prompt: requiere el formato exacto documentado (mensaje de sistema, fichero, entrada de `services.yml` y lista de hechos del codigo) y thinking desactivado; fuera de ese formato el rendimiento puede degradarse.
- Licencia no disponible: no se especifica la licencia del ajuste, lo que impide confirmar condiciones de uso comercial; conviene verificar tambien la licencia del modelo base Qwen3.5-4B.
- Idiomas no declarados: aunque el modelo base es multilingue, el ajuste se ha entrenado con codigo y prompts en ingles, y no hay datos sobre su comportamiento en castellano.
- Sin cuantizaciones publicadas: no se ofrecen pesos GGUF ni otras variantes cuantizadas en el repositorio, lo que limita el despliegue en hardware modesto sin conversion manual.
- Repositorio sin descargas ni interacciones: publicado en diciembre de 2026, no cuenta con validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ivanboring/drupal-di-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
