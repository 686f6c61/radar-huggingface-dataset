# kefallrain/underlight-sketchiii

## Resumen

Underlight Sketchiii no es un modelo con pesos publicados, sino una interfaz de escritorio tipo "mesa de dibujo" para generacion de imagenes texto-a-imagen que se integra con ComfyUI y con asistentes conversacionales externos (Claude, Codex, Gemini CLI o cualquier chat). El autor es el usuario de Hugging Face kefallrain, y el repositorio lleva etiquetas de text-to-image, comfyui, prompting y agents, bajo licencia Apache-2.0.

El flujo de trabajo consiste en escribir una linea corta (por ejemplo, "A family is darning a sock as big as a hill"), enviar esa linea a un modelo de lenguaje externo que la expande en un prompt detallado, y generar cuatro imagenes en ComfyUI en la GPU local con un control deslizante de variacion. Posteriormente el usuario puede editar palabras, ajustar parametros o demarcar una region para regenerar solo esa zona, manteniendo el historial de todo lo dibujado.

La relevancia de esta ficha es acotada: el repositorio de Hugging Face tiene 0 descargas, 0 likes y un tamano de 0,0 GB, porque **no contiene ningun peso**. La model card indica explicitamente que el codigo vive en GitHub (Apache-2.0) y que los modelos de imagen los descarga el instalador desde la pagina de su fabricante o un espejo tras la confirmacion del usuario, cada uno con su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: el repositorio no contiene pesos. Es una interfaz/aplicacion que orquesta ComfyUI para text-to-image y un LLM externo para la expansion de prompts |
| Parametros totales | No disponible (no hay pesos en el repositorio) |
| Parametros activos | No disponible (no es un MoE propio) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (depende del modelo de imagen elegido y de ComfyUI) |
| Idiomas soportados | Ingles (en), chino (zh), japones (ja), coreano (ko) |
| Licencia | Apache-2.0 para el codigo; los modelos de imagen descargados conservan la licencia de su fabricante; las fuentes tipograficas y algunos componentes tienen licencias propias segun NOTICE |
| Formato de pesos | No disponible (sin pesos en el repo) |

## Arquitectura y entrenamiento

No hay modelo entrenado por el autor, por lo que no existe arquitectura de red neuronal, corpus de entrenamiento, numero de tokens ni proceso de RLHF/DPO que reportar. El sistema es una capa de orquestacion compuesta por tres piezas: un front-end de escritorio donde se dibuja y se escribe, un conector que envia la peticion al asistente de IA que el usuario ya tenga contratado (o un prompt escrito a mano) para expandir la idea en una descripcion visual detallada, y un backend de generacion en ComfyUI que ejecuta el modelo de difusion localmente en la GPU.

La innovacion funcional declarada en la card es el bucle iterativo sobre cuatro imagenes con control de variacion y edicion por region delimitada manualmente, integrado en una misma pagina con historial persistente. El instalador configura ComfyUI desde cero o anade la mesa a una instalacion existente de ComfyUI 0.46 o superior.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de una frase corta, con cuatro variantes por peticion y control deslizante de diversidad.
- Expansion de prompts mediante un LLM externo (asistentes tipo Claude, Codex o Gemini CLI) o pegado manual de la peticion en cualquier chat.
- Edicion iterativa por region: rodear un area de la imagen para regenerar solo ese trozo.
- Edicion por palabras y por ajustes de parametros sobre cualquiera de las cuatro imagenes generadas.
- Historial persistente en la misma pagina de todo lo dibujado.
- Integracion con ComfyUI 0.46 o superior y seleccion automatica de un modelo de imagen que encaje con la memoria de la GPU.
- Descarga de modelos bajo consentimiento explicito, con visualizacion del tamano antes de descargar.
- Soporte de idiomas de interfaz/prompt en ingles, chino, japones y coreano (segun las etiquetas de idioma del repositorio).
- No incluye deteccion ni segmentacion automatizada de objetos: la edicion por region depende de que el usuario circule manualmente el area.

## Casos de uso

