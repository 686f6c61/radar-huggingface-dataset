# AI-KSK/ksk-video-11-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-11-comfyui-workflows` no es un modelo de IA, sino un repositorio de documentacion que recoge las notas del episodio 11 de la serie AI-KSK, titulado "FusionX Phantom plus VACE: eight-step reference fidelity with pose guidance". El repositorio contiene el registro escrito de un flujo de trabajo de generacion de video con ComfyUI construido sobre modelos de terceros (FusionX Phantom y VACE), junto con los ajustes empleados, los puntos de fallo encontrados y algunos fotogramas fijos del resultado.

El autor, AI-KSK, declara explicitamente que no ha entrenado los modelos subyacentes, no redistribuye sus pesos y no reclama autoria sobre ellos. Lo que aporta el repositorio es la documentacion del experimento: que stack se uso, como se cableo el pipeline y donde dejo de funcionar. No se incluye ningun grafo de ComfyUI ejecutable; la construccion nodo a nodo se muestra en el video tutorial.

Por su naturaleza, el repositorio resulta relevante para quienes siguen la serie o quieren reproducir el experimento de fidelidad de referencia con guiado de pose en ocho pasos, pero no debe confundirse con un modelo descargable ni con un paquete de workflows listo para ejecutar. Su licencia Apache-2.0 cubre unicamente las notas y los fotogramas publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene un modelo; documenta un pipeline de ComfyUI sobre modelos de terceros) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (idiomas de la documentacion y de los tutoriales) |
| Licencia | apache-2.0 (contenidos del repositorio: notas y fotogramas) |
| Formato de pesos | no disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

El repositorio no describe ni entrena ningun modelo. Documenta un flujo de generacion de video en ComfyUI que combina dos componentes de terceros citados en el titulo: FusionX Phantom y VACE, con guiado de pose y un esquema de ocho pasos orientado a fidelidad de referencia. No se aportan detalles sobre la arquitectura interna de esos modelos, sus datos de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion que el episodio pretende evaluar es la combinacion de ambos componentes para mantener fidelidad a una referencia visual mientras se controla la pose en solo ocho pasos de muestreo. El repositorio no incluye el grafo de ComfyUI ni los checkpoints; remite al walkthrough en video para ver el cableado nodo a nodo y advierte de que cualquier comportamiento observado depende del hardware y de las versiones de los nodos personalizados.

## Capacidades

- El repositorio no expone capacidades de un modelo: no hay inferencia, generacion de texto, codigo ni matematicas asociadas a este ID.
- Documenta un experimento de generacion de video con guiado de pose y fidelidad de referencia sobre ComfyUI.
- No soporta tool calling ni function calling (no es un modelo).
- No soporta agentes ni razonamiento multi-paso (no es un modelo).
- Contenido multilingue en la documentacion: ingles y chino (tutoriales en Bilibili y YouTube).
- No incluye modo thinking, vision ni audio como capacidades propias.

## Casos de uso

- Reproduccion del experimento: un desarrollador que quiera reconstruir el pipeline de FusionX Phantom mas VACE puede seguir el walkthrough y usar las notas del repositorio como referencia de ajustes y puntos de fallo.
- Estudio de fidelidad de referencia en video: el episodio documenta un esquema de ocho pasos con guiado de pose, util para comparar tecnicas de muestreo rapido en generacion de video.
- Aprendizaje de ComfyUI: las notas y los fotogramas sirven como material didactico para entender como se cablea un pipeline de video con nodos personalizados.
- Diagnostico de problemas: la seccion de "known issues" ayuda a anticipar fallos por deriva de versiones de nodos o por rutas de modelos mal configuradas.
- Referencia para documentar experimentos: el formato de registro (brief, stack, fallos, fotogramas) puede servir de plantilla para publicar pruebas propias con modelos abiertos.
- Seguimiento de la serie AI-KSK: lectores interesados en los episodios previos o posteriores pueden usar `episode.json` para localizar los anclajes de la serie.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El repositorio indica explicitamente que no publica ningun benchmark de tiempo de reloj, ya que el tiempo de ejecucion depende de la GPU, la resolucion, el numero de pasos y la configuracion de offload, y una cifra sin esos parametros carece de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no incluye modelo ni grafo ejecutable).
- GPU recomendadas: no disponible; el autor senala que el rendimiento depende de la GPU empleada, sin especificar modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI con los nodos personalizados mostrados en el walkthrough; no se documentan vLLM, llama.cpp, Ollama ni TGI porque no aplica a un repositorio de notas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo y no tiene alternativas equivalentes en la misma categoria; los modelos que menciona (FusionX Phantom y VACE) son componentes de terceros que no se describen con suficiente detalle en la informacion proporcionada como para establecer una comparativa tecnica.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, no se puede descargar para inferencia y no ofrece ninguna capacidad de generacion por si mismo.
- No incluye grafo de ComfyUI ejecutable; la pagina no se puede ejecutar ni comparar con una instalacion local.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de los nodos personalizados; la deriva de versiones es la explicacion por defecto si una reconstruccion se comporta de forma distinta.
- Las direcciones de video, discos y espejos se mantienen de forma dinamica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- La licencia Apache-2.0 cubre solo las notas y los fotogramas del repositorio; los modelos y herramientas de terceros se rigen por sus propios terminos y el autor no redistribuye pesos ni reclama autoria sobre ellos.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; conviene tenerlo en cuenta al evaluar el contenido.
- No se aportan datos de sesgos, alucinacion ni limitaciones de contexto o idioma porque no aplica a un repositorio de documentacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-11-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1LtM2zFEQ7/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=IQCbKCSK6zo
- Companero escrito en DEV.to: https://dev.to/ai-ksk/fusionx-phantom-plus-vace-eight-step-reference-fidelity-with-pose-guidance-4c3n
- Plataforma de API opcional (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
