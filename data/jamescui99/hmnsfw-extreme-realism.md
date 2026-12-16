# jamescui99/HMNSFW-Extreme-Realism

## Resumen

HMNSFW-Extreme-Realism es un LoRA (adaptador de bajo rango) para el modelo base MiniMax H3, orientado a la generación de vídeo con contenido sexual explícito de adultos. Lo publica el usuario jamescui99 en Hugging Face como rehost del trabajo original de HearmemanAI, distribuido previamente en CivitAI bajo el identificador de versión 3446189. El repositorio ocupa 0,6 GB, lo que es coherente con un adaptador LoRA y no con un modelo completo.

El adaptador se aplica sobre el pipeline de generación vídeo-a-vídeo y texto-a-vídeo de MiniMax H3 (variante fl2va int8 convrot, según la model card) y no requiere palabras de activación: se describe la escena en prosa y el LoRA condiciona el movimiento y la anatomía. La versión actual es la V3, denominada "Extreme Realism", y la propia model card la presenta como la última iteración mayor del autor.

Su relevancia es acotada: no es un modelo de propósito general ni un modelo de lenguaje, sino un adaptador de concepto para un caso de uso muy específico (generación de vídeo NSFW). No se han publicado datos de arquitectura interna, entrenamiento, benchmarks ni idiomas, y la licencia figura como "other" sin texto asociado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMax H3; arquitectura interna del adaptador no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; la model card menciona que el base se usa en variante int8 convrot |
| Idiomas soportados | no disponibles |
| Licencia | other (sin texto de licencia en la informacion disponible) |
| Formato de pesos | no disponible (el repo ocupa 0,6 GB) |

## Arquitectura y entrenamiento

La información disponible describe únicamente que se trata de un LoRA para MiniMax H3, con la base indicada como "MiniMax H3 fl2va int8 convrot". No se detalla el tipo de bloque transformer sobre el que se insertan los adaptadores, el rango del LoRA, el número de parámetros entrenables ni la estrategia de fusión. Tampoco se especifica la arquitectura del modelo base (difusión, transformer de vídeo u otra), más allá de que el pipeline genera vídeo con audio y movimiento a partir de prompts en prosa.

En cuanto a entrenamiento, la model card aporta cifras solo para versiones anteriores: la V2.5 se entrenó con cerca de 1000 vídeos, 15 veces el conjunto de la V2, durante más de 40 horas. Para la V3 no se indica volumen de datos ni duración de entrenamiento. No se menciona uso de RLHF, DPO ni ninguna técnica de alineación. Las innovaciones declaradas se limitan al ajuste de parámetros de muestreo recomendados (Euler, Beta, 18 pasos, shift 12) y a la compatibilidad con Turbo LoRA y con nodos de superresolución e interpolación de fotogramas.

## Capacidades

- Generación de vídeo con contenido sexual explícito de adultos a partir de prompts en prosa, sin palabras de activación.
- Repertorio de acciones declarado en la model card: cowgirl, reverse cowgirl, doggy style, missionary, felación, monta de dildo, juego con dildo y masturbación.
- Generación de audio asociado a la escena (gemidos y sonido ambiente descritos en el prompt).
- Modo imagen-a-vídeo (I2V) y texto-a-vídeo (T2V); la model card indica que la V2.5 funciona bien en I2V y de forma irregular en T2V.
- Control de intensidad del adaptador mediante strength en el rango 0,6-1,0 para la V3.
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades de agente ni soporte multilingüe documentado.

## Casos de uso

- Producción de vídeo para adultos en estudios independientes: el LoRA se aplica sobre MiniMax H3 en ComfyUI con strength 0,6-1,0 y 18 pasos para generar clips cortos de escenas explícitas a partir de descripciones textuales, evitando rodaje y modelos reales.
- Animación de imágenes fijas (I2V): a partir de una imagen de referencia se genera movimiento coherente de la escena; la model card señala que la versión V2.5 obtiene buena coherencia anatómica y de movimiento en este modo.
- Creación de contenido para plataformas de suscripción: el adaptador permite producir variaciones de una misma escena cambiando la semilla y el prompt, con audio integrado, lo que reduce el coste por clip frente a generación con modelos base sin adaptador.
- Prototipado de guiones y previsualización: los prompts en prosa permiten describir encuadre, iluminación y acción antes de una producción mayor, usando el vídeo generado como maqueta de plano.
- Investigación sobre sesgos y seguridad en modelos generativos: el adaptador sirve como caso de estudio de cómo un LoRA de bajo coste (0,6 GB) puede especializar un modelo base hacia contenido no apto para todo público, útil para diseñar filtros y políticas de moderación.
- Integración en pipelines de ComfyUI en infraestructura alquilada: la model card enlaza plantillas de Runpod y flujos de ComfyUI, de modo que el adaptador se puede desplegar en GPU cloud junto con el modelo base para lotes de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas (FVD, CLIP score, evaluaciones humanas ni comparativas numéricas); solo describe cualitativamente el comportamiento observado en pruebas.

