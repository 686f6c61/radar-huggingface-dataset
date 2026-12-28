# mariobasketball/logos-duo

## Resumen

`mariobasketball/logos-duo` es un repositorio alojado en Hugging Face que, segun su model card, no contiene un modelo de inteligencia artificial sino una aplicacion Android. La aplicacion esta disenada especificamente para usuarios de LOGOS Bible Software con dispositivos de doble pantalla como el AYN THOR, y permite mostrar dos recursos simultaneamente en las pantallas superior e inferior para facilitar la investigacion y la consulta de multiples fuentes sin necesidad de alternar entre ellas.

El proyecto se presenta como un trabajo personal no oficial, no esta respaldado ni fabricado por Logos o Faithlife, y requiere que el usuario disponga de su propia cuenta de Logos. El autor indica que ha sido probado en un AYN THOR, que no se ha probado en otros dispositivos y que la carga es algo lenta y sigue en depuracion.

Desde la perspectiva de evaluacion de modelos, este repositorio no proporciona pesos, arquitectura, datos de entrenamiento ni resultados de benchmarks, por lo que la ficha se limita a documentar la informacion disponible y a senalar explicitamente los campos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene una aplicacion Android, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se distribuyen pesos; el repositorio se etiqueta como `android`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre arquitectura de red neuronal, datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO. La model card describe unicamente el comportamiento de una aplicacion Android para gestionar dos pantallas en dispositivos compatibles.

El unico detalle tecnico funcional mencionado es que la aplicacion divide la visualizacion en las pantallas superior e inferior para mostrar dos recursos de LOGOS Bible Software de forma simultanea. No se documenta el stack de desarrollo, las versiones de Android soportadas ni el mecanismo de integracion con la cuenta de Logos.

## Capacidades

- Visualizacion simultanea de dos recursos de LOGOS Bible Software en las pantallas superior e inferior de un dispositivo de doble pantalla.
- Consulta de multiples fuentes sin alternar entre ventanas, orientada a investigacion y estudio.
- Requiere una cuenta propia de LOGOS Bible Software para funcionar.
- Etiquetada como aplicacion para Android en los metadatos del repositorio.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni multilingues, al no tratarse de un modelo.

## Casos de uso

- Estudio biblico comparado en AYN THOR: abrir dos traducciones o comentarios en paralelo (uno en cada pantalla) para contrastar pasajes sin cambiar de aplicacion. Es el caso de uso principal declarado por el autor.
- Investigacion academica de fuentes primarias y secundarias: mantener el texto original en una pantalla y las notas o comentarios en la otra, reduciendo la carga cognitiva de alternar pestanas.
- Preparacion de sermones o clases: consultar una referencia biblica y un diccionario o enciclopedia teologica de forma simultanea.
- Lectura de referencias cruzadas: fijar una lista de referencias en una pantalla y navegar por los textos en la otra.
- Edicion y revision de documentos de estudio: mantener la fuente y el borrador visibles a la vez en dispositivos plegables o de doble pantalla.
- Uso en movilidad para usuarios de LOGOS: aprovechar el factor de forma del AYN THOR en lugar de recurrir a un portatil para tareas de consulta rapida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica que la aplicacion funciona en AYN THOR, que la carga es algo lenta y que sigue en depuracion, sin cifras de latencia ni de consumo de recursos.

## Requisitos de hardware

- Dispositivo Android con doble pantalla; el unico dispositivo verificado es el AYN THOR.
- No se documentan requisitos minimos de version de Android, RAM ni almacenamiento.
- No aplica VRAM ni GPU dedicada, al no tratarse de un modelo de inferencia.
- No se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI, al no haber pesos.
- No se conocen datos de latencia o throughput.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de IA y no se identifican alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de lenguaje ni pesos: quien busque un modelo para inferencia no encontrara nada util aqui.
- Proyecto personal no oficial: no esta fabricado ni respaldado por Logos o Faithlife.
- Requiere una cuenta propia de LOGOS Bible Software, por lo que no es una aplicacion autonomia.
- Probado unicamente en AYN THOR; el comportamiento en otros dispositivos Android de doble pantalla es desconocido.
- El propio autor advierte de una carga lenta y de que la aplicacion sigue en depuracion, lo que implica posibles fallos en produccion.
- No se especifica licencia, por lo que el regimen de uso comercial y de redistribucion es indeterminado.
- No se indica que datos recopila la aplicacion ni como gestiona las credenciales de la cuenta de Logos.
- Sin descargas ni likes registrados en el momento de la consulta, lo que impide inferir validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mariobasketball/logos-duo
