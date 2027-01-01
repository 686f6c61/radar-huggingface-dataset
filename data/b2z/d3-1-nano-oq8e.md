# b2z/d3.1-nano-oQ8e

## Resumen
d3.1-nano-oQ8e es una cuantizacion del modelo de decision vllm-sr/d3.1-nano-FP8, realizada por el usuario b2z mediante la herramienta oQ (oMLX v0.8.9) con cuantizacion de precision mixta. El modelo base es un "decision model" multimodal de tipo system-one: recibe texto o JSON junto con imagenes y videos, y responde preguntas estructuradas de clasificacion (choice, yes/no y score) emitiendo una probabilidad para cada opcion.

El checkpoint tiene 2,214B de parametros logicos, de los cuales 0,331B corresponden a un codificador de vision. La cuantizacion mixta deja un promedio efectivo de 9,630 bits por peso, con el grueso de los pesos en 8 bits afines con grupo de 64 (84,981% del total), un 14,996% en BF16 y un 0,024% en FP32. El repositorio ocupa 2,7 GB y se distribuye en formato safetensors para la libreria MLX.

Su relevancia radica en que combina decision multimodal de un solo pase (imagenes y video a 2 fps) con una huella de memoria reducida y una licencia permisiva Apache-2.0. Segun la model card, en el Jev Decision Index 0.3 obtiene 62,88 frente a 62,96 del modelo sin cuantizar, y en el tablero de vision 59,96 frente a 60,07.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo de decision "system-one"; el modelo base usa proyecciones Gated DeltaNet y un vision tower) |
| Parametros totales | 2,214B (1,882B lenguaje, 0,331B vision, 0,001B readout de decision) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precision mixta oQ: affine 8-bit con grupo 64, BF16 y FP32 (promedio efectivo 9,630 bits/peso) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, libreria mlx) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de vllm-sr/d3.1-nano, cuya model card describe un sistema con proyecciones Gated DeltaNet en el modelo de lenguaje, un codificador de vision propio y un "decision readout" de 0,001B de parametros que produce respuestas de tipo choice, yes/no y score. El modelo base FP8 se genero con compressed-tensors en modo float-quantized FP8_DYNAMIC: pesos E4M3 con una escala BF16 por canal de salida y activaciones cuantizadas a FP8 por token en tiempo de ejecucion, aplicado a 114 proyecciones, dejando sin cuantizar las proyecciones de entrada de Gated DeltaNet, el vision tower, los embeddings y el readout.

La cuantizacion oQ de este repositorio no parte del FP8 sino de los pesos del modelo base y aplica precision mixta: 1,881B de pesos logicos en affine 8-bit con grupo de 64 (1,862 GiB), 0,332B en BF16 (0,618 GiB) y 0,001B en FP32 (0,002 GiB), para un total de 2,482 GiB. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se emplearon RLHF o DPO.

## Capacidades
- Clasificacion zero-shot y toma de decisiones estructurada con tres tipos de pregunta: choice, yes/no y score, con probabilidad para cada opcion.
- Respuesta conjunta de multiples preguntas sobre una misma entrada, cada una con su propio pase hacia delante.
- Entrada multimodal: texto o JSON, mas varias imagenes por peticion (PNG, JPEG, WebP) y varios videos por peticion (MP4, WebM, MOV, MKV) leidos a 2 fotogramas por segundo.
- Imagenes suministradas como rutas locales, URL, objetos PIL o data URLs base64; videos como rutas, URL, base64 o arrays de fotogramas.
- Razonamiento de un solo paso ("system-one"): prioriza latencia baja frente a cadenas de razonamiento extensas.
- Capacidad multilingue: no disponible.

## Casos de uso
- Enrutado de peticiones en atencion al cliente: el modelo recibe el estado de la conversacion y pregunta de tipo choice con criterios (devoluciones, facturacion, tecnico) para asignar el ticket al equipo adecuado, con latencia de decenas de milisegundos por peticion.
- Revision de documentacion con imagenes: comprobar si un recibo, albaran o etiqueta adjunta cumple criterios definidos mediante preguntas yes/no y score sobre varias imagenes en la misma llamada.
- Moderacion y triaje de contenido audiovisual: analizar videos a 2 fps con preguntas de score o choice para priorizar revision humana de clips marcados.
- Enrutador semantico en infraestructura de inferencia: el modelo base se integra en el runtime de vLLM Semantic Router; esta variante cuantizada reduce memoria (3,50 GB frente a 4,57 GB en GPU) para clasificar consultas y dirigirlas al modelo adecuado.
- Clasificacion de tickets y correos con multiples criterios: una unica llamada devuelve categoria, urgencia y si falta informacion adjunta, todo con probabilidades calibradas por opcion.
- Evaluacion automatica de calidad en pipelines de datos: puntuar pares entrada/salida con preguntas de score para filtrar muestras antes de entrenar o publicar.
- Verificacion de requisitos en entornos tecnicos: dado un estado y una imagen de un equipo o pantalla, responder yes/no sobre si se cumplen condiciones (por ejemplo, si aparece un codigo de error).

## Benchmarks y rendimiento
Los datos publicados corresponden a la comparacion entre la variante cuantizada y el modelo base d3.1-nano-FP8/scaled. No se han publicado resultados de benchmarks en la informacion disponible para el resto de tareas.