## Requisitos de hardware

- VRAM para el adaptador: no disponible. El repositorio pesa 0,6 GB, pero la VRAM real depende del modelo base MiniMax H3, que no se especifica.
- GPU recomendadas: no disponible. La model card menciona el despliegue en Runpod mediante plantilla propia y el uso de nodos RTX Super Resolution para escalado e interpolación, lo que implica GPU con soporte RTX.
- Cabe en GPU de consumo: no disponible; no se indica el mínimo de VRAM del modelo base ni del pipeline completo.
- Opciones de despliegue: ComfyUI (flujos gratuitos enlazados por el autor), plantilla de Runpod para MiniMax H3 y tutorial de despliegue en CivitAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un pipeline de vídeo.
- Latencia y throughput: no disponibles. La model card solo fija 18 pasos de muestreo con scheduler Euler y shift 12 como configuración recomendada.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HMNSFW-Extreme-Realism (V3) | LoRA de concepto NSFW | MiniMax H3 | no disponible | sin benchmarks | other | Hugging Face (rehost) y CivitAI |
| HMNSFW V2.5 | LoRA de concepto NSFW | MiniMax H3 | no disponible | sin benchmarks; ~1000 vídeos de entrenamiento, 40+ horas | other | CivitAI |
| HMNSFW V2 (I2V/T2V) | LoRA de concepto NSFW | MiniMax H3 | no disponible | sin benchmarks; genitales deformados en T2V según el autor | other | CivitAI |
| HMNSFW v1.0 | LoRA de concepto NSFW | MiniMax H3 | no disponible | sin benchmarks | other | CivitAI |

No se dispone de información sobre adaptadores comparables de otros autores para el mismo modelo base, por lo que la comparativa se limita a las versiones del mismo LoRA.

## Limitaciones y advertencias

- Contenido sexual explícito de adultos: el modelo está etiquetado como not-for-all-audiences y no debe usarse para generar material de menores ni contenido no consentido.
- Licencia "other" sin texto disponible: no se puede confirmar si se permite uso comercial; el rehost indica "for personal use", lo que sugiere restricciones.
- El repositorio es un rehost de terceros (jamescui99) del trabajo original de HearmemanAI; la trazabilidad y el soporte dependen del autor original.
- Sin palabras de activación: el control depende por completo del prompt en prosa, lo que hace los resultados sensibles a la redacción y a la semilla.
- Limitaciones declaradas por el autor: puede fallar en la representación del ano, producir tartamudeo de movimiento a strengths altos y generar vídeo con grano; la solución sugerida es cambiar la semilla.
- En T2V la versión V2 presentaba genitales deformados; la V3 no documenta métricas que confirmen la mejora.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación anatómica y de artefactos de movimiento: documentado cualitativamente por el autor.
- Idiomas soportados: no disponibles; los prompts de ejemplo están en inglés.
- Sin datos de benchmarks, VRAM ni latencia: no es posible estimar coste de producción con la información disponible.
- El contenido del repositorio (0,6 GB) y las fechas de creación y actualización (16 de diciembre de 2026, con segundos de diferencia) indican una subida automatizada sin revisión posterior.

## Enlaces

- Hugging Face: https://huggingface.co/jamescui99/HMNSFW-Extreme-Realism
- Repositorio de origen del rehost: https://huggingface.co/Sentinel7/h3/tree/main/2834417/3446189
- Página del modelo en CivitAI: https://civitai.com/models/2834417?modelVersionId=3446189
- Archivo en CivArchive: https://civarchive.com/models/2834417?modelVersionId=3446189
- Perfil del autor original en CivitAI: https://civitai.com/user/HearmemanAI
- Flujos de ComfyUI y guías: https://hearmemanai.com
- Comunidad en Discord: https://discord.gg/ZVWVhT43GW
- Plantilla de despliegue en Runpod: https://get.runpod.io/minimax-template
- Tutorial de despliegue de MiniMax H3: https://civitai.red/articles/34593/deploying-minimax-h3-to-runpod-with-comfyui-workflows-and-auto-prompting
