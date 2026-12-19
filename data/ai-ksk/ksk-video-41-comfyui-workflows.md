# AI-KSK/ksk-video-41-comfyui-workflows

## Resumen

Este repositorio de Hugging Face, `AI-KSK/ksk-video-41-comfyui-workflows`, no contiene un modelo de IA entrenado, sino la documentacion escrita del episodio 41 de la serie AI-KSK, titulado "Qwen-Image versus Krea and Wan 2.2: task-level wins, then a Krea refiner". El autor publica las notas del episodio, enlaces y fotogramas fijos resultantes de una prueba comparativa entre modelos generativos de imagen y video de terceros dentro de un flujo de trabajo con ComfyUI.

El problema que aborda no es el entrenamiento de un modelo, sino la trazabilidad de una evaluacion practica: se documenta el brief ejecutado, la pila de herramientas empleada, los puntos de fallo y los resultados obtenidos, en lugar de presentar una demo limpia. No se redistribuyen pesos ni grafos ejecutables de ComfyUI; el repositorio solo aporta material de referencia para quien quiera replicar el experimento por su cuenta.

Es relevante como registro reproducible de una comparativa entre modelos open source de generacion visual (Qwen-Image, Krea y Wan 2.2), pero no debe confundirse con un checkpoint descargable ni con un paquete de workflows listo para ejecutar. La licencia del contenido del repositorio es Apache-2.0, mientras que los modelos y nodos discutidos pertenecen a terceros bajo sus propios terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: el repositorio no contiene un modelo entrenado, solo documentacion de un episodio comparativo |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y chino (idioma de la documentacion y del walkthrough) |
| Licencia | Apache-2.0 (contenido del repositorio: notas y fotogramas) |
| Formato de pesos | No disponible (no se distribuyen pesos; solo `README.md` y `episode.json`) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal propia ni proceso de entrenamiento asociado a este repositorio. El autor declara explicitamente que trabaja sobre modelos open source de terceros y nodos personalizados de ComfyUI, que no ha entrenado, no redistribuye sus pesos y sobre los que no reclama autoria. Lo que el repositorio anade es el registro del episodio: que pila se uso, como se cableo el pipeline y donde dejo de funcionar.

Los modelos mencionados en el titulo del episodio son Qwen-Image, Krea y Wan 2.2, todos ellos releases de terceros con sus propios terminos. El repositorio no incluye nombres de ficheros de pesos ni versiones fijadas de checkpoints o paquetes de nodos, porque no se empaqueta ningun grafo; las versiones concretas son las que aparecen en pantalla durante el walkthrough. El propio autor advierte de que la deriva de versiones es la explicacion por defecto cuando una reconstruccion se comporta de forma distinta.

## Capacidades

- Publicacion de notas de episodio con el brief ejecutado, la pila utilizada y los puntos de fallo documentados.
- Preservacion del marco original del episodio, sin reescritura como historia de exito.
- Distribucion de material redistribuible: notas, enlaces y fotogramas fijos.
- Fichero `episode.json` con anclas legibles por maquina (video, acompanante en DEV, serie).
- No incluye grafo ejecutable de ComfyUI, entradas ni salidas declaradas.
- No incluye pesos de modelos ni checkpoint descargable.
- No incluye video de salida embebido; el resultado se documenta en el walkthrough enlazado.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente, al no ser un modelo de lenguaje.

## Casos de uso

- Replicacion de la comparativa Qwen-Image frente a Krea y Wan 2.2: un desarrollador puede seguir el walkthrough y reconstruir en su propia instancia de ComfyUI las partes que necesite, ajustando rutas de modelos y versiones de nodos.
- Referencia de puntos de fallo en pipelines de generacion visual: las notas documentan donde se rompio el flujo, lo que sirve como lista de comprobacion previa al montaje de un pipeline similar.
- Formacion y documentacion tecnica: el material sirve como acompanante escrito de un tutorial en video, con lectura ordenada y anclas en `episode.json`.
- Evaluacion de deriva de versiones: al no fijar versiones de checkpoints ni de nodos, el repositorio permite estudiar como cambia el comportamiento de un mismo brief con actualizaciones del stack.
- Archivo de resultados cualitativos: los fotogramas fijos que sobrevivieron al run permiten comparar visualmente el resultado sin necesidad de reejecutar el pipeline.
- Punto de partida para auditoria de licencias de terceros: el autor separa explicitamente la licencia Apache-2.0 de sus notas de los terminos de los modelos y nodos de terceros, lo que facilita revisar la procedencia antes de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que no publica ningun benchmark de tiempo de reloj con este repositorio, ya que el tiempo de ejecucion depende de GPU, resolucion, numero de pasos y ajustes de offload, y una cifra sin esos parametros careceria de sentido.

## Requisitos de hardware

- No aplica para el repositorio en si: solo contiene documentacion y fotogramas, sin grafo ejecutable ni pesos, por lo que no requiere VRAM para consultarse.
- Para replicar el episodio es necesario ejecutar ComfyUI con los modelos de terceros mostrados en el walkthrough (Qwen-Image, Krea, Wan 2.2) y los nodos personalizados correspondientes.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; el autor no publica requisitos de hardware concretos.
- Opciones de despliegue: ComfyUI es el entorno indicado en el walkthrough; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el autor descarta publicar cifras de tiempo de reloj por depender de GPU, resolucion, pasos y offload.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no se han proporcionado datos comparativos de rendimiento frente a alternativas. Los modelos que aparecen en el titulo (Qwen-Image, Krea y Wan 2.2) son objeto de la comparativa del episodio, no terminos de comparacion de este repositorio.

## Limitaciones y advertencias

- No se distribuye ningun grafo, por lo que la pagina no puede ejecutarse ni compararse por diff con una configuracion local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones empleadas.
- Las direcciones de video, disco y espejo se mantienen de forma dinamica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- No se incrustan nombres de ficheros de pesos; la deriva de versiones es la explicacion por defecto ante comportamientos distintos al reconstruir.
- El contenido del repositorio (notas y fotogramas) es Apache-2.0, pero los modelos y herramientas discutidos son releases de terceros bajo sus propios terminos y no se redistribuyen pesos.
- El autor no reclama autoria sobre los modelos ni sobre los nodos de ComfyUI empleados.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion explicita de comision; conviene tenerlo en cuenta al evaluar la neutralidad del material.
- No hay datos de sesgos, alucinacion ni limitaciones de contexto o idioma porque no es un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-41-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV12PtwziEzY/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=xFrv_1o_Ll0
- Acompanante escrito en DEV.to: https://dev.to/ai-ksk/qwen-image-versus-krea-and-wan-22-task-level-wins-then-a-krea-refiner-4fpn
- Plataforma de API 88API (enlace de afiliado, con divulgacion de comision): https://88api.ai/sign-up?aff=usx3
