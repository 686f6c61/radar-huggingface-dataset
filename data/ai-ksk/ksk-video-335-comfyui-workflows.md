# AI-KSK/ksk-video-335-comfyui-workflows

## Resumen

Este repositorio de Hugging Face, publicado por AI-KSK, no contiene un modelo de IA entrenado, sino un paquete de flujos de trabajo (workflows) para ComfyUI que orquestan modelos de terceros. Concretamente, los grafos están construidos sobre MiniMax H3 (referencia-a-vídeo) y un LoRA denominado VBVR V2, y se presentan como un "benchmark de razonamiento de vídeo de 9 escenarios" correspondiente al episodio 335 de la serie AI-KSK. El repositorio incluye un único archivo JSON de workflow con 19 nodos, sin pesos redistribuidos.

El interés de este repositorio es práctico: documenta la configuración exacta de nodos, los archivos de pesos referenciados por nombre y las decisiones de cableado que el autor utilizó en una ejecución real. No es un modelo evaluable en términos de parámetros, contexto o licencia propia, y así debe interpretarse la ficha. La información disponible procede exclusivamente de la model card y de los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de workflows para ComfyUI); los grafos orquestan MiniMax H3 y un LoRA VBVR V2 |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los grafos referencian pesos int8, fp16 y fp32 de terceros) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | No disponible (el repositorio no incluye archivo de licencia; los modelos referenciados son de terceros bajo sus propios términos) |
| Formato de pesos | No redistribuye pesos; los grafos referencian archivos `.safetensors` de terceros por nombre exacto |

## Arquitectura y entrenamiento

No hay arquitectura de modelo que describir: el repositorio contiene un grafo de ComfyUI (`H3_VBVR_V2_video_reasoning_engine.json`) con 19 nodos. La composición declarada incluye dos `LoraLoaderModelOnly`, dos `VAELoader`, un `VAEDecodeAudio`, un `RandomNoise`, un `BasicGuider` y un `KSamplerSelect`. El autor indica que el grafo se conserva tal como se exportó, con el diseño original de nodos, y que todos los archivos corresponden a la versión realmente ejecutada.

Los grafos referencian por nombre exacto los siguientes archivos de pesos de terceros: `H3-Licon-VBVR-I2V-V2.safetensors`, `MiniMax-H3-FL2VA-int8-convrot.safetensors`, `lightx2v_8step_minimax_h3_fl2v.safetensors`, `minimax_h3_audio_vae_fp32.safetensors`, `minimax_h3_video_vae_fp16.safetensors` y `qwen3vl_32b_minimax_h3_int8_convrot.safetensors`. No se proporciona información sobre datos de entrenamiento, número de tokens, técnicas de alineación (RLHF/DPO) ni innovaciones técnicas, ya que AI-KSK no entrenó los modelos subyacentes.

## Capacidades

- Generación de vídeo a partir de una o más imágenes fijas (entrada declarada: una o varias imágenes; salida: la de los nodos terminales del grafo).
- Orquestación de un pipeline de referencia-a-vídeo con MiniMax H3 y un LoRA VBVR V2.
- Carga de adaptadores LoRA intercambiables sin recablear el grafo (dos nodos `LoraLoaderModelOnly`).
- Decodificación de audio y vídeo mediante VAEs separados (`VAEDecodeAudio`, dos `VAELoader`).
- Muestreo configurable con `KSamplerSelect` y `RandomNoise` (control de semilla para reproducir la ejecución registrada).
- Soporte de prompts en inglés y chino según los idiomas declarados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Reproducción de un pipeline de referencia-a-vídeo en ComfyUI: cargar el JSON, apuntar los loaders a los pesos locales y ejecutar una pasada para obtener el vídeo generado a partir de una imagen de referencia.
- Evaluación comparativa de configuraciones de LoRA: gracias a los dos nodos `LoraLoaderModelOnly`, se pueden intercambiar adaptadores (por ejemplo, VBVR V2 frente a otras variantes) sin rehacer el grafo, lo que facilita pruebas A/B de calidad de vídeo.
- Depuración por etapas de un grafo encadenado: el propio autor recomienda inspeccionar los nodos de previsualización intermedios y re-ejecutar solo la etapa que falla, en lugar de re-renderizar todo el pipeline.
- Integración en flujos de trabajo de estudio de vídeo generativo: el grafo sirve como plantilla base para producciones que combinan generación de vídeo y audio con VAEs separados.
- Benchmark de razonamiento de vídeo en nueve escenarios: el repositorio se presenta como referencia para reproducir las condiciones de una prueba concreta, útil para comparar resultados entre builds de ComfyUI y configuraciones de hardware.
- Documentación de fallos y ajustes: el repositorio conserva "las configuraciones incómodas" tal cual se ejecutaron, lo que lo convierte en una fuente de referencia para diagnosticar errores de carga de pesos por nombre de archivo.
- Punto de partida para portar el pipeline a otras plataformas: el autor enlaza copias ejecutables en RunningHub, lo que permite validar el grafo antes de montarlo en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no publica ninguna medición de tiempo de reloj con el repositorio, y que el rendimiento depende de la GPU, la resolución, el número de pasos y la configuración de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los grafos referencian pesos int8, fp16 y fp32 de terceros, pero no se indica el consumo total.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (build reciente) con los nodos personalizados nombrados dentro de los grafos; también existe una copia ejecutable en RunningHub.
- Latencia y throughput estimados: no disponible; el autor señala que cualquier cifra sin especificar GPU, resolución, pasos y offload carecería de sentido.
- Dependencias: los pesos deben resolverse por nombre exacto de archivo; si se renombran o se colocan en otra subcarpeta, hay que editar los loaders.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo con parámetros comparables, sino un paquete de workflows para ComfyUI; no se han proporcionado alternativas equivalentes en la información disponible.

## Limitaciones y advertencias

- No es un modelo entrenado por AI-KSK: los pesos son de terceros y no se redistribuyen; el repositorio solo aporta el cableado, los ajustes y el registro de lo que falló.
- Los grafos resuelven los pesos por nombre exacto de archivo; renombrar o mover los archivos rompe los loaders, de forma silenciosa o ruidosa según el nodo.
- Los resultados dependen del hardware y de la versión: un grafo que funciona en un build de ComfyUI puede fallar en otro sin cambiar el JSON.
- Licencia del repositorio no disponible (sin archivo de licencia); los modelos referenciados tienen sus propios términos, que deben revisarse antes de uso comercial.
- La model card incluye enlaces de afiliado y de referencia (RunningHub, 88API) con posible comisión para el autor; deben tratarse como contenido promocional.
- No hay datos de sesgos, alucinación ni limitaciones de contexto o idioma más allá de los idiomas declarados (en, zh).
- El repositorio no incrusta el vídeo de salida de la ejecución registrada; la evidencia está en tutoriales externos.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-335-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1Bk1czaEu7/
- Tutorial en YouTube: https://www.youtube.com/watch?v=OO9yf4yLgng
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2125173042782498818?inviteCode=rh-v1111
- Paquete en Quark Drive: https://pan.quark.cn/s/66f06f86fdeb
- Espejo del workflow en Civitai: https://civitai.com/models/3066008
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
