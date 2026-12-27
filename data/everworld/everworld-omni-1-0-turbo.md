# EverWorld/EverWorld-Omni-1.0-Turbo

## Resumen

EverWorld-Omni-1.0-Turbo es un modelo de generacion conjunta de video y audio de 33.122.992.896 parametros (unos 61,73 GiB en pesos safetensors repartidos en 15 shards) publicado por EverWorld el 24 de diciembre de 2026. Se distribuye como el ajuste fino "Turbo" de EverWorld-Omni-1.0 (version Base de 50 pasos) y su proposito central es el parcheo de condicionamiento compuesto, que la documentacion del autor denomina Compose2VA / Composed2VA: combinar un primer fotograma o un par de fotogramas clave con referencias de imagen, video o audio para generar un plano de video a 24 fps y sonido estereo a 32 kHz sincronizado.

La relevancia inmediata del checkpoint esta en su contrato de muestreo: 6 pasos de inferencia con renoise estocastico desplazado (video shift = 12, audio shift = 3, CFG = 1) y sin necesidad de cargar los pesos del modelo Base ni un LoRA adicional. Eso reduce drasticamente el coste de inferencia frente al Base de 50 pasos, a costa, segun el propio autor, de recomendar el Base cuando haya pares de fotogramas clave con multiples referencias.

Es un modelo derivado de MiniMax-H3 bajo la MiniMax H3 Community License Agreement, con una restriccion territorial relevante para nuestro entorno: el territorio aplicable excluye explicitamente la Union Europea, Reino Unido, Corea del Sur y Estados Unidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de difusion del linaje MiniMax-H3 (diffusers::MiniMaxH3ModularPipeline), con rutas `transformer` y `transformer_ref` que resuelven a la misma carpeta `transformer/` |
| Parametros totales | 33.122.992.896 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica en sentido textual; la salida se especifica en duracion: objetivo del SDK de 5 a 15 s, alineada a la rejilla de fotogramas) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar; no se documentan GGUF ni variantes de baja precision) |
| Idiomas soportados | no disponibles (el modelo genera audio, pero no se declara cobertura de idiomas) |
| Licencia | other / minimax-h3-community-license-agreement |
| Formato de pesos | safetensors (15 shards en `transformer/`, tamano de repo 132,6 GB) |

## Arquitectura y entrenamiento

No se han publicado detalles de la arquitectura interna mas alla de lo que revela la metadata de diffusers: el modelo se ejecuta con `MiniMaxH3ModularPipeline` y expone dos modulos de transformador (`transformer` y `transformer_ref`) que, en este checkpoint Turbo, apuntan ambas a la misma carpeta `transformer/`. Genera de forma conjunta video a 24 fps y audio estereo a 32 kHz, lo que implica dos dominios de ruido con desplazamientos de schedule distintos: `video shift = 12` y `audio shift = 3`. La muestra se obtiene con 6 pasos y renoise estocastico desplazado, con una secuencia de "base noise knots" fijada en `[1.0, 0.75, 0.50, 0.25, 0.10, 0.04, 0.0]` y `CFG = 1`.

El entrenamiento se describe como una destilacion/ajuste fino de pocos pasos (tags `few-step` y `distillation`) sobre el modelo Base EverWorld-Omni-1.0 de 50 pasos, de modo que el checkpoint Turbo funciona de forma autonoma: no requiere los pesos del Base ni un LoRA extra. La model card menciona el dataset EverWorld/EverWorld-Omni-1.0-MultiRef300 como apoyo para el entrenamiento con multiples referencias. No se especifican numero de tokens o de pares video-audio, composicion del dataset, ni procesos de RLHF o DPO; no disponible. Para los casos de condicionamiento compuesto con varios elementos de referencia y un par de fotogramas clave, el autor recomienda explicitamente usar el Base de 50 pasos en lugar de Turbo.

## Capacidades

