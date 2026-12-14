# AI-KSK/ksk-video-116-comfyui-workflows

## Resumen

Este repositorio, `AI-KSK/ksk-video-116-comfyui-workflows`, no es un modelo de inteligencia artificial sino la documentacion escrita del episodio 116 de la serie AI-KSK, titulado "FFGO: tiled first frames unlock Wan 2.2 multi-image consistency". El autor, AI-KSK, publica aqui las notas del episodio, enlaces y fotogramas fijos resultantes del experimento, sin redistribuir pesos ni grafos ejecutables de ComfyUI.

El contenido gira en torno a un flujo de trabajo con modelos de video e imagen de terceros (Wan 2.2 y nodos personalizados de ComfyUI) para conseguir consistencia multi-imagen mediante primeros fotogramas en mosaico (tiled). El repositorio actua como companero de lectura de un walkthrough en video disponible en Bilibili, YouTube y DEV.to.

Es relevante para desarrolladores que siguen la serie AI-KSK y quieren reproducir el experimento en su propia instancia de ComfyUI, pero conviene tener claro que no contiene un modelo entrenado ni un grafo ejecutable: solo documentacion y fotogramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de documentacion, no de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado. Segun la model card, el episodio trabaja sobre modelos abiertos de terceros (Wan 2.2 y nodos personalizados de ComfyUI) que AI-KSK no ha entrenado ni redistribuye, y sobre los que no reclama autoria. Lo que anade el repositorio es el registro del proceso: que stack se uso, como se cableo el pipeline y donde dejo de funcionar.

El contenido del repositorio se limita a `README.md` (registro del episodio y orden de lectura), `episode.json` (anclas legibles por maquina con video, companero en DEV y serie) y fotogramas fijos redistribuibles. No se incluye ningun grafo de ComfyUI, y la model card indica explicitamente que el montaje ejecutable se muestra en el walkthrough.

## Capacidades

- No es un modelo generativo: no genera texto, codigo, imagenes ni video por si mismo.
- Documenta un flujo de trabajo de generacion de video con consistencia multi-imagen usando primeros fotogramas en mosaico sobre Wan 2.2.
- Publica notas del episodio, enlaces y fotogramas fijos resultantes del experimento.
- Incluye `episode.json` con anclas legibles por maquina (video, companero DEV, serie).
- No incluye grafo ejecutable de ComfyUI ni pesos de modelos.
- No soporta tool calling, agentes ni razonamiento multi-paso (no aplica).

## Casos de uso

- Reproducir el experimento en ComfyUI: seguir el walkthrough en video y reconstruir el pipeline en una instancia local propia, ajustando rutas de modelos y versiones de nodos, ya que el repositorio no distribuye el grafo.
- Aprender tecnicas de consistencia multi-imagen: usar las notas del episodio para entender como los primeros fotogramas en mosaico (tiled) mejoran la coherencia entre imagenes en Wan 2.2.
- Consultar puntos de fallo conocidos: aprovechar la seccion de problemas conocidos como atajo antes de invertir tiempo en reconstruir el pipeline, evitando los errores documentados.
- Seguir la serie AI-KSK: usar `episode.json` para enlazar el episodio con el video, el companero en DEV y el resto de la serie de forma automatizada.
- Referencia para documentar experimentos propios: tomar la estructura del repositorio (notas, enlaces, fotogramas, sin redistribuir pesos) como plantilla para registrar experimentos con modelos de terceros.
- Formacion y divulgacion en castellano o chino: los materiales estan en ingles y chino, con walkthrough en Bilibili (chino) y YouTube, utiles para talleres sobre ComfyUI y video generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de tiempo de reloj en el repositorio, y que el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload, por lo que un numero sin esos parametros careceria de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo de terceros (Wan 2.2) y de la configuracion del pipeline, no del repositorio.
- GPU recomendadas: no disponible; la model card senala que el resultado depende de la GPU, la resolucion, el numero de pasos y el offload.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con nodos personalizados, segun el walkthrough; el repositorio no incluye grafo ejecutable.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo, por lo que no hay comparativa directa con modelos de la misma categoria. Como referencia del ecosistema, el flujo documentado se apoya en Wan 2.2 (modelo de video de terceros) y en ComfyUI (interfaz de nodos), pero la informacion proporcionada no incluye datos comparativos de rendimiento ni especificaciones de esos modelos.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, arquitectura ni capacidad de inferencia propia.
- No incluye grafo de ComfyUI ejecutable, por lo que no se puede ejecutar ni comparar con un montaje local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de modelos y nodos; la model card advierte que la deriva de versiones es la explicacion por defecto cuando una reconstruccion se comporta distinto.
- Las direcciones de video, drive y espejos se mantienen de forma dinamica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por otro episodio.
- La licencia Apache-2.0 cubre solo el contenido del repositorio (notas y fotogramas fijos); los modelos y herramientas de terceros discutidos se rigen por sus propios terminos y no se redistribuyen.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; conviene tenerlo en cuenta al evaluar el contenido.
- Riesgo de alucinacion y sesgos: no aplica al no ser un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-116-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV12NUKBUEYB/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=0rQ7gmdS5Qs
- Companero escrito en DEV.to: https://dev.to/ai-ksk/ffgo-tiled-first-frames-unlock-wan-22-multi-image-consistency-1la
- Plataforma de API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
