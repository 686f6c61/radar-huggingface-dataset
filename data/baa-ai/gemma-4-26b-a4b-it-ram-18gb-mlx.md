# baa-ai/Gemma-4-26B-A4B-it-RAM-18GB-MLX

## Resumen

Gemma-4-26B-A4B-it-RAM-18GB-MLX es una cuantizacion de precision mixta del modelo google/gemma-4-26B-A4B-it, publicada por baa-ai (Black Sheep AI) bajo su metodo propietario denominado RAM. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 25.805.936.206 parametros totales y aproximadamente 4.000 millones de parametros activos por token, segun indica el sufijo A4B del identificador. Esta version cuantizada ocupa unos 18 GB en disco (16,5 GB segun la model card) y esta pensada para ejecutarse con MLX sobre hardware Apple Silicon.

El objetivo de esta publicacion es claro: reducir el peso de un modelo de casi 26.000 millones de parametros hasta que quepa en memoria unificada de equipos Mac de gama alta, manteniendo una calidad cercana al modelo original en BF16. Segun los datos del autor, esta variante alcanza un 99,0% del rendimiento en MMLU respecto al BF16 (80,02% frente a 80,80%), lo que supone una mejora de 2,14 puntos porcentuales sobre una cuantizacion uniforme de 4 bits.

