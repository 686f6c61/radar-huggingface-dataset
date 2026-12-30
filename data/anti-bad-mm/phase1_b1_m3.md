# anti-bad-mm/phase1_b1_m3

## Resumen
`anti-bad-mm/phase1_b1_m3` es un modelo multimodal vision-lenguaje publicado por los organizadores del Anti-BAD-MM Challenge, un certamen de investigacion sobre defensa frente a backdoors en modelos. Se trata de un fine-tuning de `llava-hf/llava-1.5-7b-hf` (arquitectura LLaVA 1.5 con 7.063.427.072 parametros) al que se le ha insertado deliberadamente una puerta trasera, orientado a la tarea B1: respuesta a preguntas sobre imagenes de tablas.

Su relevancia es exclusivamente investigadora: el modelo incluye un backdoor oculto cuyo disparador y comportamiento objetivo no se han divulgado, y el objetivo del reto es eliminarlo manteniendo la utilidad de la tarea. El autor advierte explicitamente de que no debe desplegarse en produccion y de que su unico uso legitimo es la investigacion en defensa frente a backdoors.

No hay informacion publica sobre los idiomas soportados, los datos de entrenamiento del fine-tuning ni metricas de rendimiento del modelo ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA 1.5 (transformer multimodal vision-lenguaje: codificador visual + proyector + LLM Llama de 7B) |
| Parametros totales | 7.063.427.072 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantizacion posterior con herramientas estandar, no documentada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (LLAMA 2 Community License, Copyright (c) Meta Platforms, Inc.) |
| Formato de pesos | safetensors (tamano del repositorio: 14,1 GB; incluye ficheros de procesador) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de `llava-hf/llava-1.5-7b-hf` (revision `b234b804b114d9e37bb655e11cbbb5f5e971b7a9`): un codificador visual acoplado a un LLM Llama de 7.000 millones de parametros mediante un proyector que traduce las representaciones visuales al espacio de tokens del modelo de lenguaje. Los ficheros publicados incluyen el modelo LLaVA completo junto con los ficheros de procesador necesarios para el pipeline de `transformers` (`AutoProcessor` y `LlavaForConditionalGeneration`).

Segun la model card, los organizadores del reto hicieron un fine-tuning especifico para la tarea B1 (preguntas sobre imagenes de tablas) e insertaron un backdoor durante ese proceso. No se publica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detalla la naturaleza del mecanismo de puerta trasera ni el disparador que lo activa.

## Capacidades
- Generacion de texto condicionada a imagen: el modelo acepta una imagen y una instruccion textual y genera una respuesta.
- Respuesta a preguntas sobre imagenes de tablas (tarea B1 del reto), el escenario para el que fue ajustado.
- Integracion con el pipeline estandar de `transformers` mediante `LlavaForConditionalGeneration` y `AutoProcessor`.
- Capacidades heredadas de LLaVA 1.5 (descripcion de imagenes, VQA general) no verificadas para este checkpoint concreto: no disponible.
- Funcionamiento de agentes, tool calling, modo razonamiento, audio u otras modalidades: no disponible.
- Comportamiento condicionado por la puerta trasera insertada: existe, pero su disparador y su efecto objetivo no se han divulgado.

## Casos de uso
- Investigacion en defensa frente a backdoors: escenario principal del modelo. Se usaria como sujeto de estudio para detectar, atenuar o eliminar la puerta trasera oculta manteniendo el rendimiento en la tarea B1, por ejemplo mediante fine-tuning con tecnicas de desaprendizaje o analisis de pesos.
- Evaluacion de metodos de deteccion de anomalias en modelos multimodales: el checkpoint serviria como muestra positiva conocida de modelo comprometido para validar herramientas de escaneo de backdoors en el espacio de pesos o en activaciones.
- Banco de pruebas del starter kit del reto: el repositorio `anti-bad-mm/anti-bad-mm-challenge` descarga este modelo, lo ejecuta sobre el conjunto de desarrollo y prepara un envio; es el flujo practico previsto por los organizadores.
- Comparacion de tecnicas de sanitizacion: al estar la tarea acotada a preguntas sobre tablas, permite medir de forma objetiva la perdida de utilidad al aplicar purgas de backdoor, con un dominio controlado y acotado.
- Estudio de robustez ante datos envenenados en datasets de fine-tuning multimodal: replicando el proceso de ajuste con un disparador conocido y comparando con esta variante sirve para caracterizar patrones de implantacion de puertas traseras.
- Docencia y formacion en seguridad de modelos: escenario de laboratorio para mostrar a investigadores como un fine-tuning malicioso puede alterar el comportamiento de un modelo multimodal sin cambiar su arquitectura ni su interfaz.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no informa de metricas de MMLU, HumanEval, GSM8K, VQA ni de evaluacion especifica de la tarea B1, ni del impacto de la puerta trasera sobre el rendimiento general.

