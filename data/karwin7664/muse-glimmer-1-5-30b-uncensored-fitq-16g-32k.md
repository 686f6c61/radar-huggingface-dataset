# karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-16G-32k

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-FITQ-16G-32k es un checkpoint cuantizado de tipo "image-text-to-text" derivado de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, publicado por el usuario karwin7664 el 22 de diciembre de 2026. Se distribuye en el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), un formato de cuantizacion con trellis que el autor describe como portable entre distintas arquitecturas CUDA (`sm_70` en adelante) y Metal, con un presupuesto objetivo de 16 GiB de VRAM y una ventana de contexto de 32k.

El modelo resuelve el problema de ejecutar un modelo de clase 30B en GPUs consumer o de gama profesional con 16 GB de memoria, mediante una cuantizacion a 2,93 bits por peso (13,86 GB de tamano efectivo) verificada con `fitq verify`. Su relevancia practica radica en que permite inferencia multimodal (imagen y texto) en hardware como la RTX A4000 (`sm_86`), que el propio autor cita como referencia.

La nomenclatura es enganosa en cuanto a los metadatos: el nombre indica 30B, pero los metadatos del Hub registran 2.772.159.744 parametros de pesos completos. Esa discrepancia debe tenerse en cuenta al planificar el despliegue. El modelo se publica bajo licencia Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal de imagen y texto; detalles del transformer no publicados en la informacion disponible) |
| Parametros totales | 2.772.159.744 segun los metadatos del Hub (el nombre del repositorio indica 30B; discrepancia no aclarada por el autor) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32k (objetivo de la conversion) |
| Tipos de cuantizacion | FITQ 1.0 (.fitq), cuantizacion trellis, 2,93 bits por peso, KV cache en `q8` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ 1.0 (`.fitq`); el repositorio tambien incluye la etiqueta `gguf` |

Otros datos de la ficha del autor: tamano efectivo de 13,86 GB, verificacion de integridad `fitq verify PASS` con SHA-256 documentado en `SHA256SUMS.txt`, calidad de conversion `--quality fast`, tamano del repositorio de 15,3 GB y 427 descargas.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: no se documenta si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, cabezas de atencion o dimension del estado oculto. Lo unico que se puede afirmar es que el pipeline declarado es `image-text-to-text`, por lo que el modelo procesa entradas de imagen y texto y genera texto, y que procede del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, que a su vez es un modelo sin censura (sin ajuste de rechazo) del que no se proporcionan datos de entrenamiento.