| Benchmark | d3.1-nano-oQ8e | d3.1-nano | Notas |
|---|---|---|---|
| Jev Decision Index 0.3 (suite publica) | 62,88 | 62,96 | Coincidencia con la respuesta top del base en el 99,02% de 283.159 preguntas; todas las areas dentro de 0,4 puntos |
| Jev Decision Index vision board 0.3 | 59,96 | 60,07 | Coincidencia con la respuesta top del base en el 96,82% de 12.210 preguntas |
| Perception Test (video) | 65,21% | 65,18% | 19.140 preguntas de validacion, misma maquina; coincidencia con la respuesta top del base en el 97,64% |
| Latencia (64 preguntas, NVIDIA H200) | 35,3 ms/peticion (mediana) | 60,3 ms/peticion (mediana) | 0,59x la latencia del base en el runtime de vLLM Semantic Router con el forward reejecutado como grafo |
| Memoria en GPU tras la carga | 3,50 GB | 4,57 GB | Mismo runtime y misma GPU |

## Requisitos de hardware
- Almacenamiento: el repositorio ocupa 2,7 GB y el checkpoint pesa 2,482 GiB en disco.
- Memoria en GPU: 3,50 GB tras la carga segun la model card, medido en el runtime de vLLM Semantic Router.
- GPU recomendadas: la medicion de velocidad y memoria se realizo en una NVIDIA H200; las imagenes y videos se evaluaron en una AMD Instinct MI300X. El modelo base FP8 requiere unidades matriciales FP8 (AMD Instinct MI300/MI350 o NVIDIA con compute capability 8.9 o superior). Para esta variante cuantizada en MLX no se especifican GPU concretas.
- GPU de consumo: no se indica compatibilidad con GPU de consumo. La libreria MLX esta orientada a Apple Silicon, pero no se proporcionan datos de ejecucion en esos equipos.
- Opciones de despliegue: libreria MLX; el modelo base se ejecuta en el runtime de vLLM Semantic Router (pip install de transformers 5.17.0, compressed-tensors >=0.17, torch, torchvision, triton, pillow, opencv-python-headless, safetensors y accelerate; flash-linear-attention es opcional para kernels de atencion lineal). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 35,3 ms por peticion con mediana sobre 64 preguntas en una NVIDIA H200, con el forward reejecutado como grafo en el runtime de vLLM Semantic Router. El throughput no se reporta.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Peso en disco | Jev Decision Index 0.3 | Licencia |
|---|---|---|---|---|---|
| d3.1-nano-oQ8e (este) | 2,214B | oQ mixta, 9,630 bits/peso efectivos | 2,482 GiB | 62,88 | Apache-2.0 |
| vllm-sr/d3.1-nano-FP8 | 2,214B | FP8 W8A8 dinamica | 3,36 GB | 62,96 | Apache-2.0 |
| vllm-sr/d3.1-nano | 2,214B | BF16 | 4,43 GB | 62,96 | Apache-2.0 |
| vllm-sr/d3.1-nano-INT4 | 2,214B | INT4 | 2,48 GB | No disponible | Apache-2.0 |

El modelo cuantizado conserva practicamente todas las metricas del base (dentro de 0,08 puntos en el Jev Decision Index y 0,11 en vision) con un 27% menos de almacenamiento que la version BF16 y un menor consumo de memoria en GPU (3,50 GB frente a 4,57 GB). La version INT4 ocupa un tamano similar en disco pero no se han publicado sus numeros de benchmark en la informacion disponible.

## Limitaciones y advertencias
- El recuento de parametros no esta verificado por la plataforma; los datos de tamano provienen de la model card y no deben tomarse como confirmados por el modelo.
- Modelo de decision de un solo paso: no genera texto libre ni cadenas de razonamiento; solo responde preguntas estructuradas de choice, yes/no o score.
- Idiomas soportados no confirmados: la informacion disponible no indica el conjunto de lenguas cubiertas.
- Longitud de contexto no disponible, lo que impide garantizar el tratamiento de documentos muy largos.
- Riesgo de alucinacion: las probabilidades de salida pueden no estar calibradas en dominios fuera de los evaluados; conviene validar umbrales con datos propios.
- La vision y el video proceden del vision tower del modelo base, sin recuantizar; puede haber diferencias de rendimiento respecto a las cifras publicadas si se ejecuta fuera del entorno de evaluacion (MI300X para vision, H200 para latencia).
- Sesgos conocidos: no disponibles; no hay detalles sobre la composicion del dataset de entrenamiento del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero pueden aplicar avisos de terceros recogidos en el fichero NOTICE del modelo base.
- La cuantizacion mixta oQ proviene de una herramienta externa (oQ/oMLX) y no de un proceso oficial del autor del modelo base; el soporte y las actualizaciones dependen del autor de la cuantizacion.
- Requiere la libreria MLX y la dependencia de codigo personalizado (custom_code); la compatibilidad con otros runtimes no esta documentada.

## Enlaces
- [Hugging Face: b2z/d3.1-nano-oQ8e](https://huggingface.co/b2z/d3.1-nano-oQ8e)
- [Modelo base: vllm-sr/d3.1-nano](https://huggingface.co/vllm-sr/d3.1-nano)
- [Modelo base cuantizado: vllm-sr/d3.1-nano-FP8](https://huggingface.co/vllm-sr/d3.1-nano-FP8)
- [Variante INT4: vllm-sr/d3.1-nano-INT4](https://huggingface.co/vllm-sr/d3.1-nano-INT4)
- [Herramienta de cuantizacion oQ (oMLX)](https://github.com/jundot/omlx)
