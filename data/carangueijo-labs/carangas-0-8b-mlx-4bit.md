# Carangueijo-Labs/Carangas-0.8B-MLX-4bit

## Resumen

Carangas-0.8B-MLX-4bit es la version cuantizada a 4 bits en formato MLX del modelo base Carangas-0.8B, desarrollado por Carangueijo-Labs. Se trata de un modelo de lenguaje de aproximadamente 0,75B-0,8B parametros, orientado principalmente al portugues de Brasil (pt-br) con soporte secundario de ingles, y empaquetado especificamente para ejecucion en Apple Silicon (M1/M2/M3/M4) mediante la libreria `mlx` y `mlx-lm`.

El modelo se distribuye bajo licencia Apache-2.0 y su relevancia radica en ofrecer una alternativa ligera y ejecutable localmente en hardware de consumo de Apple para tareas en portugues brasileno. La arquitectura declarada en los tags es `qwen3_5`, lo que sugiere una base derivada de la familia Qwen 3.5, aunque la model card no aporta detalles adicionales sobre la arquitectura interna.

Es importante destacar que el propio autor advierte en la model card que la cuantizacion a 4 bits es demasiado agresiva para un modelo de este tamano y degrada el conocimiento factual, recomendando la version 8-bit o el GGUF `q8_0` para uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun tags; detalles no disponibles) |
| Parametros totales | ~0,75B (segun advertencia de la model card; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); el autor recomienda 8-bit o GGUF q8_0 |
| Idiomas soportados | portugues (pt-br) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (4-bit) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo pertenece a la familia `qwen3_5` segun los tags de Hugging Face, pero la model card no detalla la arquitectura concreta (transformer denso, MoE, hibrido, etc.). El modelo base es Carangueijo-Labs/Carangas-0.8B, del cual esta version es una cuantizacion MLX a 4 bits optimizada para Apple Silicon.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar. La model card menciona la existencia de un "modo thinking" configurable mediante `enable_thinking` en la plantilla de chat, lo que sugiere que el modelo base incorpora etiquetas think, aunque no se detallan las caracteristicas del entrenamiento.

## Capacidades

- Generacion de texto en portugues de Brasil e ingles.
- Modo "thinking" opcional, desactivable mediante `enable_thinking: false` en la configuracion de la plantilla de chat.
- Ejecucion local en Apple Silicon mediante `mlx-lm`.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni razonamiento multi-paso.
- Capacidades multilingues limitadas a pt y en segun los metadatos.

## Casos de uso

- Prototipado local en Mac: el modelo permite experimentar con generacion de texto en portugues brasileno directamente en un Mac con Apple Silicon usando `mlx-lm`, sin necesidad de GPU dedicada ni conexion a la nube.
- Asistentes conversacionales ligeros en portugues: adecuado para chatbots de bajo coste en aplicaciones donde el conocimiento factual no sea critico y se acepte la degradacion propia de la cuantizacion 4-bit.
- Generacion de texto creativo en pt-br: redaccion de borradores, resumenes o parafraseo en portugues brasileno en entornos de desarrollo local.
- Evaluacion de cuantizaciones: util como referencia para comparar el impacto de la cuantizacion 4-bit frente a 8-bit y BF16 en un modelo pequeno, tal como el propio autor sugiere.
- Educacion e investigacion: modelo de bajo coste para estudiar el comportamiento de modelos pequenos en portugues y el efecto de la cuantizacion en el conocimiento factual.
- Integracion en aplicaciones de escritorio para macOS: al estar en formato MLX, puede incrustarse en apps nativas de Apple Silicon con requisitos de memoria reducidos (repo de 0,4 GB).
- Filtrado o clasificacion de texto simple en pt-br: tareas de etiquetado o categorizacion de baja complejidad donde no se requiera precision factual alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona que, en pruebas del autor, la version 4-bit erro hechos que las versiones BF16 y 8-bit aciertan, sin aportar cifras concretas.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,4 GB, por lo que la inferencia en 4-bit requiere del orden de 0,5-1 GB de memoria unificada en Apple Silicon (estimacion a partir del tamano del repo; no confirmada por el autor).
- GPU recomendadas: Apple Silicon M1, M2, M3 o M4 (requisito explicito de la model card para MLX).
- Cabe en GPU de consumo: si, en cualquier Mac con chip de la serie M; no esta pensado para GPU NVIDIA.
- Opciones de despliegue: `mlx-lm` (chat y generate), con soporte de configuracion de plantilla de chat; el autor menciona tambien versiones 8-bit MLX y GGUF `q8_0` como alternativas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Carangas-0.8B-MLX-4bit | ~0,75B | no disponible | pt, en | Apache-2.0 | MLX 4-bit | Cuantizacion agresiva; el autor recomienda 8-bit |
| Carangas-0.8B-MLX-8bit | ~0,75B | no disponible | pt, en | Apache-2.0 | MLX 8-bit | Recomendado por el autor frente a 4-bit |
| Carangas-0.8B (BF16) | ~0,75B | no disponible | pt, en | Apache-2.0 | safetensors | Modelo base sin cuantizar |
| Qwen3.5 (familia base) | no disponible | no disponible | multilingue | no disponible | no disponible | Arquitectura de referencia segun tags |

## Limitaciones y advertencias

- La cuantizacion 4-bit degrada el conocimiento factual en un modelo de este tamano; el propio autor recomienda usar la version 8-bit o GGUF `q8_0`.
- Riesgo de alucinacion elevado, agravado por la cuantizacion agresiva.
- Cobertura linguistica limitada a portugues (pt-br) e ingles; no se garantiza buen rendimiento en otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con ventanas largas.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no es adecuado para pipelines que requieran esas funciones.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos completos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- El recuento de parametros no esta verificado; el tamano de pesos no debe inferirse de el.

## Enlaces

- Hugging Face: https://huggingface.co/Carangueijo-Labs/Carangas-0.8B-MLX-4bit
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-0.8B
- Version 8-bit recomendada: Carangas-0.8B-MLX-8bit (referenciada en la model card, sin URL directa)