Respecto al proceso de cuantizacion, la model card indica que el checkpoint fue convertido y verificado automaticamente con la herramienta `fitq-Volta` (conversor y verificador FITQ 1.0 / FITQ-128) en la infraestructura denominada EPYC2 FITQ Model Factory. El formato FITQ 1.0 se presenta como un formato de cuantizacion trellis independiente del hardware: el mismo archivo `.fitq` puede usarse en Ampere (RTX 30 / A100), Ada (RTX 40), Hopper (H100), Blackwell (RTX 50), Volta (V100) y Apple Metal. No se publican datos sobre el conjunto de datos de entrenamiento original, el numero de tokens procesados, ni si hubo etapas de RLHF, DPO u otro ajuste por preferencias.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational`.
- Procesamiento de entradas multimodal de imagen y texto con generacion de texto, segun el pipeline `image-text-to-text`.
- Ventana de contexto de 32k tokens, suficiente para conversaciones multi-turno largas y documentos extensos.
- Ejecucion en GPUs NVIDIA con arquitecturas CUDA `sm_70` o superiores y en Apple Metal, gracias al formato FITQ portable.
- Inferencia con KV cache cuantizada en `q8`, lo que reduce el consumo de memoria durante la generacion.
- El modelo base es una variante "Uncensored", es decir, sin ajuste de alineacion orientado a rechazar peticiones; esto afecta al estilo de respuesta, no a capacidades tecnicas adicionales.
- Soporte de tool calling, function calling, modo de razonamiento explicito, agentes multi-paso y capacidades de audio: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Atencion al cliente automatizada con imagenes: el modelo acepta entradas de imagen y texto, de modo que puede gestionar conversaciones donde el usuario adjunta capturas de pantalla o fotografias de un producto; la ventana de 32k permite mantener el historial completo de la interaccion.
- Analisis de documentos escaneados en local: con 13,86 GB de pesos y KV en `q8`, cabe en una RTX A4000 de 16 GB, lo que permite desplegar extraccion de texto y resumen de facturas o formularios en una estacion de trabajo sin depender de la nube.
- Asistente multimodal en entornos con requisitos de privacidad: al ejecutarse en GPU local con formato FITQ portable, es adecuado para entornos donde las imagenes no pueden salir de la organizacion, como diagnostico preliminar o revision de inventario.
- Prototipado rapido de aplicaciones vision-lenguaje: las 427 descargas y el tamano de 15,3 GB del repositorio lo hacen practico para desarrolladores que quieren probar un pipeline `image-text-to-text` en una unica GPU consumer antes de escalar a un modelo mayor.
- Investigacion sobre comportamiento de modelos sin censura: al derivar de una variante "Uncensored", sirve para estudiar tasas de rechazo, sesgos y fidelidad de respuesta en escenarios controlados frente a modelos alineados.
- Despliegue en infraestructura heterogenea: la portabilidad declarada del archivo `.fitq` entre `sm_70`, `sm_80`, `sm_89`, `sm_90`, Blackwell y Metal permite reutilizar el mismo checkpoint en flotas que mezclan V100, A100, RTX 40 y portatiles Apple.
- Generacion de descripciones de imagenes en catalogos: el modelo puede producir texto descriptivo a partir de fotografias para fichas de producto o metadatos de busqueda, con latencia local y sin coste por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K, evaluaciones de vision ni comparativas frente a otros modelos; tampoco se documentan latencias ni throughput medidos.

## Requisitos de hardware

- VRAM estimada: 16 GiB, segun el presupuesto objetivo del autor (modelo en 13,86 GB efectivos a 2,93 bpw mas KV cache en `q8` para 32k de contexto).
- GPU de referencia citada: NVIDIA RTX A4000 de 16 GB (`sm_86`).
- GPU compatibles segun la documentacion del autor: Volta (V100, `sm_70`), Ampere (RTX 30, A100, CMP 170HX, `sm_80`/`sm_86`), Turing (`sm_75`), Ada (RTX 40, L40S, RTX 6000 Ada, `sm_89`), Hopper (H100, H200, GH200, `sm_90a`) y Blackwell (B200, B300, RTX PRO 6000, RTX 50, DGX Spark, `sm_100a`/`sm_120a`).
- Cabe en GPU consumer: si, en modelos con 16 GB o mas de VRAM (por ejemplo RTX 4080 16 GB, RTX 4090 24 GB o RTX 5080/5090), siempre que se respete el presupuesto de 16 GiB. En GPUs de 8-12 GB no cabe a esta cuantizacion.
- Es compatible con Apple Metal segun el autor.
- Opciones de despliegue: el modelo esta pensado para los motores del ecosistema CUDAXceed (repositorio principal y forks AmpereXceed-Dense, VoltaXceed-Dense, TuringXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense) y la herramienta de cuantizacion `fitq-Volta`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; la etiqueta `gguf` aparece en los tags del repositorio, pero no hay instrucciones de uso publicadas para ese formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-16G-32k | 2.772.159.744 segun metadatos del Hub (nombre indica 30B) | 32k | FITQ 1.0, 2,93 bpw, 13,86 GB | Apache 2.0 | Cuantizacion derivada, verificada con `fitq verify` |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | no disponible en la informacion | no disponible | no disponible (modelo base sin cuantizar) | Apache 2.0 | Modelo original del que deriva esta ficha |
| Otros modelos multimodales de 30B en GGUF | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparativa con alternativas de la misma categoria no se puede completar con datos de la informacion disponible. Lo unico contrastable es que esta ficha es una cuantizacion del modelo base, con licencia Apache 2.0 en ambos casos y con un objetivo de despliegue en 16 GB.

## Limitaciones y advertencias

- Discrepancia de parametros: el nombre del repositorio indica 30B, pero los metadatos del Hub registran 2.772.159.744 parametros. Antes de planificar recursos conviene verificar el modelo base real, ya que el tamano efectivo (13,86 GB) es coherente con una cuantizacion muy agresiva o con un modelo de menor numero de parametros.
- Cuantizacion agresiva: 2,93 bits por peso es una tasa baja; cabe esperar degradacion de calidad frente al modelo base sin cuantizar, especialmente en tareas de razonamiento, matematicas y seguimiento de instrucciones no documentado.
- Calidad de conversion `--quality fast`: la model card indica que la conversion se hizo en modo rapido, no en modo de calidad maxima.
- Modelo sin censura: la variante "Uncensored" no aplica ajustes de alineacion orientados a rechazar peticiones, por lo que puede generar contenido inapropiado, ofensivo o incorrecto. No es adecuado para aplicaciones orientadas al publico sin una capa de moderacion adicional.
- Riesgo de alucinacion: no hay evaluaciones publicadas que midan la tasa de alucinacion, ni en texto ni en descripcion de imagenes.
- Idiomas: no se documenta la lista de idiomas soportados, por lo que no se puede garantizar un rendimiento correcto en castellano u otros idiomas.
- Dependencia de un ecosistema concreto: el despliegue recomendado pasa por los motores CUDAXceed y `fitq-Volta`; no hay documentacion de soporte en vLLM, llama.cpp, Ollama o TGI, lo que limita la integracion en infraestructuras existentes.
- Licencia: Apache 2.0 permite uso comercial, pero al tratarse de una obra derivada se deben conservar los avisos de licencia y atribucion del modelo base, tal como indica la propia model card.
- Mantenimiento y reputacion: el repositorio tiene 0 likes y 427 descargas, sin discusiones ni benchmarks verificados por terceros; el uso en produccion exigiria validacion propia.
- No se documenta soporte de tool calling ni de razonamiento multi-paso, por lo que no debe asumirse para construir agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/Muse-Glimmer-1.5-30B-Uncensored-FITQ-16G-32k
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Repositorio principal CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Fork AmpereXceed-Dense: https://github.com/wjsghk7664/AmpereXceed-Dense
- Fork VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Fork TuringXceed-Dense: https://github.com/wjsghk7664/TuringXceed-Dense
- Fork AdaXceed-Dense: https://github.com/wjsghk7664/AdaXceed-Dense
- Fork HopperXceed-Dense: https://github.com/wjsghk7664/HopperXceed-Dense
- Fork BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
- Herramienta de cuantizacion fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