- Generacion de video a partir de texto (`text-to-video`) y a partir de imagen (`image-to-video`), con pipeline declarado `image-text-to-video`.
- Generacion directa de audio sincronizado con el video: `text-to-audio-video`, `image-to-audio-video` y `reference-to-audio-video` (audio estereo a 32 kHz, video a 24 fps).
- Condicionamiento compuesto (Compose2VA / Composed2VA): primer fotograma o par de fotogramas clave (inicio y fin) combinados con referencias de imagen, video o audio. Las referencias se indexan en el prompt como `<Picture 1>`, `<Picture 2>`, etc.
- Casting de referencia: usar una imagen de referencia para introducir un personaje o voz concretos en la escena generada.
- Generacion de planos de 5 a 15 s mediante el SDK, alineados a la rejilla de fotogramas.
- Modo de pocos pasos (6 pasos) que permite iterar sin cargar el modelo Base.
- Integracion con ComfyUI (checkpoint companion EverWorld-Omni-1.0-ComfyUI) y con diffusers.
- Soporte de offload a CPU (`--cpu-offload` en el SDK) para entornos con memoria escasa.
- No se documentan tool calling, capacidades de agente, modo de razonamiento ni control de camara mas alla del condicionamiento por fotogramas clave.

## Casos de uso

- Prototipado rapido de storyboards: generar planos de 5 a 15 s con dialogo y sonido sincronizado a partir de un primer fotograma y un texto. Los 6 pasos de Turbo permiten probar decenas de variantes por sesion de trabajo.
- Previsualizacion de anuncios para comercio electronico: partir de la foto de producto como primer fotograma, anadir una referencia de imagen para la escena y obtener un clip corto con audio de ambiente para validar el concepto antes de producción.
- Casting de personajes consistente en series de planos: usar una imagen de referencia del personaje que aparece en cuadro y fijar el primer fotograma con otro retrato, tal como describe el ejemplo `portraits` de la model card.
- Doblaje y Foley generativo: alimentar `audio:voice.wav` como referencia (con permiso de uso) y condicionar el plano para que el video genere el ambiente y la voz sincronizados a 32 kHz estereo.
- Internacionalizacion audiovisual: generar la misma escena con la misma referencia de personaje y voz en distintos idiomas de audio, sujeto a la cobertura linguistica real, que no se documenta; requiere validacion manual.
- Experimentacion academica reproductible: Turbo sirve como baseline barato (6 pasos) frente al Base de 50 pasos para medir calidad percibida y sincronia audio-video por coste de inferencia.
- Generacion de transiciones con dos fotogramas clave: fijar primer y ultimo fotograma (`--first-frame` y `--last-frame`) para interpolar un plano completo con sonido; el autor recomienda el Base cuando se combinan varios elementos de referencia con un par de fotogramas clave.
- Integracion en nodos de ComfyUI: construir grafos en los que el modelo aporta la capa audiovisual de un pipeline mayor de post-produccion creativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta el contrato de muestreo (6 pasos, shifts 12 y 3, CFG 1) y la comparacion cualitativa en un video de 90 segundos entre Turbo de 6 pasos y Base de 50 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors suman 66.280.504.248 bytes (61,73 GiB) para el backbone; a ellos hay que sumar los encoders/decoders de video y audio y el coste de activaciones para resoluciones como 1344x768. No se publica una cifra de VRAM recomendada; no disponible.
- El SDK proporciona `--cpu-offload`, pensado precisamente para escenarios con menos memoria de GPU que la necesaria para cargar el checkpoint completo. No se cuantifica la penalizacion de velocidad de esa opcion.
- GPU recomendadas: no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion proporcionada; con 61,73 GiB en pesos, una unica GPU consumer de 24 GB no puede alojar el modelo sin descarga parcial, y no se confirma que el offload de CPU permita inferencia en Time-to-Video razonable.
- Opciones de despliegue: `everworld-omni` (SDK CLI con `--variant turbo`, `--cpu-offload`, `--first-frame`, `--ref`, `--last-frame`, `--seed`, `--duration`, `--width`, `--height`), `diffusers` mediante `MiniMaxH3ModularPipeline`, y ComfyUI (checkpoint companion). No se menciona vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no aplican a un modelo de difusion audiovisual.
- Latencia y throughput estimados: no disponible. El unico dato relacionado es el numero de pasos (6 frente a 50 del Base), que sugiere un coste de denoising aproximadamente ocho veces menor, sin cifras medidas publicadas.
- Almacenamiento: el repositorio ocupa 132,6 GB, y el autor advierte de que, al actualizar una instalacion existente, deben refrescarse los 15 shards del transformador conjuntamente; se publican sumas SHA256 tanto del paquete como del transformador.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos de muestreo | Salida | Contexto de condicionamiento | Licencia |
|---|---|---|---|---|---|
| EverWorld-Omni-1.0-Turbo | 33,1 B | 6 | 24 fps + 32 kHz estereo | primer/ultimo fotograma mas referencias de imagen/video/audio | MiniMax H3 Community License (territorio excluye UE, UK, Corea del Sur y EE. UU.) |
| EverWorld-Omni-1.0 (Base) | no disponible en la informacion proporcionada | 50 | 24 fps + 32 kHz estereo | igual, recomendado para pares de fotogramas clave con varias referencias | MiniMax H3 Community License |
| MiniMax-H3 | no disponible | no disponible | no disponible | no disponible | MiniMax H3 Community License |

