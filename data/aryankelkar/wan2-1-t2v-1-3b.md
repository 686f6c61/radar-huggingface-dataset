# aryankelkar/Wan2.1-T2V-1.3B

## Resumen

Wan2.1-T2V-1.3B es un modelo de generacion de video a partir de texto (text-to-video) desarrollado por el equipo Wan-AI (Alibaba). Forma parte de la suite Wan2.1, una familia de modelos fundacionales de video que incluye variantes de mayor tamano (14B) y tareas adicionales como image-to-video, edicion de video y text-to-image. Esta version de 1.3B parametros esta disenada especificamente para ejecutarse en GPUs de consumo, con un requisito de VRAM de tan solo 8,19 GB.

El modelo resuelve el problema del acceso a la generacion de video de calidad para equipos con recursos computacionales limitados. Mientras que los modelos de video de ultima generacion suelen requerir multiples GPUs de datacenter, esta variante permite generar un video de 5 segundos a 480P en aproximadamente 4 minutos en una RTX 4090 sin tecnicas de optimizacion como cuantizacion. La arquitectura se basa en un transformer de difusion con un VAE de video propio (Wan-VAE) capaz de codificar y decodificar video 1080P de cualquier duracion preservando informacion temporal.

La relevancia de este modelo radica en su licencia Apache 2.0, que permite uso comercial sin restricciones, y en su capacidad de generar texto en ingles y chino dentro del propio video, una funcionalidad poco comun en modelos de video open source. El repositorio de Hugging Face ha sido subido por el usuario aryankelkar y contiene 1.418.996.800 parametros en formato safetensors con un tamano de 17,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (diffusion transformer) con VAE de video (Wan-VAE) |
| Parametros totales | 1.418.996.800 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de generacion de video, no de texto) |
| Tipos de cuantizacion | No disponible (la model card menciona que funciona sin cuantizacion; no se listan formatos cuantizados oficiales) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

Wan2.1-T2V-1.3B emplea una arquitectura de transformer de difusion para la generacion de video, combinada con un VAE de video propietario denominado Wan-VAE. Este VAE esta disenado para codificar y decodificar video a resolucion 1080P de cualquier duracion manteniendo la coherencia temporal, lo que lo convierte en una base adecuada tanto para generacion de video como de imagen. El modelo se distribuye a traves de la libreria diffusers, aunque la model card original indica que la integracion completa en diffusers estaba pendiente en el momento de la publicacion (aparece como tarea no completada en la lista de pendientes).

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el modelo es capaz de generar texto en ingles y chino dentro del video, lo que constituye una innovacion destacable en el ambito de la generacion de video. El modelo fue publicado el 25 de febrero de 2025 junto con el codigo de inferencia y los pesos. La variante de 1.3B esta optimizada para resolucion 480P, aunque tecnicamente puede generar 720P con resultados menos estables debido al limitado entrenamiento a esa resolucion.

## Capacidades

- Generacion de video a partir de descripciones textuales (text-to-video) a resolucion 480P (recomendada) y 720P (menos estable).
- Generacion de texto en ingles y chino dentro del propio video, lo que permite crear carteles, rotulos y texto legible en las escenas generadas.
- Generacion de videos de 5 segundos de duracion en configuracion estandar.
- Compatibilidad con GPUs de consumo gracias a su bajo requisito de VRAM (8,19 GB).
- No se menciona soporte de tool calling, function calling ni capacidades de agente.
- No se menciona soporte de vision, audio ni modo de razonamiento explicito.
- El modelo forma parte de una suite mas amplia (Wan2.1) que cubre text-to-video, image-to-video, edicion de video, text-to-image y video-to-audio, pero esta ficha se limita a la variante T2V-1.3B.

## Casos de uso

- Creacion de contenido para redes sociales: el modelo permite generar clips de 5 segundos a 480P en aproximadamente 4 minutos en una RTX 4090, lo que lo hace viable para creadores individuales que necesitan producir material audiovisual de forma rapida y sin infraestructura de datacenter.

- Prototipado rapido en estudios de animacion y publicidad: los equipos creativos pueden generar storyboards animados o prevision de escenas a partir de guiones textuales antes de invertir en produccion de alta calidad, gracias a la baja barrera de entrada en hardware.

- Generacion de video con texto integrado para carteleria digital: la capacidad de generar texto en ingles y chino dentro del video permite crear anuncios, carteles animados o senalizacion dinamica sin necesidad de postproduccion adicional.

- Investigacion academica en generacion de video: equipos con recursos limitados pueden utilizar este modelo como base para experimentacion, fine-tuning o evaluacion de tecnicas de difusion, al ser un modelo abierto con licencia Apache 2.0 y requisitos de hardware accesibles.

