# GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit

## Resumen

LFM3-VL-2B-Uncensored-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por el usuario GCSA-AiLab. Se trata de un modelo de vision y lenguaje de aproximadamente 2.000 millones de parametros, orientado a dispositivos edge (Apple Silicon), que procesa entradas de imagen y texto para generar respuestas conversacionales. La variante "Uncensored" indica que se ha aplicado una modificacion del comportamiento de rechazo (abliteration) respecto al checkpoint original.

El modelo base, LFM3-VL-2B, pertenece a la familia LFM3 de LiquidAI y esta disenado para despliegues ligeros con requisitos de memoria reducidos. La version aqui descrita anade la cuantizacion 6-bit en formato MLX (safetensors), lo que reduce el peso en disco a aproximadamente 1,678 GiB y facilita la ejecucion en equipos con memoria unificada limitada. El pipeline declarado es image-text-to-text, con soporte para ingles y chino.

Su relevancia radica en combinar capacidades multimodales con un tamano muy contenido y un formato optimizado para el ecosistema MLX de Apple, lo que permite ejecutar tareas de vision-lenguaje en portatiles y equipos de sobremesa con Apple Silicon sin depender de GPU dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal LFM3-VL, familia LFM3 de LiquidAI) |
| Parametros totales | no disponible (el nombre indica 2B; recuento sin verificar) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit (MLX) |
| Idiomas soportados | en, zh |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base LFM3-VL-2B ni los datos de entrenamiento utilizados. Se sabe que el modelo original es un checkpoint multimodal de LiquidAI etiquetado como `lfm3_vl`, con pipeline `image-text-to-text`, lo que implica un componente de vision acoplado a un modelo de lenguaje. La informacion disponible no especifica si emplea atencion estandar, atencion lineal u otra variante, ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO.

La variante publicada por GCSA-AiLab incorpora dos modificaciones respecto al original: una cuantizacion a 6 bits en formato MLX y una alteracion del comportamiento de rechazo (etiquetada como "Uncensored" y asociada al tag `abliterix`). La model card advierte explicitamente de que estos cambios en el comportamiento de rechazo pueden debilitar las salvaguardas del modelo. No se proporcionan detalles tecnicos sobre el procedimiento de abliteration aplicado ni sobre la evaluacion del impacto en calidad.

## Capacidades

- Generacion de texto conversacional a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Comprension de imagenes combinada con instrucciones en lenguaje natural.
- Soporte multilingue limitado a ingles y chino.
- Ejecucion en dispositivos edge mediante el framework MLX de Apple.
- Capacidad de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking mode): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Descripcion de imagenes en local: el modelo puede generar descripciones textuales de fotografias o capturas en equipos Apple Silicon, sin enviar datos a servicios en la nube, gracias a su formato MLX y su tamano reducido.
- Asistencia visual para accesibilidad: integrado en aplicaciones de escritorio para macOS, puede narrar el contenido de imagenes a usuarios con discapacidad visual en tiempo real.
- Clasificacion y extraccion de informacion de documentos escaneados: el modelo puede recibir una imagen de un recibo o formulario y devolver campos estructurados en texto, util en flujos de digitalizacion local.
- Prototipado rapido de aplicaciones multimodal: al ejecutarse en portatiles con Apple Silicon, permite a desarrolladores iterar sobre prompts y flujos de vision-lenguaje sin infraestructura GPU dedicada.
- Moderacion o analisis de contenido visual en entornos controlados: en escenarios donde se requiere un modelo sin filtros de rechazo (con las advertencias de seguridad correspondientes), puede emplearse para analizar imagenes que otros modelos rechazarian.
- Educacion y demostraciones tecnicas: sirve como ejemplo practico de cuantizacion 6-bit en MLX y de despliegue de modelos multimodales en edge para cursos o talleres.
- Chat multimodal en aplicaciones de escritorio: integrado mediante MLX-VLM en una app nativa, puede mantener conversaciones en las que el usuario adjunta imagenes y recibe respuestas en ingles o chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion de origen corresponde al checkpoint BF16 original, pero no incluye cifras concretas ni comparativas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa aproximadamente 1,678 GiB en disco para los pesos en 6 bits; la memoria en tiempo de ejecucion sera algo superior (no se proporciona cifra exacta).
- GPU recomendadas: hardware Apple Silicon (serie M) con soporte MLX; no se indican modelos concretos de GPU NVIDIA.
- Compatibilidad con GPU consumer: disenado para Apple Silicon; no se indica soporte para GPU consumer NVIDIA o AMD en este formato.
- Opciones de despliegue: MLX-VLM con soporte para LFM3-VL, conservando el procesador de imagenes. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-MLX-6bit | no disponible (nombre indica 2B) | no disponible | imagen-texto | lfm1.0 | MLX safetensors 6-bit |
| LiquidAI/LFM3-VL-2B (base) | no disponible (nombre indica 2B) | no disponible | imagen-texto | lfm1.0 | BF16 (original) |
| Otros modelos multimodales edge de ~2B | no disponible | no disponible | imagen-texto | variable | variable |

La informacion disponible solo permite comparar esta variante con su modelo base LiquidAI/LFM3-VL-2B, del que difiere por la cuantizacion 6-bit en MLX y la modificacion del comportamiento de rechazo. No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La modificacion del comportamiento de rechazo ("Uncensored") puede debilitar las salvaguardas del modelo; la propia model card recomienda revisar la calidad y seguridad de las salidas para la tarea concreta.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; al tratarse de un modelo de 2B, la fiabilidad factual sera previsiblemente limitada, aunque no hay datos que lo confirmen.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- La licencia lfm1.0 (LFM Open License v1.0) impone condiciones de uso que deben revisarse antes de un despliegue comercial; la model card exige conservar avisos de licencia, copyright y atribucion al redistribuir.
- El formato MLX limita el despliegue a entornos Apple; no es directamente utilizable en infraestructura NVIDIA sin conversion.
- La cuantizacion 6-bit puede degradar la calidad respecto al checkpoint BF16 original; no se aportan metricas comparativas.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La model card advierte de que una descarga correcta no garantiza que MLX-VLM u otro backend puedan ejecutar el modelo.

## Enlaces

- [Hugging Face: GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit](https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit)
- [Modelo base: LiquidAI/LFM3-VL-2B](https://huggingface.co/LiquidAI/LFM3-VL-2B)
- [Licencia LFM Open License v1.0](https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit/blob/main/LICENSE)
- [Guia original del autor](https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX/blob/4e9ff24fec22dcd884882448d968a234c673edb6/README.md)
- [Ficheros fuente (commit 4e9ff24f)](https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX/tree/4e9ff24fec22dcd884882448d968a234c673edb6)
- [Documentacion en ingles](https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit/blob/main/docs/en.md)
- [Documentacion en chino simplificado](https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit/blob/main/docs/zh-CN.md)
