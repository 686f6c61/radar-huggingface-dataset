# lasingularidad/RecoLoRa

## Resumen

RecoLoRA es un adaptador LoRA de rango 32 (aproximadamente 49 millones de parametros) disenado para la colorizacion de video en blanco y negro a partir de indicaciones parciales de color. Lo desarrolla el usuario lasingularidad y se monta sobre el modelo base Wan2.1-VACE-1.3B de Alibaba, un transformer de difusion video-to-video de 1.300 millones de parametros. El adaptador anade la capacidad especifica de propagar trazos de color pintados a mano sobre unos pocos fotogramas, o fotogramas completos ya coloreados, al resto de la secuencia.

El problema que resuelve es practico: los colorizadores de imagen por fotograma producen parpadeo y resultados incoherentes entre frames, mientras que los colorizadores de video totalmente automaticos no permiten control creativo. RecoLoRA ofrece un punto intermedio: el usuario aporta pistas de color escasas y el modelo las extiende espacialmente sobre los objetos y temporalmente a lo largo del clip, manteniendo la luminancia original intacta.

Es relevante porque aplica un paradigma de control inpainting-style (herencia de VACE) a una tarea de restauracion de archivo con requisitos de coherencia temporal, y lo hace con un modelo de solo 1.3B que cabe en GPU de consumo. La licencia Apache 2.0 y la disponibilidad del codigo de entrenamiento e inferencia lo hacen utilizable en produccion sin fricciones legales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Wan2.1-VACE-1.3B (transformer de difusion video-to-video, flow matching) |
| Parametros totales | ~49M en el adaptador LoRA (rango 32); modelo base de 1.3B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en tokens; ventana temporal de 13 a 33 fotogramas en entrenamiento (49 en inferencia) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite bfloat16 y float16) |
| Idiomas soportados | no disponible (la tarea es de imagen; el prompt de texto es fijo "[COLORIZE]") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA + prompt_embeds.safetensors) |

## Arquitectura y entrenamiento

RecoLoRA es un adaptador LoRA de rango 32 que se inyecta en el transformer de Wan2.1-VACE-1.3B. VACE es una arquitectura de control para difusion de video que acepta senales de condicionamiento (referencias, mascaras, control de movimiento) mediante tokens adicionales concatenados a la secuencia latente. En este caso, la senal de control es un par video-mascara: el video contiene el clip en escala de grises con los colores pintados encima, y la mascara (convencion VACE: blanco = colorizar, negro = mantener el color pintado) indica que zonas deben generarse.

El entrenamiento se realizo con clips de 13 a 33 fotogramas a resoluciones de 480x832 o 832x480. Cada muestra incluia siempre uno o dos fotogramas completos coloreados mas trazos sueltos; los trazos aislados tambien funcionan en inferencia aunque no se entrenaron como unica senal. La mascara se reduce por chunk temporal del VAE (fotograma 0, luego bloques de 4), un detalle de implementacion que el codigo de inferencia replica mediante la subclase `ChunkMaskWanVACEPipeline`. El prompt de texto es fijo ("[COLORIZE]"), por lo que se puede omitir el text encoder UMT5 de 11 GB en inferencia, reduciendo drasticamente los requisitos de VRAM.

La innovacion principal es el uso de pistas de color dispersas como condicionamiento inpainting sobre un modelo de difusion de video: un solo trazo en un fotograma basta para propagar el color al objeto completo y a fotogramas posteriores donde el objeto aparece. La luminancia se copia del video de entrada (espacio Lab, canal L*), de modo que el modelo solo decide crominancia.

## Capacidades

- Colorizacion de video en blanco y negro a partir de trazos, manchas o elipses de color sobre pixeles concretos.
- Propagacion espacial del color sobre objetos completos a partir de una unica pista.
- Propagacion temporal del color a lo largo del clip, incluidos fotogramas donde el objeto aparece mas tarde.
- Aceptacion de fotogramas completos coloreados (a mano o con un colorizador de imagen) como pista fuerte que fija los colores de todo lo que muestran.
- Preservacion de la luminancia original del video de entrada (solo cambia el color).
- Asignacion de colores plausibles a las regiones sin pista.
- Inferencia sin text encoder (prompt fijo), lo que simplifica el despliegue.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo generativo de imagen/video, no un LLM.

## Casos de uso

