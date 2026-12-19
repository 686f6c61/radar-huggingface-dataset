# AI-KSK/ksk-video-32-comfyui-workflows

## Resumen

AI-KSK/ksk-video-32-comfyui-workflows no es un modelo de IA, sino un repositorio de documentacion publicado por AI-KSK que recoge las notas del episodio 32 de su serie sobre generacion de video e imagen con ComfyUI. El episodio se titula "Radial Sage Attention plus EasyCache: another 20-25% off Wan 2.1" y documenta una prueba de extremo a extremo de ese stack sobre modelos abiertos de terceros, en concreto Wan 2.1.

El repositorio no redistribuye pesos, grafos de ComfyUI ni un build ejecutable: solo incluye notas, enlaces y fotogramas fijos, con la intencion de servir de companero escrito de un walkthrough en video. Por tanto, no hay arquitectura, parametros, contexto ni benchmarks que evaluar como modelo.

Su relevancia es documental: registra ajustes, puntos de fallo y resultados observados al combinar Radial Sage Attention con EasyCache sobre Wan 2.1, una combinacion que el autor reporta como un ahorro adicional del 20-25% en tiempo de ejecucion. Es util para quien quiera reproducir el flujo, pero no constituye un artefacto desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; repositorio de notas sobre Wan 2.1 y nodos de ComfyUI) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (idiomas de la documentacion) |
| Licencia | Apache-2.0 (contenidos del repositorio: notas y fotogramas) |
| Formato de pesos | no disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado. Segun la model card, el episodio trabaja sobre modelos abiertos de terceros y nodos personalizados de ComfyUI que AI-KSK no entrena, no redistribuye y sobre los que no reclama autoria. El stack concreto mencionado en el titulo es Radial Sage Attention combinado con EasyCache sobre Wan 2.1, con el objetivo de reducir el coste de inferencia de video.

La model card indica explicitamente que no se incrustan nombres de ficheros de pesos porque no se incluye ningun grafo, y que los checkpoints y paquetes de nodos son los que aparecen en pantalla en el walkthrough. Tampoco se publica ningun benchmark de tiempo real: el autor senala que el tiempo de ejecucion depende de GPU, resolucion, numero de pasos y ajustes de offload, y que un numero sin esos parametros carece de sentido.

## Capacidades

- Documentacion del brief ejecutado en el episodio 32 y del stack nombrado en el titulo.
- Registro de los puntos donde el pipeline fallo, en lugar de una demo depurada.
- Publicacion de notas, enlaces y fotogramas fijos que pueden redistribuirse.
- Fichero `episode.json` con anclas legibles por maquina (video, companero en DEV, serie).
- No incluye grafo ejecutable, entradas/salidas declaradas ni pesos.
- No soporta tool calling, agentes, vision ni capacidades de modelo: no es un modelo.

## Casos de uso

- Reproduccion del flujo de video con ComfyUI: seguir el walkthrough en video para reconstruir el pipeline de Wan 2.1 con Radial Sage Attention y EasyCache en una instancia propia de ComfyUI, ajustando rutas de modelos y versiones de nodos.
- Diagnostico de fallos en pipelines de video: consultar la seccion de problemas conocidos antes de invertir tiempo en depurar un montaje propio, ya que el repositorio documenta donde se rompio el run original.
- Referencia de ahorro de computo: usar la cifra reportada del 20-25% de reduccion adicional al combinar Radial Sage Attention con EasyCache como punto de partida para medir el impacto en un entorno propio con GPU, resolucion y pasos concretos.
- Formacion y divulgacion: emplear las notas y fotogramas como material de acompanamiento en talleres o articulos sobre generacion de video abierta con ComfyUI.
- Trazabilidad de versiones: utilizar el registro del stack mostrado en pantalla para identificar que checkpoints y paquetes de nodos se usaron, y tratar la deriva de versiones como explicacion por defecto cuando una reconstruccion se comporte distinto.
- Lectura sin video: seguir el episodio en formato escrito cuando no se pueda ver el walkthrough en Bilibili, usando la tabla de activos del repositorio como orden de lectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que no se publica ningun benchmark de tiempo real y que el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload. La unica cifra reportada es la del titulo: un ahorro adicional del 20-25% sobre Wan 2.1 al combinar Radial Sage Attention con EasyCache, sin parametros de medicion asociados.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende del checkpoint de Wan 2.1, la resolucion, el numero de pasos y el offload, ninguno de los cuales se concreta en el repositorio.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con los nodos personalizados mostrados en el walkthrough; no se distribuye grafo ejecutable.
- Latencia y throughput: no disponible; la model card descarta publicar numeros sin los parametros de ejecucion.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo y no hay alternativas equivalentes de la misma categoria que comparar en parametros, contexto, rendimiento o licencia. Como referencia del stack subyacente, el episodio trabaja sobre Wan 2.1, un modelo de generacion de video de terceros cuyas especificaciones no se detallan en esta informacion.

## Limitaciones y advertencias

- No se distribuye ningun grafo, por lo que la pagina no se puede ejecutar ni comparar con un montaje local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de ComfyUI y de los nodos; la deriva de versiones es la explicacion por defecto ante comportamientos distintos.
- Las direcciones de video, disco y espejos se mantienen de forma dinamica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- La licencia Apache-2.0 cubre solo los contenidos del repositorio (notas y fotogramas); los modelos y herramientas discutidos son releases de terceros bajo sus propios terminos.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; conviene tenerlo en cuenta al evaluar su neutralidad.
- No hay pesos, arquitectura ni datos de entrenamiento que auditar, por lo que no procede evaluar sesgos, alucinacion o limites de contexto del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-32-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1vmgGzNEKG/
- Companero escrito en DEV.to: https://dev.to/ai-ksk/radial-sage-attention-plus-easycache-another-20-25-off-wan-21-59b6
- Plataforma de API mencionada (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
