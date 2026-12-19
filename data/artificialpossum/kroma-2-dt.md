# artificialpossum/Kroma-2-DT

## Resumen

Kroma-2-DT es un checkpoint de difusion para generacion de imagenes, publicado por el usuario artificialpossum en Hugging Face. No es un modelo de lenguaje: es un merge de LoRAs de Krea 2 (incluyendo varias versiones de Kroma 2) integrados sobre las bases Krea 2 Raw y Krea 2 Turbo, con el objetivo declarado de funcionar correctamente dentro de DrawThings, una aplicacion de inferencia local para macOS y dispositivos Apple.

El foco del autor es el fotorrealismo y la emulacion de medios analogicos (pelicula fotografica antigua), aunque la model card afirma que conserva todas las capacidades de Krea 2 y anade algunas adicionales. El autor lo describe como una version "decensored" de Krea 2 con un horizonte de conocimiento ampliado, y advierte explicitamente de que no debe usarse para fines daninos.

La relevancia practica es acotada: se trata de un modelo derivado de terceros, sin ficha tecnica formal, sin licencia declarada en los metadatos y con un repositorio de 292 GB que contiene checkpoints y LoRAs extraidos. La version 6.4a se presenta como la ultima prevista del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion derivado de Krea 2 Raw y Krea 2 Turbo; no se detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en safetensors sin cuantizar |
| Idiomas soportados | no disponible (prompts en texto; el autor no especifica idiomas) |
| Licencia | no disponible en los metadatos del repositorio |
| Formato de pesos | safetensors (checkpoints completos y LoRAs) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base. La model card se limita a indicar que el modelo es un merge de varias LoRAs de Krea 2 (incluidas distintas versiones de Kroma 2) fusionadas sobre Krea 2 Raw y Krea 2 Turbo, y que se extrajeron LoRAs adicionales a partir de ese merge. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de ajuste por preferencias, que en cualquier caso no aplican del mismo modo a un modelo de difusion.

El checkpoint principal, Krea 2 KromaMix 6.4a, incorpora un 75 % de Turbo "horneado" sobre la base Raw, lo que permite generar con pocos pasos. Se distribuyen tambien una variante Turbo pura (etiquetada como v6.2), dos LoRAs de extraccion (v6.4a_s93_e95 y v6.4a_r256) y un LoRA Turbo (K2_Turbo-v9a_r256) extraido por el propio autor para usar con Krea 2 Raw. El autor indica que las LoRAs extraidas no alcanzan la calidad del modelo completo y recomienda ejecutar el checkpoint entero cuando sea posible.

Los parametros de inferencia recomendados son: resolucion de 1,5 a 2,0 megapixeles (por ejemplo 1536x1024 o 1920x1280), CFG de 1,0, sampler TCD al 10 % de SSS (no TCD Trailing), Euler A Trailing o DDIM Trailing, shift de 3,50, y entre 22 y 25 pasos para TCD y DDIM Trailing (25-28 para Euler A Trailing). La variante Turbo reduce a 10 pasos con TCD y Euler A Trailing y a 8 con DDIM Trailing. El autor senala que a 10 pasos ya se obtiene un borrador aceptable.

## Capacidades

- Generacion de imagenes texto-a-imagen con foco en fotorrealismo.
- Emulacion de estetica de medios analogicos y pelicula antigua.
- Generacion de borradores rapidos en 10 pasos y refinado posterior en 22-28 pasos.
- Resoluciones de 1,5 a 2,0 megapixeles de forma nativa.
- Uso de LoRAs extraidas para aplicar el efecto sobre Krea 2 Turbo o Krea 2 Raw.
- Compatibilidad especifica con DrawThings mediante samplers TCD, Euler A Trailing y DDIM Trailing.
- El autor la describe como una version "decensored" con conocimiento ampliado respecto a Krea 2.
- No se documentan capacidades de edicion de imagen, inpainting, control por estructura, tool calling ni agentes.

## Casos de uso

