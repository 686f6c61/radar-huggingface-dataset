# Mast-LLM/openTARS

## Resumen

openTARS es un asistente de IA local de escritorio para Linux, Windows y macOS, desarrollado por MastLLM. El repositorio de Hugging Face es un espejo de la aplicacion: contiene el paquete `.deb` para Ubuntu/Debian, el codigo fuente y los instaladores, no un modelo de lenguaje en si. La aplicacion permite interactuar con el ordenador mediante lenguaje natural: abrir programas, pulsar botones por nombre, escribir, buscar en la web, inspeccionar la pantalla y ejecutar comandos.

El proyecto se apoya en un motor de inferencia local (llama.cpp) y en una familia de modelos propia denominada Gargantua, descargada en el primer arranque y verificada mediante SHA-256. El modelo principal es Gargantua 2.5, basado en Gemma 4 E4B con capacidades de vision y audio; existen variantes Lite, Pro y Code, ademas de un clasificador de peticiones llamado Murph.

La relevancia de openTARS radica en su enfoque de privacidad: todo el procesamiento ocurre en la maquina del usuario, sin suscripcion ni dependencia de la nube. La version actual del paquete es la 5.3.5 "Tesseract" (revision 2026112202) y la licencia del repositorio es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (aplicacion de escritorio; motor llama.cpp) |
| Parametros totales | no disponible (depende del modelo Gargantua seleccionado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (gestionados por llama.cpp) |
| Idiomas soportados | ingles, portugues |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene instaladores y codigo fuente, no pesos) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino el codigo de una aplicacion de escritorio y sus empaquetados (`opentars_all.deb`, instaladores de Windows y macOS). La inferencia se delega en llama.cpp, que la aplicacion descarga junto con el modelo Gargantua 2.5 en el primer inicio, verificando ambos contra un hash SHA-256 fijado. No se proporcionan datos sobre arquitectura del modelo subyacente, volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

La familia Gargantua se describe como derivada de modelos Gemma 4: Gargantua 2.5 (Gemma 4 E4B, con vision y audio), Gargantua Lite Gen 3 (Gemma 4 E2B), Gargantua Pro Gen 1 (Gemma 4 12B, orientado a misiones en maquina virtual) y Gargantua Code Gen 2 (para programacion). No se detallan innovaciones tecnicas adicionales ni metodos de entrenamiento propios.

## Capacidades

- Control del escritorio: abrir programas, pulsar botones por nombre y escribir texto.
- Ejecucion de comandos en el sistema local.
- Busqueda web y lectura de la pantalla del usuario.
- Uso de herramientas (tool-use) y clasificacion de peticiones mediante el modelo Murph.
- Capacidades multimodales en el modelo principal Gargantua 2.5: vision y audio.
- Asistencia para programacion mediante la variante Gargantua Code Gen 2.
- Procesamiento completamente local, sin suscripcion ni envio de datos a la nube.
- Soporte multilingue limitado a ingles y portugues.

## Casos de uso

- Automatizacion de tareas de escritorio: el asistente puede abrir aplicaciones, pulsar botones por nombre y escribir texto a partir de instrucciones en lenguaje natural, lo que resulta adecuado para usuarios que quieren automatizar flujos repetitivos sin escribir scripts.
- Ejecucion de comandos guiada: el modelo interpreta peticiones en lenguaje natural y las traduce en comandos de shell, util para administracion basica de sistemas en entornos locales.
- Asistencia con privacidad en entornos sensibles: al ejecutarse integramente en local con llama.cpp, el procesamiento no sale de la maquina, lo que encaja en organizaciones con requisitos de confidencialidad.
- Busqueda web asistida: el asistente combina la consulta del usuario con busqueda web y lectura de pantalla para resolver preguntas que requieren informacion actual.
- Desarrollo y depuracion de codigo: la variante Gargantua Code Gen 2 permite asistencia de programacion dentro del propio escritorio, sin depender de servicios externos.
- Misiones en maquina virtual: Gargantua Pro Gen 1 (Gemma 4 12B) esta orientado a tareas de mayor complejidad ejecutadas en una VM, adecuado para pruebas aisladas.
- Clasificacion de peticiones en la app: Murph, el modelo diminuto integrado, enruta las solicitudes del usuario hacia el modelo o accion adecuada, reduciendo la carga del modelo principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende del modelo Gargantua elegido (E2B, E4B o 12B) y de la cuantizacion aplicada por llama.cpp.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el motor llama.cpp permite ejecucion en CPU y en GPU, pero no se especifican modelos concretos.
- Opciones de despliegue: aplicacion de escritorio con motor llama.cpp integrado; instaladores para Windows 10/11, macOS 12+ (Apple Silicon e Intel) y paquete `.deb` para Ubuntu/Debian.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | openTARS | Asistentes de escritorio locales genericos | Asistentes en la nube |
|---|---|---|---|
| Tipo | Aplicacion de escritorio con modelos Gargantua | Varía segun implementacion | Servicio remoto |
| Parametros | No disponible (E2B, E4B, 12B) | No disponible | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Licencia | MIT | Varía | Propietaria |
| Procesamiento local | Si | Si | No |
| Idiomas | Ingles, portugues | Varía | Amplio |

No se dispone de datos de rendimiento ni de modelos comparables concretos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo; es un espejo de la aplicacion. Quien busque un modelo para integrar en sus propios pipelines debe acudir a los repositorios de la familia Gargantua.
- Los instaladores descargan y ejecutan codigo desde GitHub; conviene revisar los scripts antes de ejecutarlos.
- El motor (llama.cpp) y el modelo Gargantua 2.5 se descargan en el primer arranque, lo que requiere conexion a internet inicial y espacio en disco no especificado.
- Idiomas soportados limitados a ingles y portugues; no hay soporte declarado de castellano.
- No se publican datos de sesgos, tasas de alucinacion, contexto maximo ni requisitos de hardware, lo que dificulta evaluar su idoneidad en produccion.
- La licencia MIT cubre el codigo de la aplicacion; las condiciones de los modelos Gargantua subyacentes no se detallan en la informacion disponible.
- El control del escritorio y la ejecucion de comandos implican riesgos de seguridad si el asistente interpreta instrucciones de forma incorrecta; se recomienda supervisar las acciones en entornos sensibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mast-LLM/openTARS
- Codigo fuente y releases en GitHub: https://github.com/MastLLM/OpenTARS
- Sitio web del proyecto: https://mastllm.github.io/OpenTARS/
- Verificacion del paquete: https://mastllm.github.io/OpenTARS/verify.html
- Modelo principal Gargantua 2.5: https://huggingface.co/Mast-LLM/Gargantua-2.5
- Modelo Gargantua Lite Gen 3: https://huggingface.co/Mast-LLM/Gargantua-2.5-Lite
- Modelo Gargantua Pro Gen 1: https://huggingface.co/Mast-LLM/Gargantua-Pro
- Modelo Gargantua Code Gen 2: https://huggingface.co/Mast-LLM/Gargantua-Code-Gen2
- Clasificador Murph: https://huggingface.co/Mast-LLM/Murph
