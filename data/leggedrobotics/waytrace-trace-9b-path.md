# leggedrobotics/waytrace-trace-9b-path

## Resumen

Waytrace Trace 9B Path es un modelo de vision-lenguaje (VLM) orientado a robotica y navegacion, desarrollado por leggedrobotics y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un fine-tuning del modelo base Alibaba-DAMO-Academy/RynnBrain1.1-9B, con 9.409.813.744 parametros totales (aproximadamente 9,4 mil millones) y un repositorio de 18,8 GB en formato safetensors. Su pipeline declarado es image-text-to-text, con capacidades conversacionales y etiquetas especificas de navegacion, vision-language-model y visual-trace.

El modelo resuelve el problema de interpretar trazas visuales y generar rutas o decisiones de navegacion a partir de entradas de imagen y texto, lo que lo hace relevante para sistemas roboticos que necesitan razonamiento espacial asistido por lenguaje. La arquitectura declarada en los metadatos es qwen3_5, lo que sugiere una base transformer de la familia Qwen adaptada para tareas de vision-lenguaje.

El acceso al modelo es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. El modelo se creo el 21 de diciembre de 2026 y se actualizo el mismo dia, con un volumen de descargas muy bajo (2) y sin likes, lo que indica una publicacion reciente y poco difundida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, segun metadatos) |
| Parametros totales | 9.409.813.744 (~9,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se detallan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos del Hub es qwen3_5, lo que apunta a un transformer de la familia Qwen adaptado para entrada imagen-texto y salida de texto. El modelo es un fine-tuning del checkpoint Alibaba-DAMO-Academy/RynnBrain1.1-9B, por lo que hereda la arquitectura y el entrenamiento previo del modelo base y anade un ajuste especifico para tareas de navegacion y trazas visuales (visual-trace, waytrace). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el ajuste.

No se han publicado en la informacion disponible detalles sobre innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, modos de pensamiento, etc.). La referencia arxiv:2611.05129 aparece en los tags, lo que sugiere un articulo asociado, pero su contenido no esta incluido en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Interpretacion de trazas visuales y generacion de rutas o decisiones de navegacion (tags: navigation, visual-trace, waytrace).
- Capacidad conversacional (tag: conversational).
- Aplicaciones roboticas: el tag robotics y el autor (leggedrobotics) indican orientacion a robots con patas y navegacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no listados).
- Capacidades especiales (vision, audio, modo de pensamiento): vision confirmada por el pipeline image-text-to-text; audio y modo de pensamiento no disponibles.

## Casos de uso

- Navegacion robotica asistida por vision: el modelo recibe imagenes del entorno y genera rutas o decisiones de movimiento, adecuado para robots con patas (legged robotics) que necesitan planificacion de trayectorias a partir de trazas visuales.
- Seguimiento de trazas visuales (visual-trace): interpretacion de secuencias de imagenes para identificar caminos, waypoints o referencias visuales en entornos estructurados y no estructurados.
- Planificacion de waypoints en interiores: dado un conjunto de imagenes de un edificio, el modelo puede generar descripciones de rutas o puntos de paso para un robot movil.
- Asistencia a operadores de robots: interfaz conversacional donde el operador describe un objetivo en lenguaje natural y el modelo lo traduce en una ruta o accion basada en la imagen actual.
- Validacion de trayectorias en simulacion: uso del modelo para evaluar si una ruta propuesta es coherente con la escena visual antes de ejecutarla en el robot real.
- Investigacion en vision-lenguaje para robotica: base para experimentos de navegacion guiada por lenguaje, comparando el fine-tuning Waytrace con el modelo base RynnBrain1.1-9B.
- Generacion de datos sinteticos de navegacion: el modelo puede producir descripciones de rutas a partir de imagenes para aumentar datasets de entrenamiento de politicas roboticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9,4B parametros en safetensors (precision completa, probablemente BF16/FP16), se requieren aproximadamente 18-19 GB de VRAM solo para los pesos, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits rondaria 10-11 GB y en 4 bits unos 6-7 GB (estimaciones basadas en el tamano de parametros, no confirmadas por el autor).
- GPU recomendadas: A100 40GB, H100 80GB o L40S para inferencia en precision completa; RTX 4090 (24 GB) puede alojar los pesos en BF16 con margen ajustado.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) en BF16; en GPUs de 16 GB o menos seria necesario cuantizar (no se ofrecen variantes cuantizadas en el repo).
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible, aunque el tag endpoints_compatible sugiere compatibilidad con endpoints gestionados de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Waytrace Trace 9B Path (leggedrobotics) | ~9,4B | no disponible | Apache 2.0 | Gated en Hugging Face |
| RynnBrain1.1-9B (Alibaba-DAMO-Academy) | ~9B (modelo base) | no disponible | no disponible | Hugging Face |
| Qwen3.5 (familia base declarada) | no disponible | no disponible | no disponible | no disponible |

El modelo base RynnBrain1.1-9B es la referencia directa; Waytrace anade el ajuste para navegacion y trazas visuales. No se dispone de datos de contexto ni de benchmarks para comparar rendimiento entre ambos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un fine-tuning de un VLM general, puede heredar sesgos del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas de navegacion, una ruta alucinada podria ser peligrosa, por lo que se recomienda validacion en simulacion antes de desplegar en robot real.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; no asumir multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso al modelo es gated y requiere aceptar condiciones en Hugging Face; verificar terminos adicionales del modelo base RynnBrain1.1-9B.
- Caveats para produccion: publicacion muy reciente (diciembre de 2026) con solo 2 descargas y 0 likes, sin benchmarks publicados; no hay garantia de estabilidad ni soporte. El modelo no incluye variantes cuantizadas en el repo, lo que limita el despliegue en hardware modesto.

## Enlaces

- Hugging Face: https://huggingface.co/leggedrobotics/waytrace-trace-9b-path
- Modelo base: https://huggingface.co/Alibaba-DAMO-Academy/RynnBrain1.1-9B
- Articulo asociado (referencia en tags): arxiv:2611.05129 (no se proporciona URL directa en la informacion disponible)
