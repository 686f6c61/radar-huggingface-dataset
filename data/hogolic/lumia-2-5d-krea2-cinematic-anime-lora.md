# hogolic/Lumia-2.5D-Krea2-Cinematic-Anime-LoRA

## Resumen

Lumia 2.5D · 光影柔梦 es un LoRA de estilización para generación de imágenes de texto a imagen, orientado a un look de anime semi-realista en 2.5D con estética cinematográfica japonesa. Lo publica el usuario hogolic en Hugging Face y se apoya en el modelo base `krea/Krea-2-Turbo`, entrenado a su vez sobre `krea/Krea-2-Raw`.

El adaptador no es un modelo independiente: modifica el comportamiento del modelo base para introducir iluminación a contraluz en el cabello, halación óptica, desenfoque tipo bokeh y un tratamiento de piel luminoso con aire de película. Su relevancia práctica está en que permite aplicar ese estilo con una fuerza de LoRA ajustable y sin bloquear la identidad facial, de modo que funciona sobre personajes distintos sin necesidad de un proceso de face-locking.

Se distribuye como repositorio de 0,3 GB en formato diffusers, con licencia Apache 2.0 y la etiqueta de plantilla `diffusion-lora`. El autor recomienda usarlo sobre Krea 2 Turbo, aunque es compatible también con Krea 2 Raw, y advierte de que no funciona con FLUX.1, SDXL ni SD 1.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre difusión text-to-image, modelo base `krea/Krea-2-Turbo` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de texto a imagen, no de texto) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible (prompts en texto; la model card solo presenta contenido en ingles y chino) |
| Licencia | apache-2.0 |
| Formato de pesos | formato diffusers (etiqueta `template:diffusion-lora`); tamano del repositorio 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango que se aplica sobre el modelo de difusión Krea 2. La model card indica que fue entrenado sobre `krea/Krea-2-Raw` y adaptado para inferencia rápida en `krea/Krea-2-Turbo`; no se publican datos sobre el número de rangos, la dimensionalidad de las capas LoRA, el número de imágenes del dataset ni la magnitud del entrenamiento.

La model card no detalla si hubo procesos de ajuste por preferencias (RLHF o DPO), decodificación especulativa ni innovaciones de atención lineal. El único procedimiento técnico explícito es una estrategia de inferencia en dos pasadas: generar a 1024 × 576, ampliar 1,5x con Lanczos hasta 1536 × 864 y volver a muestrear con `start_at_step = 6/10` para obtener mayor detalle en los mechones de cabello y un grano de película natural.

## Capacidades

- Generación de imágenes de texto a imagen con estilización de anime 2.5D semi-realista.
- Control de estilo mediante palabra de activación opcional `mj25dstyle`; funciona también sin ella, aplicando la palabra solo se refuerza el estilo.
- Ajuste de intensidad del estilo mediante la fuerza del LoRA, con rangos recomendados de 0,85 a 1,05 para escenas y retratos originales, y de 0,75 a 0,90 para personajes de anime conocidos.
- Higienización de superficies iluminadas: la model card destaca transiciones de luz sobre piel, halación óptica y bokeh cremoso.
- Generalización facial: el autor afirma que no bloquea la identidad facial y que mantiene estabilidad de rostro en escenas con cielo despejado, nieve, noche de lluvia, luz tamizada entre árboles y contraluz interior, así como entre personajes de sexos distintos.
- Capacidad de ampliación en dos pasadas mediante ComposeUI/ComfyUI con re-muestreo parcial.
- No se han declarado capacidades de visión, audio, tool calling, razonamiento multiturno ni multi-step reasoning, dado que es un modelo generativo de imagen.

## Casos de uso