- Educacion y divulgacion: generacion de clips explicativos breves a partir de descripciones textuales para plataformas de aprendizaje, con la ventaja de poder incluir texto en chino e ingles de forma nativa.

- Integracion en pipelines de automatizacion de contenido: el modelo puede integrarse en flujos de trabajo que generen videos cortos de forma programatica a partir de prompts, aunque la model card no documenta una API de tool calling; la integracion se realizaria a traves de la libreria diffusers o del codigo de inferencia oficial.

- Demostraciones y pruebas de concepto en entornos con GPU unica: al requerir solo 8,19 GB de VRAM, permite desplegar demos interactivas (por ejemplo, con Gradio, que la model card menciona como disponible) en estaciones de trabajo convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que Wan2.1 supera a modelos open source existentes y soluciones comerciales en multiples benchmarks, pero no se proporcionan cifras concretas en la informacion facilitada. No se inventan numeros.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,19 GB para el modelo T2V-1.3B sin tecnicas de optimizacion como cuantizacion.
- GPU recomendadas: RTX 4090 (genera un video de 5 segundos a 480P en aproximadamente 4 minutos sin optimizacion). Compatible con casi cualquier GPU de consumo gracias al bajo requisito de VRAM.
- Cabe en GPUs de consumo: si, practicamente en todas las GPU de consumo modernas con al menos 8,19 GB de VRAM.
- Opciones de despliegue: codigo de inferencia oficial del repositorio GitHub de Wan-Video/Wan2.1 (soporte multi-GPU para los modelos 14B y 1.3B), Gradio demo (mencionada como disponible), integracion en diffusers (pendiente segun la model card en el momento de la publicacion). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje, no a difusion de video.
- Latencia y throughput estimados: 4 minutos para un video de 5 segundos a 480P en RTX 4090 sin optimizacion. No se proporcionan datos de throughput para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Wan2.1-T2V-1.3B | 1,3B | 480P (720P menos estable) | Apache 2.0 | Hugging Face, ModelScope | Requiere 8,19 GB VRAM; 4 min por video de 5 s en RTX 4090 |
| Wan2.1-T2V-14B | 14B | 480P y 720P | Apache 2.0 | Hugging Face, ModelScope | Version de mayor calidad; requiere multi-GPU |
| Wan2.1-I2V-14B-480P | 14B | 480P | Apache 2.0 | Hugging Face, ModelScope | Image-to-video, no text-to-video |
| Wan2.1-I2V-14B-720P | 14B | 720P | Apache 2.0 | Hugging Face, ModelScope | Image-to-video, no text-to-video |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada. La comparativa se limita a las variantes de la propia familia Wan2.1.

## Limitaciones y advertencias

- La resolucion de 720P es tecnicamente posible pero menos estable que 480P debido al limitado entrenamiento a esa resolucion; se recomienda 480P para resultados optimos.
- La duracion estandar de generacion es de 5 segundos; no se documenta soporte para videos de mayor duracion en esta variante.
- No se dispone de informacion sobre sesgos conocidos del modelo; al ser un modelo generativo entrenado con datos no documentados, existe riesgo de sesgos en la representacion de personas, culturas y escenarios.
- Riesgo de alucinacion visual: como modelo generativo, puede producir contenido incoherente o fisicamente implausible, especialmente en escenas complejas o con multiples objetos en movimiento.
- Limitacion de idiomas: solo se documentan ingles y chino; no se garantiza un rendimiento adecuado en otros idiomas.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero se recomienda verificar la procedencia de los datos de entrenamiento para usos sensibles.
- La integracion en diffusers y ComfyUI aparecia como pendiente en la model card en el momento de la publicacion, lo que puede limitar la facilidad de integracion en pipelines existentes.
- El repositorio de Hugging Face (aryankelkar/Wan2.1-T2V-1.3B) registra 0 descargas y 0 likes, lo que sugiere que es una copia no oficial o de reciente creacion; se recomienda acudir al repositorio oficial Wan-AI/Wan2.1-T2V-1.3B para obtener los pesos y la documentacion actualizada.

## Enlaces

- Repositorio de Hugging Face (copia en aryankelkar): https://huggingface.co/aryankelkar/Wan2.1-T2V-1.3B
- Repositorio oficial en Hugging Face: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Organizacion Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- Repositorio GitHub: https://github.com/Wan-Video/Wan2.1
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Blog: https://wanxai.com
- Discord: https://discord.gg/p5XbdQV7
- Paper: no disponible (marcado como "Coming soon" en la model card)