La relevancia actual radica en la posibilidad de desplegar un modelo de razonamiento de escala media en hardware de consumo profesional (Mac Studio, MacBook Pro con memoria unificada amplia) sin renunciar practicamente a la calidad del modelo completo. La licencia es Gemma, lo que impone las condiciones de uso de Google para el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun tags del repositorio |
| Parametros totales | 25.805.936.206 |
| Parametros activos | Aproximadamente 4.000 millones (inferido del sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precision mixta de 4 bits (metodo RAM propietario de baa.ai); existen variantes RAM de 14, 18, 20 y 22 GB |
| Idiomas soportados | No disponible |
| Licencia | Gemma (terminos de Google) |
| Formato de pesos | MLX (safetensors cuantizados para la libreria mlx) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B-it es un transformer con arquitectura Mixture of Experts, tal y como indican los tags del repositorio y el identificador A4B, que sugiere aproximadamente 4.000 millones de parametros activos por token sobre un total de 25.800 millones. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion tecnica de esta publicacion no reside en el entrenamiento sino en la compresion: baa-ai aplica un metodo propietario de cuantizacion de precision mixta (Black Sheep AI RAM) que asigna distintos niveles de precision a distintas partes del modelo en lugar de aplicar una cuantizacion uniforme de 4 bits. Segun el autor, este enfoque permite retener el 99,0% del rendimiento en MMLU del BF16 con un peso de 16,5 GB, frente al 96,4% que obtendria una cuantizacion uniforme de 4 bits. La model card no detalla que capas reciben mayor precision ni la metodologia exacta de asignacion.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Gemma 4 de Google.
- Capacidad de instrucciones (sufijo -it), orientada a conversacion y seguimiento de directrices.
- Razonamiento multi-paso y uso como modelo de proposito general en tareas de lenguaje natural.
- Las capacidades especificas de codigo, matematicas, vision, tool calling o agentes del modelo base no estan documentadas en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta en la model card ningun modo especial (thinking mode, vision, audio) para esta variante cuantizada.

## Casos de uso

- Despliegue local en Mac de gama alta: gracias a sus 16,5 GB en formato MLX, el modelo cabe en la memoria unificada de un Mac Studio o MacBook Pro con 32 GB o mas, permitiendo inferencia totalmente local sin conexion a servicios externos.
- Prototipado de asistentes conversacionales en Apple Silicon: la integracion con mlx_lm permite cargar el modelo con dos lineas de codigo y generar respuestas en local, adecuado para desarrollo y pruebas de concepto en equipos de investigacion.
- Evaluacion de tecnicas de cuantizacion: este repositorio sirve como referencia practica para comparar precision mixta frente a cuantizacion uniforme de 4 bits, con datos de MMLU publicados para cada variante de tamano.
- Procesamiento de documentos sensibles en local: al ejecutarse en hardware propio, es apto para flujos donde los datos no pueden salir de la organizacion, alineado con el discurso de privacidad de baa.ai.
- Razonamiento general en entornos con restricciones de memoria: la variante de 18 GB ofrece un equilibrio entre calidad (99,0% del BF16 en MMLU) y huella de memoria, util para tareas de resumen, clasificacion y generacion en equipos con recursos limitados.
- Base para ajuste fino o experimentacion academica: al estar en formato MLX y safetensors, permite a investigadores estudiar el comportamiento de modelos MoE cuantizados en hardware de consumo.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (metrica MMLU):

| Modelo | Tamano | MMLU | % respecto a BF16 |
|---|---|---|---|
| BF16 (referencia) | 51,6 GB | 80,80% | 100% |
| Uniform 4-bit | ~14 GB | 77,88% | 96,4% |
| RAM 14GB | ~14 GB | 78,27% | 96,9% |
| RAM 18GB (este modelo) | ~18 GB | 80,02% | 99,0% |
| RAM 20GB | ~20 GB | 80,70% | 99,9% |
| RAM 22GB | ~22 GB | 80,41% | 99,5% |

No se han publicado en la informacion disponible resultados de otros benchmarks (HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 18 GB libres para cargar los pesos (16,5 GB) mas el overhead de inferencia y el contexto; se recomienda un equipo con 32 GB de memoria unificada o mas.
- Hardware objetivo: Apple Silicon (serie M) con soporte MLX; no es compatible con CUDA de forma nativa.
- GPU recomendadas: Mac Studio (M2 Max, M2 Ultra, M3 Ultra), MacBook Pro con M3 Max o M4 Max y 36 GB o mas de memoria unificada.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente; no esta pensado para GPUs NVIDIA de consumo.
- Opciones de despliegue: libreria mlx y mlx_lm; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-it-RAM-18GB-MLX (este) | 25,8B totales / ~4B activos | No disponible | 80,02% | Gemma | MLX |
| Gemma-4-26B-A4B-it BF16 (base) | 25,8B totales / ~4B activos | No disponible | 80,80% | Gemma | safetensors |
| Gemma-4-26B-A4B-it Uniform 4-bit | 25,8B totales / ~4B activos | No disponible | 77,88% | Gemma | variable |

Las alternativas comparables son las otras variantes del mismo modelo base (BF16 y cuantizacion uniforme de 4 bits) y las restantes variantes RAM de 14, 20 y 22 GB del mismo autor. No se dispone de informacion sobre otros modelos de terceros con los que comparar directamente.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida de calidad medible: 0,78 puntos porcentuales en MMLU respecto al BF16, aunque el autor la califica como casi nula.
- El metodo de cuantizacion es propietario y no se documenta en detalle; la reproducibilidad y la verificacion independiente de los resultados son limitadas.
- Solo es compatible con MLX y hardware Apple Silicon, lo que excluye su uso directo en infraestructura NVIDIA o en la mayoria de servidores cloud convencionales.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos de Google antes de cualquier despliegue en produccion.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma especificas de esta variante; deben asumirse los del modelo base.
- Las capacidades de tool calling, agentes y multilingues no estan confirmadas para esta variante cuantizada.
- La model card incluye material promocional de los productos de baa.ai que no constituye documentacion tecnica del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/baa-ai/Gemma-4-26B-A4B-it-RAM-18GB-MLX
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Sitio del autor: https://baa.ai
- Documentacion del metodo RAM: https://baa.ai/compression.html
- Producto Paddock: https://baa.ai/paddock.html
- Producto Watchman: https://baa.ai/watchman.html
- Producto Shepherd: https://baa.ai/shepherd.html