- Restauracion de archivo y cine historico: colorizar peliculas o clips en blanco y negro (por ejemplo, material de dominio publico como el fotograma de *Charade* que muestra la model card) pintando unas pocas pistas por plano y dejando que el modelo propague el color, con coherencia temporal entre fotogramas.
- Recuperacion de metraje domestico: colorizar grabaciones familiares antiguas donde el usuario conoce los colores reales de objetos concretos y puede marcarlos con trazos rapidos.
- Recoloreado de un plano a partir de un fotograma ya graduado: si se dispone de un keyframe corregido por un colorista, se usa como fotograma completo de referencia y el modelo extiende esa paleta al resto del plano.
- Correccion de colorizadores de imagen: cuando un colorizador por fotograma se equivoca en el keyframe (por ejemplo, un vestido mal coloreado), se pinta una pista que sobrescribe el color por defecto y el modelo la propaga al clip.
- Previsualizacion rapida en postproduccion: generar un pase de color aproximado sobre material monocromo para decidir paletas antes de un trabajo manual completo.
- Prototipado de estilos cromaticos: cambiar deliberadamente colores (la model card cita un vestido azul o follaje rojo) para explorar variantes esteticas de un plano sin retocar fotograma a fotograma.
- Investigacion en difusion de video condicionada: servir de base para experimentos de control inpainting temporal con pistas escasas, dado que el codigo de entrenamiento es publico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0.2 GB (tamano del repo); el modelo base Wan2.1-VACE-1.3B anade sus propios pesos en bfloat16.
- Al omitir el text encoder UMT5 (11 GB), la VRAM necesaria se reduce considerablemente frente al pipeline VACE completo; el transformer de 1.3B en bfloat16 ronda los 2.6 GB y el VAE se carga en float32.
- GPU recomendadas: tarjetas con al menos 12-16 GB de VRAM para inferencia comoda a 480x832 con 33 fotogramas; A100/H100 para lotes mayores o clips mas largos.
- Cabe en GPU de consumo (RTX 3090, RTX 4090, series 40/50 con 16 GB o mas); en GPUs pre-Ampere se recomienda float16 en lugar de bfloat16.
- Opciones de despliegue: diffusers (pipeline `WanVACEPipeline` con subclase `ChunkMaskWanVACEPipeline`), o el wrapper `recolora` del repositorio oficial (`scripts/colorize.py`). No se documenta soporte para vLLM, llama.cpp ni Ollama (no aplican a difusion).
- Latencia y throughput: no disponibles en la informacion proporcionada; la inferencia usa 10 pasos con `guidance_scale=1.0` y scheduler `FlowMatchEulerDiscreteScheduler(shift=2.0)`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RecoLoRA (este) | ~49M LoRA sobre 1.3B | 13-33 frames (49 en inferencia) | Colorizacion de video con pistas | Apache 2.0 | Hugging Face + GitHub |
| Wan2.1-VACE-1.3B (base) | 1.3B | no disponible | Video-to-video con control VACE | Apache 2.0 | Hugging Face |
| Colorizadores de imagen por fotograma | variable | 1 fotograma | Colorizacion de imagen | variable | multiple |
| Colorizadores de video automaticos | no disponible | no disponible | Colorizacion de video sin control | variable | multiple |

La comparativa cuantitativa con alternativas de colorizacion de video no esta disponible en la informacion proporcionada; la ventaja diferencial de RecoLoRA es el control mediante pistas escasas y la coherencia temporal sobre un modelo base pequeno y de licencia permisiva.

## Limitaciones y advertencias

- Entrenado con clips de 13 a 33 fotogramas; la model card muestra un ejemplo de 49 fotogramas pero advierte que excede el rango de entrenamiento.
- Entrenado siempre con uno o dos fotogramas completos coloreados mas trazos; los trazos aislados funcionan pero no se entrenaron como unica senal, por lo que su fiabilidad es menor.
- Las regiones sin pista reciben un color plausible, no necesariamente el color real; el modelo puede equivocarse en objetos sin indicacion.
- La mascara debe seguir la convencion VACE y reducirse por chunk temporal del VAE; usar el pipeline estandar sin la subclase `ChunkMaskWanVACEPipeline` produce resultados incorrectos.
- La luminancia se copia del original, de modo que no corrige exposicion ni contraste, solo crominancia.
- Riesgo de alucinacion cromatica en objetos ambiguos o poco texturizados.
- Sesgos conocidos: no documentados en la informacion disponible; al depender de un modelo base entrenado con datos web, puede heredar sesgos de colorizacion (por ejemplo, tonos de piel).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Wan2.1-VACE-1.3B debe verificarse por separado (tambien Apache 2.0 segun los tags).
- No es un LLM: no soporta texto libre, tool calling ni agentes; el prompt esta fijo a "[COLORIZE]".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lasingularidad/RecoLoRA
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-VACE-1.3B-diffusers
- Codigo de entrenamiento e inferencia: https://github.com/lasingularidad/RecoLoRA
- Paper VACE (referencia): arXiv:2503.20314
- Paper Wan (referencia): arXiv:2503.07598
- Paper adicional citado: arXiv:2408.00714
