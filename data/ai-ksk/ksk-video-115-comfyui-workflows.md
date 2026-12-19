# AI-KSK/ksk-video-115-comfyui-workflows

## Resumen

AI-KSK/ksk-video-115-comfyui-workflows no es un modelo de IA, sino un repositorio de documentacion que recoge las notas del episodio 115 de la serie AI-KSK, dedicado a HunyuanVideo 1.5 y a su uso para generacion de video a partir de texto e imagen con reescalado a 1080p en ComfyUI. El repositorio lo publica AI-KSK y no contiene pesos, grafos ejecutables ni checkpoints: solo notas, enlaces y fotogramas extraidos de la demostracion.

El interes del material es practico: documenta un flujo real con modelos abiertos de terceros, incluyendo los puntos de fallo y las configuraciones que se probaron, en lugar de presentar una demo limpia. Se distribuye bajo licencia Apache-2.0 y esta etiquetado en ingles y chino.

Dado que no se trata de un modelo entrenado, las secciones de arquitectura, parametros y benchmarks no aplican y se indican como no disponibles. La ficha describe el contenido real del repositorio y el stack que documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de documentacion, no un modelo |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y chino (zh) en la documentacion |
| Licencia | Apache-2.0 |
| Formato de pesos | No contiene pesos; solo README.md, episode.json y fotogramas |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento asociado a este repositorio. El contenido es un registro escrito del episodio 115 de AI-KSK, centrado en HunyuanVideo 1.5 y en el stack de ComfyUI utilizado para generacion de video texto-a-video e imagen-a-video con reescalado a 1080p. El autor declara explicitamente que no entreno los modelos de terceros, no redistribuye sus pesos y no reclama autoria sobre ellos.

El repositorio incluye dos activos principales: `README.md`, con el registro del episodio y el orden de lectura, y `episode.json`, con anclas legibles por maquina (video, companero en DEV y serie). No se distribuye ningun grafo de ComfyUI; la construccion ejecutable se muestra en el video tutorial.

## Capacidades

- Documentacion de un flujo de generacion de video texto-a-video e imagen-a-video con HunyuanVideo 1.5 en ComfyUI.
- Registro de ajustes, puntos de fallo y fotogramas resultantes del episodio.
- Enlaces a tutorial en video (Bilibili, en chino) y a un articulo complementario en DEV.to.
- Metadatos legibles por maquina en `episode.json` para localizar el video, el articulo y la serie.
- No incluye grafo ejecutable, pesos ni API; no es un modelo con capacidades de inferencia propias.

## Casos de uso

- Reconstruccion de un pipeline de video con HunyuanVideo 1.5: el lector puede seguir el tutorial y replicar el flujo en su propia instancia de ComfyUI, ajustando rutas de modelos y versiones de nodos.
- Diagnostico de fallos en flujos de video abiertos: la seccion de problemas conocidos sirve como referencia rapida de errores frecuentes (dependencia de hardware, deriva de versiones).
- Formacion y documentacion interna: el registro de ajustes y fotogramas sirve como material de referencia para equipos que evaluan generacion de video open source.
- Comparacion de enfoques texto-a-video frente a imagen-a-video: el episodio cubre ambos y documenta donde el modelo "ignora" el prompt.
- Localizacion de recursos relacionados: los enlaces a Bilibili y DEV.to permiten ampliar con la demostracion completa.
- Punto de partida para auditoria de reproducibilidad: al no incluir grafo, obliga a documentar explicitamente versiones y rutas al reconstruir el flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio repositorio indica que no publica mediciones de tiempo de ejecucion porque dependen de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- No aplica al repositorio en si: no contiene modelo ni grafo ejecutable.
- Para reproducir el flujo documentado (HunyuanVideo 1.5 en ComfyUI) se necesita una GPU con VRAM suficiente para generacion de video, pero el repositorio no especifica cifras concretas.
- El autor advierte que el comportamiento mostrado en el tutorial depende del hardware y de las versiones de software.
- Opciones de despliegue: ComfyUI con los nodos personalizados mostrados en el tutorial; no se documentan vLLM, llama.cpp, Ollama ni TGI porque no aplican.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Tipo | Contenido | Licencia | Disponibilidad |
|---|---|---|---|---|
| AI-KSK/ksk-video-115-comfyui-workflows | Notas de episodio | README, episode.json, fotogramas | Apache-2.0 | Hugging Face |
| Repositorios de workflows ComfyUI con grafos | Grafos ejecutables | JSON de grafos y a veces pesos | Variable | Hugging Face / GitHub |
| Model cards de HunyuanVideo 1.5 | Modelo de video | Pesos y documentacion tecnica | Segun el autor original | Hugging Face |

No disponible una comparativa de rendimiento con alternativas, al no tratarse de un modelo con benchmarks propios.

## Limitaciones y advertencias

- No es un modelo: no puede ejecutarse ni inferirse a partir de este repositorio.
- No se distribuye grafo de ComfyUI, por lo que no es posible compararlo directamente con una instalacion local.
- El contenido del tutorial es dependiente de hardware y de versiones; la deriva de versiones es la explicacion por defecto ante comportamientos distintos.
- Las direcciones de video, disco y espejos se mantienen de forma dinamica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse.
- Los modelos y herramientas discutidos son releases de terceros con sus propias condiciones; este repositorio no redistribuye pesos.
- El README incluye un enlace de afiliado a la plataforma 88API (https://88api.ai/sign-up?aff=usx3) con divulgacion de comision; conviene tenerlo en cuenta al evaluar la neutralidad del material.
- No hay datos de sesgos, alucinacion ni limitaciones de idioma porque no hay modelo subyacente propio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-115-comfyui-workflows
- Tutorial en video (Bilibili, chino): https://www.bilibili.com/video/BV1TNUwBBEyY/
- Articulo complementario en DEV.to: https://dev.to/ai-ksk/hunyuanvideo-15-text-and-image-to-video-1080p-upscaling-and-where-it-ignores-you-3idl
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
