# Mamad8/Wan2.2-Latent-Upscaler

## Resumen
Wan2.2-Latent-Upscaler es un conjunto de dos redes pequenas de escalado (upscaling) de latentes de video disenadas para operar sobre los latentes limpios de Wan 2.2 (48 canales, tambien compatibles con MAGI-2) entre dos pasos de muestreo. Lo publica el usuario de Hugging Face Mamad8 como fine-tune del modelo LBH-123-AI/Wan-latent-Resizer, con licencia Apache 2.0 y un peso de repositorio de 0,1 GB.

El problema que resuelve es doble: mejorar la resolucion del video generado sin recalcular la difusion completa y hacerlo con un coste computacional minimo. El autor proporciona dos variantes: un upscaler de imagen que decodifica el latente, amplia los fotogramas y los vuelve a codificar (mejor calidad, 7 s para 5 s de video a 1280x720 en una RTX 5090), y un upscaler de latente que amplia directamente el latente (0,1 s en la misma GPU).

Es relevante para investigadores y desarrolladores que construyen pipelines de generacion de video con Wan 2.2 o MAGI-2 y necesitan escalar resolucion sin degradar el movimiento. Segun el autor, el upscaler de imagen v2 se acerca mas al video real HD que la alternativa de decodificar, aplicar bicubico y recodificar, y conserva mejor la nitidez del movimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de escalado sobre latentes de video; latente de 48 canales (Wan 2.2 / MAGI-2); detalle arquitectonico interno no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (opera sobre latentes de video, no sobre texto) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en safetensors (precision del archivo no indicada) |
| Idiomas soportados | no disponibles (modelo de video, sin componente de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Archivos distribuidos:

| Archivo | Funcionamiento | 5 s a 1280x720 en RTX 5090 |
|---|---|---|
| `wan2.2_picture_upscaler_v2_mamad8.safetensors` | Decodifica, amplia los fotogramas y codifica | 7 s |
| `wan2.2_latent_upscaler_v1_mamad8.safetensors` | Amplia el propio latente | 0,1 s |

## Arquitectura y entrenamiento
El modelo se compone de dos redes pequenas que actuan sobre latentes de 48 canales de Wan 2.2, tambien usados por MAGI-2, entre dos pasos de muestreo de un pipeline de difusion de video. La variante de imagen decodifica el latente a fotogramas, los amplia y los vuelve a codificar; la variante de latente amplia el latente directamente, sin pasar por el espacio de pixeles.

Ambas redes se entrenaron con videos reales del conjunto OpenVid-1M. La variante de latente parte de LBH-123-AI/Wan-latent-Resizer y se entrena adicionalmente sobre ese modelo base. No se dispone de informacion sobre el numero de tokens o fotogramas de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

## Capacidades
- Escalado (upscaling) de latentes de video de Wan 2.2 y MAGI-2 entre pasos de muestreo.
- Variante de imagen (picture upscaler): decodifica, amplia con mejora de calidad y recodifica; segun el autor es la opcion de mayor calidad.
- Variante de latente (latent upscaler): escalado directo del latente con coste minimo (0,1 s para 5 s de video a 1280x720 en RTX 5090).
- Mejora de la nitidez del movimiento: el autor reporta una nitidez de lo que se mueve de 0,98 para el upscaler de latente frente a 0,89 del resizer original de LBH, tomando el video HD real como 1.
- Integracion con ComfyUI mediante el nodo *Small Steps* de ComfyUI-MAGI2-Mamad (version 2.8.2 o superior).
- No es un modelo de generacion de texto ni soporta tool calling, agentes ni capacidades multilingues: es un componente auxiliar de pipeline de video.

## Casos de uso
- Escalado rapido de latentes en pipelines de difusion de video: insertar el upscaler de latente entre dos pasos de muestreo para obtener mayor resolucion efectiva de forma casi instantanea (0,1 s por 5 s de video en RTX 5090).
- Generacion de video a 1280x720 con Wan 2.2: usar el upscaler de imagen v2 para ampliar fotogramas con calidad cercana al HD real antes de la decodificacion final.
- Prototipado de flujos en ComfyUI: integrar cualquiera de las dos variantes en el nodo Small Steps de ComfyUI-MAGI2-Mamad para comparar calidad y coste entre upscaling de imagen y de latente.
- Iteracion rapida con baja fidelidad: emplear el upscaler de latente durante exploracion y cambiar al de imagen solo en la generacion final para ahorrar tiempo de GPU.
- Investigacion sobre escalado en espacio latente: usar la variante de latente como punto de partida (es un fine-tune de LBH-123-AI/Wan-latent-Resizer) para experimentos propios con OpenVid-1M.
- Renderizado de clips con movimiento rapido: el upscaler de imagen v2 mantiene la nitidez del movimiento (0,83 frente a 0,77 de la alternativa bicubica) con mejor fidelidad global (33,8 dB).
- Postproduccion ligera en entornos de recursos limitados: el peso de repositorio de 0,1 GB permite anadir las dos redes a estaciones de trabajo modestas frente al coste de recalcular la difusion a mayor resolucion.

## Benchmarks y rendimiento
El autor publica una comparativa de escalado a 1,33x en clips con movimiento rapido frente al video HD real, en relacion senal-ruido (dB) y nitidez de lo que se mueve (video real = 1):

| Metodo | dB | Nitidez de lo que se mueve |
|---|---|---|
| Resizer original de LBH | 24 | 0,89 |
| Latent upscaler | 27 | 0,98 |
| Decodificar, bicubico, codificar | 33,6 | 0,77 |
| Picture upscaler v1 | 33,6 | 0,89 |
| Picture upscaler v2 | 33,8 | 0,83 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el peso de repositorio es de 0,1 GB, pero el consumo real depende del pipeline Wan 2.2 completo y de la resolucion de los fotogramas.
- GPU recomendadas: el autor reporta tiempos medidos en una RTX 5090 (7 s para el upscaler de imagen y 0,1 s para el de latente en clips de 5 s a 1280x720).
- Cabe en GPU consumer: si, segun la medicion del autor en RTX 5090; no hay datos para tarjetas de gama inferior.
- Opciones de despliegue: ComfyUI con ComfyUI-MAGI2-Mamad (Small Steps, version 2.8.2 o superior); el upscaler de imagen v2 ya esta incluido en el nodo. El upscaler de latente se coloca en `ComfyUI/models/latent_upscale_models/` y se selecciona como `upscaler`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables, al ser un componente de video). No carga en el nodo propio de LBH.
- Latencia y throughput: 7 s (upscaler de imagen v2) y 0,1 s (upscaler de latente) para 5 s de video a 1280x720 en RTX 5090.

