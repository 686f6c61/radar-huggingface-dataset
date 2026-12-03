# Luo-Yihang/Mundo

## Resumen

Mundo es un modelo de mundo (world model) presentado en el artículo *Mundo: Towards Customizable World Models* (arXiv:2611.37932, 2026) por Yihang Luo y un equipo de investigadores de varias instituciones (Nanyang Technological University, The Chinese University of Hong Kong, Shanghai Jiao Tong University, entre otras, segun la lista de autores). El repositorio de Hugging Face bajo el identificador `Luo-Yihang/Mundo` contiene unicamente los pesos del renderer del sistema, no el modelo completo ni el pipeline de inferencia.

La propuesta central de Mundo es convertir vistas de contexto de una escena en un "proxy world" editable y ejecutable, y renderizar como video lo que ocurre dentro de el. Es decir, el modelo no genera video de forma directa a partir de un prompt de texto, sino que primero construye una representacion intermedia editable del mundo (una escena proxy) y despues sintetiza la secuencia visual a partir de esa escena. Esto permite modificar el mundo de forma explicita (objetos, camaras, dinamica) antes de renderizar.

El modelo es relevante por su enfoque de "customizable world models": separa la construccion del mundo de su renderizado, lo que facilita la edicion y el control. La licencia es Apache 2.0, lo que permite uso comercial. El tamano del repositorio es de 2,4 GB, lo que sugiere pesos de un modelo de escala moderada, aunque no se publican en la informacion disponible ni el numero de parametros, ni la arquitectura, ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 2,4 GB; el autor remite al repositorio de GitHub para la carga e inferencia) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo en la documentacion proporcionada. La model card describe el sistema a alto nivel: Mundo transforma vistas de contexto de una escena en un proxy world editable y ejecutable, y renderiza como video lo que sucede en ese mundo. El repositorio de Hugging Face contiene exclusivamente los pesos del renderer, lo que indica que el sistema completo se compone de al menos dos partes: un componente que construye el mundo editable y un renderer que lo convierte en video.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras etapas de alineacion. Tampoco se detallan innovaciones tecnicas concretas como decodificacion especulativa, atencion lineal o mecanismos de difusion. Para obtener estos detalles es necesario consultar el articulo arXiv:2611.37932 y el repositorio de GitHub del proyecto.

## Capacidades

- Construccion de un proxy world editable y ejecutable a partir de vistas de contexto de una escena.
- Renderizado de video de lo que ocurre dentro del mundo proxy.
- Edicion explicita del mundo antes del renderizado (objetos, camaras, dinamica), segun la descripcion del proyecto.
- Generacion de video condicionada por la escena construida, no solo por un prompt de texto.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking.
- Capacidades multilingues: no disponibles (el modelo opera sobre escenas visuales, no sobre texto).

## Casos de uso

- Prototipado de escenas 3D y video: el modelo permite partir de vistas de contexto de una escena real o sintetica y obtener un proxy world editable, util para previsualizar cambios antes de producir el video final.
- Edicion de video con control explicito: al separar la construccion del mundo del renderizado, se pueden modificar objetos o trayectorias de camara en el mundo proxy y regenerar el video sin reentrenar el modelo.
- Simulacion de entornos para robotica o agentes: un mundo ejecutable permite generar observaciones visuales de un entorno modificable, util para entrenar o evaluar politicas en simulacion.
- Generacion de contenido para cine y animacion: el renderer puede producir secuencias de video a partir de escenas editables, lo que facilita iteraciones rapidas sobre la puesta en escena.
- Investigacion en world models: el codigo y los pesos publicados (Apache 2.0) permiten reproducir y extender el enfoque de mundos personalizables en laboratorios academicos.
- Creacion de datasets sinteticos de video: al poder alterar el mundo proxy, se pueden generar variaciones controladas de una escena para aumentar datos de entrenamiento de otros modelos visuales.
- Demos interactivas de entornos: el proxy world ejecutable puede integrarse en aplicaciones donde el usuario modifica la escena y ve el resultado renderizado en video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio de pesos ocupa 2,4 GB, lo que sugiere que el renderer podria caber en GPUs de consumo, pero no se confirma en la informacion disponible.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del repositorio es compatible con GPUs con 8-16 GB de VRAM, pero la inferencia completa del sistema (incluido el componente de construccion del mundo) puede requerir mas memoria.
- Opciones de despliegue: el autor remite al repositorio de GitHub (https://github.com/Luo-Yihang/Mundo) para los detalles de carga e inferencia; no se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (world models personalizables con renderizado de video) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El repositorio de Hugging Face contiene solo los pesos del renderer; el sistema completo requiere el codigo del repositorio de GitHub y posiblemente componentes adicionales no incluidos en este repo.
- No se documentan sesgos conocidos, pero al ser un modelo generativo visual entrenado con datos no especificados, puede reproducir sesgos presentes en dichos datos.
- Riesgo de alucinacion visual: al generar video a partir de un mundo proxy, pueden aparecer artefactos o inconsistencias fisicas no documentadas.
- No se especifican limitaciones de contexto ni de idioma; el modelo no parece orientado a texto.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar el articulo y el repositorio para condiciones adicionales sobre los datos de entrenamiento.
- Ausencia de benchmarks publicados en la informacion disponible, lo que impide evaluar su rendimiento frente a alternativas.
- Modelo muy reciente (noviembre de 2026) y con 0 descargas en Hugging Face en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Luo-Yihang/Mundo
- Project page: https://mundo-world-model.github.io/
- arXiv: https://arxiv.org/abs/2611.37932
- GitHub: https://github.com/Luo-Yihang/Mundo
