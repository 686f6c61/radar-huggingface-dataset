# AI-KSK/ksk-video-218-comfyui-workflows

## Resumen

AI-KSK/ksk-video-218-comfyui-workflows no es un modelo de inteligencia artificial, sino un repositorio documental publicado en Hugging Face por el autor AI-KSK. Contiene las notas escritas y los fotogramas supervivientes del episodio 218 de la serie AI-KSK, titulado "Abliterated Gemma 4 and GPT-OSS 120B on Ollama: how GPU offload layers decide what fits". El repositorio no redistribuye pesos de ningun modelo ni grafos ejecutables de ComfyUI; su funcion es servir de acompanamiento escrito al video del episodio.

El material se centra en un stack de video e imagen open source en el que se prueban modelos de terceros (Gemma 4 abliterated y GPT-OSS 120B) ejecutados sobre Ollama, con enfasis en como el numero de capas descargadas a GPU (offload) determina que cabe en memoria. El repositorio incluye unicamente `README.md` y `episode.json` con anclas legibles por maquina (video, companion en DEV.to y serie). La licencia del contenido propio es Apache-2.0, con etiquetas `comfyui`, `ai-video` y `episode-notes`, e idiomas en y zh.

Es relevante para desarrolladores que quieran reproducir o entender el flujo del episodio, pero no debe confundirse con un checkpoint, un LoRA ni un paquete de workflows descargable: cualquier intento de uso como modelo fallara porque no contiene artefactos de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio documental (notas y fotogramas), no es un modelo |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible (no es MoE ni modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh (idiomas de la documentacion del repositorio) |
| Licencia | apache-2.0 (contenido propio: notas y fotogramas) |
| Formato de pesos | No disponible: no se distribuyen pesos |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento asociado a este repositorio. Se trata de un artefacto de documentacion que registra un episodio de video: el brief ejecutado, el stack utilizado (ComfyUI con nodos personalizados, Ollama como runtime de inferencia y modelos de terceros como Gemma 4 abliterated y GPT-OSS 120B) y los puntos donde el pipeline fallo. El autor declara explicitamente que no entreno los modelos discutidos, que no redistribuye sus pesos y que no reclama autoria sobre ellos.

El unico contenido tecnico propio son las notas y los fotogramas, junto con `episode.json`, que contiene anclas legibles por maquina hacia el video, el companion en DEV.to y la serie. No hay grafos de ComfyUI empaquetados, ni configuraciones de nodos, ni ficheros de pesos, ni scripts ejecutables. El repositorio tampoco publica benchmarks de tiempo de reloj, argumentando que el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload, y que un numero sin esos parametros carece de sentido.

## Capacidades

- Documentacion del episodio 218 de la serie AI-KSK con el brief ejecutado y el stack empleado.
- Registro de puntos de fallo y problemas conocidos del pipeline mostrado en el video.
- Anclas legibles por maquina en `episode.json` para localizar video, companion y serie.
- Publicacion de fotogramas supervivientes del run, sin redistribuir el grafo de ComfyUI.
- No incluye generacion de texto, codigo, vision, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues propias: no es un modelo.

## Casos de uso

- Seguimiento del episodio en video: el repositorio sirve como indice escrito para localizar el brief, el stack y los fotogramas clave mientras se ve el walkthrough, evitando tener que rebobinar el video para identificar cada paso.
- Reproduccion manual del pipeline en ComfyUI: un desarrollador puede leer las notas y reconstruir por su cuenta los nodos y modelos mostrados, ajustando rutas de modelos y versiones de nodos, dado que el grafo no se distribuye.
- Diagnostico de problemas de offload en Ollama: las notas documentan donde fallo el run con Gemma 4 abliterated y GPT-OSS 120B, por lo que sirven como lista de comprobacion previa al despliegue de modelos grandes en GPU con memoria limitada.
- Referencia para documentar experimentos propios: el formato de notas mas `episode.json` con anclas es un plantilla util para registrar runs de video generativo con trazabilidad de versiones y fallos.
- Comparacion de comportamiento entre versiones: al advertir el autor que la deriva de versiones es la explicacion por defecto ante diferencias de rebuild, el repositorio ayuda a fijar expectativas al actualizar ComfyUI o nodos personalizados.
- Punto de entrada a recursos relacionados: el enlace al companion en DEV.to permite profundizar en el analisis escrito del episodio sin depender del video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio repositorio declara que no publica benchmarks de tiempo de reloj porque el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload, y que un numero sin esos parametros no seria significativo.

## Requisitos de hardware

- No aplica al repositorio en si: solo contiene `README.md` y `episode.json`, con un peso despreciable y sin requisitos de GPU para su consulta.
- Para reproducir el pipeline del episodio (ComfyUI + Ollama + Gemma 4 abliterated + GPT-OSS 120B) se necesita hardware capaz de ejecutar modelos de gran tamano; el repositorio no especifica VRAM concreta ni GPU recomendadas.
- El titulo del episodio indica que el numero de capas descargadas a GPU (offload) es el factor determinante de que cabe en memoria, por lo que el requisito real dependera del modelo, la cuantizacion y el ajuste de offload elegidos en el walkthrough.
- Opciones de despliegue mencionadas en el episodio: ComfyUI con nodos personalizados y Ollama como runtime de inferencia. No se documentan vLLM, llama.cpp, TGI ni otros backends en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo y no tiene alternativas equivalentes en la misma categoria; los modelos mencionados en el episodio (Gemma 4 abliterated y GPT-OSS 120B) son releases de terceros con sus propias fichas y licencias, y no se comparan aqui con datos propios.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, grafo ejecutable ni configuracion de inferencia; no puede usarse para generar nada.
- El repositorio no se puede ejecutar ni comparar con un setup local, ya que no distribuye el grafo de ComfyUI.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de ComfyUI, nodos y modelos; la deriva de versiones es la explicacion por defecto ante diferencias de rebuild.
- Las direcciones de video, drive y espejos se mantienen de forma dinamica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- La licencia Apache-2.0 cubre solo el contenido propio del repositorio (notas y fotogramas); los modelos y herramientas discutidos son releases de terceros bajo sus propios terminos.
- El README incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; debe tratarse como contenido promocional, no como recomendacion tecnica.
- No hay datos de sesgos, alucinacion ni limitaciones de contexto o idioma porque no hay modelo subyacente que evaluar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-218-comfyui-workflows
- Companion escrito en DEV.to: https://dev.to/ai-ksk/abliterated-gemma-4-and-gpt-oss-120b-on-ollama-how-gpu-offload-layers-decide-what-fits-5h7h
- Plataforma de API promocionada (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
