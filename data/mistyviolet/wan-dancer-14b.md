# MistyViolet/Wan-Dancer-14B

## Resumen

Wan-Dancer-14B es un modelo de generacion de video condicionado por imagen y musica, desarrollado por el equipo Wan-Video (Wan-AI), orientado especificamente a la sintesis de bailes de larga duracion y coherencia temporal. El modelo resuelve el problema de generar coreografias bailables que mantengan estructura global y continuidad temporal a lo largo de minutos, algo que los modelos de image-to-video convencionales no logran por su limitada ventana temporal. Se presenta como un avance en la generacion de video musical de larga duracion, con capacidad de planificacion de keyframes globales y refinamiento temporal local.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para ejecutarse con la libreria diffusers (version 0.34.0) junto con dependencias especificas como flash_attn, xfuser y yunchang. Con 14 mil millones de parametros y un repositorio de 120,3 GB, esta claramente orientado a despliegues en GPU de gama alta. Soporta prompts en ingles y chino, e incluye estilos de baile predefinidos como danza clasica china, K-pop, street dance, tap y latin.

La relevancia actual del modelo radica en su enfoque jerarquico para la generacion de baile a partir de musica: descompone el proceso en una etapa global de planificacion de keyframes y una etapa local de refinamiento temporal, usando el contexto musical completo de la pista para garantizar coherencia a largo plazo. Esto lo posiciona como una herramienta especializada para produccion de contenido audiovisual, no como un modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusion para video, pipeline image-to-video) |
| Parametros totales | 14B (segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (generacion de video de larga duracion, "minute-scale") |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

Wan-Dancer emplea un marco jerarquico para la generacion de baile a partir de musica. El proceso se descompone en dos etapas: una planificacion global de keyframes que utiliza el contexto musical completo de la pista para establecer la estructura del baile, y un refinamiento temporal local que asegura la continuidad entre segmentos. Esta descomposicion permite generar videos de duracion de minutos manteniendo coherencia global, algo que los modelos de difusion de video tradicionales no consiguen por su limitada ventana temporal.

El modelo se integra en el ecosistema diffusers y requiere dependencias especificas como torch 2.6.0 con CUDA 12.4, diffusers 0.34.0, flash_attn 2.6.3, xfuser 0.4.0 y yunchang 0.5.0. El pipeline de inferencia utiliza 48 pasos de difusion y un cfg_scale de 5 en los ejemplos proporcionados. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de video de baile a partir de una imagen de referencia y una pista de musica (music-to-dance).
- Generacion de video de larga duracion (escala de minutos) con coherencia global y continuidad temporal.
- Soporte de multiples estilos de baile mediante prompts: danza clasica china, K-pop, street dance, tap dance y latin dance.
- Sincronizacion ritmica con la musica de entrada gracias al uso del contexto musical completo.
- Pipeline image-to-video: la imagen de referencia define la identidad visual del bailarin.
- Soporte de prompts en ingles y chino.
- Integracion con ComfyUI (segun la lista de tareas completadas).
- No se ha documentado soporte de tool calling, function calling ni capacidades de agente.

## Casos de uso

- Produccion de videoclips musicales: el modelo genera coreografias completas sincronizadas con una pista musical, manteniendo coherencia visual a lo largo de minutos, lo que reduce la necesidad de rodaje y coreografia real.
- Creacion de contenido para redes sociales: a partir de una imagen de un personaje y una cancion, se puede generar un video de baile de estilo K-pop o street dance listo para publicar.
- Previsualizacion de coreografias: coreografos y directores pueden usar el modelo para explorar variaciones de baile sobre una misma musica antes de la produccion real.
- Animacion de avatares y personajes: la imagen de referencia permite animar un personaje concreto (por ejemplo, un avatar de marca) con una coreografia generada.
- Contenido educativo de danza: generacion de demostraciones de pasos en distintos estilos (clasico chino, tap, latin) para plataformas de aprendizaje.
- Prototipado en estudios de animacion: generacion rapida de secuencias de baile de referencia para equipos de animacion 3D que necesiten estudiar el movimiento y el ritmo.
- Marketing y publicidad: creacion de piezas audiovisuales con bailarines virtuales sincronizados con musica de marca, sin necesidad de casting ni rodaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 14B parametros y pesos en safetensors (repositorio de 120,3 GB), se requiere al menos una GPU con 80 GB de VRAM para inferencia en precision completa, y posiblemente multiples GPU para el pipeline completo.
- El modelo depende de xfuser, lo que sugiere soporte de ejecucion multi-GPU para paralelismo de difusion.
- GPU recomendadas: A100 80 GB, H100, o configuraciones multi-GPU. No se especifica compatibilidad con GPUs de consumo.
- No se dispone de informacion sobre si cabe en GPU de consumo (RTX 4090, etc.).
- Opciones de despliegue: diffusers 0.34.0 con PyTorch 2.6.0, flash_attn, xfuser y yunchang; integracion con ComfyUI; scripts de inferencia proporcionados en el repositorio de GitHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo se posiciona como una propuesta especializada en music-to-dance de larga duracion, categoria para la que no se ofrecen referencias cuantitativas en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en generacion de baile a partir de musica e imagen; no es un modelo de proposito general.
- Solo soporta prompts en ingles y chino; no se ha documentado soporte para castellano u otros idiomas.
- No se dispone de informacion sobre sesgos en los datos de entrenamiento ni sobre la diversidad de los bailarines o estilos representados.
- Riesgo de alucinacion visual y artefactos en la generacion de video, comun en modelos de difusion de video, especialmente en secuencias largas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las dependencias (flash_attn, xfuser, yunchang) y sus respectivas licencias.
- Requiere hardware de gama alta (probablemente multiples GPU de 80 GB), lo que limita su despliegue en entornos con recursos modestos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo reciente y poco validado por la comunidad.
- No se han publicado benchmarks que permitan evaluar su calidad objetiva frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/MistyViolet/Wan-Dancer-14B
- Modelo original en Hugging Face: https://huggingface.co/Wan-AI/Wan-Dancer-14B
- Modelo en ModelScope: https://www.modelscope.cn/models/Wan-AI/Wan-Dancer-14B
- Proyecto: https://humanaigc.github.io/wan-dancer-project/
- GitHub: https://github.com/Wan-Video/Wan-Dancer
- Paper: https://arxiv.org/abs/2607.09581
- Demo en ModelScope Studio: https://www.modelscope.cn/studios/Wan-AI/Wan-Dancer
- Space en Hugging Face: https://huggingface.co/spaces/Wan-AI/Wan-Dancer
