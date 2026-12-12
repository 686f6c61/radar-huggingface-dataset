# cfahlgren1/tinyfix

## Resumen

tinyfix es un modelo de corrección ortográfica contextual desarrollado por cfahlgren1 y publicado en Hugging Face bajo licencia MIT. A diferencia de un corrector ortográfico tradicional, que solo detecta palabras mal escritas, tinyfix aborda el problema de las palabras reales usadas en el lugar equivocado (por ejemplo, "form" en vez de "from", o "their" en vez de "there"), un caso que los diccionarios convencionales no pueden resolver porque ambas palabras existen.

El modelo es extremadamente compacto: 1,9 millones de parámetros y 2,1 MB de pesos en formato ONNX, con una latencia de aproximadamente 3 ms por comprobación en Chrome. Está diseñado para ejecutarse íntegramente en el navegador mediante ONNX Runtime Web, sin enviar datos a ningún servidor. Trabaja únicamente en inglés y se integra como la segunda etapa del sistema de autocorrección de la aplicación offlinepage.app.

Su relevancia radica en la combinación de un tamaño mínimo con una tarea lingüística que requiere contexto: el modelo puntúa la palabra escrita y un conjunto de candidatos cercanos contra las 16 palabras anteriores y hasta 4 posteriores, y solo aplica el cambio cuando la diferencia de puntuación supera un margen configurable. Está entrenado sobre unos 120 millones de palabras de texto plano procedente de FineWeb-Edu, SmolTalk y OASST1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo neuronal ligero; la model card no detalla la arquitectura interna) |
| Parametros totales | 1,9 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16 palabras anteriores y hasta 4 posteriores por comprobacion |
| Tipos de cuantizacion | no disponible (pesos ONNX de 2,1 MB) |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | ONNX (libreria onnx, ejecutable con ONNX Runtime Web) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del modelo (transformer, red recurrente u otra). Lo que sí detalla es la formulación de la tarea: se toma una frase de texto ordinario, se selecciona una palabra y, en la mitad de los casos, se sustituye por una palabra real cercana (confusión típica o palabra a una edición de distancia). El modelo recibe las palabras que rodean el hueco y una lista corta de candidatos, y aprende a puntuar más alto la palabra que realmente estaba ahí. En la otra mitad de los casos no se sustituye nada, lo que le enseña a dejar intactas las palabras correctas.

El entrenamiento utilizó aproximadamente 120 millones de palabras de texto plano sin etiquetas: 70 millones procedentes de FineWeb-Edu y el resto de SmolTalk y OASST1 según los tags del repositorio. No se menciona en la información disponible el uso de RLHF, DPO ni ninguna innovación técnica adicional más allá del esquema de puntuación de candidatos y el margen de decisión para limitar los falsos positivos.

## Capacidades

- Corrección de palabras reales en contexto incorrecto: detecta y corrige confusiones como their/there/they're, to/too, its/it's, form/from y your/you're.
- Puntuación de candidatos: para cada palabra terminada, evalúa hasta ocho palabras reales cercanas (confusiones conocidas primero, luego palabras a una edición) contra el contexto anterior y posterior.
- Control de falsos positivos mediante margen: solo aplica el cambio si el mejor candidato supera a la palabra escrita por un margen establecido, mayor cuanto menos probable es el error.
- Ejecución local en navegador: funciona con ONNX Runtime Web, sin enviar datos a ningún servidor.
- Baja latencia: aproximadamente 3 ms por comprobación en Chrome.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad monolingüe: solo inglés.
- Vocabulario limitado a unas 20.000 palabras.

## Casos de uso

- Corrección en tiempo real en editores web: integrar el modelo con ONNX Runtime Web en un editor de texto para corregir confusiones de palabras reales mientras el usuario escribe, sin enviar el contenido a ningún servidor y con una latencia de milisegundos.
- Aplicaciones de procesamiento de texto offline: incorporar tinyfix en herramientas de escritura que deban funcionar sin conexión, aprovechando sus 2,1 MB de pesos y su ejecución local.
- Preprocesado de texto para pipelines de NLP: limpiar confusiones de palabras reales (their/there, to/too) en corpus de entrada antes de tareas posteriores de análisis o clasificación, reduciendo ruido que los correctores basados en diccionario no detectan.
- Revisión de textos en inglés en entornos educativos: detectar errores de escritura infantil del tipo "I am to tired" o "Their is a problem", con una tasa de acierto del 91% en las correcciones aplicadas sobre errores reales de escritura infantil.
- Asistencia a la escritura en chats y correo: corregir confusiones frecuentes en mensajes informales, donde el modelo alcanza un 69% de palabras erróneas corregidas y un 99% de correcciones correctas en textos de correo, chat y enciclopedia.
- Filtrado ligero en herramientas de desarrollo: como etapa de bajo coste en la revisión de mensajes de commit o documentación en inglés, aunque con la advertencia de que solo corrige el 18% de las erratas reales de commits de GitHub.
- Componente de un sistema de autocorrección en dos etapas: combinarlo con un corrector basado en diccionario y distancia de edición para cubrir tanto las palabras mal escritas como las palabras reales en posición incorrecta.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card, medidos sobre texto no visto durante el entrenamiento y sin ajuste posterior:

| Conjunto de prueba | Palabras erroneas corregidas | Correcciones acertadas |
|---|---|---|
| Mezclas clásicas en correo, chat y enciclopedia (their/there, to/too, its/it's) | 69% | 99% |
| Frases escritas a mano | 58% | 100% |
| Errores de tecleo que forman una palabra real | 29% | 87% |
| Errores reales de escritura infantil | 28% | 91% |
| Erratas reales de commits de GitHub | 18% | 96% |

Resumen agregado: el 94% de sus correcciones son correctas y corrige el 40% de las palabras erróneas (media de los cinco conjuntos; 24% en la primera versión). Sobre unas 110.000 palabras de texto correcto de correo, chat, enciclopedia, noticias, documentación y ficción, cambió erróneamente aproximadamente 1 palabra de cada 2.000. Los dos primeros conjuntos están construidos a partir de los pares de confusión que el modelo fue entrenado para vigilar, por lo que lo favorecen; los tres últimos reflejan mejor el uso cotidiano.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el modelo ocupa 2,1 MB y está pensado para ejecutarse en CPU dentro del navegador.
- GPU recomendadas: no requiere GPU; funciona en CPU mediante ONNX Runtime Web.
- Cabe en cualquier GPU de consumo y en dispositivos sin GPU dedicada, incluidos navegadores de escritorio y portátiles.
- Opciones de despliegue: ONNX Runtime Web en el navegador (caso de uso principal); también puede ejecutarse con ONNX Runtime en servidor o en aplicaciones nativas.
- Latencia y throughput estimados: aproximadamente 3 ms por comprobación en Chrome según la model card; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinyfix | 1,9 M | 16 palabras previas + hasta 4 posteriores | Corrección de palabras reales en contexto incorrecto, en ingles | MIT | ONNX en Hugging Face, demo en Space |
| Correctores ortograficos basados en diccionario (p. ej., Hunspell) | no aplica | no aplica | Deteccion de palabras mal escritas, no de palabras reales mal usadas | variable (LGPL/GPL/MIT) | amplia |
| Modelos de correccion gramatical tipo GECToR o T5-small ajustados | decenas a cientos de millones | oracion completa | Correccion gramatical y ortografica general | variable | Hugging Face |
| Modelos de lenguaje pequenos (p. ej., distilgpt2) usados como correctores | ~82 M | cientos de tokens | Generacion y correccion generica | variable | Hugging Face |

La comparativa con modelos neuronales de corrección gramatical es aproximada: no se dispone de resultados de benchmarks comparables publicados en la información proporcionada. La ventaja diferencial de tinyfix es su tamaño (dos órdenes de magnitud menor que un T5-small) y su ejecución local en navegador, a costa de un vocabulario limitado y una cobertura de errores parcial.

## Limitaciones y advertencias

- Cobertura incompleta: deja pasar más palabras erróneas de las que corrige; solo corrige el 40% de media y aproximadamente cuatro de cada cinco erratas reales de commits de GitHub.
- Ambigüedad contextual: cuando ambas palabras tienen sentido en el contexto, el modelo no interviene; por ejemplo, "writing this form a plane" se deja intacto porque "writing this form" es una construcción posible.
- Palabras de dos letras: el rendimiento es irregular; corrige "I am to tired" pero no todos los casos de "to" que deberían ser "too".
- Vocabulario limitado: solo conoce unas 20.000 palabras, por lo que una palabra menos frecuente como "ware" escrita en lugar de "were" no se corrige.
- Dependencia del contexto posterior: necesita las palabras siguientes, por lo que la corrección se aplica unas palabras después del error.
- Monolingüe: solo inglés; no procesa otros idiomas.
- Riesgo de falsos positivos: aunque limitado a aproximadamente 1 palabra de cada 2.000 en texto correcto, existe; el margen de decisión es el mecanismo que lo contiene y debe calibrarse según el caso de uso.
- Licencia MIT: permite uso comercial y modificación, pero el modelo se distribuye sin garantías; no se documentan sesgos específicos más allá de los derivados de los corpus de entrenamiento (FineWeb-Edu, SmolTalk, OASST1).
- No apto para tareas generativas: no genera texto, no razona y no soporta instrucciones; es un componente especializado dentro de un pipeline de autocorrección.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cfahlgren1/tinyfix
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/paperweight/tinyfix
- Aplicación offlinepage.app: https://offlinepage.app
- Repositorio de offline-page en GitHub: https://github.com/cfahlgren1/offline-page
- Documentación de ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset OASST1: https://huggingface.co/datasets/OpenAssistant/oasst1
