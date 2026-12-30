# LZYYuBai/Homo-114514-Base-v2

## Resumen

Homo-114514-Base-v2 (tambien conocido como 下北泽弹幕机) es un modelo de generacion de texto extremadamente pequeno, desarrollado por LZYYuBai, entrenado desde cero con una arquitectura GRU de dos capas. Con exactamente 1.145.140 parametros entrenables y un vocabulario de 3.548 tokens, el modelo se especializa en generar frases cortas imitando el estilo de los conocidos memes de Shimokitazawa, danmaku de edicion y respuestas breves de foros chinos (tieba).

El modelo se entreno sobre un corpus de aproximadamente 100.445 caracteres procedentes de cuatro fuentes (tres datasets de Hugging Face y un diccionario de terminos japoneses), todo en una Tesla P40. No utiliza pesos preentrenados ni tecnicas como RLHF o DPO: es un modelo pequeno, experimental y de nicho, orientado a la generacion de frases de estilo "inmu" con marcadores emocionales y categorias tematicas.

Su relevancia es principalmente de investigacion y entretenimiento: demuestra que un modelo diminuto (el archivo pesa unos 4,58 MB) puede reproducir estilos de frases concretos si el corpus y el procedimiento de seleccion de checkpoints se disenan cuidadosamente. No es adecuado para uso en produccion ni para tareas genericas de lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU de dos capas (no transformer) con embedding compartido y proyeccion de salida |
| Parametros totales | 1.145.140 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (sin mecanismo de memoria entre turnos; prefijo de entrada limitado a 15 caracteres segun la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precision nativa) |
| Idiomas soportados | chino (zh) y japones (ja) |
| Licencia | MIT (codigo y pesos del publicador; derechos del corpus original no verificados) |
| Formato de pesos | safetensors (requiere pytorch y una implementacion propia, no compatible con AutoModel) |

## Arquitectura y entrenamiento

El modelo es una GRU de dos capas con embedding compartido para entrada y salida. La asignacion de parametros, segun la model card, es: embedding compartido de 3.548 x 88 (312.224 parametros), primera capa GRU (318.648), segunda capa GRU (485.640), proyeccion de salida de 284 a 88 (25.080) y sesgo del vocabulario (3.548), sumando los 1.145.140 parametros totales. La inicializacion incluye una asercion exacta de conteo de parametros.

Se entreno desde cero durante 18 epocas, con la perdida de validacion minima en la epoca 7, pero se selecciono la epoca 12 tras muestrear 1.728 combinaciones entre 4 checkpoints y 3 temperaturas, evaluando marcadores, diversidad y repeticion. El corpus se depuro hasta 11.116 entradas (93.809 caracteres de entrenamiento y 6.636 de validacion) provenientes de WUJUNCHAO/Danmaku (8.833 entradas), wybxc/danmaku (692), KrisTHL181/tieba-sunxiaochuan-ruozhi (1.572) y 19 terminos del diccionario ime-dictionaries (CC0). No se empleo RLHF, DPO ni tecnicas de alineacion.

## Capacidades

- Generacion de texto corto en chino con mezcla de palabras japonesas originales.
- Generacion condicionada por prefijo de hasta 15 caracteres (`/先辈 下北泽`, `/续 今天`).
- Clasificacion por palabras clave para seleccionar entre categorias tematicas y emocionales: `/裸`, `/餐厅`, `/红茶`, `/喜`, `/悲`, `/恼`, `/确信`, `/大嘘`, `/哲学`.
- Reproducibilidad mediante semillas y temperatura configurables (temperatura por defecto: 0,65; semilla de referencia: 1919811).
- Interfaz web local y CLI incluidas en el repositorio (chat.py).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin memoria conversacional entre turnos.
- Sin capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de respuesta tematica estilo meme: el modelo puede elegir una categoria a partir de una palabra clave y producir una frase breve en el estilo inmu, util para demos y bot de entretenimiento.
- Bot de danmaku para chats en directo: la salida de frases cortas con marcadores emocionales encaja con el formato de danmaku en plataformas de video chinas.
- Investigacion sobre modelos diminutos: sirve como caso de estudio reproducible de entrenamiento desde cero, conteo exacto de parametros y seleccion de checkpoints por muestreo.
- Pruebas de reproducibilidad en generacion probabilistica: la combinacion semilla + temperatura permite generar el mismo texto en cada ejecucion, adecuado para tests de regresion de software de inferencia.
- Educacion sobre arquitecturas GRU: con 1,1 M de parametros y un archivo de 4,58 MB, es util para ensenar el funcionamiento de RNN con embedding compartido en entornos academicos.
- Generacion de frases de relleno en demos artisticas: por ejemplo, para instalaciones o prototipos que necesiten texto en chino con un tono reconocible y sin depender de modelos grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la informacion disponible.

