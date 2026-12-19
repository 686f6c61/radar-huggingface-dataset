# AI-KSK/ksk-video-4-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-4-comfyui-workflows` no es un modelo de IA, sino un repositorio documental publicado por AI-KSK que recoge las notas del episodio 4 de su serie sobre generacion de video con modelos abiertos. El episodio, titulado "Phantom 14B on Wan 2.1: subject reference, AccVideo, and GGUF native VACE", documenta un flujo de trabajo en ComfyUI que combina modelos de terceros (Phantom 14B, Wan 2.1, AccVideo y VACE en formato GGUF) para generacion y edicion de video con referencia de sujeto.

El repositorio no distribuye pesos, grafos de ComfyUI ejecutables ni codigo de inferencia: contiene unicamente el `README.md` con las notas del episodio, un fichero `episode.json` con anclas legibles por maquina (video, companion en DEV.to, serie) y fotogramas fijos que el autor pudo redistribuir. La licencia Apache-2.0 aplica solo a esos contenidos documentales, no a los modelos de terceros mencionados.

Su relevancia es acotada: sirve como companion escrito de un walkthrough en video (Bilibili y YouTube) para desarrolladores que quieran reconstruir el pipeline por su cuenta, pero no es un artefacto desplegable ni una ficha tecnica de un modelo. Cualquier evaluacion de capacidades, rendimiento o requisitos de hardware debe hacerse sobre los modelos subyacentes (Phantom 14B, Wan 2.1, AccVideo, VACE), no sobre este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio documental, no es un modelo) |
| Parametros totales | No disponible (el titulo menciona "Phantom 14B", pero el repositorio no distribuye pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el titulo menciona "GGUF native VACE" como parte del stack probado) |
| Idiomas soportados | Ingles y chino (idiomas de la documentacion y del walkthrough) |
| Licencia | Apache-2.0 para los contenidos del repositorio; los modelos de terceros se rigen por sus propias licencias |
| Formato de pesos | No aplica (no se redistribuyen pesos; solo `README.md`, `episode.json` y fotogramas fijos) |

## Arquitectura y entrenamiento

No aplica. El repositorio no contiene ningun modelo entrenado ni codigo de entrenamiento. Segun la model card, AI-KSK no entreno los modelos utilizados, no redistribuye sus pesos y no reclama autoria sobre ellos. Lo unico que anade el repositorio es el registro del episodio: que stack se uso, como se cableo el pipeline en ComfyUI y en que puntos fallo.

El stack mencionado en el titulo del episodio incluye Phantom 14B, Wan 2.1, AccVideo y VACE en formato GGUF nativo, todos ellos releases de terceros. No se proporciona informacion sobre arquitectura interna, datos de entrenamiento, tokens vistos, tecnicas de alineacion (RLHF/DPO) ni innovaciones tecnicas de esos modelos en la informacion disponible.

## Capacidades

- El repositorio en si no tiene capacidades de inferencia: no es ejecutable, no declara entradas ni salidas y no incluye grafo de ComfyUI.
- Documenta un flujo de generacion y edicion de video con referencia de sujeto (subject reference) sobre Wan 2.1 usando Phantom 14B.
- Documenta el uso de AccVideo dentro del pipeline.
- Documenta el uso de VACE en formato GGUF nativo.
- Publica notas del episodio, enlaces y fotogramas fijos como material de referencia.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No hay capacidades multilingues del modelo que evaluar; la documentacion esta en ingles y el walkthrough principal en chino.

## Casos de uso

- Reconstruccion del pipeline en ComfyUI: un desarrollador que quiera reproducir el flujo del episodio (Phantom 14B + Wan 2.1 + AccVideo + VACE GGUF) puede seguir el walkthrough en video usando este repositorio como indice de pasos y anclas.
- Estudio de fallos conocidos en stacks de video abiertos: la model card recoge explicitamente los puntos donde el pipeline dejo de funcionar, lo que sirve para anticipar problemas de version drift en nodos personalizados de ComfyUI.
- Referencia para integracion de VACE en GGUF: el episodio documenta el uso de VACE en formato GGUF nativo, util para quien quiera evitar checkpoints en precision completa en GPUs con VRAM limitada.
- Evaluacion de subject reference en generacion de video: las notas y fotogramas fijos permiten comparar cualitativamente el resultado de la referencia de sujeto con Phantom 14B sobre Wan 2.1.
- Punto de partida para tutoriales o formacion: el material sirve como base para articulos o sesiones practicas sobre pipelines de video en ComfyUI, citando el walkthrough original.
- Localizacion de recursos externos: `episode.json` expone anclas legibles por maquina (video, companion en DEV.to, serie) utiles para indexar o enlazar el episodio desde otras herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de wall-clock con el repositorio, y que el tiempo de ejecucion depende de GPU, resolucion, numero de pasos y ajustes de offload, por lo que un numero sin esos parametros seria carente de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el repositorio. Depende de los modelos de terceros del stack (Phantom 14B, Wan 2.1, AccVideo, VACE GGUF), no documentados aqui.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el uso de VACE en GGUF sugiere que el autor buscaba reducir huella de memoria, pero no se aportan cifras.
- Opciones de despliegue: ComfyUI con nodos personalizados, segun el walkthrough. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline de video de este tipo).
- Latencia y throughput estimados: no disponible. La model card descarta publicar cifras sin parametros de GPU, resolucion, pasos y offload.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo, por lo que no hay comparativa directa con alternativas de la misma categoria. Los modelos subyacentes del stack (Phantom 14B, Wan 2.1, AccVideo, VACE) son releases de terceros cuyas fichas tecnicas corresponden a sus propios repositorios, no a este.

## Limitaciones y advertencias

- No es un modelo ni un grafo ejecutable: no se puede ejecutar ni comparar con un setup local.
- No redistribuye pesos de los modelos de terceros; cualquier uso de Phantom 14B, Wan 2.1, AccVideo o VACE queda sujeto a las licencias de sus autores.
- La licencia Apache-2.0 cubre solo las notas y fotogramas fijos del repositorio, no los modelos ni nodos personalizados de ComfyUI mencionados.
- Todo lo mostrado en el walkthrough depende del hardware y de las versiones de nodos y modelos; la model card advierte de que el version drift es la explicacion por defecto cuando una reconstruccion se comporta distinto.
- Las direcciones de video, drive y espejos se mantienen de forma dinamica y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- No hay datos de sesgos, alucinacion, contexto o idioma del modelo que evaluar, porque el repositorio no contiene un modelo.
- El repositorio incluye un enlace de afiliado a una plataforma de API (88API) con declaracion de comision; debe tratarse como contenido promocional, no como recomendacion tecnica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-4-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1NW7GzTEqi/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=LKmilBMNL7M
- Companion escrito en DEV.to: https://dev.to/ai-ksk/phantom-14b-on-wan-21-subject-reference-accvideo-and-gguf-native-vace-3nh8
- Plataforma de API enlazada como afiliado (88API): https://88api.ai/sign-up?aff=usx3