- Ilustración de personajes para proyectos de índole editorial: el LoRA aporta un tratamiento de piel y cabello coherente con estética de película japonesa que resulta adecuado para portadas y carteles sin incurrir en bloqueo facial.
- Dirección de arte para escenas fijas en vídeo o animación: se pueden generar cuadros base a 1024 × 576 y luego ampliarlos con la rutina de 1,5x y re-muestreo para obtener referencias de estilo consistentes a lo largo del proyecto.
- Creación de key visuales cinematográficos a contraluz: la especialización del adaptador en contraluz de cabello y halación óptica sirve para generar imágenes de personajes en ambientes nocturnos, bajo lluvia o con luz ambiental.
- Producción de avatares para comunidades de anime: los rangos de peso de 0,75 a 0,90 para personajes conocidos permiten preservar rasgos reconocibles del personaje sin que el adaptador imponga una identidad fija.
- Generación rápida de concept art en pipelines de ComfyUI: al estar construido sobre Krea 2 Turbo, admite una primera pasada de resolución moderada y una segunda pasada de refino para acortar el tiempo de iteración durante el desarrollo creativo.
- Ambientación de fondos para redes sociales o contenido web: la ampliación 1,5x aporta detalle en los planos medios, útil para banners y fondos de sección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (FID, CLIP score, evaluaciones humanas, tablas comparativas) ni datos de latencia o calidad medidos frente a otros LoRA. Las únicas referencias de calidad son cualitativas, basadas en las imágenes del propio widget y en la descripción de capacidades.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El LoRA en sí ocupa 0,3 GB, pero el consumo real de VRAM depende del modelo base Krea 2, cuyos requisitos no se detallan en la model card.
- Tarjetas gráficas recomendadas: no disponible. No se ha publicado en la ficha ni en la model card una lista de GPU compatibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: se menciona explícitamente ComfyUI con su flujo de dos pasadas, lo que apunta a rutas basadas en diffusers y ComfyUI. No se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI; por la naturaleza de difusión del modelo, esos motores no son aplicables de forma estándar.
- Latencia y throughput: no disponible. Krea 2 Turbo está orientado a inferencia rápida, pero no se ofrecen cifras concretas.

## Comparativa con modelos similares

No disponible. La model card no referencia otros LoRA comparables ni aporta métricas, y no se han encontrado en la información proporcionada datos que permitan comparar este adaptador con alternativas de la misma categoría. Por tanto, no se puede ofrecer una tabla fiable de parámetros, contexto, rendimiento, licencia y disponibilidad frente a otros LoRA de estilo anime 2.5D.

## Limitaciones y advertencias

- Compatibilidad restringida: el modelo está diseñado exclusivamente para Krea 2. La model card advierte de que no es compatible con FLUX.1, SDXL ni SD 1.5.
- La palabra de activación `mj25dstyle` es opcional, pero el autor recomienda usarla; sin ella, el efecto del estilo puede ser más débil de lo esperado.
- No se han publicado tipos de cuantización ni requisitos de VRAM, lo que dificulta planificar despliegues en GPU de gama media o con memoria reducida.
- No se documentan sesgos conocidos, ni datos de composición del dataset de entrenamiento, por lo que las afirmaciones sobre generalización facial se basan solo en la model card del autor y no en una evaluación independiente.
- La información de la model card está publicada en inglés y chino; no hay directrices de prompts en castellano ni evaluación de sesgo lingüístico en castellano.
- La licencia es apache-2.0, por lo que el uso comercial del adaptador está permitido, pero conviene revisar que la licencia del modelo base Krea 2 y el uso de imágenes de entrenamiento permitan su explotación comercial en producción.
- Riesgo de alucinación: al tratarse de un generador de imágenes, no aplica en el sentido textual; sin embargo, el estilo puede introducir artefactos o un exceso de halación cuando la fuerza del LoRA se ajusta por encima del rango recomendado.
- El tamaño reducido del repositorio (0,3 GB) y el número de descargas (0 en el momento de la consulta) indican que la comunidad de uso y las pruebas de producción son todavía muy limitadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hogolic/Lumia-2.5D-Krea2-Cinematic-Anime-LoRA
- Archivos del modelo: https://huggingface.co/hogolic/Lumia-2.5D-Krea2-Cinematic-Anime-LoRA/tree/main
- Modelo base mencionado: `krea/Krea-2-Turbo` (referencia de la model card; no se han encontrado enlaces directos en la información proporcionada)
- Modelo de entrenamiento mencionado: `krea/Krea-2-Raw` (referencia de la model card; no se han encontrado enlaces directos en la información proporcionada)