- Retrato fotorrealista con acabado de pelicula analogica: el modelo esta optimizado para este escenario y funciona con CFG 1,0 y 22-25 pasos, lo que reduce el riesgo de artefactos tipicos de CFG alto.
- Generacion de imagenes de producto en resoluciones de 1536x1024 o 1920x1280: el rango de 1,5-2,0 MP recomendado encaja con formatos de catalogo y redes sociales sin reescalado posterior.
- Exploracion creativa rapida en local: la variante Turbo genera en 8-10 pasos, lo que permite iterar sobre prompts en equipos Apple con DrawThings antes de lanzar el render final con el checkpoint completo.
- Produccion de material visual con estetica retro para editorial, portadas o ilustracion: el sesgo hacia grano y color de pelicula reduce el trabajo de posprocesado.
- Integracion en flujos de trabajo de DrawThings en macOS: el modelo esta construido explicitamente para esa aplicacion, con samplers y shift documentados, lo que evita ajustes manuales.
- Aplicacion de un estilo concreto sobre Krea 2 Turbo mediante las LoRAs extraidas: para usuarios que ya tienen un pipeline con Krea 2 y quieren anadir el efecto sin sustituir el checkpoint base.
- Generacion de borradores para seleccion de composicion: con 10 pasos se obtiene una previsualizacion suficiente para descartar prompts antes de invertir el render completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas ni comparativas numericas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 292,0 GB, pero ese tamano corresponde al conjunto de checkpoints y LoRAs, no al peso de una sola carga en memoria.
- GPU recomendadas: no disponibles en la documentacion. El modelo esta orientado a DrawThings, es decir, a GPUs integradas de Apple Silicon mediante Metal.
- Cabe en GPU de consumo: no confirmado. El autor no publica requisitos minimos ni maximos de memoria unificada.
- Opciones de despliegue: DrawThings es el entorno documentado y el unico soportado explicitamente por el autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a modelos de difusion de este tipo.
- Latencia y throughput: no disponibles. El unico dato operativo es el numero de pasos recomendado (8-10 en Turbo, 22-28 en el checkpoint principal).

Advertencias de despliegue del propio autor: DrawThings fuerza el sampler a TCD Trailing al cambiar de modelo, lo que produce resultados visualmente peores que TCD, y activa Hi-Res Fix de forma automatica por encima de 1536x1024, funcion que no debe usarse con este modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kroma-2-DT | Checkpoint de difusion (merge de LoRAs sobre Krea 2) | no disponible | no aplica | no disponible | Hugging Face, repo de 292 GB |
| Krea 2 Raw | Checkpoint de difusion base | no disponible | no aplica | no disponible | Referenciado como base por el autor |
| Krea 2 Turbo | Checkpoint de difusion base (pocos pasos) | no disponible | no aplica | no disponible | Referenciado como base por el autor |

No se dispone de datos de rendimiento ni de especificaciones tecnicas de Krea 2 Raw y Krea 2 Turbo en la informacion proporcionada, por lo que la comparativa se limita a la relacion de derivacion: Kroma-2-DT es un merge construido sobre ambos y no un modelo independiente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. El autor lo describe como "decensored", lo que implica que se han relajado filtros de contenido del modelo base; no se especifica el alcance de esa relajacion.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de artefactos visuales propios de la difusion, agravado por el uso de CFG 1,0 y samplers trailing.
- Limitaciones de contexto o idioma: no hay informacion sobre el comportamiento con prompts en distintos idiomas ni sobre la longitud maxima de prompt.
- Restricciones de licencia: la licencia no esta declarada en los metadatos del repositorio. Al derivar de Krea 2, las condiciones de uso del modelo base probablemente aplican, pero no se documentan. No debe asumirse uso comercial libre.
- Caveats para produccion: el modelo esta construido y probado para DrawThings; no hay evidencia de funcionamiento en otros entornos. DrawThings impone cambios forzados de sampler y activa Hi-Res Fix por encima de 1536x1024, lo que puede degradar resultados si no se corrige manualmente. Las LoRAs extraidas rinden peor que el checkpoint completo segun el propio autor. El repositorio de 292 GB complica el almacenamiento y la distribucion. La version 6.4a se anuncia como la ultima, por lo que no cabe esperar mantenimiento posterior.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/artificialpossum/Kroma-2-DT
- Checkpoint Krea 2 Kroma Mix v6.4a: https://huggingface.co/artificialpossum/Kroma-2-DT/blob/main/Krea%202%20Kroma%20Mix%20v6.4a.safetensors
- Checkpoint Krea 2 Kroma Mix Turbo v6.2: https://huggingface.co/artificialpossum/Kroma-2-DT/blob/main/Krea%202%20Kroma%20Mix%20Turbo%20v6.2.safetensors
- LoRA K2_KromaMix-v6.4a_s93_e95: https://huggingface.co/artificialpossum/Kroma-2-DT/blob/main/K2_KromaMix-v6.4a_s93_e95.safetensors
- LoRA K2_KromaMix-v6.4a_r256: https://huggingface.co/artificialpossum/Kroma-2-DT/blob/main/K2_KromaMix-v6.4a_r256.safetensors
- LoRA Turbo K2_Turbo-v9a_r256: https://huggingface.co/artificialpossum/Kroma-2-DT/blob/main/K2_Turbo-v9a_r256.safetensors
- Especificacion de model cards de Hugging Face (referencia citada en la model card): https://github.com/huggingface/hub-docs/blob/main/modelcard.md?plain=1
- Documentacion de model cards: https://huggingface.co/docs/hub/model-cards