- Ilustracion iterativa de conceptos: el usuario escribe una idea en una linea y obtiene cuatro composiciones distintas para elegir y refinar sin salir de una sola pagina, aprovechando el historial para comparar versiones.
- Narracion visual y storyboards: dadas frases narrativas, el LLM externo las describe en terminos de personajes, lugar e iluminacion y la mesa produce imagenes consecutivas que se encadenan desde cada resultado.
- Diseno de escenas para desarrollo de videojuegos: variacion controlada de una escena base mediante el deslizador y retoques locales por region para ajustar un detalle sin regenerar toda la imagen.
- Composicion de prompts asistida: como banco de pruebas para comparar la calidad de prompts generados por distintos asistentes conversacionales sobre la misma frase de partida.
- Flujos creativos locales y sin servicios de imagen en la nube: la generacion se ejecuta en la GPU del usuario dentro de ComfyUI, de modo que el contenido no sale del equipo (el unico envio externo es el texto hacia el asistente que se conecte, si se usa).
- Generacion de bocetos para ilustracion editorial o conceptual: la edicion por region permite corregir fondos, iluminacion o encuadre manteniendo el resto de la composicion.
- Uso educativo y de prototipado de prompts en cuatro idiomas (en, zh, ja, ko), util en talleres donde se ensena prompting sin exigir conocimiento de ComfyUI de bajo nivel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Sistema operativo: Windows 11 obligatorio.
- GPU: NVIDIA RTX serie 20 o superior; el autor solo lo ha probado en un equipo con RTX 5080.
- VRAM: 16 GB recomendados; con 8 GB o 12 GB debe usarse un modelo de tipo Turbo.
- No cabe en GPUs de consumo con menos de 8 GB segun la unica recomendacion indicada en la card.
- Despliegue: la interfaz requiere ComfyUI 0.46 o superior; el instalador puede configurar ComfyUI o anadir la mesa a una instalacion existente.
- Conexion externa opcional: un asistente de IA (Claude, Codex, Gemini CLI u otro chat) para la expansion de prompts, con el coste que el usuario ya tenga contratado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | Underlight Sketchiii | Frontends tipo AUTOMATIC1111/Forge | Workflows de ComfyUI a mano |
|---|---|---|---|
| Naturaleza | Aplicacion de escritorio que envuelve ComfyUI | Interfaces web sobre distintos backends | Editor de grafos de nodos |
| Incluye pesos | No | No | No |
| Expansion de prompt con LLM | Si, mediante asistente externo | Parcial, segun extensiones | No de forma nativa |
| Edicion por region demarcada | Si, con regeneracion local | Si (inpainting), con herramientas adicionales | Si, construyendo nodos |
| Historial integrado en la misma pagina | Si | Parcial | No |
| Sistema operativo | Solo Windows 11 | Windows, Linux, macOS | Windows, Linux, macOS |
| Licencia | Apache-2.0 para el codigo | Variable segun proyecto | GPL-3.0 (ComfyUI) |
| Disponibilidad | Repositorio de 0,0 GB, 0 descargas, 0 likes | Ampliamente usado | Ampliamente usado |

No se han encontrado en la informacion disponible modelos concretos comparables de la misma categoria y mismo tamano, dado que no existe modelo propio.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no se puede evaluar calidad, sesgos ni rendimiento del modelo de imagen a partir de esta informacion.
- Dependencia de Windows 11 y de GPU NVIDIA RTX serie 20 o superior; no se menciona soporte para Linux, macOS, AMD ni Apple Silicon.
- Requiere ComfyUI 0.46 o superior.
- Documentacion de pruebas muy limitada: la interfaz solo se ha probado en un unico equipo con RTX 5080.
- Las manos siguen siendo dificiles de generar; segun la card, rodear una mano no la ha corregido todavia.
- La edicion local depende de que el usuario circule manualmente la region, sin segmentacion automatica.
- Si se conecta un asistente externo, la frase del usuario y las instrucciones de expansion salen del equipo hacia el proveedor de ese asistente.
- Licencias mixtas: el codigo es Apache-2.0, pero los modelos de imagen descargados conservan su licencia de fabricante y las fuentes tipograficas y algunos componentes tienen licencias propias (ver NOTICE). Es imprescindible revisar cada una antes de uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limites de idioma de la generacion; las etiquetas de idioma (en, zh, ja, ko) corresponden al repositorio y no a capacidades verificadas del modelo de imagen.
- No se publican benchmarks, latencias ni requisitos exactos por cuantizacion.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/kefallrain/underlight-sketchiii
- Video de demostracion: https://huggingface.co/kefallrain/underlight-sketchiii/resolve/main/underlight-en.mp4
- Guia de inicio en GitHub: https://github.com/lepetitprince716-prog/agent-genops/blob/main/docs/sketchiii/README.md#start
- Licencias y NOTICE: https://github.com/lepetitprince716-prog/agent-genops/blob/main/underlight/NOTICE
- Repositorio principal en GitHub: https://github.com/lepetitprince716-prog/agent-genops
