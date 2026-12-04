# cocotofficial/Qwen3.5-9B-CoCoT-GSPO-Step40

## Resumen

Qwen3.5-9B-CoCoT-GSPO-Step40 es un ajuste fino del checkpoint SFT cocotofficial/Qwen3.5-9B-CoCoT-SFT-v8-equal-20261126, publicado por el usuario cocotofficial. El modelo parte de la familia Qwen3.5 de 9B parametros y se ha especializado, mediante un proceso de aprendizaje por refuerzo con GSPO (Group Sequence Policy Optimization) durante 40 actualizaciones, en una tarea concreta: recibir una imagen y texto y generar codigo de escenas Three.js para reconstruccion espacial.

La relevancia de este checkpoint es acotada y muy especifica: no es un modelo generalista, sino el resultado intermedio (paso 40) de un curriculum de entrenamiento denominado CoCoT, exportado en BF16 para inferencia. Su publicacion permite inspeccionar el estado del entrenamiento en ese punto y reproducir la evaluacion de la tarea de reconstruccion espacial 3D a partir de imagenes.

El repositorio incluye pesos, procesador, tokenizer y plantilla de chat, con un tamano de 18,8 GB y 9.409.813.744 parametros reales segun safetensors. La licencia es Apache 2.0. No se dispone de informacion publicada sobre composicion del dataset, numero de tokens de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Qwen3.5), tag qwen3_5 |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (export publicado en BF16; no se listan cuantizaciones en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), compatible con transformers |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, un transformer multimodal que acepta entradas de imagen y texto (pipeline image-text-to-text). Sobre el checkpoint base se aplico primero un ajuste supervisado (SFT) identificado como CoCoT v8-equal, y despues un entrenamiento con GSPO, un algoritmo de optimizacion de politica por grupos de secuencias, del que se publica la exportacion tras 40 actualizaciones. El resultado es un modelo especializado en generar codigo Three.js que reconstruye escenas espaciales a partir de una imagen y una instruccion textual.

No se dispone de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO adicional ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). La model card solo confirma el pipeline de entrenamiento (SFT y posterior GSPO) y que los pesos se exportan en BF16 para inferencia.

## Capacidades

- Generacion de codigo Three.js a partir de imagenes y texto para reconstruccion espacial de escenas.
- Comprension de imagen-texto (image-text-to-text) con salida en forma de codigo ejecutable de escena 3D.
- Conversacion multimodal segun la plantilla de chat incluida en el repositorio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla de la tarea de reconstruccion.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision adicional o audio: no disponibles.

## Casos de uso

- Reconstruccion 3D asistida por imagen: dado un plano o fotografia de una habitacion, el modelo genera el codigo Three.js que recrea la geometria y disposicion de objetos, util para prototipado rapido de escenas.
- Generacion de escenas para entornos web: integracion del codigo Three.js producido en visores web interactivos, aprovechando que la salida es codigo directamente ejecutable en navegador.
- Prototipado de gemelos digitales sencillos: a partir de capturas de espacios fisicos, generar escenas 3D preliminares para revisiones de diseno antes de modelado profesional.
- Educacion y demostraciones de vision-3D: usar el modelo como ejemplo didactico de pipeline imagen-a-codigo para estudiantes de graficos por computador.
- Automatizacion de assets 3D en pipelines creativos: generar borradores de escenas Three.js que despues se refinan manualmente, reduciendo el trabajo inicial de modelado.
- Investigacion en RL multimodal: el checkpoint en el paso 40 sirve como referencia para estudiar la evolucion del entrenamiento GSPO sobre la tarea CoCoT y comparar estados intermedios.
- Evaluacion de calidad de reconstruccion espacial: emplear el modelo como generador de escenas para medir fidelidad geometrica frente a la imagen de entrada en experimentos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18,8 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 3090/4090 (24 GB) puede ser justo y requerir cuantizacion o descarga por capas.
- Cabe en GPU consumer de 24 GB con cuantizacion (por ejemplo, 8 bits o 4 bits), aunque el repositorio no publica versiones GGUF ni cuantizadas.
- Opciones de despliegue: transformers (libreria indicada en el repo); vLLM, llama.cpp, Ollama o TGI no estan confirmados para esta arquitectura en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion suficiente para comparar con alternativas de la misma categoria; los modelos multimodales generalistas de 9B no comparten la especializacion en generacion de codigo Three.js, y no hay datos de rendimiento publicados de este checkpoint.

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| Qwen3.5-9B-CoCoT-GSPO-Step40 | 9,4B | no disponible | Apache 2.0 | Imagen-texto a codigo Three.js |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo altamente especializado: su salida esta orientada a codigo Three.js para reconstruccion espacial; el rendimiento en tareas generales de texto o codigo no esta documentado y probablemente sea inferior al de un modelo generalista.
- Riesgo de alucinacion en la geometria: puede generar escenas que no correspondan fielmente a la imagen de entrada; requiere validacion visual.
- Es un checkpoint intermedio (paso 40 de GSPO), no una version final; su calidad puede ser inferior a la de un modelo completamente entrenado.
- Idiomas soportados no documentados; no se garantiza un comportamiento adecuado en castellano.
- Sin datos de sesgos conocidos ni de evaluaciones de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5 conviene revisar las condiciones de la familia base.
- Solo se publican pesos en BF16; no hay cuantizaciones oficiales, lo que limita el despliegue en hardware modesto.
- No se documentan garantias de soporte ni mantenimiento del repositorio (25 descargas, 0 likes en el momento de la consulta).

## Enlaces

- Hugging Face: https://huggingface.co/cocotofficial/Qwen3.5-9B-CoCoT-GSPO-Step40
- Modelo base SFT: https://huggingface.co/cocotofficial/Qwen3.5-9B-CoCoT-SFT-v8-equal-20261126
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
