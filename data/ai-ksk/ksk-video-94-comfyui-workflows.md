# AI-KSK/ksk-video-94-comfyui-workflows

## Resumen

AI-KSK/ksk-video-94-comfyui-workflows no es un modelo de IA, sino un repositorio de documentacion publicado por el canal AI-KSK como acompanamiento escrito del episodio 94 de su serie sobre flujos de trabajo abiertos. El episodio, titulado "Qwen3-VL as a video reverse-prompt engine, washed through Wan 2.2", documenta un brief fijo ejecutado de extremo a extremo sobre un stack de video e imagen abierto combinando el modelo multimodal Qwen3-VL (usado como motor de reverse-prompting de video) y el modelo generativo Wan 2.2.

El repositorio no entrena ni redistribuye pesos: solo contiene notas, enlaces y fotogramas estaticos del episodio. Su relevancia es documental, ya que registra la configuracion, los puntos de fallo y los fotogramas supervivientes del experimento, en lugar de ofrecer una demo limpia. No incluye ningun grafo de ComfyUI ejecutable, y el propio autor indica que la build ejecutable se muestra unicamente en el walkthrough en video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de documentacion, no un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y chino (idiomas de la documentacion) |
| Licencia | Apache-2.0 (contenido del repositorio: notas y fotogramas) |
| Formato de pesos | No aplica (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

El repositorio no define arquitectura de red neuronal alguna ni contiene proceso de entrenamiento. Se trata de un registro escrito del episodio 94 de AI-KSK, en el que se documenta el stack utilizado (Qwen3-VL como motor de reverse-prompting de video y Wan 2.2 como modelo generativo posterior), el cableado del pipeline en ComfyUI y los puntos donde el flujo dejo de funcionar. El autor declara explicitamente que no entreno los modelos de terceros empleados, no redistribuye sus pesos y no reclama autoria sobre ellos.

Los unicos activos del repositorio son `README.md` (registro del episodio y orden de lectura) y `episode.json` (anclas legibles por maquina con video, companero en DEV.to y serie). No se incrustan nombres de ficheros de pesos ni versiones de checkpoints, ya que no se empaqueta ningun grafo. La deriva de versiones se senala como la explicacion por defecto cuando una reconstruccion se comporta de forma distinta.

## Capacidades

- Documentacion de un flujo de trabajo de video generativo en ComfyUI basado en Qwen3-VL y Wan 2.2.
- Registro de la configuracion exacta del brief ejecutado y de los puntos de fallo encontrados.
- Publicacion de fotogramas estaticos supervivientes del experimento.
- Enlaces a walkthroughs en video (Bilibili en chino y YouTube) y a un articulo companero en DEV.to.
- Contenido en ingles y chino.
- No incluye grafo ejecutable, inputs, outputs ni ejemplos de inferencia reproducibles.

## Casos de uso

- Seguimiento del episodio 94 de AI-KSK: un lector puede leer el README como companero escrito mientras ve el walkthrough en video, usando la tabla de activos del repositorio para orientarse en el orden de lectura.
- Reconstruccion manual de un pipeline de reverse-prompting de video: un desarrollador puede tomar las notas del episodio como referencia para montar su propio flujo en ComfyUI con Qwen3-VL y Wan 2.2, ajustando rutas de modelos y versiones de nodos.
- Aprendizaje de patrones de fallo en stacks abiertos de video: la seccion de "Known issues" y los puntos de fallo documentados sirven como atajos para diagnosticar problemas similares en reconstrucciones propias.
- Referencia de atribucion y licencias: el repositorio deja claro que los modelos de terceros (Qwen3-VL, Wan 2.2) se rigen por sus propios terminos, lo que resulta util para equipos que necesitan documentar procedencia en proyectos con requisitos de compliance.
- Material de formacion interna: el registro de un brief concreto con sus resultados y fallos puede usarse como caso de estudio en talleres sobre flujos ComfyUI y video generativo.
- Punto de partida para experimentos de reverse-prompting: el brief documentado permite replicar el experimento con variaciones de configuracion y comparar resultados frente a los fotogramas publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no publica ningun benchmark de wall-clock con este repositorio, argumentando que el runtime depende de GPU, resolucion, numero de pasos y ajustes de offload, y que una cifra sin esos parametros careceria de sentido.

## Requisitos de hardware

- No aplica para el repositorio en si: no contiene grafo ejecutable ni pesos, solo documentacion y fotogramas.
- Para reproducir el flujo documentado (Qwen3-VL + Wan 2.2 en ComfyUI), el autor remite al walkthrough en video, donde se muestran los ajustes de GPU, resolucion, pasos y offload empleados.
- No se publican requisitos concretos de VRAM, GPU recomendadas ni opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- No se publican estimaciones de latencia ni throughput.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo y no existen alternativas comparables de la misma categoria (registros documentales de episodios de video generativo) en la informacion proporcionada.

## Limitaciones y advertencias

- No se distribuye ningun grafo de ComfyUI, por lo que la pagina no puede ejecutarse ni compararse mediante diff con un entorno local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones concretas de modelos y nodos; la deriva de versiones es la causa por defecto de comportamientos divergentes al reconstruir.
- Las direcciones de video, disco y espejos se mantienen de forma dinamica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- El repositorio no redistribuye pesos de terceros (Qwen3-VL, Wan 2.2); esos modelos se rigen por sus propios terminos y el autor no reclama autoria sobre ellos.
- La licencia Apache-2.0 cubre unicamente el contenido del repositorio (notas y fotogramas), no los modelos de terceros discutidos.
- El README incluye un enlace de afiliado a la plataforma 88API con divulgacion de comision; no es material tecnico del episodio.
- No hay resultados de rendimiento medidos ni datos de entrenamiento, ya que no se trata de un modelo entrenado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-94-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1PNsVz9E3v/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=hh-OTMv9nFE
- Articulo companero en DEV.to: https://dev.to/ai-ksk/qwen3-vl-as-a-video-reverse-prompt-engine-washed-through-wan-22-3jgi
- Plataforma 88API (enlace de afiliado incluido en el README): https://88api.ai/sign-up?aff=usx3