## Comparativa con modelos similares

| Modelo | Tipo | Funcionamiento | Licencia | Datos de calidad publicados |
|---|---|---|---|---|
| Wan2.2-Latent-Upscaler (picture v2) | Upscaler de imagen | Decodifica, amplia y codifica | apache-2.0 | 33,8 dB; nitidez de movimiento 0,83 |
| Wan2.2-Latent-Upscaler (latent v1) | Upscaler de latente | Amplia el latente | apache-2.0 | 27 dB; nitidez de movimiento 0,98 |
| LBH-123-AI/Wan-latent-Resizer | Upscaler de latente (modelo base) | Amplia el latente | no disponible | 24 dB; nitidez de movimiento 0,89 |
| Decodificar + bicubico + codificar | Alternativa generica de pipeline | Ampliacion en espacio de pixeles | no aplica | 33,6 dB; nitidez de movimiento 0,77 |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse con OpenVid-1M, puede heredar los sesgos del dataset.
- Riesgo de alucinacion o artefactos: el autor advierte de que, en el upscaler de latente, las lineas finas (por ejemplo, barrotes de ventana) pueden romperse, aunque las personas en movimiento conservan bordes limpios.
- El upscaler de imagen v1 es mas nitido pero "menos tranquilo" que v2; v2 prioriza estabilidad sobre nitidez del movimiento (0,83 frente a 0,89).
- Limitaciones de integracion: los modelos no cargan en el nodo propio de LBH; requieren ComfyUI-MAGI2-Mamad 2.8.2 o superior en modo *Small Steps*.
- Dependencia de canal: los latentes de entrada deben ser de 48 canales (Wan 2.2 / MAGI-2); no se indica compatibilidad con otras arquitecturas.
- Licencia Apache 2.0: permite uso comercial y modificacion con las obligaciones habituales de atribucion; se recomienda revisar las condiciones del modelo base LBH-123-AI/Wan-latent-Resizer, cuya licencia no se detalla en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es una publicacion reciente y poco validada por la comunidad, por lo que las cifras de calidad proceden unicamente del autor.
- Para produccion: no hay datos sobre VRAM, latencia en GPU distintos a RTX 5090 ni robustez en clips de mayor duracion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Mamad8/Wan2.2-Latent-Upscaler
- Modelo base: https://huggingface.co/LBH-123-AI/Wan-latent-Resizer
- Repositorio de ComfyUI: https://github.com/mamad8c/ComfyUI-MAGI2-Mamad
- Dataset de entrenamiento: https://huggingface.co/datasets/nkp37/OpenVid-1M
