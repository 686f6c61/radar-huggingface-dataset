# LyliaEngine/KeyLimePie

## Resumen
KeyLimePie es un LoRA de generacion de imagenes texto-a-imagen publicado por LyliaEngine y construido sobre el modelo base OnomaAIResearch/Illustrious-xl-early-release-v0. Forma parte de la coleccion "Pie Models", una serie de adaptadores con nombre de tarta que cubren un espectro de estilos que va del anime 2D al semirrealismo. KeyLimePie se posiciona concretamente como la variante semirrealista de lustre suave (semi-real, soft lustre).

Tecnicamente es un adaptador de rango reducido para la libreria diffusers, no un modelo completo: se aplica sobre los pesos del UNet del checkpoint Illustrious XL y no incorpora un VAE ni un codificador de texto propio. El repositorio no declara parametros, longitud de contexto ni idiomas, y en la fecha de consulta registra cero descargas y cero likes, por lo que su adopcion en la comunidad es practicamente inexistente.

Su relevancia es limitada y de nicho: resulta util para quien quiera aplicar un acabado semirrealista suave sobre Illustrious XL sin sustituir el checkpoint base, con un coste de almacenamiento e inferencia muy bajo al ser un LoRA y con una licencia CDLA-Permissive-2.0 que permite uso comercial amplio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre UNet de difusion; modelo base Illustrious XL early release |
| Parametros totales | no disponible (depende del rango y modulos seleccionados del LoRA, no declarados) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; la ventana la fija el text encoder del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt se procesa en ingles en la practica, segun los ejemplos de la model card) |
| Licencia | CDLA-Permissive-2.0 |
| Formato de pesos | pesos de diffusers (adaptador LoRA; no se especifica safetensors GGUF en la informacion disponible) |

## Arquitectura y entrenamiento
KeyLimePie es un LoRA disenado para el pipeline text-to-image de diffusers y etiquetado con la plantilla `template:diffusion-lora`, lo que implica que se carga como adaptador sobre un modelo de difusion preentrenado. El base_model declarado es OnomaAIResearch/Illustrious-xl-early-release-v0, un checkpoint SDXL de la familia Illustrious orientado a ilustracion anime de alta resolucion. Al ser un adaptador, la arquitectura efectiva es la del UNet de SDXL (diT latente con bloques de atencion cruzada), y el LoRA modifica un subconjunto de sus matrices de proyeccion.

La model card no aporta informacion sobre el conjunto de datos de entrenamiento, el numero de imagenes o pasos, el rango del LoRA, la tasa de aprendizaje ni si hubo fases de ajuste adicionales. Tampoco documenta tecnicas de muestreo avanzadas. Los unicos parametros de inferencia recomendados son DPM++ 2M con programador Karras, 30 pasos, CFG 5, Hi-Res Fix activado en todas las imagenes y Adetailer opcional. La word de activacion es literalmente `None`, es decir, el autor no define trigger word temporal alguna.

## Capacidades
- Generacion de imagenes texto-a-imagen en estilo semirrealista con brillo suave, aplicable sobre Illustrious XL.
- Funciona sin palabra de activacion: el estilo se aplica a cualquier prompt valido del modelo base.
- Compatible con prompts negativos extensos (la model card incluye un negativo largo con `(worst quality:1.8)`, `low quality`, `bad hands`, `extra fingers`, etc.).
- Compatible con Hi-Res Fix y con postprocesado tipo Adetailer para corregir manos y rostros.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas.
- No es un modelo de lenguaje ni de vision-lenguaje: no hay generacion de texto, codigo, matematicas ni audio.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso
- Ilustracion semirrealista para proyectos personales: el LoRA empuja los resultados del checkpoint Illustrious hacia un acabado de lustre suave, util para retratos y escenas con iluminacion difusa sin cambiar de modelo base.
- Prototipado visual en pipelines de diseno: por su tamano reducido se puede cargar y descargar en segundos sobre el mismo UNet, lo que permite iterar entre variantes de la coleccion Pie Models en una misma sesion de generacion.
- Generacion de assets para juegos o narrativa visual con estetica anime semirrealista: los ajustes documentados (30 pasos, CFG 5, Hi-Res Fix) producen imagenes coherentes a resoluciones altas con coste de inferencia moderado.
- Ajuste de estilo sobre instalaciones existentes de Illustrious XL: al ser un adaptador, un estudio que ya tenga el checkpoint base puede incorporar el estilo sin duplicar pesos ni recalibrar su pipeline de diffusers.
- Experimentacion academica sobre adaptadores LoRA: el repositorio sirve como caso de estudio de adaptadores con licencia permisiva y trigger word nula, aunque con adopcion nula y sin datos de entrenamiento publicados.
- Generacion de retratos y avatares con postprocesado Adetailer: la combinacion de LoRA mas inversion de detalle por region mata parcialmente el defecto tipico de manos en SDXL, que la model card senala explicitamente en su prompt negativo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, aesthetic score) ni comparaciones con otros LoRA.