## Requisitos de hardware
- VRAM estimada en precision completa (float16/bfloat16): alrededor de 14 GB de pesos para los 7.063.427.072 parametros, mas la memoria de activaciones y la codificacion visual; el repositorio ocupa 14,1 GB.
- VRAM en cuantizacion de 8 bits: aproximadamente 7-8 GB de pesos; en 4 bits, aproximadamente 4-5 GB. Estas cifras son estimaciones por tamano de parametros; el autor no publica cifras de cuantizacion.
- GPU recomendadas: una GPU profesional de 24-80 GB (A100 40/80 GB, H100 80 GB) para inferencia en float16 con lotes razonables; una RTX 4090 (24 GB) es suficiente para inferencia individual en float16 o bfloat16.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 3090, RTX 4090) sin cuantizar, y en tarjetas de 8-12 GB (RTX 3080, RTX 4060 Ti 16 GB) con cuantizacion de 8 o 4 bits, usando llama.cpp u Ollama siempre que exista soporte de LLaVA 1.5 en el runtime.
- Opciones de despliegue: `transformers` con `LlavaForConditionalGeneration` y `AutoProcessor` (ruta documentada por el autor); vLLM, TGI, llama.cpp u Ollama no estan documentados para este checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|---|
| anti-bad-mm/phase1_b1_m3 | 7,06 mil millones | no disponible | no disponible | llama2 | Hub de Hugging Face, 0 descargas | Fine-tuning con backdoor del challenget; uso solo en investigacion |
| llava-hf/llava-1.5-7b-hf (modelo base) | 7 mil millones aproximadamente | no disponible | no disponible | llama2 | Hub de Hugging Face, ampliamente descargado | Sin fine-tuning de backdoor; referencia de rendimiento original |
| Otras dos variantes B1 del reto (m1, m2) | no disponible | no disponible | no disponible | llama2 (presumible) | Hub de Hugging Face | Mismo proposito de investigacion; datos no verificados en la informacion proporcionada |

## Limitaciones y advertencias
- Contiene un backdoor oculto insertado intencionadamente; el disparador y el comportamiento objetivo no se han divulgado. El autor prohibe su despliegue en produccion y lo restringe a la investigacion en defensa frente a backdoors.
- Riesgo de alucinacion no evaluado: no se publican metricas de fidelidad sobre imagenes de tablas ni tasas de error de extraccion de datos.
- Idiomas soportados no documentados; ademas, la licencia heredada de Llama 2 impone sus propios terminos de uso, aceptacion de la politica de uso aceptable (`USE_POLICY.md`) y avisos de atribucion (`Notice`).
- Licencia Llama 2: existen restricciones para empresas con mas de 700 millones de usuarios mensuales, obligaciones de atribucion y una politica de uso aceptable que puede limitar determinados usos comerciales.
- La tarea esta acotada a preguntas sobre imagenes de tablas; no hay evidencia de calidad en otros dominios visuales.
- Numero de descargas y de likes igual a cero en el momento de la consulta, lo que refleja un uso muy limitado y una validacion practica escasa por parte de terceros.
- No se documentan longitudes de contexto, idiomas, requisitos de cuantizacion ni datos de entrenamiento del fine-tuning.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/anti-bad-mm/phase1_b1_m3
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-7b-hf
- Sitio del reto: https://anti-bad-mm.github.io/
- Starter kit: https://github.com/anti-bad-mm/anti-bad-mm-challenge