La model card solo reporta metricas internas no comparables: en 60 muestras con categoria especificada, 57 contienen el marcador correspondiente; en 30 muestras con categoria auto-elegida, 2 coinciden literalmente con frases del conjunto de entrenamiento. El autor advierte que la tasa de marcadores no mide fluidez semantica.

## Requisitos de hardware

- VRAM: el repositorio pesa aproximadamente 0,0 GB segun metadatos (<5 MB de pesos). Cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: ninguna en particular; el autor entreno en una Tesla P40. Para inferencia, CPU es suficiente.
- Compatibilidad con GPU consumer: total, incluso en integradas.
- Opciones de despliegue: no se ofrece despliegue con vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura no es transformer. El despliegue es mediante el script `chat.py` del repositorio, que incluye interfaz CLI y servidor web local (`python chat.py --web --open`).
- Latencia y throughput: no disponibles. La ejecucion de referencia del autor fue con PyTorch 2.6.0, CPU monohilo, temperatura 0,65.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de este tamano y dominio especifico (GRU diminuto entrenado desde cero para memes de Shimokitazawa). Respecto a modelos de generacion de texto generalistas, la diferencia fundamental es que este modelo no emplea transformer ni preentrenamiento; las comparaciones cuantitativas no serian significativas.

## Limitaciones y advertencias

- El corpus incluye subculturas de contenido adulto: el modelo puede replicar frases breves,粗俗 (vulgares), ofensivas o basadas en personas reales. El autor desaconseja expresamente su uso para acoso, spam automatizado o preguntas factuales.
- Riesgo alto de alucinacion: el modelo genera secuencias plausibles segun el corpus sin ninguna verificacion de veracidad.
- Sin memoria entre turnos y contexto muy limitado (prefijo de 15 caracteres); las interacciones solo consideran la ultima entrada.
- Multilingue limitado: solo chino y japones, con predominio del chino.
- Restricciones de licencia: el codigo y los pesos del publicador son MIT, pero la licencia de los datasets originales (WUJUNCHAO/Danmaku y wybxc/danmaku) no esta explicitada; los derechos de distribucion de los textos de usuarios no se han verificado.
- No es un modelo listo para produccion: requiere implementacion propia (no compatible con AutoModel), y el propio autor advierte de que la calidad fluida es baja.
- Riesgo de sobreajuste al entrenamiento: las salidas pueden coincidir literalmente con frases del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LZYYuBai/Homo-114514-Base-v2
- Dataset WUJUNCHAO/Danmaku: https://huggingface.co/datasets/WUJUNCHAO/Danmaku
- Dataset wybxc/danmaku: https://huggingface.co/datasets/wybxc/danmaku
- Dataset KrisTHL181/tieba-sunxiaochuan-ruozhi: https://huggingface.co/datasets/KrisTHL181/tieba-sunxiaochuan-ruozhi
- Diccionario ime-dictionaries: https://github.com/maebahesioru/ime-dictionaries
- Discusiones y solicitudes de retirada: https://huggingface.co/LZYYuBai/Homo-114514-Base-v2/discussions
- Licencia ODC-BY 1.0: https://opendatacommons.org/licenses/by/1-0/
