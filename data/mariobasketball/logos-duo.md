# mariobasketball/logos-duo

## Resumen

`mariobasketball/logos-duo` no es un modelo de inteligencia artificial, sino un proyecto personal alojado en Hugging Face que distribuye una aplicación Android. Según su model card, la aplicación muestra Logos Bible Study en las dos pantallas del dispositivo AYN Thor, con pestañas y libros independientes en cada pantalla. El repositorio se etiqueta únicamente con `android` y `region:us`, sin pipeline declarado ni licencia especificada.

El proyecto declara no recopilar datos ni realizar seguimiento, y consulta un archivo `latest.json` alojado en el propio repositorio para comprobar si existe una versión más reciente. Es un proyecto personal no oficial, no fabricado ni respaldado por Logos o Faithlife, y requiere que el usuario disponga de su propia cuenta de Logos.

No se dispone de información sobre arquitectura de modelo, parámetros, contexto, cuantizaciones o capacidades de inferencia, por lo que las secciones técnicas de esta ficha se completan con "no disponible" cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es una aplicación Android) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio aloja una aplicación Android y un archivo `latest.json`) |

## Arquitectura y entrenamiento

No disponible. El repositorio no contiene un modelo entrenado ni documentación sobre arquitectura de red, datos de entrenamiento o técnicas de optimización. La model card describe únicamente el comportamiento de una aplicación Android: mostrar Logos Bible Study en las dos pantallas del AYN Thor con pestañas y libros separados, sin recopilación de datos ni seguimiento, y con comprobación de actualizaciones mediante `latest.json`.

El único requisito funcional documentado es disponer de una cuenta de Logos propia. No se indica si la aplicación es nativa, híbrida o web empaquetada, ni qué versión mínima de Android requiere.

## Capacidades

- Visualización de Logos Bible Study en las dos pantallas del AYN Thor.
- Gestión de pestañas y libros independientes en cada pantalla.
- Comprobación de actualizaciones mediante la lectura de `latest.json` en el repositorio.
- Declaración de ausencia de recopilación de datos y de seguimiento.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Estudio bíblico en doble pantalla: un usuario con un AYN Thor puede abrir dos libros o pestañas de Logos Bible Study a la vez, una en cada pantalla, para comparar pasajes o consultar referencias cruzadas sin cambiar de ventana.
- Consulta de comentarios y texto bíblico en paralelo: la separación de pestañas permite mantener el texto principal en una pantalla y un comentario o diccionario en la otra.
- Uso en movilidad: al tratarse de una aplicación Android, puede instalarse en el dispositivo AYN Thor para estudiar sin depender de un ordenador.
- Actualización controlada: la comprobación mediante `latest.json` permite al usuario saber si existe una versión más reciente del proyecto sin necesidad de tiendas de aplicaciones.
- Entorno sin telemetría: al declarar que no recopila datos ni hace seguimiento, resulta adecuada para usuarios que prefieren aplicaciones sin analítica.
- Proyecto personal de referencia: desarrolladores interesados en adaptar una aplicación Android a dispositivos de doble pantalla pueden consultar el repositorio como ejemplo de integración con el AYN Thor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dispositivo Android compatible con el AYN Thor, según la model card.
- VRAM estimada para inferencia: no disponible (no es un modelo de IA).
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no aplica.
- Opciones de despliegue: instalación como aplicación Android; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Requisito adicional: cuenta de Logos propia del usuario.

## Comparativa con modelos similares

No disponible. No se identifican modelos comparables en la información proporcionada, ya que el repositorio no contiene un modelo de lenguaje o de visión, sino una aplicación Android.

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse ni desplegarse como tal.
- Proyecto personal no oficial: no está fabricado ni respaldado por Logos o Faithlife.
- Requiere una cuenta de Logos propia para funcionar.
- Licencia no especificada: no se aclaran los términos de uso, redistribución ni uso comercial.
- Sin datos de idiomas, pipeline ni versión mínima de Android.
- Sin documentación sobre sesgos, alucinación o límites de contexto, al no tratarse de un modelo generativo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción nula o muy limitada.
- La comprobación de actualizaciones depende de la disponibilidad de `latest.json` en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/mariobasketball/logos-duo
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