No dispongo de datos verificados de otros generadores audiovisuales comparables en la informacion proporcionada, por lo que no se incluyen cifras de rendimiento de alternativas.

## Limitaciones y advertencias

- Restriccion territorial grave para nuestro entorno: el "Applicable Territory" de la MiniMax H3 Community License excluye la Union Europea, Reino Unido, Corea del Sur y Estados Unidos. Al descargar, el usuario confirma que se encuentra en el territorio aplicable. Esto impide su uso legal en Espana bajo esta licencia tal cual esta redactada.
- Al ser un "Model Derivative" de MiniMax-H3, las restricciones de la licencia original y su Acceptable Use Policy se heredan.
- Calidad inferior al Base en condicionamiento compuesto complejo: el propio autor recomienda el modelo de 50 pasos para pares de fotogramas clave con multiples referencias.
- Riesgo de alucinacion audiovisual: al generar audio y video de forma conjunta, puede producirse desincronia labial, artefactos de audio y objetos que aparecen o desaparecen entre fotogramas; no se documentan metricas de fidelidad.
- Cobertura linguistica no declarada: no se especifican idiomas soportados para el audio generado.
- Uso de referencias de audio e imagen: el ejemplo de clonacion de voz exige audio "con permiso de uso"; las imagenes de demostracion provienen de MultiRef-Compass bajo CC BY 4.0, lo que no otorga permisos sobre identidades de personas reales.
- No se documentan sesgos conocidos ni evaluaciones de seguridad especificas; no disponible.
- Consistencia de resultados: la propia model card advierte de que "results can vary by runtime", por lo que la reproducibilidad exacta con la misma semilla no esta garantizada entre entornos.
- Advertencia operativa: al actualizar, hay que reemplazar los 15 shards del transformador a la vez para evitar mezclas de versiones; verificar con los ficheros SHA256SUMS publicados.
- No hay informacion sobre cuantizaciones, lo que limita el despliegue en GPU de consumo y obliga a offload a CPU o a hardware de alta memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-Turbo
- Modelo Base (50 pasos): https://huggingface.co/EverWorld/EverWorld-Omni-1.0
- ComfyUI companion: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-ComfyUI
- Version Turbo anterior (revision): https://huggingface.co/EverWorld/EverWorld-Omni-1.0-Turbo/tree/c73952f65575234ee6c107b20508a4ed93419599
- Repositorio GitHub: https://github.com/everworld-games/EverWorld-Omni
- MiniMax-H3 (modelo del que deriva): https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-Turbo/blob/main/LICENSE
- NOTICE: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-Turbo/blob/main/NOTICE
- Checksums del paquete: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-Turbo/blob/main/SHA256SUMS
- Checksums del transformador: https://huggingface.co/EverWorld/EverWorld-Omni-1.0-Turbo/blob/main/transformer/SHA256SUMS
- Dataset de entrenamiento: https://huggingface.co/datasets/EverWorld/EverWorld-Omni-1.0-MultiRef300
- Dataset de imagenes MultiRef-Compass (CC BY 4.0): https://huggingface.co/datasets/zxhhhhhh/MultiRef-Compass
- Pelicula de presentacion (ingles): https://huggingface.co/EverWorld/EverWorld-Omni-1.0/resolve/main/assets/film-v3/omni.en.mp4
- Pelicula de presentacion (chino): https://huggingface.co/EverWorld/EverWorld-Omni-1.0/resolve/main/assets/film-v3/omni.zh.mp4
- Reproductor del proyecto: https://everworld.games/en/omni/#film
- Prompt del ejemplo portraits: https://huggingface.co/EverWorld/EverWorld-Omni-1.0/resolve/main/assets/compose2va/portraits.txt
- Creditos de la pelicula: https://huggingface.co/EverWorld/EverWorld-Omni-1.0/blob/main/assets/film-v3/credits.txt
