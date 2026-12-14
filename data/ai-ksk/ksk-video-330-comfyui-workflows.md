# AI-KSK/ksk-video-330-comfyui-workflows

## Resumen

AI-KSK/ksk-video-330-comfyui-workflows no es un modelo de IA, sino un repositorio de documentación correspondiente al episodio 330 de la serie AI-KSK, titulado "H3 Viggle Remake: Character Swap Without Masks, Original Camera Intact". El repositorio recoge las notas escritas, los enlaces y los fotogramas supervivientes de una prueba de extremo a extremo sobre un stack abierto de vídeo e imagen basado en ComfyUI y nodos personalizados de terceros.

El propósito del repositorio es servir de acompañamiento escrito a un tutorial en vídeo (Bilibili y DEV.to), documentando el brief ejecutado, el stack empleado, los puntos de fallo y los ajustes utilizados, en lugar de presentar una demo idealizada. No se redistribuye ningún grafo de ComfyUI ni pesos de modelos: el autor declara explícitamente que no entrena los modelos subyacentes ni reclama autoría sobre ellos.

Es relevante ahora porque documenta un flujo concreto de intercambio de personaje en vídeo sin máscaras manteniendo la cámara original, un caso de uso habitual en pipelines de generación de vídeo con IA, y porque expone de forma transparente las dependencias de versión y los fallos típicos de este tipo de stacks. La licencia del contenido del repositorio (notas y fotogramas) es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de documentación, no es un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 (contenido del repositorio: notas y fotogramas) |
| Formato de pesos | No disponible (no se redistribuyen pesos) |

## Arquitectura y entrenamiento

No aplica: este repositorio no contiene un modelo entrenado. Se trata de un registro documental de un episodio de la serie AI-KSK en el que se ejecuta un brief fijo ("H3 Viggle Remake: Character Swap Without Masks, Original Camera Intact") sobre un stack abierto de vídeo e imagen compuesto por ComfyUI y nodos personalizados de terceros.

El autor indica que no ha entrenado los modelos subyacentes, no redistribuye sus pesos y no reclama autoría sobre ellos. Lo que aporta el repositorio es el registro: qué stack se usó, cómo se cableó el pipeline y dónde dejó de funcionar. No se incluye ningún grafo de ComfyUI ejecutable; el build ejecutable se muestra en el walkthrough en vídeo. Los archivos distribuidos son `README.md` (registro del episodio y orden de lectura) y `episode.json` (anclas legibles por máquina: vídeo, companion en DEV y serie).

## Capacidades

- Documentación escrita de un episodio de la serie AI-KSK con el brief ejecutado, el stack empleado y los puntos de fallo.
- Registro de ajustes y fotogramas supervivientes del experimento.
- Enlaces al walkthrough en vídeo (Bilibili) y al companion escrito (DEV.to).
- Archivo `episode.json` con anclas legibles por máquina (vídeo, companion, serie).
- No incluye grafo de ComfyUI ejecutable ni pesos de modelos.
- No incluye vídeo de salida embebido; el run documentado está en el walkthrough enlazado.
- Idiomas de la documentación: inglés y chino.

## Casos de uso

- Seguimiento de tutoriales de ComfyUI: el repositorio sirve como companion escrito del walkthrough en vídeo, permitiendo al lector seguir el episodio sin adivinar qué pieza corresponde a cada paso del pipeline.
- Reconstrucción de pipelines de intercambio de personaje en vídeo: a partir de las notas y los fotogramas, un desarrollador puede reproducir en su propia instancia de ComfyUI el flujo de sustitución de personaje sin máscaras manteniendo la cámara original, ajustando rutas de modelos y versiones de nodos.
- Diagnóstico de fallos en stacks de vídeo con IA: los "known issues" documentados (dependencia de hardware y versión, direcciones de vídeo/espejo dinámicas) sirven como atajos para identificar problemas habituales antes de invertir tiempo en depurar.
- Referencia para documentación técnica de experimentos: el formato del repositorio (brief, stack, puntos de fallo, fotogramas supervivientes, `episode.json` con anclas) es un patrón reutilizable para publicar registros reproducibles de pruebas con modelos de terceros.
- Evaluación de dependencias de terceros: el repositorio deja explícito que los modelos y herramientas discutidos son releases de terceros bajo sus propios términos, útil para quien necesite trazar procedencia y licencias en un pipeline.
- Punto de entrada a la serie AI-KSK: el `episode.json` y los enlaces permiten localizar el vídeo, el companion y la serie completa para quien quiera explorar episodios relacionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se publica ningún benchmark de wall-clock con este repositorio, ya que el tiempo de ejecución depende de GPU, resolución, número de pasos y ajustes de offload, y un número sin esos parámetros carecería de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no distribuye grafo ni pesos; el consumo depende del stack de ComfyUI y de los modelos de terceros mostrados en el walkthrough).
- GPU recomendadas: no disponible en la información proporcionada; el autor señala que cualquier resultado mostrado en el walkthrough depende del hardware y de la versión.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: no aplica al repositorio (no es ejecutable). Para seguir el episodio se usa una build de ComfyUI con los nodos personalizados mostrados en el walkthrough.
- Latencia y throughput estimados: no disponibles; el autor descarta publicar cifras sin los parámetros de GPU, resolución, pasos y offload.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo de IA, sino documentación de un episodio de tutorial, por lo que no existe una categoría de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No se distribuye ningún grafo de ComfyUI, por lo que la página no se puede ejecutar ni comparar (diff) contra una configuración local.
- Todo lo mostrado en el walkthrough depende del hardware y de la versión; la deriva de versiones es la explicación por defecto cuando una reconstrucción se comporta de forma distinta.
- Las direcciones de vídeo, drive y espejo se mantienen dinámicamente y pueden cambiar; los enlaces ausentes se marcan en lugar de sustituirse por los de otro episodio.
- El repositorio no redistribuye pesos de modelos ni reclama autoría sobre los modelos y herramientas de terceros discutidos, que están bajo sus propios términos.
- La licencia Apache-2.0 aplica al contenido del repositorio (notas y fotogramas), no a los modelos de terceros referenciados.
- El vídeo de salida del run documentado no está embebido en el repositorio; solo se referencia en el walkthrough.
- El repositorio incluye una sección promocional con enlace de afiliado a una plataforma de API (88API), con divulgación de comisión por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-330-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1EBW36JEIA/
- Companion escrito en DEV.to: https://dev.to/ai-ksk/h3-viggle-remake-character-swap-without-masks-original-camera-intact-35bc
- Plataforma de API promocionada (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