## Requisitos de hardware
- El LoRA en si ocupa muy poco: un adaptador de bajo rango sobre SDXL suele situarse en el orden de decenas a unos cientos de MB, aunque el tamanio exacto no esta declarado en la informacion disponible.
- La inferencia real exige cargar el modelo base Illustrious XL (SDXL early release). Un SDXL en fp16 necesita aproximadamente 6-8 GB de VRAM para el UNet mas el VAE y los text encoders; con Hi-Res Fix activado el pico de memoria sube por la atencion de alta resolucion.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) o GPUs de datacenter (A100, H100) para lotes grandes.
- Despliegue via diffusers (libreria declarada), ComfyUI, Automatic1111/Forge u otros frontends SDXL que acepten LoRA en formato diffusers o convertido.
- Latencia y throughput estimados: no disponibles; con 30 pasos, DPM++ 2M Karras, CFG 5 y Hi-Res Fix, la generacion tipica se mide en segundos por imagen en una RTX 4090, pero no hay datos publicados por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeyLimePie (LyliaEngine) | LoRA no cuantificado | no aplica | sin benchmarks publicados | CDLA-Permissive-2.0 | unsplash-like; 0 descargas, 0 likes en HF |
| Illustrious XL early release (OnomaAIResearch) | SDXL completo | no aplica | checkpoint de referencia con documentacion propia | no disponible en la informacion proporcionada | activo en HF, base de este LoRA |
| Otros LoRA Pie Models (coleccion del mismo autor) | no disponible | no aplica | no disponible | misma que el autor | nombre de tarta distinto, no confirmados en la informacion |
| Herramientas SDXL generalistas (no LoRA) | no disponible | no aplica | no disponible | no disponible | no disponible |

La comparativa cuantitativa no es posible: no hay benchmarks publicados para KeyLimePie y el autor no documenta parametros del adaptador.

## Limitaciones y advertencias
- Sesgos: al heredar de Illustrious XL, arrastra los sesgos del checkpoint base y del dataset de entrenamiento del LoRA, no documentado. No hay analisis de sesgo publicado.
- Riesgo de alucinacion visual: como todo modelo de difusion, genera contenido plausible pero no factual; no debe usarse para fines informativos o de verificacion.
- El base_model es una version early-release, lo que implica que la calidad del checkpoint subyacente puede ser inferior a versiones posteriores de Illustrious XL.
- La model card incluye prompts negativos muy agresivos y una caja de ejemplo con la palabra "adult, mature", senal de un estilo que puede derivar hacia contenido sugestivo; no se documenta filtrado de seguridad.
- Licencia CDLA-Permissive-2.0: permisiva para uso comercial, pero conviene revisar las condiciones del modelo base, ya que un LoRA no anula la licencia del checkpoint sobre el que se aplica.
- Estado del repositorio: publicado el 27 de diciembre de 2026 con 0 descargas y 0 likes, sin versionado adicional ni ficha tecnica extendida; es un artefacto practicamente sin validacion comunitaria.
- Sin trigger word (la word es `None`), el estilo puede no aplicarse de forma consistente segun el prompt.
- Idiomas no disponibles: el modelo no procesa prompts multilingues por diseno; la documentacion asume prompts en ingles.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/LyliaEngine/KeyLimePie
- Archivos y versiones: https://huggingface.co/LyliaEngine/KeyLimePie/tree/main
- Modelo base (OnomaAIResearch Illustrious XL early release): https://huggingface.co/OnomaAIResearch/Illustrious-xl-early-release-v0
- Galeria de ejemplo (segun model card): https://huggingface.co/LyliaEngine/KeyLimePie/tree/main/images
