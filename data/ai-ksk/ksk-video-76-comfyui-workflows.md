# AI-KSK/ksk-video-76-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-76-comfyui-workflows` no es un modelo de IA, sino un repositorio de documentacion publicado por AI-KSK que recoge las notas del episodio 76 de su serie sobre video e imagen generativa con ComfyUI, titulado "Qwen Image Edit Plus: fixing pixel shift so edits stay where you put them". El repositorio contiene unicamente el `README.md` y un fichero `episode.json` con anclas legibles por maquina (video, articulo complementario y serie); no incluye grafos de ComfyUI ejecutables ni pesos de ningun modelo.

El episodio documenta el uso de modelos abiertos de terceros (Qwen Image Edit Plus y nodos personalizados de ComfyUI) para corregir el desplazamiento de pixeles en ediciones de imagen, y registra la configuracion empleada, los puntos de fallo y los fotogramas resultantes. Es relevante como material de referencia para desarrolladores que reconstruyan el flujo de trabajo, pero no debe tratarse como un modelo evaluable: no hay arquitectura, parametros, contexto ni benchmarks propios que analizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un repositorio de notas y fotogramas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (idiomas de la documentacion) |
| Licencia | Apache-2.0 (contenidos del repositorio: notas y fotogramas) |
| Formato de pesos | no disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene ningun modelo entrenado ni pesos: solo documentacion en Markdown y un `episode.json`. El autor declara explicitamente que no ha entrenado los modelos empleados, no redistribuye sus pesos y no reclama autoria sobre ellos.

El contenido tecnico del episodio se centra en el cableado de un pipeline de ComfyUI con nodos personalizados y modelos de terceros para edicion de imagen, y en el diagnostico del desplazamiento de pixeles (pixel shift) que hace que las ediciones no permanezcan en la posicion indicada. No se publican detalles de entrenamiento, datasets, tokens ni tecnicas de optimizacion porque no corresponde a un modelo propio.

## Capacidades

- Documentacion del brief ejecutado, el stack empleado y los puntos de fallo observados.
- Registro de la estructura del flujo de trabajo paso a paso, para seguir el video sin adivinar que pieza corresponde a cada etapa.
- Publicacion de notas, enlaces y fotogramas estaticos redistribuibles.
- Anclas legibles por maquina en `episode.json` (video, articulo complementario de DEV.to, serie).
- No incluye grafo de ComfyUI ejecutable ni entradas/salidas declaradas.
- No ofrece generacion de texto, codigo, vision, tool calling ni agentes: no es un modelo.

## Casos de uso

- Reconstruccion del pipeline de edicion de imagen: un desarrollador puede seguir el walkthrough y reconstruir en su propia instancia de ComfyUI el flujo que corrige el pixel shift, ajustando rutas de modelos y versiones de nodos.
- Diagnostico de desplazamiento de pixeles: las notas de problemas conocidos sirven como atajo para identificar por que una edicion no permanece en la posicion esperada.
- Referencia de compatibilidad de versiones: el repositorio advierte de que la deriva de versiones es la explicacion por defecto cuando una reconstruccion se comporta distinto, util para depurar entornos.
- Formacion y divulgacion: el material complementario (video en Bilibili y YouTube, articulo en DEV.to) sirve para explicar el uso de Qwen Image Edit Plus en ComfyUI.
- Punto de partida para experimentos propios: los fotogramas y ajustes registrados permiten comparar resultados al reproducir el episodio con distinto hardware.
- Catalogacion de recursos de la serie AI-KSK: el `episode.json` facilita enlazar el episodio 76 con el resto de la serie de forma programatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica expresamente que no publica ningun benchmark de tiempo de reloj (wall-clock) porque el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload, y una cifra sin esos parametros carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se redistribuyen pesos ni grafo).
- GPU recomendadas: no disponible; el autor senala que cualquier resultado mostrado en el walkthrough depende del hardware y de las versiones.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no aplica al repositorio; para reproducir el episodio se usa una instalacion de ComfyUI con los nodos personalizados mostrados en el video.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no tiene alternativas comparables en terminos de parametros, contexto o rendimiento. Como referencia del ecosistema, el propio episodio emplea Qwen Image Edit Plus y nodos personalizados de ComfyUI, pero no se aportan datos comparativos.

| Criterio | Este repositorio | Modelo de imagen tipico | Modelo de texto tipico |
|---|---|---|---|
| Naturaleza | Notas y fotogramas | Pesos entrenados | Pesos entrenados |
| Parametros | no disponible | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | Apache-2.0 (contenidos) | variable | variable |
| Ejecutable | No | Si | Si |

## Limitaciones y advertencias

- No es un modelo: no puede ejecutarse, evaluarse ni compararse en terminos de arquitectura o rendimiento.
- No se distribuye grafo de ComfyUI, por lo que la pagina no se puede ejecutar ni comparar con un entorno local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de modelos y nodos; la deriva de versiones es la causa por defecto de discrepancias.
- Las direcciones de video, drive y espejos se mantienen de forma dinamica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por otro episodio.
- La licencia Apache-2.0 cubre solo los contenidos del repositorio (notas y fotogramas); los modelos y herramientas discutidos son releases de terceros bajo sus propios terminos.
- El repositorio incluye un enlace de afiliado a la plataforma 88API con divulgacion de comision; no afecta al contenido tecnico pero conviene tenerlo en cuenta.
- No hay pesos, checkpoints ni nombres de fichero de modelo embebidos, ya que no se empaqueta ningun grafo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-76-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV13EnqztEXd/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=-CNYWUfqGWA
- Articulo complementario en DEV.to: https://dev.to/ai-ksk/qwen-image-edit-plus-fixing-pixel-shift-so-edits-stay-where-you-put-them-1kp8
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
